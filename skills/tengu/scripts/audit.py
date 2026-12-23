"""Check claims against the run before asking Codex for a verdict."""
from datetime import date
from statistics import median
from urllib.parse import urlsplit
import math
import re

from collect import TARGETS, lines

ACTIONS = ("add", "simplify", "remove", "replace")


def need(row, key):
    val = row.get(key)
    if not isinstance(val, str) or not val.strip():
        raise ValueError("Missing text field " + key)
    return val.strip()


PAIR = ("case", "before", "after", "baseline_pass", "candidate_pass")


def compare(sample):
    """Compare equivalent fixture runs with paired checks. Positive savings mean lower cost."""
    metric = need(sample, "metric")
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


def evidence(run, source):
    src = {k: need(source, k) for k in ("kind", "date", "locator", "mechanism")}
    src["date"] = date.fromisoformat(src["date"]).isoformat()
    if src["date"] > run["date"]:
        raise ValueError("Future evidence date")
    location = src["locator"]
    if src["kind"] == "public":
        url = urlsplit(location)
        if url.scheme != "https" or not url.hostname or url.username is not None or url.query:
            raise ValueError("Use a public HTTPS link without credentials or a query")
    elif src["kind"] == "private":
        if location not in run["private"]:
            raise ValueError("Use a private alias approved at start")
    elif src["kind"] != "local" or not re.fullmatch("[a-z0-9-]+", location):
        raise ValueError("Use a public link, approved alias or local fixture slug")
    return src


def citations(run, locations):
    for loc in locations:
        cite = {k: loc[k] for k in ("target", "path", "start", "end")}
        excerpt = lines(run, **cite)
        if not excerpt.strip():
            raise ValueError("Empty local evidence")
        yield dict(cite, excerpt=excerpt)


def review(run, packet, history):
    if set(packet["coverage"]) != set(TARGETS) or not isinstance(packet["ideas"], list):
        raise ValueError("Cover all seven targets and supply a list of ideas")
    pins = {k: v.get("sha") for k, v in run["targets"].items()}
    coverage = {name: need(packet["coverage"], name) for name in TARGETS}
    ideas, skipped, seen = [], [], set()
    for row in packet["ideas"]:
        target, action = row["target"], row["action"]
        if not pins.get(target) or action not in ACTIONS:
            raise ValueError("Choose a pinned target and a supported action")
        key = target + ":" + need(row, "cause")
        if not re.fullmatch(r"[a-z]+:[a-z0-9]+(?:-[a-z0-9]+)*", key) or key in seen:
            raise ValueError("Use one stable, unique cause slug per target")
        seen.add(key)
        source = evidence(run, row["source"])
        details = {k: need(row, k) for k in ("problem", "change", "tradeoff", "check", "rollback")}
        changed = row.get("new_evidence", "").strip()
        if key in history and (source["date"] <= history[key]["date"] or not changed):
            skipped.append([key, "repeat"])
            continue
        if changed:
            details["new_evidence"] = changed
        local = list(citations(run, row["local"]))
        cited = {c["target"] for c in local}
        if target not in cited:
            raise ValueError("Cite the project that owns the change")
        if "trial" in row:
            trial = compare(row["trial"])
            if trial["failed_checks"] or (action in ("remove", "simplify") and trial["median_saved"] <= 0):
                skipped.append([key, "failed comparison"])
                continue
            # Only the documented fields of a pair go on, with the values that `compare` has checked.
            details["trial"] = dict(trial, cases=[{k: pair[k] for k in PAIR} for pair in row["trial"]["pairs"]])
        elif source["kind"] == "local" and (action != "add" or len(cited) < 2):
            raise ValueError("Local evidence needs a trial, or lines from two projects for an add")
        elif action != "add":
            details["retirement_proof"] = need(row, "retirement_proof")
        ideas.append(dict(key=key, target=target, action=action, local=local, source=source, **details))
    return dict(date=run["date"], pair=run["pair"], pins=pins, coverage=coverage, ideas=ideas, skipped=skipped)


def markdown(result):
    out = ["# Tengu · " + result["date"]]
    if not result["ideas"]:
        out += ["", "No changes recommended."]
    for item in result["ideas"]:
        src = item["source"]
        out += ["", f"## {item['key']} · {item['action']}", "", item["change"], "", item["problem"], ""]
        for c in item["local"]:
            pin = result["pins"][c["target"]][:10]
            out.append(f"- `{c['target']}@{pin} {c['path']}#L{c['start']}-L{c['end']}`")
        out.append(f"- Source: {src['mechanism']} ({src['date']}, {src['locator']})")
        if "trial" in item:
            t = item["trial"]
            out.append(f"- Trial: median saved {t['median_saved']:g} {t['metric']} over {t['pairs']} pairs. "
                       f"Cost rose in {t['worse_cases']}.")
        fields = ("new_evidence", "retirement_proof", "tradeoff", "check", "rollback")
        out += [f"- {k.replace('_', ' ').capitalize()}: {item[k]}" for k in fields if k in item]
    out += ["", "## Coverage", ""]
    for name, note in result["coverage"].items():
        out.append(f"- **{name.title()}** · {(result['pins'][name] or 'gap')[:10]} — {note}")
    review = result["review"]
    out += ["", "## Independent review", "", review["coverage"], ""]
    out += [f"- {d['key']} · {d['decision']} — {d['reason']}" for d in review["decisions"]]
    return "\n".join(out) + "\n"
