"""One independent veto over the evidence in a weekly review."""
import json
import os
from pathlib import Path
import subprocess
import tempfile

from audit import need


def pair():
    p = dict(claude="claude-fable-5-2", claude_effort="max",
             codex=os.getenv("TENGU_MODEL") or "gpt-6.3-astra",
             codex_effort=os.getenv("TENGU_EFFORT") or "max")
    if p["codex_effort"] not in ("high", "xhigh", "max", "ultra"):
        raise ValueError("Use high, xhigh, max or ultra for TENGU_EFFORT")
    need(p, "codex")
    return p


def record(**fields):
    return dict(type="object", properties=fields, required=list(fields), additionalProperties=False)


TEXT = {"type": "string"}
DECISION = record(key=TEXT, decision=dict(type="string", enum=["keep", "drop"]), reason=TEXT)
SCHEMA = record(coverage=TEXT, decisions=dict(type="array", items=DECISION))
PROMPT = """You are the independent reviewer of this packet: a weekly review of seven DevOps skill projects that hand
work to each other. Answer in English. Use only the packet, never tools or delegation. The helper pinned each excerpt
from Git. The rest is the author's claim: check it against the excerpts and trials. Return one decision for each entry
in ideas and none for skipped. Drop an idea when its evidence, controls or rollback are weak, it is unsafe, or a
smaller change would do. Add no ideas. In coverage, name what the notes and the evidence miss, even if ideas is empty.
"""


def challenge(result):
    p = result["pair"]
    if pair() != p:
        raise ValueError("Profile changed. Start a fresh review.")
    with tempfile.TemporaryDirectory() as folder:
        spec, out = Path(folder)/"schema.json", Path(folder)/"out.json"
        spec.write_text(json.dumps(SCHEMA))
        # No app of the user's Codex account: a call that only reads would run with no approval. No agent tool:
        # `agents.enabled`, because a model can bring those tools although both feature flags are off.
        cmd = [os.getenv("TENGU_CODEX") or "codex", "--disable", "multi_agent", "--disable", "multi_agent_v2",
               "--disable", "apps", "exec", "--sandbox", "read-only", "--ignore-user-config", "--skip-git-repo-check",
               "--ephemeral", "--json", "--model", p["codex"], "-c", 'web_search="disabled"',
               "-c", "agents.enabled=false", "-c", f'model_reasoning_effort="{p["codex_effort"]}"',
               "--output-schema", str(spec), "-o", str(out), "-"]
        run = subprocess.run(cmd, cwd=folder, input=PROMPT + json.dumps(result), capture_output=True,
                             text=True, timeout=1800)
        if run.returncode:
            raise ValueError("Codex failed: " + (run.stdout.strip() or run.stderr.strip())[-500:])
        events = [json.loads(line) for line in run.stdout.split("\n") if line.strip()]
        for event in events:
            item = event.get("item", event)
            if event["type"] == "turn.failed" or (item["type"] == "error" and "reroute" in str(item).lower()):
                raise ValueError("Codex failed or switched models")
            if "item" in event and item["type"] not in ("reasoning", "agent_message", "todo_list", "error"):
                used = f"{item['type']} {item.get('tool', '')}".strip()[:80]  # A tool_call item names its tool.
                raise ValueError("Codex used a tool during review: " + used)
        if not events or events[-1]["type"] != "turn.completed":
            raise ValueError("Incomplete Codex turn")
        response = json.loads(out.read_text())
    need(response, "coverage")
    decisions = response["decisions"]
    keys = sorted(i["key"] for i in result["ideas"])
    if not isinstance(decisions, list) or sorted(d["key"] for d in decisions) != keys:
        raise ValueError("Expected one Codex decision per idea")
    for d in decisions:
        need(d, "reason")
        if d["decision"] not in ("keep", "drop"):
            raise ValueError("Invalid Codex verdict")
    keep = {d["key"] for d in decisions if d["decision"] == "keep"}
    result["ideas"] = [i for i in result["ideas"] if i["key"] in keep]
    # Only what was checked above goes on: the response can hold more than the schema that Codex was asked for.
    result["review"] = {"coverage": response["coverage"],
                        "decisions": [{key: d[key] for key in ("key", "decision", "reason")} for d in decisions]}
