#!/usr/bin/env python3
"""Local, read-only review of the seven family projects. Write only private review state."""
import argparse
from datetime import date, timedelta
import fcntl
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

import panel
from audit import compare, markdown, review
from collect import TARGETS, inventory, lines


def dump(obj):
    return json.dumps(obj, indent=2, ensure_ascii=False, allow_nan=False) + "\n"


def write(path, body):
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=path.parent, delete=False) as f:
        f.write(body)
    os.replace(f.name, path)


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def past(home):
    history = {}
    for file in sorted(home.glob("*/result.json"), key=lambda p: p.stat().st_mtime_ns):
        result = read(file)
        for d in result.get("review", {}).get("decisions", []):
            if d["decision"] == "drop":
                history[d["key"]] = dict(date=result["date"], drop=d["reason"])
        for row in result["ideas"]:
            history[row["key"]] = dict(date=row["source"]["date"], keep=row["change"])
    return history


def execute(args):
    if args.cmd == "compare":
        return compare(json.load(sys.stdin))
    home = Path(os.getenv("TENGU_HOME", Path.home() / ".local/state/tengu")).expanduser().resolve()
    if args.cmd == "start":
        parent = args.parent.expanduser().resolve(strict=True)
        if any(home.is_relative_to((parent/name).resolve()) for name in TARGETS):
            raise ValueError("Keep TENGU_HOME outside all source trees")
        if any(not re.fullmatch("[a-z0-9-]+", alias) for alias in args.private):
            raise ValueError("Use neutral private aliases, e.g. team-notes")
        now = date.today()
        since = args.since or now-timedelta(days=6)
        if since > now:
            raise ValueError("Invalid time window")
        state = {"pair": panel.pair(), "parent": str(parent), "targets": inventory(parent), "private": args.private,
                 "date": str(now), "since": str(since)}
        home.mkdir(mode=0o700, parents=True, exist_ok=True)
        run = Path(tempfile.mkdtemp(prefix=f"{now}-", dir=home))
        write(run/"run.json", dump(state))
        return {"run": str(run), "pins": {k: v.get("sha") for k, v in state["targets"].items()},
                "dirty": [k for k, v in state["targets"].items() if v.get("dirty")],
                "pair": state["pair"], "since": state["since"], "date": state["date"]}
    if args.cmd == "history":
        return past(home)
    run = args.run.resolve(strict=True)
    if run.parent != home:
        raise ValueError("Use a Tengu run under TENGU_HOME")
    state = read(run/"run.json")
    if set(state["targets"]) != set(TARGETS):
        raise ValueError("Targets changed. Start a fresh review.")
    if args.cmd == "show":
        return {"text": lines(state, args.target, args.path, args.start, args.end)}
    with (home/".lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if (run/"result.json").exists():
            return read(run/"result.json")
        result = review(state, json.load(sys.stdin), past(home))
        if args.cmd == "finish":
            panel.challenge(result)
            write(run/"report.md", markdown(result))
            write(run/"result.json", dump(result))
        return result


def main():
    os.umask(0o077)
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="cmd", required=True)
    start = commands.add_parser("start", help="inventory sibling clones at their local HEAD")
    start.add_argument("parent", type=Path)
    start.add_argument("--since", type=date.fromisoformat)
    start.add_argument("--private", action="append", default=[], help="allowed private source alias")
    commands.add_parser("history", help="show the last independent decision for each cause")
    commands.add_parser("compare", help="compare paired fixture costs from stdin")
    for name in ("show", "preview", "finish"):
        cmd = commands.add_parser(name)
        cmd.add_argument("run", type=Path)
        if name == "show":
            cmd.add_argument("target", choices=TARGETS)
            cmd.add_argument("path")
            cmd.add_argument("start", type=int)
            cmd.add_argument("end", type=int)
    try:
        print(dump(execute(parser.parse_args())), end="")
    except (ValueError, KeyError, OSError, TypeError, AttributeError, OverflowError, subprocess.SubprocessError) as exc:
        parser.exit(2, f"tengu: {'Missing key ' if isinstance(exc, KeyError) else ''}{exc}\n")


if __name__ == "__main__":
    main()
