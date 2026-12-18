"""Read evidence from the commits pinned at start."""
import json
from pathlib import Path
import re
import subprocess

TARGETS = json.loads((Path(__file__).resolve().parents[1] / "targets.json").read_text("utf-8"))
SOURCES = ("Makefile", ".json", ".md", ".py", ".sh", ".ts", ".js", ".go", ".rs", ".toml", ".yaml", ".yml")
PRIVATE = re.compile(r"(^|/)(\.env|private|\.shogun|\.shinobi|\.tengu|\.ssh|\.aws|credentials|secrets?)([./]|$)", re.I)


def git(root, *args):
    proc = subprocess.run(["git", "--no-optional-locks", "-C", str(root), *args],
                          capture_output=True, timeout=25)
    if proc.returncode:
        raise ValueError("Git could not read the requested local revision or file")
    return proc.stdout.decode("utf-8")


def inventory(parent):
    targets = {}
    for name in TARGETS:
        root = parent / name
        if not (root / ".git").exists():
            targets[name] = {"status": "unavailable"}
            continue
        try:
            sha = git(root, "rev-parse", "--verify", "HEAD").strip()
            files = git(root, "ls-tree", "-rz", "--name-only", sha).split("\0")
            available = [p for p in files if p.endswith(SOURCES) and not PRIVATE.search(p)]
            targets[name] = {"status": "pinned", "sha": sha, "files": available,
                             "dirty": bool(git(root, "status", "--porcelain", "-uno"))}
        except (OSError, ValueError, subprocess.TimeoutExpired):
            targets[name] = {"status": "unavailable"}
    return targets


def lines(run, target, path, start, end):
    info = run["targets"][target]
    if path not in info.get("files", []):
        raise ValueError("File outside this run's tracked source inventory")
    if type(start) != int or type(end) != int or not 1 <= start <= end < start + 160:
        raise ValueError("Select 1 to 160 lines")
    root = Path(run["parent"]) / target
    spec = info["sha"] + ":" + path
    if int(git(root, "cat-file", "-s", spec)) > 2_000_000:
        raise ValueError("File too large")
    body = git(root, "cat-file", "blob", spec).splitlines()
    if end > len(body):
        raise ValueError("Line outside pinned file")
    return "\n".join(body[start-1:end])
