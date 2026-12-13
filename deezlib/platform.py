import fcntl
import functools
import json
import os
import posixpath
import re
import subprocess
import tempfile
import time
import tomllib
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

REPO_ROOT = Path(__file__).resolve().parents[1]
REPOS = ("openmarket-internal", "openmarket-registry")
PROBE = [
    "claude", "-p", "reply ok", "--model", "haiku", "--output-format", "stream-json",
    "--verbose", "--strict-mcp-config",
]
PROBE_TIMEOUT_SECONDS = 120
STOP_UTILIZATION = 0.90
WINDOW_CAP = 0.10
LEDGER = "platform-ledger.jsonl"
LEDGER_LOCK = "platform-ledger.lock"
GATE_LOCK = "platform-gate.lock"
GATE_GRANT_DATE = "2026-11-30"
GATE_WAIT_SECONDS = 1800
PLAYBOOK = "~/.claude/skills/clanker-mode/playbooks/platform.md"
RULE_SOURCE = REPO_ROOT / "skills" / "super-clanker" / "references" / "rules" / "platform.md"
FRICTION_DIR = Path.home() / "Documents" / "dev-notes" / "om-platform" / "friction"
FEATURE_SUBJECT = re.compile(r"^(feat|fix)\b")
IMPORT_EXTENSIONS = (".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs")
TEXT_OPENERS = "\"'`"
CLOSERS = {"[": "]", "{": "}", "(": ")"}
REVIEW_REPO = re.compile(
    r"^https://(?:(github\.com/[^/]+/[^/]+)/pull|(gitlab\.com/.+?)/-/merge_requests)/(\d+)/?$"
)
TIERS = ("low", "medium", "high")
AGENT_DOCS = ("AGENTS.md", "CLAUDE.md")
PATH_PUNCTUATION = "\"'()[]{},;:"
MANIFEST = "package.json"
EXPORT_CONDITIONS = ("bun", "import", "default")
BROAD_DIRECTORY_FILES = 200
PARAGRAPH = re.compile(r"\n[ \t]*\n")
RE_EXPORT = re.compile(r"\bexport\s+(?:type\s+)?(?:\*(?:\s+as\s+[\w$]+)?|\{[^}]*\})\s*from\s*(['\"])([^'\"\n]+)\1")
RE_EXPORT_LINE = r"(^|[^[:alnum:]_$.])export[[:space:]]+(type[[:space:]]+)?(\*|\{)"


class PlatformError(Exception):
    pass


@dataclass(frozen=True)
class Usage:
    utilization: float
    resets_at: int


@dataclass(frozen=True)
class ReportFile:
    path: Path
    stale: str | None = None


@dataclass(frozen=True)
class Package:
    root: str
    name: str | None
    exports: tuple | None


@dataclass(frozen=True)
class RepoConfig:
    name: str
    path: Path
    branch: str
    review: str | None
    shared: tuple
    high: tuple
    spread: str | None
    importer_limit: int
    source_suffixes: tuple
    suppressions: tuple
    ratchets: tuple
    largest: int
    largest_exclude: tuple


def config_for(name, hub_root=REPO_ROOT):
    path = Path(hub_root) / "projects" / name / "platform.toml"
    try:
        return _repo_config(name, tomllib.loads(path.read_text(encoding="utf-8")))
    except FileNotFoundError:
        raise PlatformError(f"no platform config for {name} at {path}") from None
    except KeyError as exc:
        raise PlatformError(f"platform config {path} has no {exc.args[0]}") from None
    except (tomllib.TOMLDecodeError, TypeError, ValueError, AttributeError) as exc:
        raise PlatformError(f"bad platform config {path}: {' '.join(str(exc).split())}") from None


def _repo_config(name, raw):
    return RepoConfig(
        name=name,
        path=Path(raw["path"]).expanduser(),
        branch=raw.get("branch", "main"),
        review=raw.get("review"),
        shared=tuple(raw.get("shared", ())),
        high=tuple(raw.get("high", ())),
        spread=raw.get("spread"),
        importer_limit=int(raw.get("importer_limit", 20)),
        source_suffixes=tuple(raw.get("source_suffixes", (".ts", ".tsx"))),
        suppressions=tuple(raw.get("suppressions", ())),
        ratchets=tuple((entry["file"], entry["name"]) for entry in raw.get("ratchets", ())),
        largest=int(raw.get("largest", 10)),
        largest_exclude=tuple(raw.get("largest_exclude", ())),
    )


def _git(directory, *args, ok=(0,)):
    done = subprocess.run(
        ["git", "-c", "core.quotePath=false", "-C", str(directory), *args], capture_output=True, text=True,
    )
    if done.returncode not in ok:
        raise PlatformError(f"git {' '.join(args[:2])} in {directory}: {done.stderr.strip()[-200:]}")
    return done.stdout


def parse_usage(lines):
    for line in lines:
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if not isinstance(event, dict) or "rate_limit_event" not in str(event.get("type", "")):
            continue
        info = event.get("rate_limit_info") or {}
        window = (info.get("unifiedWindows") or {}).get("seven_day") or {}
        utilization, resets_at = window.get("utilization"), window.get("resetsAt")
        if isinstance(utilization, (int, float)) and isinstance(resets_at, (int, float)):
            return Usage(float(utilization), int(resets_at))
    raise PlatformError("the probe printed no rate_limit_event with a seven_day window")


def probe(run=subprocess.run, timeout=PROBE_TIMEOUT_SECONDS):
    try:
        done = run(PROBE, capture_output=True, text=True, timeout=timeout, cwd=Path.home())
    except (OSError, subprocess.SubprocessError) as exc:
        raise PlatformError(f"usage probe failed: {exc}") from exc
    return parse_usage((done.stdout or "").splitlines())


def _matches(path, pattern):
    return PurePosixPath(path).full_match(pattern)


def _spread_key(path, pattern):
    depth = len(PurePosixPath(pattern).parts)
    parts = PurePosixPath(path).parts
    if len(parts) < depth or not _matches(PurePosixPath(*parts[:depth]), pattern):
        return None
    return PurePosixPath(*parts[:depth]).as_posix()


def tier(paths, config, count_importers, named=None):
    named = named or {}
    high = [f"{path} matches {glob}" for path in paths for glob in config.high if _matches(path, glob)]
    high += [reason for reason in (_named_reason(path, named) for path in paths) if reason]
    if high:
        return "high", high
    counts = {path: count_importers(path) for path in paths}
    uncertain = [f"cannot count importers of {path}, so it tiers high" for path, n in counts.items() if n is None]
    if uncertain:
        return "high", uncertain
    reasons = []
    if config.spread:
        areas = sorted({key for key in (_spread_key(p, config.spread) for p in paths) if key})
        if len(areas) > 1:
            reasons.append(f"spans {len(areas)} source areas: {', '.join(areas)}")
    reasons += [
        f"{path} has {count} importers, over {config.importer_limit}"
        for path, count in counts.items() if count > config.importer_limit
    ]
    return ("medium", reasons) if reasons else ("low", ["one area, few importers"])


def _named_reason(path, named):
    if path in named:
        return f"`{path}` is named in {named[path]}"
    for parent in PurePosixPath(path).parents:
        directory = f"{parent.as_posix()}/"
        if directory in named:
            return f"{path} is under `{directory}`, named in {named[directory]}"
    return None


def _targets(path):
    stem = posixpath.splitext(path)[0]
    if posixpath.basename(stem) == "index":
        return {stem, posixpath.dirname(stem)}
    return {stem}


def _strip_extension(specifier):
    root, extension = posixpath.splitext(specifier)
    return root if extension in IMPORT_EXTENSIONS else specifier


def _resolves(importer, specifier, targets):
    bare = _strip_extension(specifier)
    if bare.startswith("."):
        resolved = posixpath.normpath(posixpath.join(posixpath.dirname(importer), bare))
        return resolved in targets or resolved.removesuffix("/index") in targets
    tail = "/".join(bare.split("/")[-2:])
    return any(target.endswith(f"/{tail}") or target == tail for target in targets)


def _relative_importers(directory, path, ref, suffixes):
    targets = _targets(path)
    names = sorted({posixpath.basename(target) for target in targets if target})
    pattern = "['\"][^'\"]*/(" + "|".join(re.escape(name) for name in names) + r")(/index)?(\.[a-z]+)?['\"]"
    done = subprocess.run(
        ["git", "-c", "core.quotePath=false", "-C", str(directory), "grep", "-o", "-E", pattern, ref, "--",
         *(f"*{suffix}" for suffix in suffixes)],
        capture_output=True, text=True,
    )
    if done.returncode not in (0, 1):
        return None
    found = set()
    for line in done.stdout.splitlines():
        importer, _, quoted = line.removeprefix(f"{ref}:").partition(":")
        if importer != path and _resolves(importer, quoted.strip("'\"`"), targets):
            found.add(importer)
    return found


def _read_blobs(directory, ref, paths):
    request = "".join(f"{ref}:{path}\n" for path in paths).encode()
    done = subprocess.run(
        ["git", "-C", str(directory), "cat-file", "--batch"], input=request, capture_output=True,
    )
    if done.returncode != 0:
        return None
    blobs, at, out = {}, 0, done.stdout
    for path in paths:
        end = out.index(b"\n", at)
        header = out[at:end].split()
        at = end + 1
        if len(header) != 3:
            blobs[path] = None
            continue
        size = int(header[2])
        blobs[path] = out[at:at + size]
        at += size + 1
    return blobs


def _condition_targets(value):
    if value is None:
        return []
    if isinstance(value, str):
        return [value]
    if isinstance(value, list):
        return [target for item in value for target in _condition_targets(item)]
    if not isinstance(value, dict):
        raise ValueError(f"export target {value!r}")
    for condition in EXPORT_CONDITIONS:
        found = _condition_targets(value.get(condition))
        if found:
            return found
    return [target for item in value.values() for target in _condition_targets(item)]


def _export_entries(manifest):
    if not isinstance(manifest, dict):
        raise ValueError("manifest is not an object")
    exports = manifest.get("exports")
    if exports is None:
        entry = [manifest[key] for key in ("main", "module") if isinstance(manifest.get(key), str)]
        return ((".", tuple(entry + [f"./index{extension}" for extension in IMPORT_EXTENSIONS])),)
    if isinstance(exports, dict) and any(key.startswith(".") for key in exports):
        if not all(key.startswith(".") for key in exports):
            raise ValueError("exports mixes subpaths and conditions")
        return tuple((key, tuple(_condition_targets(value))) for key, value in exports.items())
    return ((".", tuple(_condition_targets(exports))),)


def _manifest_package(root, blob):
    try:
        manifest = json.loads(blob)
        exports = _export_entries(manifest)
    except (TypeError, ValueError):
        return Package(root, None, None)
    name = manifest.get("name")
    return Package(root, name if isinstance(name, str) and name else None, exports)


@functools.lru_cache(maxsize=16)
def _tree_files(directory, tree):
    listed = subprocess.run(
        ["git", "-c", "core.quotePath=false", "-C", directory, "ls-tree", "-r", "-z", "--name-only", tree],
        capture_output=True, text=True,
    )
    if listed.returncode != 0:
        return None
    return frozenset(p for p in listed.stdout.split("\0") if p)


@functools.lru_cache(maxsize=16)
def _packages_at(directory, tree):
    files = _tree_files(directory, tree)
    if files is None:
        return None
    manifests = sorted(p for p in files if posixpath.basename(p) == MANIFEST)
    blobs = _read_blobs(directory, tree, manifests)
    if blobs is None:
        return None
    return {
        posixpath.dirname(path): _manifest_package(posixpath.dirname(path), blob)
        for path, blob in blobs.items()
    }


def _tree_of(directory, ref):
    tree = subprocess.run(
        ["git", "-C", str(directory), "rev-parse", "--verify", "--quiet", f"{ref}^{{tree}}"],
        capture_output=True, text=True,
    )
    return tree.stdout.strip() if tree.returncode == 0 else None


def _owner(path, packages):
    for parent in PurePosixPath(path).parents:
        root = "" if parent.as_posix() == "." else parent.as_posix()
        if root in packages:
            return packages[root]
    return None


def _export_match(target, relative):
    clean = posixpath.normpath(target.removeprefix("./")) if target else ""
    if "*" not in clean:
        return "" if clean in (relative, _strip_extension(relative)) and clean else None
    head, _, tail = clean.partition("*")
    if relative.startswith(head) and relative.endswith(tail) and len(relative) > len(head) + len(tail):
        return relative[len(head):len(relative) - len(tail)]
    return None


def _package_specifiers(path, package):
    relative = posixpath.relpath(path, package.root or ".")
    specifiers = set()
    for subpath, targets in package.exports:
        for target in targets:
            star = _export_match(target, relative)
            if star is None:
                continue
            key = subpath.replace("*", star)
            specifiers.add(package.name if key == "." else f"{package.name}/{key.removeprefix('./')}")
    return specifiers


def _specifier_importers(directory, path, ref, suffixes, specifiers):
    patterns = [arg for spec in sorted(specifiers) for quote in "\"'" for arg in ("-e", f"{quote}{spec}{quote}")]
    done = subprocess.run(
        ["git", "-c", "core.quotePath=false", "-C", str(directory), "grep", "-l", "-F", *patterns, ref, "--",
         *(f"*{suffix}" for suffix in suffixes)],
        capture_output=True, text=True,
    )
    if done.returncode not in (0, 1):
        return None
    return {line.removeprefix(f"{ref}:") for line in done.stdout.splitlines()} - {path}


def _relative_targets(barrel, specifier, files):
    stem = posixpath.normpath(posixpath.join(posixpath.dirname(barrel), specifier))
    bare = _strip_extension(stem)
    candidates = {stem, *(f"{bare}{ext}" for ext in IMPORT_EXTENSIONS),
                  *(f"{bare}/index{ext}" for ext in IMPORT_EXTENSIONS)}
    return candidates & files


def _workspace_package(specifier, packages):
    named = [p for p in packages.values() if p.name and (specifier == p.name or specifier.startswith(f"{p.name}/"))]
    return max(named, key=lambda p: len(p.name), default=None)


def _workspace_targets(specifier, package, files):
    if package.exports is None:
        return None
    subpath = "." if specifier == package.name else f"./{specifier[len(package.name) + 1:]}"
    found = set()
    for key, targets in package.exports:
        head, star, tail = key.partition("*")
        if not star and key != subpath:
            continue
        if star and not (subpath.startswith(head) and subpath.endswith(tail) and len(subpath) > len(head) + len(tail)):
            continue
        value = subpath[len(head):len(subpath) - len(tail)] if star else ""
        for target in targets:
            resolved = posixpath.normpath(posixpath.join(package.root, target.replace("*", value)))
            if resolved in files:
                found.add(resolved)
    return found or None


@functools.lru_cache(maxsize=16)
def _re_exports_at(directory, tree, suffixes):
    files, packages = _tree_files(directory, tree), _packages_at(directory, tree)
    if files is None or packages is None:
        return None
    listed = subprocess.run(
        ["git", "-c", "core.quotePath=false", "-C", directory, "grep", "-l", "-E", RE_EXPORT_LINE, tree, "--",
         *(f"*{suffix}" for suffix in suffixes)],
        capture_output=True, text=True,
    )
    if listed.returncode not in (0, 1):
        return None
    barrels = [line.removeprefix(f"{tree}:") for line in listed.stdout.splitlines()]
    blobs = _read_blobs(directory, tree, barrels)
    if blobs is None or any(blob is None for blob in blobs.values()):
        return None
    edges, unresolved = {}, set()
    for barrel, blob in blobs.items():
        for match in RE_EXPORT.finditer(blob.decode("utf-8", "replace")):
            specifier = match.group(2)
            if specifier.startswith("."):
                targets = _relative_targets(barrel, specifier, files)
            else:
                package = _workspace_package(specifier, packages)
                if package is None:
                    continue
                targets = _workspace_targets(specifier, package, files)
                if targets is None:
                    unresolved.add(package.root)
                    continue
            for target in targets:
                edges.setdefault(target, set()).add(barrel)
    return edges, frozenset(unresolved)


def _reached_through(path, edges):
    reached, pending = {path}, [path]
    while pending:
        for barrel in edges.get(pending.pop(), ()):
            if barrel not in reached:
                reached.add(barrel)
                pending.append(barrel)
    return reached


def _reach_specifiers(path, packages, graph):
    edges, unresolved = graph
    specifiers = set()
    for reached in _reached_through(path, edges):
        package = _owner(reached, packages)
        if package is None:
            continue
        if package.exports is None or package.root in unresolved:
            return None
        found = _package_specifiers(reached, package)
        if found and package.name is None:
            return None
        specifiers |= found
    return specifiers


def importers(directory, path, ref, suffixes):
    tree = _tree_of(directory, ref)
    packages = None if tree is None else _packages_at(str(directory), tree)
    graph = None if packages is None else _re_exports_at(str(directory), tree, tuple(suffixes))
    if graph is None:
        return None
    specifiers = _reach_specifiers(path, packages, graph)
    if specifiers is None:
        return None
    if not path.endswith(tuple(suffixes)):
        return None if specifiers else 0
    found = _relative_importers(directory, path, ref, suffixes)
    if found is None:
        return None
    if specifiers:
        named = _specifier_importers(directory, path, ref, suffixes, specifiers)
        if named is None:
            return None
        found |= named
    return len(found)


def review_repo(url):
    found = REVIEW_REPO.match(url or "")
    return found and (found.group(1) or found.group(2))


def granted_review(url, hub_root=REPO_ROOT):
    repo = review_repo(url)
    return repo is not None and any(config_for(name, hub_root).review == repo for name in REPOS)


def review_config(url, hub_root=REPO_ROOT):
    repo = review_repo(url)
    for name in REPOS:
        config = config_for(name, hub_root)
        if repo is not None and config.review == repo:
            return config
    raise PlatformError(f"no platform config reviews {url}")


def review_head_ref(url):
    number = REVIEW_REPO.match(url).group(3)
    return f"merge-requests/{number}/head" if "/merge_requests/" in url else f"pull/{number}/head"


def fetch_review_head(config, url, sha):
    try:
        _git(config.path, "fetch", "--quiet", "origin", config.branch, sha)
    except PlatformError:
        _git(config.path, "fetch", "--quiet", "origin", config.branch, review_head_ref(url))
    try:
        _git(config.path, "cat-file", "-e", f"{sha}^{{commit}}")
    except PlatformError:
        raise PlatformError(f"{review_head_ref(url)} no longer points at {sha}") from None


def head_tier(config, url, sha):
    fetch_review_head(config, url, sha)
    return branch_tier(config, default_ref(config), sha, config.path)


def default_ref(config):
    return f"origin/{config.branch}"


def fetch_default(config, directory=None):
    _git(directory or config.path, "fetch", "--quiet", "origin", config.branch)
    return default_ref(config)


def repo_dir(config, cwd):
    try:
        here = _git(cwd, "rev-parse", "--path-format=absolute", "--git-common-dir").strip()
        home = _git(config.path, "rev-parse", "--path-format=absolute", "--git-common-dir").strip()
    except PlatformError:
        return config.path
    return Path(cwd) if Path(here).resolve() == Path(home).resolve() else config.path


def _backticked(paragraph):
    for line in paragraph.splitlines():
        for span in line.split("`")[1::2]:
            for word in (span, *span.split()):
                name = word.strip().strip(PATH_PUNCTUATION)
                if name:
                    yield name


def _climb(directory, packages):
    while True:
        yield directory
        if not directory or directory in packages:
            return
        directory = posixpath.dirname(directory)


def _resolutions(name, doc_dir, bases, packages):
    yield posixpath.normpath(name)
    if "/" not in name and "." not in name:
        return
    if doc_dir:
        yield posixpath.normpath(posixpath.join(doc_dir, name))
    for base in reversed(bases):
        for directory in _climb(base, packages):
            yield posixpath.normpath(posixpath.join(directory, name))


def _broad(directory, counts, packages):
    return "/" not in directory or directory in packages or counts[directory] >= BROAD_DIRECTORY_FILES


def named_paths(directory, ref):
    files = [path for path in _git(directory, "ls-tree", "-r", "-z", "--name-only", ref).split("\0") if path]
    present = set(files)
    counts = {}
    for path in files:
        for parent in PurePosixPath(path).parents:
            if parent.as_posix() != ".":
                counts[parent.as_posix()] = counts.get(parent.as_posix(), 0) + 1
    packages = {posixpath.dirname(path) for path in files if posixpath.basename(path) == MANIFEST}
    named = {}
    for doc in files:
        if posixpath.basename(doc) not in AGENT_DOCS:
            continue
        doc_dir = posixpath.dirname(doc)
        for paragraph in PARAGRAPH.split(_git(directory, "show", f"{ref}:{doc}")):
            bases = []
            for name in _backticked(paragraph):
                for candidate in _resolutions(name, doc_dir, bases, packages):
                    if candidate in present:
                        named.setdefault(candidate, doc)
                        bases.append(posixpath.dirname(candidate))
                        break
                    if candidate in counts:
                        bases.append(candidate)
                        if not _broad(candidate, counts, packages):
                            named.setdefault(f"{candidate}/", doc)
                        break
    return named


def changed_paths(directory, base, head):
    return [p for p in _git(directory, "diff", "--name-only", "-z", "--no-renames", f"{base}...{head}").split("\0") if p]


def branch_tier(config, base, head, directory):
    return tier(
        changed_paths(directory, base, head), config,
        lambda path: importers(directory, path, head, config.source_suffixes),
        named_paths(directory, base),
    )


def shared_share(config, since, until, ref=None):
    log = _git(
        config.path, "log", ref or config.branch, f"--since={since}T00:00:00", f"--until={until}T23:59:59",
        "--format=%x00%s", "--name-only",
    )
    patterns = {pattern: re.compile(pattern) for pattern in config.shared}
    hits = dict.fromkeys(config.shared, 0)
    commits = shared = 0
    for chunk in log.split("\x00")[1:]:
        subject, *files = [line for line in chunk.splitlines() if line]
        if not FEATURE_SUBJECT.match(subject):
            continue
        commits += 1
        touched = [p for p, regex in patterns.items() if any(regex.search(f) for f in files)]
        shared += bool(touched)
        for pattern in touched:
            hits[pattern] += 1
    return {
        "since": since, "until": until, "commits": commits, "shared": shared,
        "share": round(shared / commits, 4) if commits else 0.0, "hits": hits,
    }


def _skip_text(source, at):
    quote = source[at]
    at += 1
    while at < len(source) and source[at] != quote:
        at += 2 if source[at] == "\\" else 1
    return at + 1


def _skip_comment(source, at):
    if source.startswith("//", at):
        end = source.find("\n", at)
        return len(source) if end < 0 else end
    end = source.find("*/", at + 2)
    return len(source) if end < 0 else end + 2


def _top_level_entries(source, opener_at):
    closers = [CLOSERS[source[opener_at]]]
    at, count, pending = opener_at + 1, 0, True
    while at < len(source) and closers:
        char = source[at]
        if source.startswith(("//", "/*"), at):
            at = _skip_comment(source, at)
            continue
        if char.isspace():
            at += 1
            continue
        if len(closers) == 1 and char == closers[0]:
            break
        if len(closers) == 1 and pending:
            count, pending = count + 1, False
        if len(closers) == 1 and char == ",":
            pending = True
        if char in TEXT_OPENERS:
            at = _skip_text(source, at)
            continue
        if char in CLOSERS:
            closers.append(CLOSERS[char])
        elif char == closers[-1]:
            closers.pop()
        at += 1
    return count


def _ratchet_size(source, name):
    declared = re.search(rf"\b(?:const|let|var)\s+{re.escape(name)}\b[^=]*=", source)
    if declared is None:
        return None
    opener = re.compile(r"[\[{]").search(source, declared.end())
    return None if opener is None else _top_level_entries(source, opener.start())


def ratchet_sizes(config, ref=None):
    sizes = []
    for file, name in config.ratchets:
        try:
            source = _git(config.path, "show", f"{ref or config.branch}:{file}")
        except PlatformError:
            source = ""
        sizes.append({"file": file, "name": name, "size": _ratchet_size(source, name)})
    return sizes


def _tree(config, ref):
    entries = []
    for line in _git(config.path, "ls-tree", "-r", "-l", ref).splitlines():
        meta, _, path = line.partition("\t")
        size = meta.split()[-1]
        if size.isdigit():
            entries.append((path, int(size)))
    return entries


def _agents_md(entries):
    files = [{"path": p, "bytes": size} for p, size in entries if posixpath.basename(p) in ("AGENTS.md", "CLAUDE.md")]
    return {"files": len(files), "bytes": sum(f["bytes"] for f in files), "largest": sorted(
        files, key=lambda f: -f["bytes"])[:5]}


def _largest(config, entries):
    excluded = [re.compile(pattern) for pattern in config.largest_exclude]
    sources = [
        {"path": p, "bytes": size} for p, size in entries
        if p.endswith(config.source_suffixes) and not any(regex.search(p) for regex in excluded)
    ]
    return sorted(sources, key=lambda f: (-f["bytes"], f["path"]))[: config.largest]


def suppression_counts(config, ref=None):
    counts = {}
    for needle in config.suppressions:
        out = _git(config.path, "grep", "-c", "-F", "-e", needle, ref or config.branch, "--", ok=(0, 1))
        counts[needle] = sum(int(line.rsplit(":", 1)[1]) for line in out.splitlines() if ":" in line)
    return counts


def _markdown(report):
    share = report["share"]
    lines = [
        f"# Friction: {report['repo']} ({share['since']} to {share['until']})",
        "",
        f"- Shared-file share: {share['shared']} of {share['commits']} feat and fix commits "
        f"touched a shared file ({share['share'] * 100:.1f}%).",
        f"- AGENTS.md and CLAUDE.md: {report['agents_md']['files']} files, "
        f"{report['agents_md']['bytes']} bytes.",
        f"- Suppressions: {', '.join(f'{k} {v}' for k, v in report['suppressions'].items()) or 'none counted'}.",
        "",
        "## Shared files by commits touching them",
        "",
        *(f"- `{pattern}`: {count}" for pattern, count in sorted(
            share["hits"].items(), key=lambda item: -item[1])),
        "",
        "## Ratchet lists",
        "",
        *([f"- `{r['name']}` in `{r['file']}`: {'missing' if r['size'] is None else r['size']}"
           for r in report["ratchets"]] or ["- none configured"]),
        "",
        "## Largest source files",
        "",
        *(f"- `{f['path']}`: {f['bytes']} bytes" for f in report["largest"]),
        "",
    ]
    return "\n".join(lines)


def report_path(name, until, out_dir):
    return Path(out_dir) / f"{until}-{name}.json"


def _fetched_default(config, fall_back):
    try:
        return fetch_default(config), None
    except PlatformError as exc:
        if not fall_back:
            raise
        ref = default_ref(config)
        try:
            head = _git(config.path, "rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}").strip()
        except PlatformError:
            raise exc from None
        cause = " ".join(str(exc).split())
        return ref, f"{config.name}: fetch failed ({cause}); read the last fetched {ref} at {head[:10]}"


def friction(config, since, until, out_dir, fall_back=False):
    ref, stale = _fetched_default(config, fall_back)
    entries = _tree(config, ref)
    report = {
        "repo": config.name,
        "branch": config.branch,
        "head": _git(config.path, "rev-parse", ref).strip(),
        "stale": stale,
        "share": shared_share(config, since, until, ref),
        "ratchets": ratchet_sizes(config, ref),
        "agents_md": _agents_md(entries),
        "largest": _largest(config, entries),
        "suppressions": suppression_counts(config, ref),
    }
    json_path = report_path(config.name, until, out_dir)
    json_path.parent.mkdir(parents=True, exist_ok=True)
    md_path = json_path.with_suffix(".md")
    json_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    md_path.write_text(_markdown(report), encoding="utf-8")
    return report, json_path, md_path


def share_line(report):
    share = report["share"]
    return (
        f"{report['repo']}: {share['shared']} of {share['commits']} feat and fix commits "
        f"touched a shared file ({share['share'] * 100:.1f}%)"
    )


def ledger_path(root):
    return Path(root) / LEDGER


def ledger_rows(root):
    try:
        text = ledger_path(root).read_text(encoding="utf-8")
    except FileNotFoundError:
        return []
    rows = []
    for line in text.splitlines():
        try:
            row = json.loads(line)
        except ValueError:
            continue
        if isinstance(row, dict):
            rows.append(row)
    return rows


def ledger_lock_path(root):
    return Path(root) / LEDGER_LOCK


@contextmanager
def _ledger_locked(root):
    path = ledger_lock_path(root)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a") as handle:
        fcntl.flock(handle, fcntl.LOCK_EX)
        yield


def _write_rows(root, rows):
    path = ledger_path(root)
    handle, temp = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.")
    try:
        with os.fdopen(handle, "w", encoding="utf-8") as stream:
            stream.write("".join(json.dumps(row) + "\n" for row in rows))
        os.replace(temp, path)
    except BaseException:
        Path(temp).unlink(missing_ok=True)
        raise


def window_spent(rows, resets_at):
    return round(sum(
        max(0.0, row["after"] - row["before"]) for row in rows
        if row.get("resets_at") == resets_at and isinstance(row.get("after"), (int, float))
    ), 6)


def budget_refusal(usage, rows):
    if usage.utilization >= STOP_UTILIZATION:
        return f"weekly usage {usage.utilization:.0%} is at or above the 90% stop"
    spent = window_spent(rows, usage.resets_at)
    if spent >= WINDOW_CAP:
        return f"platform runs spent {spent * 100:.1f} points of this window; the cap is 10"
    return None


def _now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def check_budget(root, usage):
    rows = [
        {**row, "after": usage.utilization} if row.get("after") is None and row.get("ticket") else row
        for row in ledger_rows(root)
    ]
    return budget_refusal(usage, rows)


def record_started(root, started):
    with _ledger_locked(root):
        return _record_started(root, started)


def _record_started(root, started):
    rows = ledger_rows(root)
    opened, changed = [], False
    for ticket, run, asked in started:
        mine = [row for row in rows if row.get("ticket") == ticket]
        if any(run in row.get("runs", ()) for row in mine):
            continue
        running = next((row for row in mine if row.get("after") is None), None)
        if running is not None:
            running.setdefault("runs", []).append(run)
            changed = True
            continue
        last = mine[-1] if mine else None
        before, resets_at = (last["after"], last["resets_at"]) if last else (asked.utilization, asked.resets_at)
        row = {"at": _now(), "ticket": ticket, "runs": [run], "before": before, "after": None, "resets_at": resets_at}
        rows.append(row)
        opened.append(row)
    if opened or changed:
        _write_rows(root, rows)
    return opened


def close_run(root, usage):
    with _ledger_locked(root):
        return _close_run(root, usage)


def _close_run(root, usage):
    rows = ledger_rows(root)
    closing = [row for row in rows if row.get("after") is None]
    for row in closing:
        row.update(after=usage.utilization if row.get("ticket") else row.get("before"), closed_at=_now())
    if closing:
        _write_rows(root, rows)
    return closing[-1] if closing else None


def _platform_mandate(mandate):
    from deezlib.superclanker.config import PLATFORM_ACTOR, PLATFORM_SOURCE

    return (
        "platform" in mandate["rules"]
        and mandate["source"] == PLATFORM_SOURCE and mandate["sender"] == PLATFORM_ACTOR
    )


def _asked_reading(trigger):
    utilization, resets_at = trigger.meta.get("utilization"), trigger.meta.get("resets_at")
    if isinstance(utilization, (int, float)) and isinstance(resets_at, (int, float)):
        return Usage(float(utilization), int(resets_at))
    return None


def started_runs(root):
    from deezlib.superclanker.store import Store

    if not (Path(root) / "super.db").is_file():
        return []
    store = Store.open_read_only(root)
    try:
        runs = []
        for ticket, assignment, report in store.board():
            ran = report is not None or (assignment is not None and assignment.started_at)
            if not ran or not _platform_mandate(store.show(ticket.mandate_id)):
                continue
            reading = _asked_reading(store.ticket_origin(ticket.id))
            if reading is not None:
                runs.append((ticket.id, f"{assignment.id}@{assignment.started_at or ''}", reading))
        return runs
    finally:
        store.close()


def open_platform_ticket(root):
    from deezlib.superclanker.config import PLATFORM_SOURCE
    from deezlib.superclanker.domain import TicketState
    from deezlib.superclanker.store import Store

    if not (Path(root) / "super.db").is_file():
        return None
    store = Store.open_read_only(root)
    try:
        for ticket, _assignment, _report in store.board():
            if ticket.state is not TicketState.open:
                continue
            if "platform" in store.show(ticket.mandate_id)["rules"] or any(
                entry.text.startswith("playbook:") and entry.text.endswith("/platform.md")
                for entry in store.inputs(ticket.id)
            ):
                return ticket.id
        return next((trigger.id for trigger in store.queued() if trigger.source == PLATFORM_SOURCE), None)
    finally:
        store.close()


def ask_text(reports, usage, spent):
    stale = [report.stale for report in reports if report.stale]
    return " ".join([
        "Platform tick: start one platform ticket. Dispatch with --playbook platform "
        f"--rule platform; the playbook is {PLAYBOOK}.",
        f"Friction reports: {', '.join(str(report.path) for report in reports)}.",
        *(f"Stale: {note}." for note in stale),
        "The operator granted this platform ticket one whole-repo gate run through "
        f"`deez platform gate -- <command>` (grant dated {GATE_GRANT_DATE}); any other check stays scoped.",
        f"Weekly usage {usage.utilization:.0%}; platform runs spent {spent * 100:.1f} of 10 points this window.",
    ])


def tick(root, *, usage, open_ticket, started, reports, report_paths, ask, dry_run):
    if not dry_run:
        record_started(root, started())
    running = open_ticket()
    if running:
        return [f"refused: {running} is an open platform ask or ticket; one runs at a time"]
    try:
        current = usage()
    except PlatformError as exc:
        return [f"refused: usage unknown ({exc})"]
    if not dry_run:
        close_run(root, current)
    rows = ledger_rows(root)
    refusal = budget_refusal(current, rows)
    if refusal:
        return [f"refused: {refusal}"]
    spent = window_spent(rows, current.resets_at)
    if dry_run:
        paths = report_paths()
        planned = [ReportFile(path) for path in paths if Path(path).suffix == ".md"]
        return [f"would ask: {ask_text(planned, current, spent)}", f"would write: {', '.join(map(str, paths))}"]
    text = ask_text(reports(), current, spent)
    ask(text, current)
    return [f"asked: {text}"]


def gate_lock_path(root):
    return Path(root) / GATE_LOCK


def gate(root, command, wait_seconds=GATE_WAIT_SECONDS, run=subprocess.run, poll_seconds=0.1):
    if not command:
        raise PlatformError("gate needs a command after --")
    path = gate_lock_path(root)
    path.parent.mkdir(parents=True, exist_ok=True)
    deadline = time.monotonic() + wait_seconds
    with path.open("a") as handle:
        while True:
            try:
                fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except BlockingIOError:
                if time.monotonic() >= deadline:
                    raise PlatformError(
                        f"another whole-repo gate holds {path}; waited {wait_seconds:g}s, ran nothing"
                    ) from None
                time.sleep(poll_seconds)
        code = run(command).returncode
    return 128 - code if code < 0 else code


def _place_rule(target, apply):
    if target.exists():
        return f"{'kept' if apply else 'would keep'} {target}"
    if not apply:
        return f"would copy {RULE_SOURCE} to {target}"
    target.parent.mkdir(parents=True, exist_ok=True)
    try:
        with target.open("x", encoding="utf-8") as handle:
            handle.write(RULE_SOURCE.read_text(encoding="utf-8"))
    except FileExistsError:
        return f"kept {target}"
    return f"copied {RULE_SOURCE} to {target}"


def setup(hub_root, root, home, apply, run=subprocess.run):
    from deezlib.superclanker import launchd, rules

    return [
        _place_rule(rules.rules_dir(root) / RULE_SOURCE.name, apply),
        *launchd.install(hub_root, root, home, apply=apply, run=run, labels=(launchd.PLATFORM_LABEL,)),
    ]
