"""Run only with trusted sibling checkouts. Use this checkout even in a worktree."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[1]
helper = root/"skills/tengu/scripts/tengu.py"
siblings = Path(sys.argv[1]).resolve()
with tempfile.TemporaryDirectory() as tmp:
    family = Path(tmp).resolve()
    (family/"tengu").symlink_to(root)
    for name in ("shogun", "niten", "shinobi", "kagami", "kurama"):
        (family/name).symlink_to(siblings/name)
    env = dict(PATH=os.environ["PATH"], PYTHONDONTWRITEBYTECODE="1",
               TMPDIR=tmp, TENGU_HOME=str(family/"runs"), HOME=tmp)
    def run(*args, data=b""):
        return subprocess.check_output([sys.executable, *args], input=data, env=env)
    pins = json.loads(run(helper, "start", family))["pins"]
    assert len(pins) == 6 and all(pins.values()), pins
    trial = run(root/"examples/shinobi_reads.py", family/"shinobi/skills/shinobi/scripts")
    assert not json.loads(run(helper, "compare", data=trial))["failed_checks"]
    handoff = json.loads(run(family/"kurama/kurama.py", "--family", family, "optimize"))
    assert handoff["cwd"] == str(family) and handoff["prompt"].startswith("/tengu ")
    print("Six pins, Shinobi reads and Kurama handoff OK")
