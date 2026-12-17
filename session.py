"""Resolve the approved frontier pair before opening a new Tengu session."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess

def resolve(path):
    pair = json.loads(path.read_text())
    for role in ("claude", "codex"):
        if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_.:/-]+", pair[role]):
            raise ValueError("Invalid model name")
    catalog = subprocess.run(["codex","debug","models"],check=True,timeout=30,
                             text=True,capture_output=True)
    matches = [m for m in json.loads(catalog.stdout)["models"] if m["slug"] == pair["codex"]]
    if len(matches) != 1:
        raise ValueError("Frontier model unavailable in Codex catalog. Check access and frontier.json.")
    levels = {item["effort"] for item in matches[0]["supported_reasoning_levels"]}
    if not levels.intersection({"ultra","max"}):
        raise ValueError("No maximum effort available")
    return {"claude":pair["claude"], "codex":pair["codex"], "claude_effort":"max",
            "codex_effort":"ultra" if "ultra" in levels else "max"}

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--config",type=Path,default=Path(__file__).with_name("frontier.json"))
    p.add_argument("--show",action="store_true")
    args = p.parse_args()
    try:
        pair = resolve(args.config)
        print(json.dumps(pair),flush=True)
        if not args.show:
            os.execvpe("claude",["claude","--model",pair["claude"],"--effort","max",
                                "--disallowedTools","Agent,Task"],
                       {**os.environ,"TENGU_PAIR":json.dumps(pair),"CLAUDE_CODE_EFFORT_LEVEL":"max"})
    except (KeyError,ValueError,TypeError,OSError,subprocess.SubprocessError) as e:
        p.error(str(e))
