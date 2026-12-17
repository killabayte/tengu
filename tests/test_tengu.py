import json
from pathlib import Path
import os
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/"skills/tengu/scripts"))
import audit
import collect
import tengu


class TestTengu(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.parent = Path(tmp.name).resolve()
        self.home = self.parent/"runs"
        self.repo = self.parent/"shinobi"
        self.packet = json.loads((ROOT/"examples/packet.json").read_text())
        self.idea = self.packet["ideas"][0]
        self.file = self.repo/self.idea["local"]["path"]
        self.file.parent.mkdir(parents=True)
        self.file.write_text("example\n"*25)
        def git(*args):
            subprocess.run(["git", "-C", self.repo, *args], check=True, capture_output=True)
        git("init", "-q")
        git("add", ".")
        git("-c", "user.name=Test", "-c", "user.email=test@example.org",
            "-c", "core.hooksPath=/dev/null", "commit", "-qm", "fixture")
        self.run_data = {"date":"2026-12-14", "parent":str(self.parent),
                         "targets":collect.inventory(self.parent), "private":[]}

    def submit(self, history=None):
        return audit.review(self.run_data, self.packet, history or {})

    def test_read_committed_source(self):
        self.file.write_text("dirty\n")
        self.assertEqual(collect.lines(self.run_data,"shinobi",self.idea["local"]["path"],1,1),"example")
        self.assertEqual(len(self.submit()["ideas"]),1)

    def test_zero_is_success(self):
        self.packet["ideas"] = []
        self.assertIn("оснований", audit.markdown(self.submit()))

    def test_missing_target(self):
        del self.packet["coverage"]["tengu"]
        with self.assertRaises(ValueError):
            self.submit()

    def test_bad_locator(self):
        for path in ("../test","notes.md","/etc/passwd"):
            self.idea["local"]["path"] = path
            with self.assertRaises(ValueError):
                self.submit()

    def test_quality_before_speed(self):
        self.idea["trial"]["pairs"][1]["candidate_pass"] = False
        self.assertFalse(self.submit()["ideas"])

    def test_no_saving(self):
        for row in self.idea["trial"]["pairs"]:
            row["after"] = row["before"]
        self.assertFalse(self.submit()["ideas"])

    def test_unproven_removal(self):
        self.idea.update(action="remove",source={"kind":"public","date":"2026-12-12",
                         "mechanism":"Release","locator":"https://example.org/release"})
        del self.idea["trial"]
        self.assertFalse(self.submit()["ideas"])
        self.idea.update(retirement_verified=True,retirement_proof="Removed upstream, no callers.")
        self.assertTrue(self.submit()["ideas"])
        self.idea.update(preserves_controls=False)
        self.assertFalse(self.submit()["ideas"])

    def test_add_needs_justification(self):
        self.idea.update(action="add", simpler_option="Use built-in behavior.")
        self.assertFalse(self.submit()["ideas"])
        self.idea["worth_extra_work"] = True
        self.assertTrue(self.submit()["ideas"])

    def test_do_not_repeat(self):
        first = self.submit()["ideas"][0]
        history = {first["key"]:first}
        self.idea["change"] = "Same fix with different wording"
        self.assertFalse(self.submit(history)["ideas"])
        self.idea["source"].update(date="2026-12-14",mechanism="New reproduction")
        self.idea["new_evidence"] = "Independent reproduction on a different config."
        self.assertTrue(self.submit(history)["ideas"])

    def test_duplicate_backlog(self):
        self.idea["existing"] = True
        self.assertFalse(self.submit()["ideas"])

    def test_scope_private(self):
        self.idea["source"].update(kind="private",locator="notes")
        with self.assertRaises(ValueError):
            self.submit()
        self.run_data["private"] = ["notes"]
        self.assertTrue(self.submit()["ideas"])

    def test_public_url(self):
        self.idea["source"].update(kind="public",locator="https://example.org/?token=fiction")
        with self.assertRaises(ValueError):
            self.submit()

    def test_bad_measurement(self):
        for value in (True, -1, float("nan"), float("inf")):
            self.idea["trial"]["pairs"][0]["before"] = value
            with self.assertRaises(ValueError):
                self.submit()

    def test_feed_window(self):
        start, end = collect.date(2026,12,7), collect.date(2026,12,13)
        with patch.object(collect,"build_opener") as op:
            op.return_value.open.return_value.__enter__.return_value.read.return_value=json.dumps([
                {"tag_name":"v1", "published_at":"2026-12-07", "html_url":"https://example.org/v1"},
                {"tag_name":"v0", "published_at":"2026-12-06", "html_url":"https://example.org/v0"}])
            self.assertEqual(len(collect.releases("test/peer",start,end)["releases"]),1)
            op.return_value.open.side_effect=OSError("offline")
            self.assertEqual(collect.releases("test/peer",start,end)["status"],"unavailable")

    def test_cli_history(self):
        self.idea["source"]["date"] = "2020-01-01"
        for name in ("codex","claude"):
            # Keep mock clients executable even in checkouts without Unix mode bits.
            client = self.parent / name
            client.write_bytes((ROOT / "tests/fake.py").read_bytes())
            client.chmod(0o700)
            self.assertTrue(os.access(client, os.X_OK), "Mock CLI cannot run from the test directory")
        cfg=self.parent/"cfg.json"
        cfg.write_text(json.dumps(dict(claude="future2",codex="future")))
        env={**os.environ,"TENGU_HOME":str(self.home),"PATH":str(self.parent)+":"+os.environ["PATH"]}
        cmd=[sys.executable,ROOT/"session.py","--config",cfg]
        self.assertNotEqual(subprocess.run(cmd,env={**env,"LEVEL":"high"},capture_output=True).returncode,0)
        ultra=json.loads(subprocess.check_output(cmd+["--show"],env={**env,"LEVEL":"ultra"}))
        self.assertEqual(ultra["codex_effort"],"ultra")
        env["TENGU_PAIR"]=subprocess.check_output(cmd,env=env,text=True).splitlines()[-1]
        def call(*args):
            return json.loads(subprocess.run([sys.executable, tengu.__file__, *args], text=True,
                              env=env, check=True,
                              input=json.dumps(self.packet), capture_output=True).stdout)
        run = call("start", self.parent)["run"]
        self.assertTrue(call("preview",run)["ideas"])
        self.assertFalse(call("history"))
        env["DECISION"]="broken"
        with self.assertRaises(subprocess.CalledProcessError):
            call("finish",run)
        self.assertFalse((Path(run)/"result.json").exists())
        env["DECISION"]="drop"
        self.assertFalse(call("finish",call("start",self.parent)["run"])["ideas"])
        env["DECISION"]="keep"
        done = call("finish",run)
        self.assertTrue(done["ideas"])
        self.assertEqual(done,call("finish",run))
        self.assertEqual(len(call("history")),1)
        self.assertFalse(call("finish",call("start",self.parent)["run"])["ideas"])
        self.assertTrue((Path(run)/"report.md").exists())

    def test_install(self):
        args = [sys.executable, ROOT/"install.py"]
        env = {**os.environ, "CLAUDE_CONFIG_DIR":str(self.parent/"cc")}
        link = self.parent/"cc/skills/tengu"
        subprocess.run(args,check=True,env=env,capture_output=True)
        self.assertTrue((link/"SKILL.md").exists())
        subprocess.run(args+["--uninstall"],check=True,env=env,capture_output=True)
        self.assertFalse(link.exists())


if __name__ == "__main__":
    unittest.main()
