import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("ledger-log.sh")
PLUGIN = Path(__file__).resolve().parent.parent / "plugin.json"


class LedgerLogTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        root = Path(self.temp.name)
        self.state = root / "state"
        self.repo = root / "repo"
        self.repo.mkdir()
        subprocess.run(["git", "init", "-q", "-b", "jjholmes927-t", str(self.repo)], check=True)
        self.env = {**os.environ, "XDG_STATE_HOME": str(self.state), "E2E_LEDGER": "off"}
        self.env.pop("E2E_HARNESS", None)

    def run_log(self, *args, cwd=None, env=None):
        return subprocess.run(["bash", str(SCRIPT), *args], cwd=cwd or self.repo, env=env or self.env, capture_output=True, text=True)

    def ledger_lines(self):
        path = self.state / "e2e/ledger.tsv"
        return path.read_text().splitlines() if path.exists() else []

    def last_event(self):
        return json.loads(self.ledger_lines()[-1].split("\t", 1)[1])

    def test_finding_writes_event(self):
        result = self.run_log("finding", "--stage", "ci", "--principle", "10", "--severity", "P2")
        self.assertEqual(0, result.returncode, result.stderr)
        event = self.last_event()
        self.assertEqual(
            {"event": "finding", "stage": "ci", "principle": "10", "severity": "P2", "branch": "jjholmes927-t", "harness": "unknown"},
            {key: event[key] for key in ("event", "stage", "principle", "severity", "branch", "harness")},
        )

    def test_rules_loaded_records_version(self):
        result = self.run_log("rules", "--principles", "1,2,3", "--triggers", "core,touches:migration", "--size", "code", "--review", "ran")
        self.assertEqual(0, result.returncode, result.stderr)
        event = self.last_event()
        self.assertEqual("rules_loaded", event["event"])
        self.assertEqual(json.loads(PLUGIN.read_text())["version"], event["good_code_version"])
        self.assertEqual("core,touches:migration", event["triggers"])

    def test_rejects_unknown_stage(self):
        result = self.run_log("finding", "--stage", "lunch", "--principle", "10", "--severity", "P2")
        self.assertEqual(2, result.returncode)
        self.assertIn("usage", result.stderr)
        self.assertEqual([], self.ledger_lines())

    def test_rejects_missing_required_flags(self):
        for args in (("finding",), ("rules", "--size", "code"), ("e2e-run", "--arm", "A")):
            with self.subTest(args=args):
                result = self.run_log(*args)
                self.assertEqual(2, result.returncode, result.stderr)
                self.assertIn("usage", result.stderr)
        self.assertEqual([], self.ledger_lines())

    def test_outside_git_repo(self):
        outside = Path(self.temp.name) / "plain"
        outside.mkdir()
        result = self.run_log("e2e-run", "--arm", "A", "--ticket", "none", cwd=outside)
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertEqual("none", self.last_event()["branch"])

    def test_e2e_done_records_minutes_and_tokens(self):
        result = self.run_log("e2e-done", "--arm", "B", "--ticket", "NEV-43", "--minutes", "42", "--tokens", "180000")
        self.assertEqual(0, result.returncode, result.stderr)
        event = self.last_event()
        self.assertEqual(("e2e_done", "B", 42, 180000), (event["event"], event["arm"], event["minutes"], event["tokens"]))

    def lock_state(self):
        self.state.mkdir(parents=True, exist_ok=True)
        self.state.chmod(0o500)
        self.addCleanup(self.state.chmod, 0o700)

    def test_unwritable_state_keeps_the_event_pending_in_the_repo(self):
        self.lock_state()
        result = self.run_log("finding", "--stage", "write", "--principle", "9", "--severity", "P2")
        self.assertEqual(0, result.returncode, result.stderr)
        pending = (self.repo / ".e2e/ledger-pending.tsv").read_text()
        self.assertIn("finding\tstage=write\tprinciple=9\tseverity=P2", pending)

    def test_flush_replays_pending_events(self):
        self.lock_state()
        self.run_log("finding", "--stage", "write", "--principle", "9", "--severity", "P2")
        self.state.chmod(0o700)
        result = self.run_log("flush")
        self.assertEqual(0, result.returncode, result.stderr)
        event = self.last_event()
        self.assertEqual(("finding", "9", "jjholmes927-t"), (event["event"], event["principle"], event["branch"]))
        self.assertFalse((self.repo / ".e2e/ledger-pending.tsv").exists())

    def test_no_honeycomb_key(self):
        stubs = Path(self.temp.name) / "bin"
        stubs.mkdir()
        calls = Path(self.temp.name) / "curl-calls"
        (stubs / "security").write_text("#!/bin/sh\nexit 44\n")
        (stubs / "curl").write_text(f"#!/bin/sh\necho called >> {calls}\n")
        for stub in stubs.iterdir():
            stub.chmod(0o755)
        env = {**self.env, "PATH": f"{stubs}:{os.environ['PATH']}"}
        env.pop("E2E_LEDGER")
        result = self.run_log("finding", "--stage", "bot", "--principle", "other", "--severity", "P3", env=env)
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertEqual("finding", self.last_event()["event"])
        self.assertFalse(calls.exists())


if __name__ == "__main__":
    unittest.main()
