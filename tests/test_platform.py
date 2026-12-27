import dataclasses
import fcntl
import json
import os
import plistlib
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
from unittest import mock

from deezlib import cli, platform
from deezlib.superclanker.domain import Strength
from deezlib.superclanker.sources import platform as platform_source
from deezlib.superclanker.sources import terminal
from deezlib.superclanker.store import Store

HUB = Path(__file__).resolve().parents[1]
EVENT = {
    "type": "rate_limit_event",
    "rate_limit_info": {
        "status": "allowed",
        "utilization": None,
        "resetsAt": 1796832000,
        "unifiedWindows": {"seven_day": {"utilization": 0.54, "resetsAt": 1796832000}},
    },
}

CONFIG = """
path = "{path}"
branch = "main"
shared = ['docs/TOOLS\\.md', 'harness-budgets\\.json']
high = ["**/AGENTS.md", "CLAUDE.md", ".github/**"]
spread = "packages/*/src/*"
importer_limit = 2
source_suffixes = [".ts"]
suppressions = ["@ts-expect-error", "biome-ignore"]
largest = 2
largest_exclude = ['\\.generated\\.']
ratchets = [
  {{ file = "gate.test.ts", name = "NOT_YET_ROUTED" }},
  {{ file = "gate.test.ts", name = "BURN_DOWN" }},
  {{ file = "gate.test.ts", name = "UNCARDED" }},
  {{ file = "gate.test.ts", name = "MISSING" }},
]
"""

GATE = """
const NOT_YET_ROUTED: ReadonlySet<string> = new Set([
  // points
  "points",
  "a, b",
  /* markets ] */
  'markets',
]);
const BURN_DOWN: Record<string, number> = {
  "agent/x.ts": 3,
  "agent/y.ts": 2,
};
export const UNCARDED: ReadonlyMap<string, string> = new Map([
  ["order_cancel", "reduces exposure"],
  ["order_twap_cancel", `stops ${"slices"}`],
]);
"""


def git(repo, *args, env=None):
    return subprocess.run(
        ["git", "-C", str(repo), *args], capture_output=True, text=True, check=True,
        env={**os.environ, **(env or {})},
    ).stdout


def commit(repo, subject, files, when="2026-11-10T12:00:00"):
    for name, text in files.items():
        path = repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", subject,
        env={"GIT_AUTHOR_DATE": when, "GIT_COMMITTER_DATE": when})
    return git(repo, "rev-parse", "HEAD").strip()


class FixtureRepo(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.repo = self.tmp / "repo"
        self.repo.mkdir()
        git(self.repo, "init", "-q", "-b", "main")
        git(self.repo, "config", "user.email", "person1@example.com")
        git(self.repo, "config", "user.name", "person1")
        git(self.repo, "remote", "add", "origin", str(self.repo))
        self.hub = self.tmp / "hub"
        (self.hub / "projects" / "fixture").mkdir(parents=True)
        (self.hub / "projects" / "fixture" / "platform.toml").write_text(
            CONFIG.format(path=self.repo), encoding="utf-8"
        )
        self.config = platform.config_for("fixture", self.hub)


class UsageTest(unittest.TestCase):
    def test_reads_the_seven_day_window_not_the_top_level_utilization(self):
        lines = ["not json", json.dumps({"type": "system"}), json.dumps(EVENT)]

        usage = platform.parse_usage(lines)

        self.assertEqual(usage, platform.Usage(0.54, 1796832000))

    def test_output_without_the_event_is_an_error(self):
        with self.assertRaisesRegex(platform.PlatformError, "rate_limit_event"):
            platform.parse_usage([json.dumps({"type": "result"})])

    def test_probe_runs_one_haiku_call_with_a_timeout(self):
        seen = {}

        def run(argv, **kwargs):
            seen.update(argv=argv, **kwargs)
            return subprocess.CompletedProcess(argv, 0, json.dumps(EVENT) + "\n", "")

        self.assertEqual(platform.probe(run=run).utilization, 0.54)
        self.assertEqual(seen["argv"][:2], ["claude", "-p"])
        self.assertIn("haiku", seen["argv"])
        self.assertIn("stream-json", seen["argv"])
        self.assertGreater(seen["timeout"], 0)

    def test_a_probe_that_times_out_is_an_error(self):
        def run(argv, **_kwargs):
            raise subprocess.TimeoutExpired(argv, 1)

        with self.assertRaisesRegex(platform.PlatformError, "usage probe failed"):
            platform.probe(run=run)


class TierTest(FixtureRepo):
    def tier(self, paths, counts=None):
        counts = counts or {}
        return platform.tier(paths, self.config, lambda path: counts.get(path, 0))[0]

    def test_a_high_glob_wins_at_any_depth(self):
        self.assertEqual(self.tier(["AGENTS.md"]), "high")
        self.assertEqual(self.tier(["packages/cli/src/agent/AGENTS.md", "README.md"]), "high")
        self.assertEqual(self.tier([".github/workflows/ci.yml"]), "high")

    def test_two_top_level_source_areas_are_medium(self):
        self.assertEqual(self.tier(["packages/cli/src/actions/a.ts"]), "low")
        self.assertEqual(
            self.tier(["packages/cli/src/actions/a.ts", "packages/cli/src/agent/b.ts"]), "medium"
        )

    def test_a_source_file_over_the_importer_limit_is_medium(self):
        self.assertEqual(self.tier(["packages/cli/src/a/x.ts"], {"packages/cli/src/a/x.ts": 2}), "low")
        self.assertEqual(self.tier(["packages/cli/src/a/x.ts"], {"packages/cli/src/a/x.ts": 3}), "medium")

    def test_an_importer_count_it_cannot_read_tiers_high(self):
        level, reasons = platform.tier(["packages/cli/src/a/x.ts"], self.config, lambda _p: None)

        self.assertEqual(level, "high")
        self.assertIn("cannot count importers of packages/cli/src/a/x.ts", " ".join(reasons))

    def test_an_uncountable_path_tiers_high_beside_a_spread_and_a_busy_file(self):
        counts = {"packages/cli/src/a/x.ts": 9, "packages/sdk/src/b/y.ts": None}

        level, _reasons = platform.tier(list(counts), self.config, counts.get)

        self.assertEqual(level, "high")

    def test_a_path_outside_the_source_suffixes_is_still_asked(self):
        asked = []

        platform.tier(["docs/a.md"], self.config, lambda path: asked.append(path) or 0)

        self.assertEqual(asked, ["docs/a.md"])

    def test_importers_resolve_relative_imports_on_the_branch(self):
        commit(self.repo, "feat: base", {
            "src/shared/fmt.ts": "export const f = 1;\n",
            "src/shared/index.ts": "export * from './fmt';\n",
            "src/a.ts": "import { f } from './shared/fmt.js';\n",
            "src/b/c.ts": "import { f } from \"../shared/fmt\";\n",
            "src/other/fmt.ts": "export const g = 1;\n",
            "src/d.ts": "import { g } from './other/fmt';\n",
            "src/e.ts": "import { h } from './shared';\n",
        })

        self.assertEqual(platform.importers(self.repo, "src/shared/fmt.ts", "HEAD", (".ts",)), 3)
        self.assertEqual(platform.importers(self.repo, "src/shared/index.ts", "HEAD", (".ts",)), 1)
        self.assertEqual(platform.importers(self.repo, "src/a.ts", "HEAD", (".ts",)), 0)
        self.assertIsNone(platform.importers(self.repo, "src/a.ts", "no-such-ref", (".ts",)))

    def test_a_non_ascii_path_still_matches_the_high_globs(self):
        base = commit(self.repo, "feat: base", {"src/a.ts": "1\n"})
        commit(self.repo, "ci: deploy", {".github/workflows/déploy.yml": "on: push\n"})

        level, reasons = platform.branch_tier(self.config, base, "HEAD", self.repo)

        self.assertEqual(level, "high")
        self.assertIn(".github/workflows/déploy.yml", reasons[0])

    def test_tier_of_a_branch_reads_its_changed_paths(self):
        base = commit(self.repo, "feat: base", {"src/a.ts": "1\n"})
        commit(self.repo, "docs: agents", {"pkg/AGENTS.md": "rules\n"})

        level, reasons = platform.branch_tier(self.config, base, "HEAD", self.repo)

        self.assertEqual(level, "high")
        self.assertIn("pkg/AGENTS.md", reasons[0])


class InternalHighTest(unittest.TestCase):
    def test_lockfiles_gates_and_the_capital_line_are_high(self):
        config = platform.config_for("openmarket-internal", HUB)
        for path in (
            "bun.lock",
            "renovate.json",
            "scripts/check-commit-message.ts",
            "scripts/check-renovate-coverage.ts",
            "packages/cli/src/actions/capital.ts",
            "packages/cli/src/mcp/capital-gate.ts",
            "packages/cli/src/agent/risk-tiers.ts",
            "packages/cli/src/plugin/floors.ts",
            "packages/cli/test/capital-parity.test.ts",
            "packages/cli/test/mcp-capital-gate.test.ts",
            "packages/cli/test/watch-chain-authority.test.ts",
            "packages/cli/test/risk-tiers.test.ts",
            "packages/cli/test/capital-arm.test.ts",
        ):
            with self.subTest(path=path):
                self.assertEqual(platform.tier([path], config, lambda _path: 0)[0], "high")


HOLE_SIX = (
    "packages/cli/src/cmd/confirm.ts",
    "packages/cli/src/mcp/server.ts",
    "packages/cli/src/runner/watching/chain-authority.ts",
    "packages/cli/src/runner/watching/money-reach.ts",
    "packages/cli/src/agent/approval-host.ts",
    "packages/cli/src/mcp/assistant-reach.ts",
    "packages/cli/src/agent/tools/runtime-written-fields.ts",
    "packages/cli/src/execution/hyperliquid/executor.ts",
    "packages/cli/test/watch-armed-execution.test.ts",
    "packages/cli/test/assistant-reach.test.ts",
    "packages/cli/test/watch-money-reach.test.ts",
    "packages/cli/answer-source-baseline.json",
    "packages/contracts/fixtures/wrun-conformance-v1/index.json",
    "docs-site/bun.lock",
    "scripts/changelog-collect.ts",
)


class NamedPathsTest(FixtureRepo):
    def setUp(self):
        super().setUp()
        self.config = dataclasses.replace(platform.config_for("openmarket-internal", HUB), path=self.repo)
        named = [path for path in HOLE_SIX if not path.startswith("packages/cli/src/mcp/")]
        self.base = commit(self.repo, "docs: agents", {
            **{path: "x\n" for path in HOLE_SIX},
            "packages/cli/src/agent/kept.ts": "x\n",
            "packages/cli/src/actions/plain.ts": "x\n",
            "packages/cli/package.json": "{}\n",
            "AGENTS.md": "".join(f"- `{path}` is load-bearing.\n" for path in named)
            + "Gates: `bun test packages/cli/test/assistant-reach.test.ts packages/cli/test/watch-money-reach.test.ts`.\n"
            + "The agent folder is `packages/cli/src/agent/`, and `docs/not-yet.md` is planned.\n"
            + "The CLI lives in `packages/cli`.\n",
            "packages/cli/CLAUDE.md": "See `packages/cli/src/mcp/server.ts`, `packages/cli/src/mcp/assistant-reach.ts`.\n",
        })

    def branch(self, files):
        git(self.repo, "checkout", "-q", "-B", "work", self.base)
        commit(self.repo, "work", files)
        return platform.branch_tier(self.config, self.base, "HEAD", self.repo)[0]

    def test_a_path_named_in_backticks_in_any_agents_or_claude_md_is_high(self):
        for path in HOLE_SIX:
            with self.subTest(path=path):
                self.assertEqual(self.branch({path: "changed\n"}), "high")

    def test_a_named_directory_makes_every_file_under_it_high(self):
        self.assertEqual(self.branch({"packages/cli/src/agent/kept.ts": "y\n"}), "high")
        self.assertEqual(self.branch({"packages/cli/src/agent/new.ts": "x\n"}), "high")

    def test_a_named_package_root_leaves_the_files_under_it_to_the_old_rules(self):
        self.assertEqual(self.branch({"packages/cli/src/x.ts": "x\n"}), "low")

    def test_a_named_file_is_high(self):
        self.assertEqual(self.branch({"packages/cli/src/mcp/server.ts": "changed\n"}), "high")

    def test_a_path_named_but_absent_at_base_and_unglobbed_keeps_the_old_rules(self):
        self.assertEqual(self.branch({"docs/not-yet.md": "x\n"}), "low")
        self.assertEqual(self.branch({"packages/cli/src/actions/plain.ts": "y\n"}), "low")
        self.assertEqual(
            self.branch({"packages/cli/src/actions/plain.ts": "y\n", "packages/sdk/src/b.ts": "x\n"}), "medium",
        )


WRUN_CLAUDE_MD = """# Rules

- The whole frame is read by `packages/sdk/src/wrun-render/` (`chart-output.ts`, `entries.ts`),
  and the reader's own `./open.ts`.
- `packages/cli` is the CLI; its entry is `main.ts`.

A later paragraph names `late.ts` and `docs/` and `packages/sdk/gen/`.
"""


class NamedDirectoriesTest(FixtureRepo):
    def setUp(self):
        super().setUp()
        self.config = dataclasses.replace(platform.config_for("openmarket-internal", HUB), path=self.repo)
        self.base = commit(self.repo, "docs: claude", {
            "packages/sdk/package.json": '{"name": "@openmarket/sdk"}',
            "packages/sdk/src/wrun-render/chart-output.ts": "x\n",
            "packages/sdk/src/wrun-render/entries.ts": "x\n",
            "packages/sdk/src/wrun-render/open.ts": "x\n",
            "packages/sdk/src/wrun-render/unnamed.ts": "x\n",
            "packages/sdk/src/plain.ts": "x\n",
            "packages/sdk/AGENTS.md": "Its reader is `./src/cut.ts`; see `src/wrun-host/venues.ts`.\n",
            "packages/sdk/src/cut.ts": "x\n",
            "packages/sdk/src/wrun-host/venues.ts": "x\n",
            "packages/cli/package.json": '{"name": "@openmarket/cli"}',
            "packages/cli/main.ts": "x\n",
            "packages/cli/other.ts": "x\n",
            "packages/cli/late.ts": "x\n",
            "docs/page.md": "x\n",
            **{f"packages/sdk/gen/f{i}.ts": "x\n" for i in range(200)},
            "CLAUDE.md": WRUN_CLAUDE_MD,
        })

    def branch(self, files):
        git(self.repo, "checkout", "-q", "-B", "work", self.base)
        commit(self.repo, "work", files)
        return platform.branch_tier(self.config, self.base, "HEAD", self.repo)[0]

    def test_every_file_under_a_named_directory_is_high(self):
        for path in (
            "packages/sdk/src/wrun-render/unnamed.ts",
            "packages/sdk/src/wrun-render/brand-new.ts",
            "packages/sdk/src/wrun-render/chart-output.ts",
        ):
            with self.subTest(path=path):
                self.assertEqual(self.branch({path: "changed\n"}), "high")

    def test_bare_and_relative_names_resolve_against_the_doc_and_the_paragraphs_directory(self):
        for path in (
            "packages/cli/main.ts",
            "packages/sdk/src/cut.ts",
            "packages/sdk/src/wrun-host/venues.ts",
        ):
            with self.subTest(path=path):
                self.assertEqual(self.branch({path: "changed\n"}), "high")

    def test_package_roots_top_level_folders_and_big_directories_stay_on_the_old_rules(self):
        for path in (
            "packages/cli/other.ts",
            "packages/cli/late.ts",
            "packages/sdk/src/plain.ts",
            "docs/page.md",
            "packages/sdk/gen/f7.ts",
        ):
            with self.subTest(path=path):
                self.assertEqual(self.branch({path: "changed\n"}), "low")


VENUE_CLAUDE_MD = """# WRun contract standard (hard rules)

- Governed venue names, rules and tables go only in the venue modules: the venue layer `packages/sdk/src/wrun-host/venues.ts` with `session-calendar.ts`, `session-facts-venues.ts`, `schema-passages-venues.ts` and `profiles-venues.ts` beside it, and for the sheet schema the retail subpath `packages/sdk/src/wrun-metadata-schema.ts` with `wrun-pin-venues.ts` and `wrun-market-facts-venues.ts`. `@openmarket/sdk/wrun-host-core`, `@openmarket/sdk/wrun-render`, `@openmarket/sdk/wrun-chart-output-zod-core` (the sheet schema's rules live in `wrun-metadata-schema-core.ts`), `@openmarket/sdk/wrun-strategy-report` (`packages/sdk/src/wrun-strategy-report/`, which imports nothing outside itself) and `@openmarket/sdk/wrun-twins` (`packages/sdk/src/wrun-twins/`, likewise; its captured data leaves out an explanation that names a governed venue) stay venue-neutral, comments included: `packages/sdk/test/wrun-host-core-closure.test.ts` and the build's `scripts/check-venue-neutral-dist.ts` refuse a governed venue name in them. A host core rule a venue changes reads the installed policy (`wrun-host/venue-policy.ts`) at call time; a sheet schema rule reads the retail sheet's words (`wrun-sheet-venue-words.ts`, installed by the retail subpath) at call time.

A later paragraph names `beside.ts`.
"""

VENUE_NAMED = (
    "packages/sdk/src/wrun-host/session-calendar.ts",
    "packages/sdk/src/wrun-host/session-facts-venues.ts",
    "packages/sdk/src/wrun-host/schema-passages-venues.ts",
    "packages/sdk/src/wrun-host/profiles-venues.ts",
    "packages/sdk/src/wrun-pin-venues.ts",
    "packages/sdk/src/wrun-market-facts-venues.ts",
    "packages/sdk/src/wrun-metadata-schema-core.ts",
    "packages/sdk/src/wrun-host/venue-policy.ts",
    "packages/sdk/src/wrun-sheet-venue-words.ts",
)


class NamedAfterAFileTest(FixtureRepo):
    def setUp(self):
        super().setUp()
        self.config = dataclasses.replace(platform.config_for("openmarket-internal", HUB), path=self.repo)
        self.base = commit(self.repo, "docs: claude", {
            "package.json": json.dumps({"name": "root", "private": True}),
            "packages/sdk/package.json": json.dumps({"name": "@openmarket/sdk"}),
            "packages/sdk/src/wrun-host/venues.ts": "x\n",
            "packages/sdk/src/wrun-metadata-schema.ts": "x\n",
            "packages/sdk/src/wrun-strategy-report/report.ts": "x\n",
            "packages/sdk/src/wrun-twins/twins.ts": "x\n",
            "packages/sdk/test/wrun-host-core-closure.test.ts": "x\n",
            "scripts/check-venue-neutral-dist.ts": "x\n",
            "packages/sdk/src/wrun-host/unnamed.ts": "x\n",
            "packages/sdk/src/beside.ts": "x\n",
            "packages/sdk/src/plain.ts": "x\n",
            **{path: "x\n" for path in VENUE_NAMED},
            "CLAUDE.md": VENUE_CLAUDE_MD,
        })
        self.named = platform.named_paths(self.repo, self.base)

    def level(self, path):
        return platform.tier([path], self.config, lambda _path: 0, self.named)[0]

    def test_bare_and_partial_names_after_a_named_file_resolve_against_its_directory_and_parents(self):
        for path in VENUE_NAMED:
            with self.subTest(path=path):
                self.assertEqual(self.level(path), "high")

    def test_the_base_ends_with_its_paragraph_and_names_no_neighbour(self):
        for path in (
            "packages/sdk/src/beside.ts",
            "packages/sdk/src/plain.ts",
            "packages/sdk/src/wrun-host/unnamed.ts",
        ):
            with self.subTest(path=path):
                self.assertEqual(self.level(path), "low")


EXPORT_IMPORT = 'import {{ t }} from "{spec}";\n'


class PackageImportersTest(FixtureRepo):
    def setUp(self):
        super().setUp()
        self.config = dataclasses.replace(platform.config_for("openmarket-internal", HUB), path=self.repo)

    def importers(self, path):
        return platform.importers(self.repo, path, "HEAD", (".ts",))

    def test_a_subpath_export_with_thirty_importers_tiers_at_least_medium(self):
        base = commit(self.repo, "feat: base", {
            "packages/contracts/package.json": json.dumps({
                "name": "@openmarket/contracts",
                "exports": {"./risk-tier": {"bun": "./src/risk-tier.ts", "default": "./dist/risk-tier.js"}},
            }),
            "packages/contracts/src/risk-tier.ts": "export const t = 1;\n",
            **{f"packages/cli/src/x/f{i}.ts": EXPORT_IMPORT.format(spec="@openmarket/contracts/risk-tier")
               for i in range(30)},
        })
        commit(self.repo, "fix: change", {"packages/contracts/src/risk-tier.ts": "export const t = 2;\n"})

        level, reasons = platform.branch_tier(self.config, base, "HEAD", self.repo)

        self.assertIn(level, ("medium", "high"))
        self.assertIn("30 importers", " ".join(reasons))

    def test_every_export_form_counts_its_package_importers(self):
        commit(self.repo, "feat: packages", {
            "packages/sdk/package.json": json.dumps({
                "name": "@x/sdk",
                "exports": {
                    ".": {"types": "./dist/index.d.ts", "bun": "./src/index.ts", "default": "./dist/index.js"},
                    "./wire": {"import": "./src/wire.ts", "default": "./dist/wire.js"},
                    "./render/*": {"bun": "./src/render/*.ts"},
                    "./plain": {"default": "./src/plain.ts"},
                },
            }),
            "packages/sdk/src/index.ts": "export {};\n",
            "packages/sdk/src/wire.ts": "export {};\n",
            "packages/sdk/src/render/open.ts": "export {};\n",
            "packages/sdk/src/plain.ts": "export {};\n",
            "packages/cli/package.json": json.dumps({"name": "@x/cli", "exports": "./src/main.ts"}),
            "packages/cli/src/main.ts": "export {};\n",
            "packages/app/a.ts": EXPORT_IMPORT.format(spec="@x/sdk"),
            "packages/app/b.ts": "export { t } from '@x/sdk';\n",
            "packages/app/c.ts": EXPORT_IMPORT.format(spec="@x/sdk/wire"),
            "packages/app/d.ts": EXPORT_IMPORT.format(spec="@x/sdk/render/open"),
            "packages/app/e.ts": EXPORT_IMPORT.format(spec="@x/sdk/plain"),
            "packages/app/f.ts": EXPORT_IMPORT.format(spec="@x/cli"),
            "packages/app/g.ts": EXPORT_IMPORT.format(spec="@x/sdk-other"),
        })

        self.assertEqual(self.importers("packages/sdk/src/index.ts"), 2)
        self.assertEqual(self.importers("packages/sdk/src/wire.ts"), 1)
        self.assertEqual(self.importers("packages/sdk/src/render/open.ts"), 1)
        self.assertEqual(self.importers("packages/sdk/src/plain.ts"), 1)
        self.assertEqual(self.importers("packages/cli/src/main.ts"), 1)

    def test_a_file_in_a_package_whose_manifest_cannot_be_read_cannot_be_counted(self):
        commit(self.repo, "feat: broken", {
            "packages/bad/package.json": "{not json",
            "packages/bad/src/index.ts": "export {};\n",
            "packages/bad/src/leaf.ts": "export {};\n",
            "packages/good/package.json": json.dumps({"name": "@x/good", "exports": {".": "./src/index.ts"}}),
            "packages/good/src/leaf.ts": "export {};\n",
        })

        self.assertIsNone(self.importers("packages/bad/src/index.ts"))
        self.assertIsNone(self.importers("packages/bad/src/leaf.ts"))
        self.assertEqual(self.importers("packages/good/src/leaf.ts"), 0)

    def shared_barrel(self, importer_count=25):
        return commit(self.repo, "feat: shared", {
            "package.json": json.dumps({"name": "root", "private": True}),
            "packages/shared/package.json": json.dumps({
                "name": "@x/shared",
                "exports": {
                    ".": {"bun": "./src/index.ts", "default": "./dist/index.js"},
                    "./wire": {"bun": "./src/wire.ts"},
                },
            }),
            "packages/shared/src/index.ts": (
                'export { a } from "./concurrency.js";\n'
                "export {\n  isENOENT,\n  type FsError,\n} from './fs-errors.js';\n"
                "export * from './mid';\n"
            ),
            "packages/shared/src/concurrency.ts": "export const a = 1;\n",
            "packages/shared/src/fs-errors.ts": "export const isENOENT = 1;\n",
            "packages/shared/src/mid.ts": "export * as deep from './deep/index.js';\n",
            "packages/shared/src/deep/index.ts": "export type { D } from './leaf';\n",
            "packages/shared/src/deep/leaf.ts": "export type D = 1;\n",
            "packages/shared/src/wire.ts": "export { w } from './wire-impl';\n",
            "packages/shared/src/wire-impl.ts": "export const w = 1;\n",
            "packages/shared/src/alone.ts": "export const z = 1;\n",
            "packages/sdk/package.json": json.dumps({
                "name": "@x/sdk", "exports": {"./watch": {"bun": "./src/watch.ts"}},
            }),
            "packages/sdk/src/watch.ts": 'export * from "@x/shared/wire";\n',
            **{f"packages/cli/src/x/f{i}.ts": EXPORT_IMPORT.format(spec="@x/shared")
               for i in range(importer_count)},
            "packages/cli/src/y/g1.ts": EXPORT_IMPORT.format(spec="@x/sdk/watch"),
            "packages/cli/src/y/g2.ts": EXPORT_IMPORT.format(spec="@x/sdk/watch"),
        })

    def test_a_file_a_package_index_re_exports_counts_the_package_importers(self):
        self.shared_barrel()

        for path in (
            "packages/shared/src/concurrency.ts",
            "packages/shared/src/fs-errors.ts",
            "packages/shared/src/deep/leaf.ts",
        ):
            with self.subTest(path=path):
                self.assertGreaterEqual(self.importers(path), 25)
        self.assertEqual(self.importers("packages/shared/src/alone.ts"), 0)

    def test_a_re_export_through_another_packages_export_counts_its_importers(self):
        self.shared_barrel()

        self.assertGreaterEqual(self.importers("packages/shared/src/wire-impl.ts"), 2)

    def test_a_barrel_re_exported_file_over_the_limit_is_not_low(self):
        base = self.shared_barrel()
        commit(self.repo, "fix: fs", {"packages/shared/src/fs-errors.ts": "export const isENOENT = 2;\n"})

        level, reasons = platform.branch_tier(self.config, base, "HEAD", self.repo)

        self.assertNotEqual(level, "low", reasons)

    def test_a_re_export_of_a_workspace_subpath_it_cannot_resolve_cannot_be_counted(self):
        commit(self.repo, "feat: built", {
            "packages/gen/package.json": json.dumps({"name": "@x/gen", "exports": {"./out": "./dist/out.js"}}),
            "packages/gen/src/out.ts": "export const o = 1;\n",
            "packages/sdk/package.json": json.dumps({"name": "@x/sdk", "exports": {".": "./src/index.ts"}}),
            "packages/sdk/src/index.ts": 'export * from "@x/gen/out";\n',
            "packages/sdk/src/alone.ts": "export const z = 1;\n",
        })

        self.assertIsNone(self.importers("packages/gen/src/out.ts"))
        self.assertEqual(self.importers("packages/sdk/src/alone.ts"), 0)

    def test_a_package_export_that_is_not_a_counted_source_file_tiers_high(self):
        base = commit(self.repo, "feat: license", {
            "packages/contracts/package.json": json.dumps({
                "name": "@x/contracts",
                "exports": {"./display-license": "./src/display-license.json", "./a": "./src/a.ts"},
            }),
            "packages/contracts/src/display-license.json": "{}\n",
            "packages/contracts/src/notes.json": "{}\n",
            "packages/contracts/src/a.ts": "export const a = 1;\n",
        })
        commit(self.repo, "fix: license", {"packages/contracts/src/display-license.json": '{"v": 2}\n'})

        level, reasons = platform.branch_tier(self.config, base, "HEAD", self.repo)

        self.assertEqual(level, "high", reasons)
        self.assertIn("packages/contracts/src/display-license.json", " ".join(reasons))
        self.assertEqual(self.importers("packages/contracts/src/notes.json"), 0)


class RegistryHighTest(unittest.TestCase):
    def test_lockfiles_scripts_and_build_config_are_high(self):
        config = platform.config_for("openmarket-registry", HUB)
        for path in (
            "scripts/deploy-staging.sh", "scripts/merge-staging-into-production.ts", "patches/x.patch",
            "renovate.json", "Taskfile.yaml", ".gitmodules", "docs-site/bun.lock",
        ):
            with self.subTest(path=path):
                self.assertEqual(platform.tier([path], config, lambda _path: 0)[0], "high")


class OriginTest(FixtureRepo):
    def clone(self):
        local = self.tmp / "local"
        git(self.tmp, "clone", "-q", str(self.repo), str(local))
        return local

    def test_friction_reads_the_origin_default_branch_after_fetching_it(self):
        commit(self.repo, "feat: first", {"docs/TOOLS.md": "1"}, "2026-11-02T12:00:00")
        local = self.clone()
        commit(self.repo, "fix: landed upstream", {"docs/TOOLS.md": "2"}, "2026-11-03T12:00:00")
        config = dataclasses.replace(self.config, path=local)

        report, _json_path, _md_path = platform.friction(config, "2026-11-01", "2026-11-30", self.tmp / "out")

        self.assertEqual((report["share"]["shared"], report["share"]["commits"]), (2, 2))
        self.assertEqual(report["head"], git(self.repo, "rev-parse", "main").strip())

    def test_tier_without_a_base_reads_the_fetched_origin_default_branch(self):
        commit(self.repo, "feat: first", {"src/a.ts": "1\n"})
        local = self.clone()
        commit(self.repo, "docs: agents", {"AGENTS.md": "rules\n"})
        git(local, "fetch", "-q", "origin")
        git(local, "checkout", "-q", "-b", "daryl/tidy", "origin/main")
        commit(local, "docs: notes", {"docs/notes.md": "notes\n"})
        (self.hub / "projects" / "fixture" / "platform.toml").write_text(
            CONFIG.format(path=local), encoding="utf-8"
        )
        out, err = StringIO(), StringIO()

        with mock.patch.object(cli, "REPO_ROOT", self.hub), mock.patch.object(Path, "cwd", return_value=local), \
                redirect_stdout(out), redirect_stderr(err):
            code = cli.main(["platform", "tier", "--repo", "fixture"])

        self.assertEqual((code, err.getvalue()), (0, ""))
        self.assertEqual(out.getvalue().splitlines()[0], "low")


    def test_a_failed_fetch_falls_back_to_the_last_fetched_default_branch_and_says_so(self):
        commit(self.repo, "feat: first", {"docs/TOOLS.md": "1"}, "2026-11-02T12:00:00")
        local = self.clone()
        git(local, "remote", "set-url", "origin", str(self.tmp / "gone"))
        config = dataclasses.replace(self.config, path=local)

        with self.assertRaises(platform.PlatformError):
            platform.friction(config, "2026-11-01", "2026-11-30", self.tmp / "out")
        report, _json_path, md_path = platform.friction(
            config, "2026-11-01", "2026-11-30", self.tmp / "out", fall_back=True,
        )

        self.assertEqual(report["head"], git(self.repo, "rev-parse", "main").strip())
        self.assertIn("fetch failed", report["stale"])
        self.assertIn("origin/main", report["stale"])
        self.assertTrue(md_path.is_file())


class FrictionTest(FixtureRepo):
    def test_share_counts_feat_and_fix_commits_over_whole_days(self):
        commit(self.repo, "feat: before", {"docs/TOOLS.md": "0"}, "2026-10-25T23:30:00")
        commit(self.repo, "feat(cli): first", {"docs/TOOLS.md": "1"}, "2026-10-26T00:30:00")
        commit(self.repo, "fix: plain", {"src/a.ts": "1"}, "2026-11-10T12:00:00")
        commit(self.repo, "chore: shared but not a feature", {"docs/TOOLS.md": "2"}, "2026-11-12T12:00:00")
        commit(self.repo, "feat: last day", {"packages/cli/harness-budgets.json": "{}"}, "2026-11-30T23:30:00")
        commit(self.repo, "fix: after", {"docs/TOOLS.md": "3"}, "2026-12-01T00:30:00")

        share = platform.shared_share(self.config, "2026-10-26", "2026-11-30")

        self.assertEqual((share["shared"], share["commits"]), (2, 3))
        self.assertEqual(share["share"], 0.6667)
        self.assertEqual(share["hits"], {"docs/TOOLS\\.md": 1, "harness-budgets\\.json": 1})

    def test_ratchet_sizes_count_top_level_entries(self):
        commit(self.repo, "feat: gate", {"gate.test.ts": GATE})

        sizes = platform.ratchet_sizes(self.config)

        self.assertEqual(sizes, [
            {"file": "gate.test.ts", "name": "NOT_YET_ROUTED", "size": 3},
            {"file": "gate.test.ts", "name": "BURN_DOWN", "size": 2},
            {"file": "gate.test.ts", "name": "UNCARDED", "size": 2},
            {"file": "gate.test.ts", "name": "MISSING", "size": None},
        ])

    def test_report_writes_json_and_markdown(self):
        commit(self.repo, "feat: start", {
            "AGENTS.md": "a" * 10,
            "pkg/CLAUDE.md": "b" * 4,
            "src/big.ts": "x" * 50 + "// @ts-expect-error\n// @ts-expect-error\n",
            "src/mid.ts": "x" * 20 + "// biome-ignore lint\n",
            "src/small.ts": "x",
            "src/huge.generated.ts": "x" * 500,
            "gate.test.ts": GATE,
            "docs/TOOLS.md": "t",
        }, "2026-11-02T12:00:00")
        out = self.tmp / "friction"

        report, json_path, md_path = platform.friction(self.config, "2026-11-01", "2026-11-30", out)

        self.assertEqual(json_path, out / "2026-11-30-fixture.json")
        self.assertEqual(json.loads(json_path.read_text(encoding="utf-8")), report)
        self.assertEqual(report["share"]["share"], 1.0)
        self.assertEqual(report["agents_md"]["bytes"], 14)
        self.assertEqual([f["path"] for f in report["largest"]], ["gate.test.ts", "src/big.ts"])
        self.assertEqual(report["suppressions"], {"@ts-expect-error": 2, "biome-ignore": 1})
        self.assertEqual(report["ratchets"][0]["size"], 3)
        markdown = md_path.read_text(encoding="utf-8")
        self.assertIn("1 of 1 feat and fix commits touched a shared file (100.0%)", markdown)
        self.assertIn("src/big.ts", markdown)


    def test_a_repo_without_ratchet_lists_says_so(self):
        commit(self.repo, "feat: start", {"src/a.ts": "x"}, "2026-11-02T12:00:00")
        bare = dataclasses.replace(self.config, ratchets=())

        _report, _json_path, md_path = platform.friction(bare, "2026-11-01", "2026-11-30", self.tmp / "out")

        self.assertIn("## Ratchet lists\n\n- none configured\n", md_path.read_text(encoding="utf-8"))


class LedgerTest(unittest.TestCase):
    RESETS = 1796832000

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "state"
        self.asked = []
        self.reported = []

    def row(self, before, after, resets=RESETS):
        self.root.mkdir(parents=True, exist_ok=True)
        with platform.ledger_path(self.root).open("a", encoding="utf-8") as handle:
            handle.write(json.dumps({"at": "x", "before": before, "after": after, "resets_at": resets}) + "\n")

    def reports(self, stale=None):
        self.reported.append(True)
        return [platform.ReportFile(Path("/notes/2026-12-08-openmarket-internal.md"), stale)]

    def report_paths(self):
        return [Path("/notes/2026-12-08-openmarket-internal.json"), Path("/notes/2026-12-08-openmarket-internal.md")]

    def tick(self, utilization=0.5, ticket=None, dry_run=False, resets=RESETS, started=(), reports=None):
        started = [(ticket_id, f"a_{ticket_id}@t1", usage) for ticket_id, usage in started]
        probes = []

        def usage():
            probes.append(True)
            return platform.Usage(utilization, resets)

        lines = platform.tick(
            self.root, usage=usage, open_ticket=lambda: ticket, started=lambda: list(started),
            reports=reports or self.reports, report_paths=self.report_paths,
            ask=lambda text, _usage: self.asked.append(text), dry_run=dry_run,
        )
        return lines, probes

    def spent(self):
        return platform.window_spent(platform.ledger_rows(self.root), self.RESETS)

    def test_stops_at_ninety_percent(self):
        lines, _probes = self.tick(utilization=0.90)

        self.assertIn("90%", lines[0])
        self.assertTrue(lines[0].startswith("refused"))
        self.assertEqual((self.asked, self.reported), ([], []))

    def test_stops_once_the_window_spent_ten_points(self):
        self.row(0.40, 0.47)
        self.row(0.50, 0.53)

        lines, _probes = self.tick(utilization=0.6)

        self.assertTrue(lines[0].startswith("refused"), lines)
        self.assertIn("10", lines[0])
        self.assertEqual(self.asked, [])

    def test_a_new_window_starts_the_sum_again(self):
        self.row(0.10, 0.60, resets=self.RESETS - 7 * 86400)

        lines, _probes = self.tick(utilization=0.2)

        self.assertEqual(len(self.asked), 1, lines)

    def test_an_open_platform_ticket_refuses_before_any_probe(self):
        lines, probes = self.tick(ticket="k_0123456789")

        self.assertEqual(lines, ["refused: k_0123456789 is an open platform ask or ticket; one runs at a time"])
        self.assertEqual((probes, self.asked), ([], []))

    def test_an_ask_names_the_reports_and_playbook_and_charges_nothing(self):
        self.tick(utilization=0.5)

        (text,) = self.asked
        self.assertIn("/notes/2026-12-08-openmarket-internal.md", text)
        self.assertIn("~/.claude/skills/clanker-mode/playbooks/platform.md", text)
        self.assertIn("--rule platform", text)
        self.assertEqual(platform.ledger_rows(self.root), [])

    def test_three_ticks_that_start_no_ticket_spend_nothing(self):
        for utilization in (0.50, 0.55, 0.60):
            self.tick(utilization=utilization)

        self.assertEqual(len(self.asked), 3)
        self.assertEqual(self.spent(), 0)

    def test_a_started_ticket_is_charged_from_its_asks_reading_to_the_next_tick(self):
        self.tick(utilization=0.50)
        started = [("k_0123456789", platform.Usage(0.50, self.RESETS))]

        lines, _probes = self.tick(utilization=0.53, ticket="k_0123456789", started=started)

        self.assertTrue(lines[0].startswith("refused"), lines)
        self.assertEqual(
            [(r["ticket"], r["before"], r["after"]) for r in platform.ledger_rows(self.root)],
            [("k_0123456789", 0.50, None)],
        )

        self.tick(utilization=0.58, started=started)

        self.assertEqual(self.spent(), 0.08)
        self.assertEqual(len(platform.ledger_rows(self.root)), 1)

    def test_closing_a_run_charges_its_ticket_up_to_that_reading(self):
        started = [("k_0123456789", "a_1@t1", platform.Usage(0.50, self.RESETS))]
        platform.record_started(self.root, started)

        closed = platform.close_run(self.root, platform.Usage(0.56, self.RESETS))

        self.assertEqual((closed["ticket"], closed["after"]), ("k_0123456789", 0.56))
        self.assertEqual(self.spent(), 0.06)

    def test_a_row_with_no_ticket_closes_at_its_own_reading(self):
        self.row(0.50, None)

        self.tick(utilization=0.58)

        (row,) = platform.ledger_rows(self.root)
        self.assertEqual(row["after"], 0.50)
        self.assertEqual(self.spent(), 0)

    def test_dry_run_prints_the_ask_and_sends_and_records_nothing(self):
        lines, _probes = self.tick(dry_run=True)

        self.assertEqual(self.asked, [])
        self.assertTrue(lines[0].startswith("would ask: "))
        self.assertIn("platform.md", lines[0])
        self.assertFalse(platform.ledger_path(self.root).exists())

    def test_dry_run_writes_no_report_and_lists_the_paths_it_would_write(self):
        lines, probes = self.tick(dry_run=True)

        self.assertEqual((self.reported, len(probes)), ([], 1))
        self.assertIn(
            "would write: /notes/2026-12-08-openmarket-internal.json, /notes/2026-12-08-openmarket-internal.md",
            lines,
        )

    def test_the_ask_grants_one_whole_repo_gate_run_through_deez_platform_gate(self):
        self.tick()

        (text,) = self.asked
        self.assertIn(
            "The operator granted this platform ticket one whole-repo gate run through `deez platform gate", text,
        )
        self.assertIn("grant dated 2026-11-30", text)

    def test_an_ask_says_when_a_report_read_a_stale_default_branch(self):
        stale = "openmarket-internal: fetch failed (offline); read the last fetched origin/main at abc1234"

        self.tick(reports=lambda: self.reports(stale))

        (text,) = self.asked
        self.assertIn(stale, text)

    def test_a_ledger_write_waits_for_another_writer_holding_the_lock(self):
        self.root.mkdir(parents=True)
        started = [("k_0123456789", "a_1@t1", platform.Usage(0.50, self.RESETS))]
        with platform.ledger_lock_path(self.root).open("a") as held:
            fcntl.flock(held, fcntl.LOCK_EX)
            writer = threading.Thread(target=platform.record_started, args=(self.root, started))
            writer.start()
            time.sleep(0.3)
            written_while_held = platform.ledger_rows(self.root)
            fcntl.flock(held, fcntl.LOCK_UN)
        writer.join(5)

        self.assertEqual(written_while_held, [])
        self.assertEqual([row["ticket"] for row in platform.ledger_rows(self.root)], ["k_0123456789"])
        self.assertEqual([p.name for p in self.root.iterdir() if p.name.startswith(".platform-ledger")], [])


class OpenTicketTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "state"
        patcher = mock.patch.dict(os.environ, {"USER": "daryl"})
        patcher.start()
        self.addCleanup(patcher.stop)

    def accept(self, store, slug, rules):
        trigger, _ = terminal.ask(store, f"do {slug}")
        return store.accept(trigger.id, slug, Strength.inferred, "s", rules, "p", "why")

    def test_finds_only_an_open_ticket_carrying_the_rule(self):
        self.assertIsNone(platform.open_platform_ticket(self.root))
        store = Store.open(self.root)
        self.addCleanup(store.close)
        self.accept(store, "other", [])
        ended = self.accept(store, "old-platform", ["platform"])
        store.stop(ended.id, "you", "done")

        self.assertIsNone(platform.open_platform_ticket(self.root))

        live = self.accept(store, "platform-run", ["platform"])

        self.assertEqual(platform.open_platform_ticket(self.root), live.id)

    def test_an_undecided_platform_ask_counts_too(self):
        store = Store.open(self.root)
        self.addCleanup(store.close)
        trigger, _receipt = platform_source.ask(store, "tick")

        self.assertEqual(platform.open_platform_ticket(self.root), trigger.id)

        store.ignore(trigger.id, "nothing today")

        self.assertIsNone(platform.open_platform_ticket(self.root))

    def test_a_started_platform_ticket_reports_the_reading_its_ask_carried(self):
        store = Store.open(self.root)
        self.addCleanup(store.close)
        trigger, _receipt = platform_source.ask(store, "tick", platform.Usage(0.41, 1796832000))
        ticket = store.accept(trigger.id, "platform-run", Strength.inferred, "s", ["platform"], "p", "why")

        self.assertEqual(platform.started_runs(self.root), [])

        store.start_assignment(store.assignment_for(ticket.id).id, "sid", 1, "/w")

        ((ticket_id, _run, reading),) = platform.started_runs(self.root)
        self.assertEqual((ticket_id, reading), (ticket.id, platform.Usage(0.41, 1796832000)))

    def charged_rows(self):
        return [(row["ticket"], row["before"], row["after"]) for row in platform.ledger_rows(self.root)]

    def test_a_second_assignment_on_the_same_ticket_opens_its_own_ledger_row(self):
        store = Store.open(self.root)
        self.addCleanup(store.close)
        trigger, _receipt = platform_source.ask(store, "tick", platform.Usage(0.40, 1796832000))
        ticket = store.accept(trigger.id, "platform-run", Strength.inferred, "s", ["platform"], "p", "why")
        first = store.assignment_for(ticket.id)
        store.start_assignment(first.id, "sid", 1, "/w")
        store.report(first.id, "ready", "r")
        platform.record_started(self.root, platform.started_runs(self.root))
        platform.close_run(self.root, platform.Usage(0.45, 1796832000))

        store.start_assignment(store.succeed_assignment(ticket.id).id, "sid", 2, "/w")
        opened = platform.record_started(self.root, platform.started_runs(self.root))
        platform.close_run(self.root, platform.Usage(0.48, 1796832000))

        self.assertEqual(len(opened), 1)
        self.assertEqual(self.charged_rows(), [(ticket.id, 0.40, 0.45), (ticket.id, 0.45, 0.48)])
        self.assertEqual(platform.window_spent(platform.ledger_rows(self.root), 1796832000), 0.08)

    def test_a_resumed_turn_after_its_run_closed_is_charged_again(self):
        store = Store.open(self.root)
        self.addCleanup(store.close)
        trigger, _receipt = platform_source.ask(store, "tick", platform.Usage(0.40, 1796832000))
        ticket = store.accept(trigger.id, "platform-run", Strength.inferred, "s", ["platform"], "p", "why")
        assignment = store.assignment_for(ticket.id)
        with mock.patch("deezlib.superclanker.store.utc_now", return_value="2026-12-08T03:00:00+00:00"):
            store.start_assignment(assignment.id, "sid", 1, "/w")
        platform.record_started(self.root, platform.started_runs(self.root))
        platform.close_run(self.root, platform.Usage(0.44, 1796832000))
        with mock.patch("deezlib.superclanker.store.utc_now", return_value="2026-12-08T05:00:00+00:00"):
            store.start_assignment(assignment.id, "sid", 2, "/w")

        self.assertEqual(len(platform.record_started(self.root, platform.started_runs(self.root))), 1)
        self.assertEqual(platform.record_started(self.root, platform.started_runs(self.root)), [])

    def test_an_open_ticket_on_the_platform_playbook_counts_too(self):
        store = Store.open(self.root)
        self.addCleanup(store.close)
        ticket = self.accept(store, "asked", [])
        store.add_input(ticket.id, "note", "playbook: /hub/skills/clanker-mode/playbooks/platform.md")

        self.assertEqual(platform.open_platform_ticket(self.root), ticket.id)


FAKE_LAUNCHCTL = """#!/usr/bin/env python3
import json, os, sys
with open(os.environ["FAKE_LAUNCHCTL_LOG"], "a", encoding="utf-8") as log:
    log.write(json.dumps(sys.argv[1:]) + "\\n")
sys.exit({"print": 113}.get(sys.argv[1], 0))
"""


class PlatformCommandTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.root = self.tmp / "state"
        self.home = self.tmp / "home"
        bin_dir = self.tmp / "bin"
        bin_dir.mkdir()
        (bin_dir / "launchctl").write_text(FAKE_LAUNCHCTL, encoding="utf-8")
        (bin_dir / "launchctl").chmod(0o755)
        self.launchctl_log = self.tmp / "launchctl.jsonl"
        patcher = mock.patch.dict(os.environ, {
            "DEEZ_SUPER_STATE": str(self.root), "HOME": str(self.home), "USER": "daryl",
            "PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}",
            "FAKE_LAUNCHCTL_LOG": str(self.launchctl_log),
        })
        patcher.start()
        self.addCleanup(patcher.stop)
        self.rule = self.root / "policy" / "rules" / "platform.md"
        self.agents = self.home / "Library" / "LaunchAgents"

    def deez(self, *argv):
        out, err = StringIO(), StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = cli.main(["platform", *argv])
        return code, out.getvalue(), err.getvalue()

    def launchctl_calls(self):
        if not self.launchctl_log.exists():
            return []
        return [json.loads(line) for line in self.launchctl_log.read_text(encoding="utf-8").splitlines()]

    def test_a_tick_asks_on_the_platform_source_in_process(self):
        report = Path("/notes/2026-12-08-openmarket-internal.md")
        with mock.patch.object(platform, "probe", return_value=platform.Usage(0.5, 1796832000)), \
                mock.patch.object(platform, "friction", return_value=({"stale": None}, None, report)), \
                mock.patch("subprocess.run", side_effect=AssertionError("shelled out")):
            code, out, err = self.deez("tick")

        self.assertEqual((code, err), (0, ""))
        self.assertTrue(out.startswith("asked: "), out)
        store = Store.open_read_only(self.root)
        self.addCleanup(store.close)
        (trigger,) = store.queued()
        self.assertEqual(
            (trigger.source, trigger.actor, trigger.thread_id),
            ("platform", "platform-tick", f"platform:{trigger.source_event_id}"),
        )
        self.assertIn(str(report), trigger.text)
        self.assertEqual(trigger.meta, {"utilization": 0.5, "resets_at": 1796832000})

    def test_a_dry_run_tick_never_fetches_or_writes_a_report(self):
        with mock.patch.object(platform, "probe", return_value=platform.Usage(0.5, 1796832000)), \
                mock.patch.object(platform, "friction", side_effect=AssertionError("fetched and wrote")):
            code, out, err = self.deez("tick", "--dry-run")

        self.assertEqual((code, err), (0, ""))
        self.assertIn("would write: ", out)
        self.assertIn("openmarket-internal.md", out)
        self.assertIn("openmarket-registry.json", out)
        self.assertFalse((self.root / "super.db").exists())

    def test_a_tick_whose_fetch_fails_still_asks_and_says_it_read_a_stale_branch(self):
        report = Path("/notes/2026-12-08-openmarket-internal.md")
        stale = "fetch failed (offline); read the last fetched origin/main at abc1234"
        seen = []

        def friction(config, since, until, out_dir, fall_back=False):
            seen.append(fall_back)
            return {"stale": f"{config.name}: {stale}"}, None, report

        with mock.patch.object(platform, "probe", return_value=platform.Usage(0.5, 1796832000)), \
                mock.patch.object(platform, "friction", side_effect=friction):
            code, out, err = self.deez("tick")

        self.assertEqual((code, err), (0, ""))
        self.assertEqual(seen, [True, True])
        self.assertIn(f"openmarket-internal: {stale}", out)

    def gate_lock(self):
        return platform.gate_lock_path(self.root)

    def test_gate_runs_the_command_while_holding_the_machine_wide_lock(self):
        probe = (
            "import fcntl, sys\n"
            "handle = open(sys.argv[1], 'a')\n"
            "try:\n"
            "    fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)\n"
            "except BlockingIOError:\n"
            "    sys.exit(7)\n"
        )

        code, _out, err = self.deez("gate", "--", sys.executable, "-c", probe, str(self.gate_lock()))

        self.assertEqual((code, err), (7, ""))
        handle = self.gate_lock().open("a")
        self.addCleanup(handle.close)
        fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)

    def test_gate_passes_a_signal_killed_command_through_as_128_plus_the_signal(self):
        for signal_name, code in (("TERM", 143), ("KILL", 137)):
            with self.subTest(signal=signal_name):
                self.assertEqual(self.deez("gate", "--", "sh", "-c", f"kill -{signal_name} $$")[0], code)

    def test_gate_refuses_in_one_line_when_another_gate_holds_the_lock(self):
        marker = self.tmp / "ran"
        self.gate_lock().parent.mkdir(parents=True, exist_ok=True)
        held = self.gate_lock().open("a")
        self.addCleanup(held.close)
        fcntl.flock(held, fcntl.LOCK_EX)

        code, out, err = self.deez("gate", "--wait", "0.2", "--", "touch", str(marker))

        self.assertNotEqual(code, 0)
        self.assertEqual(out, "")
        self.assertEqual(len(err.strip().splitlines()), 1)
        self.assertIn("gate", err)
        self.assertFalse(marker.exists())

    def check(self, utilization, rows=()):
        platform.ledger_path(self.root).parent.mkdir(parents=True, exist_ok=True)
        platform.ledger_path(self.root).write_text(
            "".join(json.dumps({"ticket": "k_1", "before": b, "after": a, "resets_at": 1796832000}) + "\n"
                    for b, a in rows), encoding="utf-8",
        )
        with mock.patch.object(platform, "probe", return_value=platform.Usage(utilization, 1796832000)):
            return self.deez("usage", "--check")

    def test_usage_check_passes_under_both_limits(self):
        code, _out, err = self.check(0.50, [(0.40, 0.45)])

        self.assertEqual((code, err), (0, ""))

    def test_usage_check_fails_at_ninety_percent(self):
        code, _out, err = self.check(0.90)

        self.assertEqual(code, 2)
        self.assertIn("90%", err)
        self.assertEqual(len(err.strip().splitlines()), 1)

    def test_usage_check_fails_once_the_window_spent_ten_points(self):
        code, _out, err = self.check(0.60, [(0.40, 0.47), (0.50, 0.53)])

        self.assertEqual(code, 2)
        self.assertIn("cap is 10", err)
        self.assertEqual(len(err.strip().splitlines()), 1)

    def test_usage_check_counts_the_open_run_up_to_now(self):
        code, _out, err = self.check(0.56, [(0.45, None)])

        self.assertEqual(code, 2)
        self.assertIn("cap is 10", err)

    def test_setup_without_apply_prints_the_plan_and_changes_nothing(self):
        code, out, err = self.deez("setup")

        self.assertEqual((code, err), (0, ""))
        self.assertIn(f"would copy {platform.RULE_SOURCE} to {self.rule}", out)
        self.assertIn(f"would create {self.agents / 'com.dboon.platform-tick.plist'}", out)
        self.assertNotIn("super-clanker.plist", out)
        self.assertFalse(self.rule.exists())
        self.assertFalse(self.agents.exists())
        self.assertEqual(self.launchctl_calls(), [])

    def test_setup_apply_copies_the_rule_and_loads_only_the_tick(self):
        code, out, err = self.deez("setup", "--apply")

        self.assertEqual((code, err), (0, ""), out)
        self.assertEqual(self.rule.read_text(encoding="utf-8"), platform.RULE_SOURCE.read_text(encoding="utf-8"))
        self.assertEqual(sorted(p.name for p in self.agents.iterdir()), ["com.dboon.platform-tick.plist"])
        job = plistlib.loads((self.agents / "com.dboon.platform-tick.plist").read_bytes())
        self.assertEqual(job["ProgramArguments"][1:], ["platform", "tick"])
        self.assertEqual(job["EnvironmentVariables"]["DEEZ_SUPER_STATE"], str(self.root))
        labels = {call[-1].rsplit("/", 1)[-1] for call in self.launchctl_calls()}
        self.assertEqual(labels, {"com.dboon.platform-tick", "com.dboon.platform-tick.plist"})

    def test_setup_apply_never_overwrites_an_existing_rule(self):
        self.rule.parent.mkdir(parents=True)
        self.rule.write_text("# Mine\nmode: auto\n", encoding="utf-8")

        code, out, _err = self.deez("setup", "--apply")

        self.assertEqual(code, 0)
        self.assertIn(f"kept {self.rule}", out)
        self.assertEqual(self.rule.read_text(encoding="utf-8"), "# Mine\nmode: auto\n")


if __name__ == "__main__":
    unittest.main()
