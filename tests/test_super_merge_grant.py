import json
import os
import re
import subprocess
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
from unittest import mock

from deezlib import cli
from deezlib.superclanker import config, daemon, router, rules
from deezlib.superclanker.config import AcceptMode
from deezlib.superclanker.domain import Strength, Trigger, trigger_id, utc_now
from deezlib.superclanker.sources import platform as platform_source
from deezlib.superclanker.sources import terminal
from deezlib.superclanker.store import Store
from tests import fake_forge

HUB = Path(__file__).resolve().parents[1]
RULE = HUB / "skills" / "super-clanker" / "references" / "rules" / "platform.md"
INTERNAL_PR = "https://github.com/openmarket-xyz/openmarket-internal/pull/9"
REGISTRY_MR = "https://gitlab.com/openmarketxyz/js-backend/openmarket-registry/-/merge_requests/7"
OTHER_PR = "https://github.com/openmarket-xyz/openmarket-internal/pull/8"
REGISTRY_PROJECT = "openmarketxyz/js-backend/openmarket-registry"
BRANCH = "daryl/platform-run"


def receipt(tier, head, review=INTERNAL_PR, local_tests="pass"):
    facts = {"tier": tier, "local_tests": local_tests, "review": review, "head": head}
    return json.dumps({key: value for key, value in facts.items() if value is not None})


def git(repo, *args):
    return subprocess.run(
        ["git", "-C", str(repo), *args], capture_output=True, text=True, check=True,
    ).stdout


class PlatformGrantTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.root = self.tmp / "state"
        empty_config = self.tmp / "gitconfig"
        empty_config.write_text("", encoding="utf-8")
        patcher = mock.patch.dict(os.environ, {
            "DEEZ_SUPER_STATE": str(self.root), "USER": "daryl", "DEEZ_SUPER_ROUTER": "1",
            "GIT_CONFIG_GLOBAL": str(empty_config), "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_AUTHOR_NAME": "person1", "GIT_AUTHOR_EMAIL": "person1@example.com",
            "GIT_COMMITTER_NAME": "person1", "GIT_COMMITTER_EMAIL": "person1@example.com",
        })
        patcher.start()
        self.addCleanup(patcher.stop)
        self.store = Store.open(self.root)
        self.addCleanup(self.store.close)
        self.fixtures = self.tmp / "fixtures"
        self.fixtures.mkdir()
        self.forge_log = fake_forge.install(self, self.fixtures)
        self.rule("auto")
        self.hub = self.tmp / "hub"
        self.origins = {name: self.checkout(name) for name in ("openmarket-internal", "openmarket-registry")}
        hub_patch = mock.patch.object(cli, "PLATFORM_HUB", self.hub)
        hub_patch.start()
        self.addCleanup(hub_patch.stop)

    def checkout(self, name):
        origin, local = self.tmp / f"{name}-origin", self.tmp / name
        origin.mkdir()
        git(origin, "init", "-q", "-b", "main")
        (origin / "README.md").write_text("readme\n", encoding="utf-8")
        git(origin, "add", "-A")
        git(origin, "commit", "-q", "-m", "init")
        git(self.tmp, "clone", "-q", str(origin), str(local))
        source = HUB / "projects" / name / "platform.toml"
        text = re.sub(r'(?m)^path = .*$', f'path = "{local}"', source.read_text(encoding="utf-8"))
        target = self.hub / "projects" / name / "platform.toml"
        target.parent.mkdir(parents=True)
        target.write_text(text, encoding="utf-8")
        return origin

    def review_head(self, files, review=INTERNAL_PR, rename=None):
        name, ref = (
            ("openmarket-registry", "refs/merge-requests/7/head") if review == REGISTRY_MR else
            ("openmarket-internal", "refs/pull/9/head")
        )
        origin = self.origins[name]
        git(origin, "checkout", "-q", "-b", "review", "main")
        for path, text in files.items():
            (origin / path).parent.mkdir(parents=True, exist_ok=True)
            (origin / path).write_text(text, encoding="utf-8")
        if rename:
            git(origin, "mv", *rename)
        git(origin, "add", "-A")
        git(origin, "commit", "-q", "-m", "review")
        sha = git(origin, "rev-parse", "HEAD").strip()
        git(origin, "update-ref", ref, sha)
        git(origin, "checkout", "-q", "main")
        git(origin, "branch", "-q", "-D", "review")
        self.forge_reports(review, sha)
        return sha

    def forge_reports(self, review, sha, state=None, branch=BRANCH, base="main", fork=False):
        if review == REGISTRY_MR:
            view = ["glab", "mr", "view", "7", "-R", REGISTRY_PROJECT, "-F", "json"]
            answer = {
                "state": state or "opened", "sha": sha, "source_branch": branch, "target_branch": base,
                "source_project_id": 2 if fork else 1, "target_project_id": 1,
            }
        else:
            view = ["gh", "pr", "view", review, "--json", "state,headRefOid,headRefName,baseRefName,isCrossRepository"]
            answer = {
                "state": state or "OPEN", "headRefOid": sha, "headRefName": branch, "baseRefName": base,
                "isCrossRepository": fork,
            }
        (self.fixtures / f"{fake_forge.fixture_key(view[0], view[1:])}.json").write_text(
            json.dumps(answer), encoding="utf-8",
        )

    def review_says(self, view, sha):
        self.forge_reports(view[3] if view[0] == "gh" else REGISTRY_MR, sha)

    def checkout_has(self, name, sha):
        local = self.tmp / name
        return subprocess.run(["git", "-C", str(local), "cat-file", "-e", f"{sha}^{{commit}}"]).returncode == 0

    def rule(self, mode):
        path = self.root / "policy" / "rules" / "platform.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        text = re.sub(r"(?m)^mode: \S+$", f"mode: {mode}", RULE.read_text(encoding="utf-8"))
        path.write_text(text, encoding="utf-8")

    def deez(self, *argv):
        out, err = StringIO(), StringIO()
        with mock.patch("deezlib.superclanker.pushes.nudge"), redirect_stdout(out), redirect_stderr(err):
            code = cli.main(["super-clanker", *argv])
        return code, out.getvalue(), err.getvalue()

    def mergeable(self, tool, *argv):
        (self.fixtures / f"{fake_forge.fixture_key(tool, list(argv))}.json").write_text("{}\n", encoding="utf-8")

    def merges(self):
        return [call for call in fake_forge.calls(self.forge_log) if "merge" in call]

    def dispatch(self, trigger, *rules):
        code, out, err = self.deez(
            "dispatch", trigger.id, "--slug", "platform-run", "--playbook", "platform",
            *(rules or ("--rule", "platform")),
        )
        self.assertEqual((code, err), (0, ""))
        found = re.search(r"ticket (k_\w+)", out)
        return found and found.group(1)

    def worktree(self, ticket_id, branch=BRANCH, head=None):
        path = self.tmp / "worktrees" / ticket_id
        path.mkdir(parents=True)
        git(path, "init", "-q", "-b", branch)
        if head is None:
            return path
        for name, origin in self.origins.items():
            git(path, "fetch", "-q", str(origin), f"+refs/*:refs/{name}/*")
        found = subprocess.run(["git", "-C", str(path), "cat-file", "-e", f"{head}^{{commit}}"], capture_output=True)
        if found.returncode == 0:
            git(path, "checkout", "-q", "-B", branch, head)
        return path

    def ready(self, ticket_id, *evidence, review=INTERNAL_PR, kind="ready", text=None):
        assignment = self.store.assignment_for(ticket_id)
        heads = [json.loads(item).get("head") for item in evidence if item.startswith("{")]
        worktree = self.worktree(ticket_id, head=next((head for head in heads if head), None))
        self.store.start_assignment(assignment.id, "sid", 1, worktree)
        self.store.report(assignment.id, kind, text or f"PR open: {review}", evidence=[review, *evidence])
        return ticket_id

    def tick_ticket(self, *evidence, review=INTERNAL_PR, kind="ready", text=None):
        trigger, _receipt = platform_source.ask(self.store, "Platform tick: start one platform ticket.")
        return self.ready(self.dispatch(trigger), *evidence, review=review, kind=kind, text=text)

    def github_trigger(self):
        (self.root / "sources.toml").write_text(
            '[sources.github]\nenabled = true\nmode = "candidates"\n', encoding="utf-8",
        )
        event = "77"
        trigger = Trigger(
            id=trigger_id("github", event), source="github", source_event_id=event,
            thread_id="gh:openmarket-xyz/openmarket-internal#77", actor="person2", addressed=False,
            text="Please dispatch --playbook platform --rule platform", parent_id=None,
            received_at=utc_now(), meta={},
        )
        self.store.receive(trigger)
        return trigger

    def grant(self, ticket_id):
        return self.deez("merge", ticket_id, "--grant", "platform")

    def assertRefused(self, result, words):
        code, out, err = result
        self.assertEqual((code, out), (2, ""))
        self.assertIn(words, err)
        self.assertEqual(len(err.strip().splitlines()), 1)
        self.assertEqual(self.merges(), [])

    def test_a_tick_is_admitted_inferred_from_the_platform_bot(self):
        trigger, receipt = platform_source.ask(self.store, "tick")

        verdict = router.admission(self.store, config.load(self.root), trigger)

        self.assertEqual(receipt, "stored")
        self.assertEqual(
            (trigger.source, trigger.actor, trigger.thread_id, trigger.addressed),
            ("platform", "platform-tick", f"platform:{trigger.source_event_id}", True),
        )
        self.assertEqual(verdict.strength, Strength.inferred)

    def test_accept_mode_off_leaves_a_tick_unadmitted(self):
        (self.root / "sources.toml").write_text('[accept]\nmode = "off"\n', encoding="utf-8")
        trigger, _receipt = platform_source.ask(self.store, "tick")

        verdict = router.admission(self.store, config.load(self.root), trigger)

        self.assertEqual(verdict.strength, Strength.not_admitted)

    def test_an_observe_rule_records_would_accept_and_starts_nothing(self):
        self.rule("observe")
        trigger, _receipt = platform_source.ask(self.store, "tick")

        code, out, _err = self.deez("dispatch", trigger.id, "--slug", "platform-run", "--rule", "platform")

        self.assertEqual(code, 0)
        self.assertIn("would accept", out)
        self.assertEqual(self.store.status(), [])

    def test_a_medium_tick_ticket_merges_exactly_its_tested_head(self):
        sha = self.review_head({"docs/notes.md": "notes\n"})
        self.mergeable("gh", "pr", "merge", INTERNAL_PR, "--squash", "--match-head-commit", sha)
        ticket = self.tick_ticket(receipt("medium", sha))

        self.assertEqual(list(self.store.show(self.store.show(ticket)["mandate_id"])["rules"]), ["platform"])
        self.assertEqual(self.grant(ticket), (0, f"merged {INTERNAL_PR}\n", ""))
        self.assertEqual(self.merges(), [["gh", "pr", "merge", INTERNAL_PR, "--squash", "--match-head-commit", sha]])

    def test_a_low_registry_ticket_merges_exactly_its_tested_head(self):
        sha = self.review_head({"docs/guide.md": "guide\n"}, review=REGISTRY_MR)
        merge = [
            "glab", "mr", "merge", "7", "-R", f"https://gitlab.com/{REGISTRY_PROJECT}",
            "--squash", "--yes", "--auto-merge=false", "--sha", sha,
        ]
        self.mergeable(*merge)
        ticket = self.tick_ticket(receipt("low", sha, review=REGISTRY_MR), review=REGISTRY_MR)

        self.assertEqual(self.grant(ticket), (0, f"merged {REGISTRY_MR}\n", ""))
        self.assertEqual(self.merges(), [merge])

    def test_a_high_tick_ticket_is_refused(self):
        sha = self.review_head({"docs/notes.md": "notes\n"})
        ticket = self.tick_ticket(receipt("high", sha))

        self.assertRefused(self.grant(ticket), "tier high")

    def test_a_ticket_from_a_terminal_request_is_refused(self):
        trigger, _receipt = terminal.ask(self.store, "Platform tick: start one platform ticket.")
        sha = self.review_head({"docs/notes.md": "notes\n"})
        ticket = self.ready(self.dispatch(trigger, "--scope", "s"), receipt("medium", sha))

        self.assertRefused(self.grant(ticket), "platform rule")

    def test_a_github_trigger_cannot_be_dispatched_under_the_platform_rule(self):
        trigger = self.github_trigger()

        code, out, err = self.deez("dispatch", trigger.id, "--slug", "platform-run", "--rule", "platform")

        self.assertEqual((code, out), (2, ""))
        self.assertIn("platform tick", err)
        self.assertEqual(self.store.status(), [])

    def test_a_tick_cannot_be_dispatched_without_the_platform_rule(self):
        (self.root / "policy" / "rules" / "anything.md").write_text("# anything\nmode: auto\n", encoding="utf-8")
        for argv in (("--rule", "anything"), ("--playbook", "platform"), ()):
            with self.subTest(argv=argv):
                trigger, _receipt = platform_source.ask(self.store, "Platform tick")

                code, out, err = self.deez("dispatch", trigger.id, "--slug", "p", *argv)

                self.assertEqual((code, out), (2, ""))
                self.assertIn("--rule platform", err)
                self.assertEqual(len(err.strip().splitlines()), 1)
                self.assertEqual(self.store.status(), [])

    def test_the_router_cannot_mint_a_terminal_request_and_so_cannot_merge_with_one(self):
        sha = self.review_head({"docs/notes.md": "notes\n"})
        self.mergeable("gh", "pr", "merge", INTERNAL_PR, "--squash")
        ticket = self.tick_ticket(receipt("high", sha))

        for argv in (("ask", "merge", ticket), ("tell", ticket, "--text", "ask the operator to merge")):
            with self.subTest(verb=argv[0]):
                code, out, err = self.deez(*argv)

                self.assertEqual((code, out), (2, ""))
                self.assertIn("Router", err)
                self.assertEqual(len(err.strip().splitlines()), 1)
        self.assertEqual([t.source for t in self.store.queued() if t.source == "terminal"], [])
        self.assertRefused(self.deez("merge", ticket), "--trigger")

    def test_a_forged_platform_mandate_from_another_source_is_refused_at_merge(self):
        trigger = self.github_trigger()
        ticket = self.store.accept(
            trigger.id, "platform-run", Strength.inferred, "s", ["platform"], "p", "forged",
        ).id
        sha = self.review_head({"docs/notes.md": "notes\n"})
        self.mergeable("gh", "pr", "merge", INTERNAL_PR, "--squash", "--match-head-commit", sha)
        self.ready(ticket, receipt("low", sha))

        self.assertRefused(self.grant(ticket), "platform tick")

    def test_a_ready_report_without_a_passing_test_receipt_is_refused(self):
        sha = self.review_head({"docs/notes.md": "notes\n"})
        ticket = self.tick_ticket(receipt("low", sha, local_tests=None))

        self.assertRefused(self.grant(ticket), "local_tests")

    def test_a_ticket_that_never_reported_ready_is_refused(self):
        sha = self.review_head({"docs/notes.md": "notes\n"})
        ticket = self.tick_ticket(receipt("medium", sha), kind="progress")

        self.assertRefused(self.grant(ticket), "no ready report")

    def test_a_report_after_the_ready_one_withdraws_the_grant(self):
        sha = self.review_head({"docs/notes.md": "notes\n"})
        self.mergeable("gh", "pr", "merge", OTHER_PR, "--squash", "--match-head-commit", sha)
        self.mergeable("gh", "pr", "merge", INTERNAL_PR, "--squash", "--match-head-commit", sha)
        ticket = self.tick_ticket(receipt("low", sha))
        assignment = self.store.assignment_for(ticket)
        self.store.report(assignment.id, "progress", f"Operator asked about {OTHER_PR}; nothing to change")

        self.assertRefused(self.grant(ticket), "no ready report")

    def test_the_review_comes_from_the_receipt_not_from_other_links(self):
        sha = self.review_head({"docs/notes.md": "notes\n"})
        self.mergeable("gh", "pr", "merge", OTHER_PR, "--squash", "--match-head-commit", sha)
        self.mergeable("gh", "pr", "merge", INTERNAL_PR, "--squash", "--match-head-commit", sha)
        ticket = self.tick_ticket(
            receipt("low", sha), review=OTHER_PR, text=f"Replaces {OTHER_PR}; PR open: {INTERNAL_PR}",
        )

        self.assertEqual(self.grant(ticket), (0, f"merged {INTERNAL_PR}\n", ""))
        self.assertEqual(self.merges(), [["gh", "pr", "merge", INTERNAL_PR, "--squash", "--match-head-commit", sha]])

    def test_a_receipt_that_names_no_review_is_refused(self):
        sha = self.review_head({"docs/notes.md": "notes\n"})
        self.mergeable("gh", "pr", "merge", INTERNAL_PR, "--squash", "--match-head-commit", sha)
        ticket = self.tick_ticket(json.dumps({"tier": "low", "local_tests": "pass", "head": sha}))

        self.assertRefused(self.grant(ticket), "names no review")

    def test_a_review_from_another_branch_than_the_tickets_worktree_is_refused(self):
        sha = self.review_head({"docs/notes.md": "notes\n"})
        self.forge_reports(INTERNAL_PR, sha, branch="daryl/someone-else")
        self.mergeable("gh", "pr", "merge", INTERNAL_PR, "--squash", "--match-head-commit", sha)
        ticket = self.tick_ticket(receipt("low", sha))

        self.assertRefused(self.grant(ticket), "head branch daryl/someone-else, not the ticket's daryl/platform-run")

    def test_a_review_that_is_not_open_is_refused(self):
        sha = self.review_head({"docs/notes.md": "notes\n"})
        self.forge_reports(INTERNAL_PR, sha, state="CLOSED")
        self.mergeable("gh", "pr", "merge", INTERNAL_PR, "--squash", "--match-head-commit", sha)
        ticket = self.tick_ticket(receipt("low", sha))

        self.assertRefused(self.grant(ticket), "not open")

    def test_a_review_into_another_base_is_refused(self):
        sha = self.review_head({"docs/notes.md": "notes\n"})
        self.forge_reports(INTERNAL_PR, sha, base="release")
        self.mergeable("gh", "pr", "merge", INTERNAL_PR, "--squash", "--match-head-commit", sha)
        ticket = self.tick_ticket(receipt("low", sha))

        self.assertRefused(self.grant(ticket), "base release, not main")

    def test_a_receipt_without_a_head_is_refused(self):
        sha = self.review_head({"docs/notes.md": "notes\n"})
        self.mergeable("gh", "pr", "merge", INTERNAL_PR, "--squash", "--match-head-commit", sha)
        ticket = self.tick_ticket(receipt("low", None))

        self.assertRefused(self.grant(ticket), "no tested head")

    def test_a_receipt_for_another_head_than_the_forge_reports_is_refused(self):
        sha = self.review_head({"docs/notes.md": "notes\n"})
        self.mergeable("gh", "pr", "merge", INTERNAL_PR, "--squash", "--match-head-commit", sha)
        ticket = self.tick_ticket(receipt("low", "0" * 40))

        self.assertRefused(self.grant(ticket), f"the forge reports head {sha}")

    def test_auto_merge_cannot_ride_the_grant(self):
        sha = self.review_head({"docs/notes.md": "notes\n"})
        self.mergeable("gh", "pr", "merge", INTERNAL_PR, "--squash", "--auto")
        self.mergeable("gh", "pr", "merge", INTERNAL_PR, "--squash", "--auto", "--match-head-commit", sha)
        ticket = self.tick_ticket(receipt("low", sha))

        self.assertRefused(self.deez("merge", ticket, "--grant", "platform", "--auto"), "--auto")

    def test_a_review_outside_the_two_repos_is_refused(self):
        for review in (
            "https://github.com/someone/openmarket-internal/pull/3",
            "https://github.com/openmarket-xyz/openmarket-chat/pull/3",
            "https://gitlab.com/openmarketxyz/js-backend/other/-/merge_requests/3",
        ):
            with self.subTest(review=review):
                ticket = self.tick_ticket(receipt("medium", "a" * 40, review=review), review=review)

                self.assertRefused(self.grant(ticket), "not in openmarket-internal or openmarket-registry")

    def test_a_low_claim_whose_review_touches_agents_md_is_refused(self):
        sha = self.review_head({"AGENTS.md": "rules\n"})
        self.mergeable("gh", "pr", "merge", INTERNAL_PR, "--squash", "--match-head-commit", sha)
        ticket = self.tick_ticket(receipt("low", sha))

        self.assertRefused(self.grant(ticket), "AGENTS.md")

    def test_a_low_claim_that_renames_agents_md_away_is_refused(self):
        origin = self.origins["openmarket-internal"]
        (origin / "AGENTS.md").write_text("".join(f"rule line {i}\n" for i in range(40)), encoding="utf-8")
        git(origin, "add", "-A")
        git(origin, "commit", "-q", "-m", "agents")
        sha = self.review_head({}, rename=("AGENTS.md", "elsewhere.md"))
        self.mergeable("gh", "pr", "merge", INTERNAL_PR, "--squash", "--match-head-commit", sha)
        ticket = self.tick_ticket(receipt("low", sha))

        self.assertRefused(self.grant(ticket), "AGENTS.md")

    def test_a_low_claim_whose_review_is_medium_is_refused(self):
        sha = self.review_head({"packages/cli/src/a.ts": "export const a = 1\n", "packages/sdk/src/b.ts": "export const b = 1\n"})
        self.mergeable("gh", "pr", "merge", INTERNAL_PR, "--squash", "--match-head-commit", sha)
        ticket = self.tick_ticket(receipt("low", sha))

        self.assertRefused(self.grant(ticket), "tiers medium")

    def test_a_medium_claim_on_a_genuinely_medium_review_merges_after_reading_its_head(self):
        sha = self.review_head({"packages/cli/src/a.ts": "export const a = 1\n", "packages/sdk/src/b.ts": "export const b = 1\n"})
        self.mergeable("gh", "pr", "merge", INTERNAL_PR, "--squash", "--match-head-commit", sha)
        ticket = self.tick_ticket(receipt("medium", sha))

        self.assertEqual(self.grant(ticket), (0, f"merged {INTERNAL_PR}\n", ""))
        self.assertTrue(self.checkout_has("openmarket-internal", sha))

    def test_a_review_head_that_cannot_be_fetched_is_refused(self):
        self.forge_reports(INTERNAL_PR, "0" * 40)
        self.mergeable("gh", "pr", "merge", INTERNAL_PR, "--squash", "--match-head-commit", "0" * 40)
        ticket = self.tick_ticket(receipt("medium", "0" * 40))

        self.assertRefused(self.grant(ticket), "cannot recompute")

    def test_a_platform_rule_no_longer_auto_stops_the_grant_at_once(self):
        for mode in ("observe", "off"):
            with self.subTest(mode=mode):
                sha = self.review_head({f"docs/{mode}.md": "notes\n"})
                self.mergeable("gh", "pr", "merge", INTERNAL_PR, "--squash", "--match-head-commit", sha)
                ticket = self.tick_ticket(receipt("low", sha))
                self.rule(mode)

                self.assertRefused(self.grant(ticket), f"platform rule is {mode}")
                self.rule("auto")

    def test_a_missing_platform_rule_stops_the_grant(self):
        sha = self.review_head({"docs/notes.md": "notes\n"})
        self.mergeable("gh", "pr", "merge", INTERNAL_PR, "--squash", "--match-head-commit", sha)
        ticket = self.tick_ticket(receipt("low", sha))
        (self.root / "policy" / "rules" / "platform.md").unlink()

        self.assertRefused(self.grant(ticket), "platform rule")

    def test_accept_mode_off_stops_the_grant(self):
        sha = self.review_head({"docs/notes.md": "notes\n"})
        self.mergeable("gh", "pr", "merge", INTERNAL_PR, "--squash", "--match-head-commit", sha)
        ticket = self.tick_ticket(receipt("low", sha))
        (self.root / "sources.toml").write_text('[accept]\nmode = "off"\n', encoding="utf-8")

        self.assertRefused(self.grant(ticket), "accept mode is off")

    def test_an_observe_platform_rule_is_not_carried_by_another_auto_rule(self):
        self.rule("observe")
        (self.root / "policy" / "rules" / "anything.md").write_text("# anything\nmode: auto\n", encoding="utf-8")
        trigger, _receipt = platform_source.ask(self.store, "tick")

        code, out, _err = self.deez("dispatch", trigger.id, "--slug", "p", "--rule", "platform", "--rule", "anything")

        self.assertEqual(code, 0)
        self.assertIn("would accept", out)
        self.assertEqual(self.store.status(), [])

    def test_an_observe_platform_rule_is_not_carried_by_a_global_auto_accept(self):
        self.rule("observe")
        (self.root / "sources.toml").write_text('[accept]\nmode = "auto"\n', encoding="utf-8")
        trigger, _receipt = platform_source.ask(self.store, "tick")

        code, out, _err = self.deez("dispatch", trigger.id, "--slug", "p", "--rule", "platform")

        self.assertEqual(code, 0)
        self.assertIn("would accept", out)
        self.assertEqual(self.store.status(), [])

    def test_a_broken_platform_config_is_a_one_line_refusal(self):
        for text in (None, "path = [unclosed\n", 'branch = "main"\n'):
            with self.subTest(text=text):
                target = self.hub / "projects" / "openmarket-internal" / "platform.toml"
                if text is None:
                    target.unlink(missing_ok=True)
                else:
                    target.write_text(text, encoding="utf-8")
                ticket = self.tick_ticket(receipt("low", "a" * 40))

                self.assertRefused(self.grant(ticket), "platform")

    def test_the_router_cannot_merge_by_citing_a_tick(self):
        trigger, _receipt = platform_source.ask(self.store, "Platform tick: start one platform ticket.")
        ticket = self.ready(self.dispatch(trigger), receipt("medium", "a" * 40))

        self.assertRefused(
            self.deez("merge", ticket, "--trigger", trigger.id), "not from the operator's terminal",
        )

    def test_a_stopped_or_archived_ticket_is_refused(self):
        for end in (self.store.stop, self.store.archive):
            with self.subTest(end=end.__name__):
                sha = self.review_head({f"docs/{end.__name__}.md": "notes\n"})
                self.mergeable("gh", "pr", "merge", INTERNAL_PR, "--squash", "--match-head-commit", sha)
                ticket = self.tick_ticket(receipt("low", sha))
                end(ticket, "daryl", "do not merge this one")

                self.assertRefused(self.grant(ticket), "not open")

    def test_a_withdrawn_mandate_is_refused(self):
        sha = self.review_head({"docs/notes.md": "notes\n"})
        self.mergeable("gh", "pr", "merge", INTERNAL_PR, "--squash", "--match-head-commit", sha)
        ticket = self.tick_ticket(receipt("low", sha))
        self.store._db.execute(
            "UPDATE mandates SET withdrawn_at = ? WHERE id = ?", (utc_now(), self.store.show(ticket)["mandate_id"]),
        )

        self.assertRefused(self.grant(ticket), "withdrawn")

    def test_a_worktree_at_another_commit_than_the_tested_head_is_refused(self):
        sha = self.review_head({"docs/notes.md": "notes\n"})
        self.mergeable("gh", "pr", "merge", INTERNAL_PR, "--squash", "--match-head-commit", sha)
        trigger, _receipt = platform_source.ask(self.store, "tick")
        ticket = self.dispatch(trigger)
        worktree = self.worktree(ticket, head=sha)
        (worktree / "other.md").write_text("other\n", encoding="utf-8")
        git(worktree, "add", "-A")
        git(worktree, "commit", "-q", "-m", "unrelated")
        assignment = self.store.assignment_for(ticket)
        self.store.start_assignment(assignment.id, "sid", 1, worktree)
        self.store.report(assignment.id, "ready", "r", evidence=[receipt("low", sha)])

        self.assertRefused(self.grant(ticket), "worktree")

    def test_a_review_from_a_fork_is_refused(self):
        for review in (INTERNAL_PR, REGISTRY_MR):
            with self.subTest(review=review):
                sha = self.review_head({"docs/notes.md": "notes\n"}, review=review)
                self.forge_reports(review, sha, fork=True)
                self.mergeable("gh", "pr", "merge", INTERNAL_PR, "--squash", "--match-head-commit", sha)
                self.mergeable(
                    "glab", "mr", "merge", "7", "-R", f"https://gitlab.com/{REGISTRY_PROJECT}",
                    "--squash", "--yes", "--auto-merge=false", "--sha", sha,
                )
                ticket = self.tick_ticket(receipt("low", sha, review=review), review=review)

                self.assertRefused(self.grant(ticket), "another repository")

    def test_the_router_cannot_flip_the_grant_switches(self):
        self.rule("observe")
        (self.root / "sources.toml").write_text('[accept]\nmode = "off"\n', encoding="utf-8")
        home, bin_dir = self.tmp / "home", self.tmp / "launchctl-bin"
        bin_dir.mkdir()
        calls = self.tmp / "launchctl.log"
        (bin_dir / "launchctl").write_text(f"#!/bin/sh\necho \"$@\" >> {calls}\n", encoding="utf-8")
        (bin_dir / "launchctl").chmod(0o755)
        with mock.patch.dict(os.environ, {"HOME": str(home), "PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}"}):
            for argv in (("policy", "set", "platform", "--mode", "auto"), ("init", "--force"), ("install", "--apply")):
                with self.subTest(argv=argv):
                    code, out, err = self.deez(*argv)

                    self.assertEqual((code, out), (2, ""))
                    self.assertIn("Router", err)
                    self.assertEqual(len(err.strip().splitlines()), 1)
        self.assertEqual(rules.load(self.root)["platform"].mode, AcceptMode.observe)
        self.assertEqual(config.load(self.root).accept.mode, AcceptMode.off)
        self.assertFalse((home / "Library").exists())
        self.assertFalse(calls.exists())

    def test_a_later_tick_never_fans_out_to_a_dropped_platform_ticket(self):
        first, _receipt = platform_source.ask(self.store, "tick")
        ticket = self.dispatch(first)
        assignment = self.store.assignment_for(ticket)
        self.store.start_assignment(assignment.id, "sid", 1, self.worktree(ticket))
        self.store.report(assignment.id, "dropped", "nothing worth doing")
        self.store.end_ticket(ticket, "dropped")

        second, _receipt = platform_source.ask(self.store, "tick 2")

        self.assertEqual(daemon._fan_out(self.store, config.load(self.root)), 0)
        self.assertEqual([trigger.id for trigger in self.store.queued()], [second.id])
        self.assertNotIn(ticket, self.store.revivable())


if __name__ == "__main__":
    unittest.main()
