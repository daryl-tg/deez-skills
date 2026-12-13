import json
import os
import plistlib
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
from unittest import mock

from deezlib import cli
from deezlib.superclanker import launchd

FAKE_LAUNCHCTL = """#!/usr/bin/env python3
import json, os, sys
with open(os.environ["FAKE_LAUNCHCTL_LOG"], "a", encoding="utf-8") as log:
    log.write(json.dumps(sys.argv[1:]) + "\\n")
sys.exit({"bootout": 3, "print": 113}.get(sys.argv[1], 0))
"""


class LaunchdTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.home = self.tmp / "home"
        self.agents = self.tmp / "agents"
        self.hub = Path("/hub")
        self.root = self.tmp / "state"
        bin_dir = self.tmp / "bin"
        bin_dir.mkdir()
        (bin_dir / "launchctl").write_text(FAKE_LAUNCHCTL, encoding="utf-8")
        (bin_dir / "launchctl").chmod(0o755)
        self.calls = self.tmp / "launchctl.jsonl"
        patcher = mock.patch.dict(os.environ, {
            "PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}",
            "FAKE_LAUNCHCTL_LOG": str(self.calls),
            "HOME": str(self.home),
        })
        patcher.start()
        self.addCleanup(patcher.stop)
        self.plist_path = self.agents / "com.dboon.super-clanker.plist"
        self.watchdog_path = self.agents / "com.dboon.super-watchdog.plist"
        self.platform_path = self.agents / "com.dboon.platform-tick.plist"
        self.domain = f"gui/{os.getuid()}"

    def install(self, apply, root=None):
        return launchd.install(self.hub, root or self.root, self.home, self.agents, apply)

    def launchctl_calls(self):
        if not self.calls.exists():
            return []
        return [json.loads(line) for line in self.calls.read_text(encoding="utf-8").splitlines()]

    def test_install_plan_writes_nothing(self):
        planned = self.install(apply=False)
        self.assertFalse(self.agents.exists())
        self.assertEqual(self.launchctl_calls(), [])
        self.assertIn(f"would create {self.plist_path}", planned)
        self.install(apply=True)
        self.assertIn(f"would replace {self.plist_path} (unchanged)", self.install(apply=False))
        moved = self.install(apply=False, root=self.tmp / "proof")
        self.assertIn(f"would replace {self.plist_path} (changed)", moved)

    def test_install_apply_writes_plist_with_keepalive_and_state_env(self):
        self.install(apply=True)
        written = plistlib.loads(self.plist_path.read_bytes())
        self.assertEqual(written, {
            "Label": "com.dboon.super-clanker",
            "ProgramArguments": ["/hub/bin/deez", "super-clanker", "daemon"],
            "RunAtLoad": True,
            "KeepAlive": True,
            "WorkingDirectory": str(self.root),
            "StandardOutPath": str(self.root / "log" / "launchd.out.log"),
            "StandardErrorPath": str(self.root / "log" / "launchd.err.log"),
            "EnvironmentVariables": {
                "PATH": f"{self.home}/.local/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin",
                "HOME": str(self.home),
                "DEEZ_SUPER_STATE": str(self.root),
            },
        })
        self.assertTrue((self.root / "log").is_dir())

    def test_install_apply_runs_bootout_bootstrap_kickstart_in_order(self):
        lines = self.install(apply=True)
        self.assertEqual(self.launchctl_calls(), [
            ["print", f"{self.domain}/com.dboon.super-clanker"],
            ["bootstrap", self.domain, str(self.plist_path)],
            ["kickstart", "-k", f"{self.domain}/com.dboon.super-clanker"],
            ["print", f"{self.domain}/com.dboon.super-watchdog"],
            ["bootstrap", self.domain, str(self.watchdog_path)],
        ])
        self.assertEqual(lines, [
            f"wrote {self.plist_path}",
            f"launchctl bootstrap {self.domain} {self.plist_path} exit 0",
            f"launchctl kickstart -k {self.domain}/com.dboon.super-clanker exit 0",
            f"wrote {self.watchdog_path}",
            f"launchctl bootstrap {self.domain} {self.watchdog_path} exit 0",
        ])

    def test_uninstall_removes_plist(self):
        self.install(apply=True)
        planned = launchd.uninstall(self.home, self.agents, apply=False)
        self.assertTrue(self.plist_path.exists())
        removed = launchd.uninstall(self.home, self.agents, apply=True)
        self.assertFalse(self.plist_path.exists())
        self.assertFalse(self.watchdog_path.exists())
        self.assertFalse(self.platform_path.exists())
        self.assertEqual(self.launchctl_calls()[-3:], [
            ["bootout", f"{self.domain}/com.dboon.super-clanker"],
            ["bootout", f"{self.domain}/com.dboon.super-watchdog"],
            ["bootout", f"{self.domain}/com.dboon.platform-tick"],
        ])
        self.assertEqual(planned, [
            f"would boot out com.dboon.super-clanker and remove {self.plist_path}",
            f"would boot out com.dboon.super-watchdog and remove {self.watchdog_path}",
            f"would boot out com.dboon.platform-tick and remove {self.platform_path}",
        ])
        self.assertEqual(removed, [
            f"launchctl bootout {self.domain}/com.dboon.super-clanker exit 3",
            f"removed {self.plist_path}",
            f"launchctl bootout {self.domain}/com.dboon.super-watchdog exit 3",
            f"removed {self.watchdog_path}",
            f"launchctl bootout {self.domain}/com.dboon.platform-tick exit 3",
            f"removed {self.platform_path}",
        ])

    def test_super_clanker_install_leaves_the_platform_tick_alone(self):
        planned = self.install(apply=False)
        self.install(apply=True)

        self.assertFalse(any("platform" in line for line in planned), planned)
        self.assertFalse(self.platform_path.exists())
        self.assertFalse(any("com.dboon.platform-tick" in " ".join(call) for call in self.launchctl_calls()))

    def test_the_platform_label_plans_and_writes_a_daily_tick(self):
        labels = (launchd.PLATFORM_LABEL,)
        planned = launchd.install(self.hub, self.root, self.home, self.agents, False, labels=labels)

        self.assertIn(f"would create {self.platform_path}", planned)
        self.assertIn(f"platform /hub/bin/deez platform tick daily at 03:00, state {self.root}", planned)

        launchd.install(self.hub, self.root, self.home, self.agents, True, labels=labels)

        self.assertEqual(plistlib.loads(self.platform_path.read_bytes()), {
            "Label": "com.dboon.platform-tick",
            "ProgramArguments": ["/hub/bin/deez", "platform", "tick"],
            "StartCalendarInterval": {"Hour": 3, "Minute": 0},
            "RunAtLoad": False,
            "WorkingDirectory": str(self.root),
            "StandardOutPath": str(self.root / "log" / "platform.out.log"),
            "StandardErrorPath": str(self.root / "log" / "platform.err.log"),
            "EnvironmentVariables": {
                "PATH": f"{self.home}/.local/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin",
                "HOME": str(self.home),
                "DEEZ_SUPER_STATE": str(self.root),
            },
        })
        self.assertNotIn(
            ["kickstart", "-k", f"{self.domain}/com.dboon.platform-tick"], self.launchctl_calls()
        )

    def test_install_verb_plans_against_the_given_state_root(self):
        proof = self.tmp / "proof"
        out, err = StringIO(), StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = cli.main(["super-clanker", "install", "--state", str(proof)])
        target = self.home / "Library" / "LaunchAgents" / "com.dboon.super-clanker.plist"
        self.assertEqual((code, err.getvalue()), (0, ""))
        self.assertIn(f"would create {target}", out.getvalue())
        self.assertIn(f"state {proof}", out.getvalue())
        self.assertFalse(target.exists())
        self.assertFalse(proof.exists())
        self.assertEqual(self.launchctl_calls(), [])


if __name__ == "__main__":
    unittest.main()


class ReinstallRaceTest(unittest.TestCase):
    def setUp(self):
        import tempfile
        from pathlib import Path
        self.tmp = tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / "state"; self.root.mkdir()
        self.agents = Path(self.tmp.name) / "agents"
        self.calls = []

    def fake_run(self, loaded_until_bootout, prints_before_gone):
        state = {"loaded": loaded_until_bootout, "polls": 0}
        def run(argv, **_kw):
            import subprocess
            self.calls.append(argv[1:])
            verb = argv[1]
            if verb == "print":
                state["polls"] += 1
                gone = (not state["loaded"]) and state["polls"] > prints_before_gone
                return subprocess.CompletedProcess(argv, 0 if (state["loaded"] or not gone) else 113)
            if verb == "bootout":
                state["loaded"] = False
            return subprocess.CompletedProcess(argv, 0)
        return run

    def test_loaded_and_unchanged_only_kickstarts(self):
        from deezlib.superclanker import launchd
        from pathlib import Path
        launchd.install("/hub", self.root, Path(self.tmp.name), self.agents, apply=True,
                        run=self.fake_run(False, 0))
        self.calls.clear()
        launchd.install("/hub", self.root, Path(self.tmp.name), self.agents, apply=True,
                        run=self.fake_run(True, 0))
        verbs = [c[0] for c in self.calls]
        self.assertNotIn("bootout", verbs)
        self.assertNotIn("bootstrap", verbs)
        self.assertIn("kickstart", verbs)

    def test_changed_plist_waits_until_booted_out_before_bootstrap(self):
        from deezlib.superclanker import launchd
        from pathlib import Path
        launchd.install("/hub", self.root, Path(self.tmp.name), self.agents, apply=True,
                        run=self.fake_run(False, 0))
        self.calls.clear()
        launchd.install("/other-hub", self.root, Path(self.tmp.name), self.agents, apply=True,
                        run=self.fake_run(True, 2), sleep=lambda _s: None)
        verbs = [c[0] for c in self.calls if c[0] != "print"]
        self.assertEqual(verbs[:3], ["bootout", "bootstrap", "kickstart"])
        polls = [c for c in self.calls if c[0] == "print"]
        self.assertGreaterEqual(len(polls), 3)
