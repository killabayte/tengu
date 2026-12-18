# Cycle 0 · Family alignment

Astra 6.3 (`xhigh`) reviewed Tengu `9b18387` against the [five pinned siblings](../../../docs/integration.md) and implemented the result. Fable 5.2 (`xhigh`) reviewed it in two rounds and gave GO with no blocking finding; round 2 applied its ten notes. Fable then made one more pass as an implementer. No private runs and no live model calls.

| Record | Content |
| --- | --- |
| [BRIEF-R1.md](BRIEF-R1.md), [r1-astra.md](r1-astra.md) | The implementer's brief and account, with round 2 at the end |
| [r1-fable.md](r1-fable.md) | Fable's review of round 1 and its check of round 2 |
| [BRIEF-R2.md](BRIEF-R2.md) | The round-2 brief: Fable's notes to apply |
| [p2-fable.md](p2-fable.md) | Pass 2: Fable's account as the implementer |
| [BRIEF-P2.md](BRIEF-P2.md), [p2-astra.md](p2-astra.md) | Pass 2: Astra's review brief and verdict |

## What changed and why

- **Scope.** Member cycles already choose and test local improvements. Tengu checks handoffs, shared costs and outside evidence. Read each backlog and latest ledger, then the research behind a disputed decision. Kurama has no cycle yet. Inspect its design and callers. The user routes a surviving proposal to one owner.
- **Launch.** Use [Claude skill settings](https://code.claude.com/docs/en/skills) as Shinobi does. Keep the two existing model IDs. Shogun and Niten use `xhigh` for repeated reviews. Use Kagami's `max` default for one weekly challenge. A catalog entry alone cannot justify paying for `ultra`. Keep it explicit. Kurama still needs the profile bridge (T3, T4).
- **Research.** Add Kurama to the inventory. Keep peers as leads. Claude already opens primary sources, including changes with no release. Delete the one-page GitHub sampler and the requirement to prove a model is the newest each week.
- **Proof.** One coverage note per target replaces four boxes. Drop self-awarded verdicts and combine cost, benefit and objection. Cite both caller and callee from Git. Keep a trial for cost, or proof of retirement for obsolete work. A cross-project addition can show a mismatch directly without inventing a cost metric.
- **Veto.** Keep one [Codex exec](https://developers.openai.com/codex/noninteractive/) turn even with no proposals. Like Kagami, inspect JSON events. One supplied packet needs neither repository tools nor thread resumption. Reject tools, reported reroutes and missing decisions. Keep files in English and chat in the user's language.
- **History.** Preserve private state outside the clones and one final result per run. Group by project and cause. Require newer evidence and a reason after a keep or veto. Changing the wording of a mechanism proves nothing.

## Evidence

`make test-family` passed seven focused tests plus the six-pin check, Kurama's doctor and optimize with simulated clients, and Shinobi's real example. A completed synthetic review made with `9b18387` still suppressed the same cause. Shinobi `355d937` read a file 1, 4 and 12 times against one read per case in the prototype. Both detected a later edit. Its S16 already records the finding. Frequency and time saved are unknown.

| Measure | Before | Candidate |
| --- | ---: | ---: |
| Four helper scripts, lines | 428 | 373 |
| `session.py`, lines | 38 | 12 |
| Installer and Shinobi example, lines | 90 | 90 |
| Main test file, lines | 175 | 120 |
| All tests including doubles and family check, lines | 190 | 175 |
| Skill and packet, words | 1,330 | 1,013 |

Count with `wc -l skills/tengu/scripts/*.py *.py examples/*.py tests/*.py` and `wc -w skills/tengu/*.md`. Follow Kagami's simplification after round 10. Fix plausible mistakes and leave contrived cases in T7.

## Pass 2 (Fable)

Fable 5.2 walked one review from `start` to `finish` against the six clones with the simulated Codex, then changed what the walk and the open reservations showed. No paid calls and no sibling changes.

- **Profile.** The skill's model applies only to a turn that the user starts with `/tengu`, and plan mode or auto mode can keep the session's model ([skills reference](https://code.claude.com/docs/en/skills)). The summary after the background veto can be a new turn. The quick start now opens Claude Code with the profile, and the skill reports another model in any turn (T8).
- **Veto prompt.** Codex now learns what the packet is, that only the excerpts are pinned, when to drop an idea and that `coverage` holds the gaps. No live turn has tested the wording.
- **Report.** Two proposals ran together without a blank line, and the source, trade-off, check and rollback lines had no labels. Each heading now carries the cause key that `history` and the veto use. Claude reads `report.md` only. `result.json` repeats the excerpts from the preview.
- **Cuts.** The 2 MB limit refused an honest citation of a large tracked file and guarded only a contrived one (T7). The `.tengu` path pattern matched nothing. `packet.md` no longer repeats the skill's sending and privacy rules.
- **Messages.** A packet without a required key now gets `Missing key 'local'`, where it got `'local'`. An idea with local evidence and no trial gets a message that also fits an `add`.
- **Left alone.** The trial and history rules, `--since` (T9), the `compare` command and the Shinobi example (T5), the profile check at finish and the Kurama bridge (T3).

The four scripts went from 374 to 373 lines. Tests stayed at 175 lines and the skill and packet at 1,013 words. `make test` and `make test-callers` passed.

Astra 6.3 (`xhigh`) reviewed pass 2 and gave GO with no blocking finding. Its three wording notes are applied: the Kurama section of `docs/integration.md` no longer repeats the model IDs, the README says "model" for what the skill sets per turn, and a missing key is reported as `Missing key`.
