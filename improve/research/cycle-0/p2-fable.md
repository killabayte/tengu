# Tengu · Pass 2 · Fable

## Summary

I walked one weekly review end to end (`start`, `history`, `show`, `preview`, `finish`, a veto, a second review and a quiet week) against the six clones with the simulated Codex, as a Claude that knows only `SKILL.md` and `packet.md`. The helper works and the flow holds. I made a small pass: three commits on `docs/family-alignment`, on top of `470dc5f`. The largest finding is outside the helper. Claude Code applies the skill's model less often than the documents said, so the quick start now opens the session with the profile. The Codex prompt and the report got clearer, one guard went, and two messages name the fix. Helper code went from 374 to 373 lines. Tests and skill words did not grow. No paid model call, no push, no remote, no sibling change.

Paths are relative to `tengu/`. `scratch/` is next to `tengu/`. Run `sh scratch/repro/run.sh` from the working folder to repeat the before and after comparisons (`scratch/before` is `git archive 470dc5f`; the last output is `scratch/repro/diff.txt`). `scratch/final` holds the last full walk.

| Commit | Content |
| --- | --- |
| `362614d` | Sharpen the veto prompt and the report, and drop the file size guard |
| `876fa16` | Open the session with the review profile and read only the report |
| `083abd6` | Record pass 2 of cycle 0 |

## Changes

1. **The review profile (reservation: frontmatter lasts one turn).** The [skills reference](https://code.claude.com/docs/en/skills) says the skill's `model` applies to "the turn when you run this skill with `/name`", that "when Claude runs the skill, the session keeps its model", and that "the same can happen in plan mode, in auto mode, or under model restrictions". `effort` and `disallowed-tools` last "for the rest of that turn". The glossary says a turn ends when Claude finishes responding, so the summary after the background `finish` can be a new turn. Auto mode is the starting mode of current interactive sessions. The old text made the start line optional and told Claude to flag a different "model or effort", but Claude cannot see its effort.
   - `README.md:20-28` opens Claude Code with `claude --model claude-fable-5-2 --effort max` and says when the skill's own request applies. `README.md:65` matches.
   - `skills/tengu/SKILL.md:17`: Claude says so in any turn that runs on another model than `pair.claude`, and names the start line.
   - `docs/integration.md:13` lists the three places that hold the Claude ID. `improve/IDEAS.md:33` (T8) keeps the watch item.
2. **The Codex prompt (reservation).** `skills/tengu/scripts/panel.py:34-39`. The old prompt called the input "this Kusanagi packet", did not say which part the helper verified, and said "flag gaps" without naming the `coverage` field of the reply. The new prompt says what the packet is, that only the excerpts are pinned from Git, when to drop an idea (weak evidence, controls or rollback, unsafe, or a smaller change would do) and that `coverage` holds the gaps. One line more. The simulated Codex still reads the packet from the last line. No live turn has tested the wording.
3. **The report.** `skills/tengu/scripts/audit.py:109-125`, reproduced in `scratch/repro/before/report-two-ideas.md` against `scratch/repro/after/report-two-ideas.md`.
   - Two proposals ran together: the second heading followed the first proposal's last bullet with no blank line.
   - The source, trial, trade-off, check and rollback lines had no labels. The reader had to know the packet order.
   - Headings were `## Kurama · add`. Two ideas for one project looked the same, and nothing linked a proposal to its line under "Independent review". Headings now carry the cause key that `history` and the veto use.
   - Same line count.
4. **Claude reads `report.md` only.** `skills/tengu/SKILL.md:36`. The old step read `report.md` and `result.json`. `result.json` repeats every excerpt Claude already checked in the preview. For two small ideas it is 5,869 bytes against 1,984 for the report (`scratch/repro/after/state/*/`). `skills/tengu/packet.md:22` follows.
5. **File size guard removed.** `skills/tengu/scripts/collect.py:44-46` (the size check stood between these lines). The 2 MB limit refused an honest citation of a large tracked file and protected only against a contrived one (`scratch/repro/before/large-file.txt`: "File too large"; after: the two lines). It also cost one Git call per excerpt. Two lines less. T7 records it. The `.tengu` alternative in `PRIVATE` matched nothing (`collect.py:9`), as the `.gitignore` leftovers in round 2.
6. **Two messages.** `skills/tengu/scripts/tengu.py:110`: a packet without a required key printed `tengu: 'local'`; it now prints `tengu: Missing field 'local'`. `skills/tengu/scripts/audit.py:102`: an idea with local evidence and no trial got "Supply paired trials or cite retirement outside the fixture", which does not fit an `add` (`scratch/repro/*/replace-local.txt`). It now says "Local evidence needs a trial, or lines from two projects for an add". `tests/test_tengu.py:76` follows. No new lines.
7. **`packet.md`.** Line 20 says that a `trial` is an object with `metric` and `pairs`; before, only the example file showed where the fields go. "Include failures" became "Report failed checks too". Line 3 no longer repeats the skill's privacy and preview rules. This paid for the longer profile sentence in the skill.
8. **Records.** `improve/research/cycle-0/README.md:35` has the "Pass 2 (Fable)" section and the 373 count. `improve/LEDGER.md` has the count and the pass. `improve/IDEAS.md`: T5 adds the follow-up decision, T7 the removed guard, T8 the profile, T9 the window.

## Left alone, and why

- **Trial and history rules, `audit.py` checks.** I tried 22 packets with one usual mistake each (`scratch/walk/mistakes.py`, output in `scratch/walk/mistakes.txt`). Each check rejects a plausible mistake with a usable message. None refused an honest packet except the size guard.
- **`--since`.** The helper stores the window and no code reads it. Removing it saves four lines but the skill then needs a sentence for the default, and `run.json` loses the reviewed window. A better change is to start from the last reviewed pins. That needs evidence from real reviews first: T9.
- **`compare` and `examples/shinobi_reads.py` (reservation T5).** The skill never calls `compare`; only `tests/family.py:31` and the docs do. The example must stay while Shinobi's CI and Makefile run it. `compare` is its only real consumer check, so both stay or go together. T5 now says Tengu decides after Shinobi drops its step.
- **`TENGU_PAIR`, `session.py`, `frontier.json`.** Kurama's `optimize` and `doctor` need them (T3). The profile check at finish costs two lines and a redo is cheap (`start` and the same packet).
- **The guide in `site/`.** Unchanged. The README carries the start line. A copy in the guide would add a fourth place for the Claude ID.
- **Sending the packet twice (`preview`, then `finish`).** A stored packet would save output tokens but adds state and code.
- **No Codex check at `start`.** A missing client fails only at `finish`, and `finish` can run again on the same RUN.

## Sizes

| Measure | Before (`470dc5f`) | After (`083abd6`) |
| --- | ---: | ---: |
| Helper scripts, `wc -l skills/tengu/scripts/*.py` | 374 | 373 |
| `session.py` | 12 | 12 |
| All tests, `wc -l tests/*.py` | 175 | 175 |
| Skill and packet, `wc -w skills/tengu/*.md` | 1,013 | 1,013 |

## Checks

- `python3 -m unittest discover -s tests`: 7 tests pass on Python 3.9.6 and 3.14.4.
- `make test-callers FAMILY=..`: "Six pins, Shinobi reads and Kurama doctor/optimize OK".
- Kurama's own `tests -k optimize` with `TEST_FAMILY=..` passes. Shinobi's CI step (`python ../tengu/examples/shinobi_reads.py skills/shinobi/scripts`) passes.
- Two concurrent `finish` calls on one run made one Codex call (`scratch/conc`).
- `codex exec --help` (codex-cli 0.178.0-alpha.5) and `claude --help` accept every flag the helper and the README use. Help only, no model call.
- The five sibling clones are unchanged (`git status --short --ignored` is empty in each). `git diff --check` is clean.
- Not tested: a real Codex turn with the new prompt, a real `/tengu` session, the hosted CI.
