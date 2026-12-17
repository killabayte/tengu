"""Pinned local Git evidence and optional public release discovery."""
from concurrent.futures import ThreadPoolExecutor
from datetime import date
import json
from pathlib import Path
import re
import subprocess
from urllib.request import build_opener, HTTPRedirectHandler, Request

TARGETS = json.loads((Path(__file__).resolve().parents[1] / "targets.json").read_text("utf-8"))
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
        if root.is_symlink() or not (root / ".git").exists():
            targets[name] = {"status": "unavailable"}
            continue
        try:
            sha = git(root, "rev-parse", "--verify", "HEAD").strip()
            files = git(root, "ls-tree", "-rz", "--name-only", sha).split("\0")
            available = [p for p in files if p and not PRIVATE.search(p)
                         and p.endswith((".md", ".py", ".sh", ".ts", ".js", ".go", ".rs", ".toml", ".yaml", ".yml"))]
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


class Direct(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def releases(peer, since, until):
    # Only public peers shipped with the skill, no local strings or access tokens.
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", peer):
        raise ValueError("Invalid public peer")
    endpoint = f"https://api.github.com/repos/{peer}/releases?per_page=30"
    request = Request(endpoint, headers={"Accept": "application/vnd.github+json", "User-Agent": "Tengu-review"})
    try:
        with build_opener(Direct).open(request, timeout=12) as response:
            rows = json.loads(response.read(4_000_000))
        if not isinstance(rows, list):
            raise ValueError("Expected a release list")
        hits = []
        for row in rows:
            if row.get("draft") or not row.get("published_at"):
                continue
            day = date.fromisoformat(row["published_at"][:10])
            if since <= day <= until:
                hits.append({"url": row["html_url"], "date": day.isoformat(),
                             "tag": row["tag_name"], "prerelease": bool(row.get("prerelease"))})
        return {"status": "sampled", "releases": hits, "page_full": len(rows) == 30}
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        return {"status": "unavailable", "error": type(exc).__name__}


def feeds(since, until):
    peers = sorted({peer for config in TARGETS.values() for peer in config["peers"]})
    with ThreadPoolExecutor(max_workers=4) as pool:
        return dict(zip(peers, pool.map(lambda name: releases(name, since, until), peers)))
