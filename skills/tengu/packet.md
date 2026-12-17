# Review packet

Use a JSON object with coverage and ideas. No qualifying ideas means an empty array. Include all five lowercase project names under coverage. For each pinned target include nonempty strings add, trim, peers and backlog, each describing checks actually made. For an unavailable target use {"gap":"reason"}. Give each retained idea the following fields.

| Field | Meaning |
| --- | --- |
| target, cause, action | Target name, stable lowercase hyphenated root cause and one of add, replace, simplify, remove |
| local | Object with path, start and end inside the target's pinned revision, one-based inclusive |
| source | Object with kind, locator, date (YYYY-MM-DD) and mechanism. Use public with a canonical HTTPS link, private with an approved alias or local with a synthetic fixture slug and a paired trial. |
| problem, change, why_now | Current issue, smallest proposed change, current evidence that makes it worth acting on |
| benefit, cost | Observed or explicitly predicted benefit, effort, ongoing latency and token impact |
| risk, counterargument, rollback | Strongest objection, possible damage and undo path |
| check, control | An observable acceptance test and a counterexample that must keep working |
| existing, verdict | Boolean for already solved or covered. Only false and verdict useful qualify. |
| new_evidence | Required for reopening a previously proposed cause, with newer dated evidence and a changed mechanism description |

For add and replace include simpler_option and set worth_extra_work true only after justifying complexity. For simplify, remove and replace include original_purpose, replacement, ablation and preserves_controls. Include the actual trial or a verified retirement (retirement_verified true and retirement_proof covering the upstream change and absence of remaining consumers).

A trial has a metric of tokens, model_calls, tool_calls, seconds, retries, manual_steps, prompt_bytes or file_reads. Its pairs are objects with unique case, numeric before and after costs, boolean baseline_pass and candidate_pass. Record all trials including regressions. Use the same task, constraints, model, effort and checks. A failed check blocks the proposal. A removal or simplification with no positive median saving fails. Do not treat the median as a statistical guarantee.

The helper checks form and local evidence ranges. The reviewer must verify source truth, relevance, retirement claims, novelty and materiality. Keep prose concise and sanitized. All retained fields can appear in the report or private ledger.
