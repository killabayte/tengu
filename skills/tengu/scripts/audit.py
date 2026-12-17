"""Apply deterministic checks after the researcher and skeptic have judged the evidence."""
from datetime import date
from statistics import median
from urllib.parse import urlsplit
import math
import re

from collect import TARGETS, lines

ACTIONS = {"add": "Добавить", "simplify": "Упростить", "remove": "Удалить", "replace": "Заменить"}
METRICS = {"tokens", "model_calls", "tool_calls", "seconds", "retries", "manual_steps", "prompt_bytes", "file_reads"}


def need(row, key):
    val = row.get(key)
    if not isinstance(val, str) or not val.strip():
        raise ValueError("Missing text field " + key)
    return val.strip()


def compare(sample):
    """Compare equivalent fixture runs with paired checks. Positive savings mean lower cost."""
    metric = need(sample, "metric")
    if metric not in METRICS:
        raise ValueError("Unsupported cost metric")
    trials = sample["pairs"]
    if not isinstance(trials, list) or not trials:
        raise ValueError("Missing paired trials")
    deltas, cases, regressions = [], set(), []
    for trial in trials:
        case = need(trial, "case")
        if case in cases:
            raise ValueError("Use distinct trial IDs")
        cases.add(case)
        a, b = trial["before"], trial["after"]
        if any(type(x) not in (int, float) or not math.isfinite(x) or x < 0 for x in (a, b)):
            raise ValueError("Costs must be finite and non-negative")
        if trial.get("baseline_pass") is not True or trial.get("candidate_pass") is not True:
            regressions.append(case)
        deltas.append(a-b)
    return {"metric": metric, "pairs": len(deltas), "median_saved": median(deltas),
            "failed_checks": regressions, "worse_cases": sum(x < 0 for x in deltas)}


def evidence(run, row):
    source = row["source"]
    when = date.fromisoformat(need(source, "date"))
    if when > date.fromisoformat(run["date"]):
        raise ValueError("Future evidence date")
    need(source, "mechanism")
    location = need(source, "locator")
    if source["kind"] == "public":
        parsed = urlsplit(location)
        if (parsed.scheme != "https" or not parsed.hostname or parsed.username is not None
                or parsed.query or parsed.fragment and any(c.isspace() for c in parsed.fragment)
                or any(c.isspace() for c in location)):
            raise ValueError("Use a canonical HTTPS locator without credentials or query parameters")
    elif source["kind"] == "private":
        if location not in run["private"] or not re.fullmatch(r"[a-z0-9-]+", location):
            raise ValueError("Use an explicitly scoped private alias only")
    elif source["kind"] == "local":
        if not re.fullmatch(r"[a-z0-9-]+", location):
            raise ValueError("Use an anonymized local fixture ID")
    else:
        raise ValueError("Unknown source kind")
    return source


def review(run, packet, history):
    coverage = packet["coverage"]
    if set(coverage) != set(TARGETS):
        raise ValueError("Cover all targets, including unavailable ones")
    summary, proposals, skipped, seen = {}, [], [], set()
    for name, target in run["targets"].items():
        entry = coverage[name]
        if target["status"] != "pinned":
            summary[name] = {"gap": need(entry, "gap")}
        else:
            summary[name] = {k: need(entry, k) for k in ("add", "trim", "peers", "backlog")}
    if not isinstance(packet["ideas"], list):
        raise ValueError("ideas must be a list, possibly empty")
    for row in packet["ideas"]:
        name, action = row["target"], row["action"]
        if name not in TARGETS or action not in ACTIONS:
            raise ValueError("Unsupported target or action")
        if run["targets"][name]["status"] != "pinned":
            raise ValueError("Cannot recommend against an unavailable target")
        key = name + ":" + need(row, "cause")
        if not re.fullmatch(r"[a-z]+:[a-z0-9]+(?:-[a-z0-9]+)*", key) or key in seen:
            raise ValueError("Use one stable, unique cause slug per target")
        seen.add(key)
        loc = row["local"]
        excerpt = lines(run, name, loc["path"], loc["start"], loc["end"])
        if not excerpt.strip():
            raise ValueError("Empty local evidence")
        source = evidence(run, row)
        if row.get("verdict") != "useful" or row.get("existing") is not False:
            skipped.append([key, "unproven or already covered"])
            continue
        if source["kind"] == "local" and not row.get("trial"):
            skipped.append([key, "local claim needs a paired comparison"])
            continue
        if key in history:
            last = history[key]
            newer = source["date"] > last["source"]["date"]
            changed = source["mechanism"] != last["source"]["mechanism"]
            if not (newer and changed and row.get("new_evidence", "").strip()):
                skipped.append([key, "repeat"])
                continue
        fields = ["problem", "change", "benefit", "cost", "risk", "check", "control",
                  "counterargument", "why_now", "rollback"]
        if action != "add":
            fields += ["original_purpose", "replacement", "ablation"]
        if action in ("add", "replace"):
            fields += ["simpler_option"]
        details = {k: need(row, k) for k in fields}
        if action != "add" and row.get("preserves_controls") is not True:
            skipped.append([key, "lost safeguards"])
            continue
        trial = compare(row["trial"]) if row.get("trial") else None
        if trial and (trial["failed_checks"] or (action in ("remove", "simplify") and trial["median_saved"] <= 0)):
            skipped.append([key, "failed comparison"])
            continue
        if action in ("remove", "simplify", "replace") and trial is None and not (source["kind"] != "local" and row.get("retirement_verified") is True and row.get("retirement_proof", "").strip()):
            skipped.append([key, "verify retirement or measure savings first"])
            continue
        if action in ("add", "replace") and row.get("worth_extra_work") is not True:
            skipped.append([key, "extra complexity not justified"])
            continue
        if row.get("retirement_verified") is True and trial is None:
            details["why_now"] += " " + need(row, "retirement_proof")
        proposals.append({"key": key, "target": name, "action": action,
                          "local": {k:loc[k] for k in ("path","start","end")},
                          "source": {k:source[k] for k in ("kind","locator","date","mechanism")},
                          "new_evidence": row.get("new_evidence",""), "trial": trial, **details})
    return {"date": run["date"], "pins": {k:v.get("sha") for k,v in run["targets"].items()},
            "coverage": summary, "ideas": proposals, "skipped": skipped}


def markdown(result):
    out = ["# Tengu · " + result["date"], ""]
    if not result["ideas"]:
        out += ["По проверенным материалам убедительных оснований для изменений нет.", ""]
    for item in result["ideas"]:
        loc, src = item["local"], item["source"]
        name = item["target"]
        label = ACTIONS[item["action"]]
        pin = result["pins"][name][:10]
        out += [f"## {name.title()} · {label}", "", item["change"], "",
                f"- {item['problem']} (\x60{pin} {loc['path']}#L{loc['start']}-L{loc['end']}\x60)",
                f"- {src['mechanism']} ({src['date']}, {src['locator']})",
                "- " + item["why_now"], "- " + item["benefit"] + " " + item["cost"]]
        if item["new_evidence"]:
            out.append("- Новое свидетельство — " + item["new_evidence"])
        if "original_purpose" in item:
            out += ["- " + item["original_purpose"] + " " + item["replacement"], "- " + item["ablation"]]
        if "simpler_option" in item:
            out.append("- " + item["simpler_option"])
        if item["trial"]:
            t = item["trial"]
            out.append(f"- Медианная экономия {t['median_saved']:g} {t['metric']} "
                       f"на {t['pairs']} парных проверках. Ухудшений по затратам — {t['worse_cases']}.")
        out += ["- " + item["risk"] + " " + item["counterargument"],
                "- " + item["check"] + " " + item["control"], "- " + item["rollback"], ""]
    out += ["## Охват", ""]
    for name, info in result["coverage"].items():
        out.append(f"- **{name.title()}** — " + " ".join(info.values()))
    return "\n".join(out) + "\n"
