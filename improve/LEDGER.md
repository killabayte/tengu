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
