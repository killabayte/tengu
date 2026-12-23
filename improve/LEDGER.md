# Ledger

Append one entry per cycle. Keep the date, base, outcome, cause and idea IDs, prediction, evidence, calls and next field check. Include no-change, discarded and inconclusive cycles. Record a later merge in the next entry. Leave earlier entries intact.

## Cycle 0 · 2026-12-18 · Family alignment (candidate)

- Base `9b18387`. One implementation by Astra 6.3, two review rounds by Fable 5.2 (GO) and one more pass by Fable, zero private reviews read, zero paid calls in checks. T1 and T2 address omitted handoffs, repeated advice and weekly overhead.
- Prediction — keep both caller paths and the veto while reducing code. [Offline checks](research/cycle-0/README.md) passed, including the real sibling entry points with simulated clients. The four scripts shrank from 428 to 373 lines. Model quality and real savings remain unmeasured.
- After five reviews, count duplicate recommendations, missed handoffs, owner decisions and useful challenges on empty weeks. T3–T5 stay with sibling owners. T8 and T9 hold the watch items from pass 2.

## Kurama follow-up · 2026-12-18 (candidate)

T3–T5 on 22a5ae9. Kurama cac8011 now returns a native handoff. Retire the bridge, preserve the profile check and keep the Shinobi experiment here. Seven tests, the read trial, six pins and the native handoff passed. Move the Kurama branch pin after merge. No live calls.

## Release 1.0.0 · 2026-12-19 (merged)

Base `192b7bc`. Cycle 0 and the Kurama follow-up (T3–T5) merged. Later merges: the family sync, no caller check of Kurama's `optimize`, and Omokage as the seventh target (T10). Cause of this entry: the pre-release review of the family by Fable 5.2 and Astra 6.3, which found no defect in Tengu. Change: the skill no longer denies `Task`, an alias of `Agent`; T1–T5 carry their merged status. Zero private reviews read, zero paid calls. Evidence: `make test` and `make test-callers` with seven pins. Next check: as in cycle 0.

## Codex 0.178 follow-up · 2026-12-19 (candidate)

Base `e8b8dc2`, outside a cycle. Issue #6. Cause: from Codex 0.178.0-alpha.5 a call of a tool that has no item type of its own arrives as a `tool_call` item with the tool's name, and a new thread, which the reviewer's turn is, reports all of them. The turn must stay free of tools, so the item rightly stops the review. But the error named neither the item nor the tool, so the owner could not tell a command from a harmless note. Change: the error of `finish` names the item type and the tool (T11). No tool is allowed. T6, T8 and T9 carry the first data that issue #6 records from the two reviews of 2026-12-19. Zero private reviews read. Evidence: `test_independent_veto` fails on `e8b8dc2` and passes here; `make test` (7 tests) and `make test-callers` with seven pins. Live Codex turns on an invented fixture showed the items: `exec` around each command, `sleep`, `view_image` and `send_message_to_user_async`. Next check: after five reviews, count the reviews that stopped on a tool, by tool name.

## Account tools follow-up · 2026-12-19 (candidate)

Base `e57d984`, outside a cycle. Kagami issue #7, which names Tengu as the second skill with these flags. Cause: the reviewer's turn must stay free of tools, and it could call two groups that the flags did not remove. A live listing with Kagami's flags, which Tengu's reviewer shares apart from `--ephemeral` (Codex 0.178.0-alpha.5, `gpt-6.3-astra`), held the six `collaboration` tools and the tools of each app that the Codex account connects. By the Codex source at that tag, the model's own entry selects the agent tools unless `agents.enabled` is false, and an app tool that the app marks as read-only would run in `codex exec` with no approval. Tengu stops the review on the item, after the call. Change: the Codex call carries `--disable apps` and `-c agents.enabled=false` (T12). The README asks for Codex 0.145 or later, the first release tag with that key, and names the apps among the things that are disabled. Zero private reviews read. Evidence: `test_history` and `test_independent_veto`, whose stand-in for Codex now refuses a call without the two settings, fail on `e57d984` and pass here; `make test` (7 tests) and `make test-callers` with seven pins. With the two settings the same listing held five direct tools and 13 tools inside the `exec` cell, all Codex's own, and none from an app or for agents. No live Tengu review ran with the new flags: Kagami's live check with the same two settings gave PASS. No app tool was called and no old CLI was run, so both statements about them rest on the source. Next check: after each Codex upgrade, repeat the listing with the reviewer's flags.

## Trial fields follow-up · 2026-12-23 (candidate)

Base `34c261a`, outside a cycle. Issue #9 and T13, from the review of the seven projects on 2026-12-23. Cause: `audit` put the pairs of a trial into an idea as they came, after `compare` had read five fields of each. Found by reading the code, not in a run. Change: the idea holds the five documented fields of each pair and nothing else. Only an idea whose pairs all passed reaches that line, so both pass fields are `true` there, the costs are finite numbers that are not negative and the case is a text. `packet.md` says that only these five fields go on. Prediction: with two more fields in a pair, one a path and one an object, the preview, the reviewer's whole input and every saved file of the run hold neither. Evidence: `test_only_documented_trial_fields_go_on` checks exactly that with the simulated reviewer, which now saves what it was sent. It fails on `34c261a`, where the preview shows both fields, and passes here. `make test-family`: 8 tests and the seven pins with Shinobi's reads. Calls: none. Not checked: a live review. Next field check: none.
