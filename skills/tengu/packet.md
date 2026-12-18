# Review packet

Send one English JSON object to `preview RUN`, then `finish RUN` on stdin. Write only material cleared for both providers. Check every excerpt in the preview. The [example](../../examples/packet.json) is a synthetic fixture with one clone and no backlog. Real Shinobi already tracks that idea as S16.

- `coverage` maps each of `shinobi`, `shogun`, `niten`, `kagami`, `kurama`, `tengu` to one short note. Name the capability and cost checked, the relevant backlog or peer, and any limits. For a missing clone give the reason.
- `ideas` is a list of new, worthwhile proposals. Use `[]` when none qualify.

| Field per idea | What to send |
| --- | --- |
| `target`, `cause`, `action` | Owner's lowercase project name, stable hyphenated cause, and `add`, `simplify`, `remove` or `replace` |
| `local` | List of objects with `target`, `path`, `start`, `end`. Cite the owner and both sides of any handoff. Use 1–160 lines per range, one-based and inclusive. The helper adds the pinned excerpts. |
| `source` | Object with `kind`, `locator`, `date` (YYYY-MM-DD) and `mechanism` (what transfers or how to reproduce). Use `public` with a primary HTTPS link without a query, `private` with an approved alias or `local` with an invented fixture slug. |
| `problem`, `change` | Observed failure or cost, then the smallest fix |
| `tradeoff` | Benefit, cost, strongest objection and why a simpler option falls short |
| `check`, `rollback` | A test and its control, what must keep working, and how to undo |
| `new_evidence` | For repeats, explain what changed. The evidence date must exceed the prior source date, or the review date for a veto. |

For local fixtures include `trial`, except for an addition demonstrated by pinned lines in two projects. Simplifications, removals and replacements always need a trial or public or private retirement evidence. Use the same tasks, settings and checks, including failures. Give `metric` (tokens, model_calls, tool_calls, seconds, retries, manual_steps, prompt_bytes or file_reads) and `pairs` with unique `case`, nonnegative `before` and `after` costs and boolean `baseline_pass` and `candidate_pass`. Failed checks withhold the idea. Removal and simplification also need positive median savings. Alternatively, cite a retirement and give `retirement_proof` covering the old purpose, remaining guarantees and absence of consumers.

The helper checks structure, dates, lines and numbers. Claude and Codex judge truth, materiality, overlap and controls. Read `skipped` for withheld causes and `review` for the final vetoes.
