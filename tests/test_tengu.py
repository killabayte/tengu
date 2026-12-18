import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
HELPER = ROOT/"skills/tengu/scripts/tengu.py"


class TestTengu(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.parent = Path(tmp.name).resolve()
        fake = self.parent/"reviewer"
        shutil.copyfile(ROOT/"tests/fake.py", fake)
        fake.chmod(0o700)
        self.env = dict(PATH=os.environ["PATH"], TENGU_CODEX=str(fake), TMPDIR=str(self.parent),
                        TENGU_HOME=str(self.parent/"runs"), CLAUDE_CONFIG_DIR=str(self.parent/"cc"),
                        GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")
        self.packet = json.loads((ROOT/"examples/packet.json").read_text())
        self.idea = self.packet["ideas"][0]
        self.file = self.parent/"shinobi"/self.idea["local"][0]["path"]
        self.file.parent.mkdir(parents=True)
        for name in ("shinobi", "kurama"):
            root = self.parent/name
            root.mkdir(exist_ok=True)
            (self.file if name == "shinobi" else root/"README.md").write_text("example\n"*25)
            for args in (["init", "-q"], ["add", "."], ["-c", "user.name=Test", "-c",
                         "user.email=test@example.org", "commit", "-qm", "fixture"]):
                subprocess.run(["git", "-C", root, *args], env=self.env, check=True, capture_output=True)
        self.packet["coverage"]["kurama"] = "Read the caller."
        self.run_dir = self.call("start", self.parent)["run"]

    def call(self, cmd, *args, error=None):
        if not args and cmd in ("preview", "finish"):
            args = [self.run_dir]
        p = subprocess.run([sys.executable, "-B", HELPER, cmd, *args], env=self.env, text=True,
                           input=json.dumps(self.packet), capture_output=True)
        if error:
            self.assertEqual(p.returncode, 2, p.stdout)
            self.assertIn(error, p.stderr)
        else:
            self.assertEqual(p.returncode, 0, p.stderr)
            return json.loads(p.stdout)

    def test_pinned_handoff(self):
        self.file.write_text("dirty\n")
        self.idea["local"].append(dict(target="kurama", path="README.md", start=1, end=1))
        cites = self.call("preview")["ideas"][0]["local"]
        self.assertEqual([c["excerpt"].splitlines()[0] for c in cites], ["example", "example"])
        self.idea["local"][1]["end"] = 26
        self.call("preview", error="outside pinned file")
        self.idea["target"] = "niten"
        self.call("preview", error="pinned target")

    def test_scope(self):
        self.idea["source"].update(kind="private", locator="notes")
        self.call("preview", error="private alias")
        run = self.call("start", self.parent, "--private", "notes")["run"]
        self.assertTrue(self.call("preview", run)["ideas"])
        self.env["TENGU_HOME"] = str(self.parent/"kurama/state")
        self.call("start", self.parent, error="outside all source trees")

    def test_removal(self):
        pairs = self.idea["trial"]["pairs"]
        pairs[1]["candidate_pass"] = False
        self.assertFalse(self.call("preview")["ideas"])
        pairs[1].update(candidate_pass=True, after=4)
        self.assertFalse(self.call("preview")["ideas"])
        del self.idea["trial"]
        self.call("preview", error="needs a trial")

    def test_independent_veto(self):
        self.assertTrue(self.call("preview")["ideas"])
        self.assertFalse(self.call("history"))
        for decision, error in (("bad", "verdict"), ("tool", "tool")):
            self.env["DECISION"] = decision
            self.call("finish", error=error)
            self.assertFalse((Path(self.run_dir)/"result.json").exists())
        self.env["DECISION"] = "drop"
        self.assertFalse(self.call("finish")["ideas"])
        self.assertIn("drop", next(iter(self.call("history").values())))
        self.packet["ideas"] = []
        run = self.call("start", self.parent)["run"]
        self.assertEqual(self.call("finish", run)["review"]["decisions"], [])
        self.assertIn("No changes", (Path(run)/"report.md").read_text())

    def test_history(self):
        done = self.call("finish")
        self.assertEqual(done["ideas"][0]["trial"]["median_saved"], 3)
        self.env["DECISION"] = "bad"
        self.assertEqual(done, self.call("finish"))
        run = self.call("start", self.parent)["run"]
        self.assertFalse(self.call("preview", run)["ideas"])
        self.idea["source"]["date"] = "2021-01-01"
        self.idea["new_evidence"] = "Reproduced after the fix."
        self.assertTrue(self.call("preview", run)["ideas"])

    def test_profiles(self):
        self.env.update(TENGU_MODEL="other", TENGU_EFFORT="xhigh")
        self.call("finish", error="Profile changed")
        run = self.call("start", self.parent)
        self.assertEqual(run["pair"]["codex"], "other")
        self.env["TENGU_PAIR"] = subprocess.check_output([sys.executable, ROOT/"session.py", "--show"], text=True)
        default = json.loads(self.env["TENGU_PAIR"])
        self.assertIn("model: " + default["claude"], (ROOT/"skills/tengu/SKILL.md").read_text())
        self.assertEqual(self.call("finish")["pair"], default)

    def test_link(self):
        link = self.parent/"cc/skills/tengu"
        cmd = [sys.executable, ROOT/"install.py"]
        subprocess.run(cmd, check=True, env=self.env, capture_output=True)
        self.assertEqual(link.resolve(), ROOT/"skills/tengu")
        subprocess.run(cmd+["--uninstall"], check=True, env=self.env, capture_output=True)
        self.assertFalse(link.is_symlink())
