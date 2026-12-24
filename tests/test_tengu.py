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

    def test_only_documented_trial_fields_go_on(self):
        """A pair can hold a field that the packet format does not know, such as the path of a measurement
        export. Neither the preview nor the reviewer nor a saved file of the run gets it."""
        pairs = self.idea["trial"]["pairs"]
        pairs[0].update(log="/private/export/first.log", host={"name": "build-7"})
        fields = [["after", "baseline_pass", "before", "candidate_pass", "case"]]*len(pairs)
        shown = self.call("preview")
        self.assertEqual([sorted(pair) for pair in shown["ideas"][0]["trial"]["cases"]], fields)
        done = self.call("finish")
        sent = (self.parent/"reviewer.input").read_text()
        self.assertEqual([sorted(pair) for pair in json.loads(sent.split("\n")[-1])["ideas"][0]["trial"]["cases"]],
                         fields)
        saved = [path.read_text() for path in Path(self.run_dir).rglob("*") if path.is_file()]
        for text in (json.dumps(shown), json.dumps(done), sent, *saved):
            self.assertNotIn("first.log", text)
            self.assertNotIn("build-7", text)
        self.assertGreater(len(saved), 1)

    def test_independent_veto(self):
        self.assertTrue(self.call("preview")["ideas"])
        self.assertFalse(self.call("history"))
        for decision, error in (("bad", "verdict"), ("tool", "review: tool_call exec")):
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

    def test_only_the_checked_fields_of_the_review_go_on(self):
        """The reviewer's response holds one more member beside `coverage` and one more in its decision. The review
        that `finish` returns and saves has the checked fields with their values and nothing else."""
        key = self.call("preview")["ideas"][0]["key"]
        self.env.update(DECISION="drop", EXTRA="1")
        review = {"coverage": "Checked.", "decisions": [{"key": key, "decision": "drop", "reason": "fixture"}]}
        done = self.call("finish")
        self.assertEqual(done["review"], review)
        self.assertEqual(done["ideas"], [])
        saved = Path(self.run_dir)/"result.json"
        self.assertEqual(json.loads(saved.read_text())["review"], review)
        self.assertEqual(self.call("preview"), done)
        for file in (saved, Path(self.run_dir)/"report.md"):
            for unasked in ("note", "score", "unasked-note", "unasked-score"):
                self.assertNotIn(unasked, file.read_text(), file.name)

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
        head = (ROOT/"skills/tengu/SKILL.md").read_text().split("---")[1].splitlines()
        self.assertIn("model: " + run["pair"]["claude"], head)
        self.assertIn("disable-model-invocation: true", head)  # the most expensive skill starts with `/tengu` only
        self.assertEqual(run["pair"]["codex_effort"], "xhigh")

    def test_link(self):
        link = self.parent/"cc/skills/tengu"
        cmd = [sys.executable, ROOT/"install.py"]
        subprocess.run(cmd, check=True, env=self.env, capture_output=True)
        self.assertEqual(link.resolve(), ROOT/"skills/tengu")
        subprocess.run(cmd+["--uninstall"], check=True, env=self.env, capture_output=True)
        self.assertFalse(link.is_symlink())
