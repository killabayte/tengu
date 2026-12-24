#!/usr/bin/env python3
"""Stand in for one ephemeral Codex turn."""
import json
import os
from pathlib import Path
import sys

args = sys.argv
assert all(x in args for x in ("--json", "--ephemeral", "read-only", "--ignore-user-config",
                               "multi_agent", "multi_agent_v2", "apps", "agents.enabled=false",
                               'web_search="disabled"'))
text = sys.stdin.read()
Path(__file__).with_suffix(".input").write_text(text)  # what the reviewer was sent, for the tests
packet = json.loads(text.split("\n")[-1])
profile = packet["pair"]
assert profile["codex"] in args and f'model_reasoning_effort="{profile["codex_effort"]}"' in args
choice = os.getenv("DECISION", "keep")
if choice == "tool":
    print(json.dumps(dict(type="item.started", item=dict(type="tool_call", tool="exec"))))
    choice = "keep"
rows = [dict(key=i["key"], decision=choice, reason="fixture") for i in packet["ideas"]]
answer = dict(coverage="Checked.", decisions=rows)
if os.getenv("EXTRA"):  # a response with a member that the schema does not know, at both levels
    answer["note"] = "unasked-note"
    for row in rows:
        row["score"] = {"points": "unasked-score"}
Path(args[args.index("-o")+1]).write_text(json.dumps(answer))
print(json.dumps(dict(type="turn.completed")))
