# Review packet

Send one English JSON object on stdin to `preview RUN`, then to `finish RUN`. The Tengu clone’s `examples/packet.json` is synthetic. Shinobi already tracks that idea as S16.

- `coverage` maps each of `shinobi`, `shogun`, `niten`, `kagami`, `kurama`, `omokage`, `tengu` to one short note. Name the capability and cost checked, the relevant backlog or peer, and any limits. For a missing clone give the reason.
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

Use `add` for a handoff mismatch fix. Local evidence needs a `trial` unless pinned lines in two projects demonstrate the addition. For a simplification, removal or replacement, supply a trial or cite public or private retirement evidence with `retirement_proof` covering the old purpose, remaining guarantees and absence of consumers.

A `trial` is an object with a `metric` name and `pairs`. Each pair has a unique `case`, nonnegative `before` and `after` costs and boolean `baseline_pass` and `candidate_pass`. Only these five fields go on. Use the same tasks, settings and checks on both sides. Report failed checks too. They withhold the idea. Removal and simplification also need positive median savings.

The helper checks structure, dates, lines and numbers. You and Codex judge the rest. The preview lists withheld causes in `skipped`.
