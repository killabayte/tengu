"""Run only with trusted sibling checkouts. Use this checkout even in a worktree."""
import json
import os
from pathlib import Path
import shutil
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
    clients = family/"bin"
    clients.mkdir()
    env = dict(PATH=str(clients)+os.pathsep+os.environ["PATH"], PYTHONDONTWRITEBYTECODE="1",
               TEST_MURAKUMO=str(clients), TMPDIR=tmp, TENGU_HOME=str(family/"runs"), HOME=tmp)
    for name in ("claude", "codex"):
        shutil.copyfile(family/"kurama/tests/provider.py", clients/name)
        (clients/name).chmod(0o700)
        assert shutil.which(name, path=env["PATH"]) == str(clients/name)
    def run(*args, data=b""):
        return subprocess.check_output([sys.executable, *args], input=data, env=env)
    pins = json.loads(run(helper, "start", family))["pins"]
    assert len(pins) == 6 and all(pins.values()), pins
    trial = run(root/"examples/shinobi_reads.py", family/"shinobi/skills/shinobi/scripts")
    assert not json.loads(run(helper, "compare", data=trial))["failed_checks"]
    for command in ("doctor", "optimize"):
        run(family/"kurama/kurama.py", "--family", family, command)
    assert (clients/"tengu").is_file()
    print("Six pins, Shinobi reads and Kurama doctor/optimize OK")
