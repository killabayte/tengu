# Tengu family alignment · Round 1 · Fable

## Verdict: GO

No blocking findings. I reviewed `git diff 9b18387 1a1704c` and the resulting tree, and walked one weekly review (`start`, `history`, `show`, `preview`, `finish`) against copies of the six clones with a simulated Codex. The helper, the packet format and the veto work together. A packet written from `packet.md` alone passed `preview` on the first try, and the usual mistakes return a message that names the fix. Kurama's real `doctor` and `optimize`, Kurama's own `test_optimize` and Shinobi's CI step all pass against the new tree. The Codex call uses only flags that `codex exec --help` (codex-cli 0.178.0-alpha.5) accepts and matches Kagami's live-tested call, plus `--ephemeral`. The line counts in `ASTRA-REVIEW.md` are exact. The notes below are small. Notes 4 to 10 are worth one fix-up commit, which can be the art commit. None needs another review round.

Paths are relative to `tengu/` unless a sibling name comes first. `audit.py`, `panel.py` and `tengu.py` are in `skills/tengu/scripts/`, and `SKILL.md` and `packet.md` in `skills/tengu/`. `scratch/` is the reviewer's own scratch folder.

## Blocking findings

None.

## Non-blocking notes (cuts first)

1. **Drop a sibling contract (T5).** Tengu's own `make test-callers` already runs `examples/shinobi_reads.py` against the Shinobi pin (`tests/family.py:30-31`). Change T5 from "move the pin" to "Shinobi drops its CI step and Makefile line" (`improve/IDEAS.md:21-23`, `docs/integration.md:17`). A Shinobi refactor then breaks only Tengu's next pin move, and the rule "coordinate the four imported functions with Tengu first" goes away.
2. **`METRICS` whitelist** (`audit.py:11,24-25`, `packet.md:18`). An honest trial measured in lines or bytes fails with "Unsupported cost metric". Codex judges the metric anyway. Accept any non-empty name: 3 lines less.
3. **Leftovers.** `.gitignore:5-6` (`.tengu/`, `*.local.json`) match nothing the helper writes. When the art lands, remove the missing-art fallback (`site/index.html:32` span, `site/guide.js:3-5`, `site/style.css:46-48`). Kagami has none.
4. **Codex's failure reason is lost.** `panel.py:52-53` uses `check=True`. A failed turn prints only the argument list and "returned non-zero exit status 1" (reproduced with `SIM_MODE=fail` and `scratch/bin/codex`). A usage limit, an expired login and a bad flag look the same. Replace `check=True` with `if run.returncode: raise ValueError("Codex failed: " + (run.stdout.strip() or run.stderr.strip())[-500:])`. That is 2 lines more; tried in `scratch/fix`, the 7 tests still pass and the message shows Codex's `turn.failed` text.
5. **The prompt asks for more than the input holds.** `panel.py:34-37` says "Decide once per key", "Drop duplicates" and "the owner's backlog". The JSON also carries `skipped` rows with keys (reproduced: 0 ideas and 2 skipped keys sent) and holds no history or backlog. A decision for a skipped key fails the paid turn at `panel.py:66-68`. Say "one decision for each entry in `ideas`" and name only what Codex can see. No new lines.
6. **`README.md:53` "For corrections, start a new review" does not work.** The new review skips every finished cause as `repeat` and reports "No changes recommended" (reproduced: second run in `scratch/state`, also `tests/test_tengu.py:98-99`). Say that a finished review is final and that a redo needs the run folder deleted or another `TENGU_HOME`.
7. **`finish` takes minutes, and the profile lasts one turn.** `SKILL.md:34` does not say that one Astra turn at `max` is slow. Claude Code moves a foreground call to the background after its 2-minute default, so the call survives, but Kagami says it outright (`kagami/skills/kagami/SKILL.md:21`). Add that sentence. The frontmatter model, effort and denied tools apply to the `/tengu` turn only (Claude Code skills reference). `README.md:59` is accurate; a hint like Shinobi's (`claude --model claude-fable-5-2 --effort max` for a whole session) would help.
8. **`packet.md`.** A handoff fix has no natural action. `replace` with a local source and two cited projects fails with "Supply paired trials or cite retirement outside the fixture" (`audit.py:104-105`); say in `packet.md:18` that a mismatch fix is an `add`. The example link (`packet.md:3`) points outside the installed skill: through the link, `../../examples/packet.json` resolves lexically to `~/.claude/examples/` (checked in `scratch/cc`). Drop the link or name the clone.
9. **The guide has no publish path.** `Makefile:3` has no `publish-site`; Shogun, Shinobi and Kagami have it. `README.md:1,7` link to the Pages site, "Offline guide" (`README.md:7`) opens HTML source on GitHub, and Development has no preview and publish line. Copy `kagami/Makefile:32-43`, Kagami's gh-pages zip link and `kagami/README.md:123` in the art commit. The README links stay dead until then.
10. **Before push.** Commit 1a1704c is authored by `Codex <codex@localhost>`; re-author it. I made no request to GitHub, so one thing is unverified: the hosted `family` job needs `killabayte/kurama` to serve 1b0da77 (`.github/workflows/ci.yml:54-59`). The five pins equal the local clones and `docs/integration.md:46-48`.

## Design

I agree with all six decisions. Tengu checks handoffs, shared cost and outside evidence, reads each member's `IDEAS.md` and `LEDGER.md` first, and leaves the routing to the user. Frontmatter replaces the launcher, and a 12-line bridge keeps Kurama working. `max` without a catalog probe matches Kagami and removes a dependency; `ultra` stays an explicit choice. Kurama belongs in the targets because every handoff runs through it. The release sampler duplicated web search. The slimmer packet keeps what a reviewer can check. My only reservations are notes 1, 5 and 7.

## What I checked

- **Sizes.** Helpers 428 to 375, `session.py` 38 to 12, installer and example 90 to 90, non-test Python 556 to 477, `test_tengu.py` 175 to 120, all tests 190 to 175, skill and packet 1,330 to 1,011 words. All confirmed with `wc`.
- **Tests.** 7 pass on Python 3.9.6 and 3.14.4. `make test-callers` passes. The baseline suite at 9b18387 passes its 16 tests.
- **Siblings.** Kurama `doctor` returns `ready: true` and `optimize` ends cleanly with its provider doubles. Kurama's `tests.test_pipeline -k optimize` passes with `TEST_FAMILY` set to the new tree. `examples/shinobi_reads.py` is unchanged and its output passes `compare`. T3, T4 and T5 describe the sibling code correctly (`kurama/musubi/clients.py:17`, `kurama/musubi/cli.py:61,88-99`, `kurama/tests/provider.py:17-19`, `shinobi/.github/workflows/ci.yml:47-53,64`).
- **History.** A result written by the 9b18387 helper still suppresses the same cause in the new `preview`.
- **Docs.** README, `docs/integration.md`, `improve/` and the guide match the code except notes 6 and 9. No stale launcher, feed, `ultra` or Russian claims remain. Fonts and license are byte-identical to Kagami's. The guide is balanced HTML, `node --check` passes, and it renders correctly in headless Chrome at 1280 px and 500 px.
- **Limits.** No paid model call, no push, no remote. The six clones are unchanged. Model quality and the real Codex turn remain untested, as Astra says.

## Good, must stay

- The helper adds the pinned excerpts, and one idea can cite both sides of a handoff (`audit.py:63-69`, `94-97`).
- History holds keeps and vetoes; reopening needs newer evidence and a reason (`tengu.py:33-42`, `audit.py:88-91`).
- One Codex turn with Kagami's flags and event rule. A failed, incomplete or tool-using turn writes no result.
- `TENGU_PAIR` precedence for Kurama, and the one-line drift test for the Claude ID (`tests/test_tengu.py:109-112`).
- `tests/family.py`: 35 lines that run the real Kurama entry points and the Shinobi example.
- The guide's story of a quiet week, where a real saving earns no proposal because S16 already holds it.

## Round 2 · commit 967e758

**Verdict: GO.** No blocking findings. I reviewed `git diff 1a1704c 967e758` and ran everything on a copy in `scratch/r2`.

- **Notes 1 to 9 are handled correctly.** T5 now asks Shinobi to drop its step, and `docs/integration.md` agrees. The `METRICS` list is gone and a trial with metric `lines` passes `preview`. The `.gitignore` leftovers and the art fallback are gone. A failed Codex turn now prints Codex's own `turn.failed` text. The prompt asks for one decision per entry in `ideas` and none for `skipped`. The README says a finished review is final and how to redo one; a fresh `TENGU_HOME` accepts the same packet again. `SKILL.md` runs `finish` in the background. `packet.md` names `add` for a handoff fix and no longer links outside the skill. `publish-site` and the `.print` CSS are byte-identical to Kagami's, and the README has the gh-pages zip link and the preview and publish line.
- **Nothing regressed.** `make test` passes 7 tests on Python 3.9.6 and 3.14.4. `make test-callers FAMILY=..` prints "Six pins, Shinobi reads and Kurama doctor/optimize OK". `node --check site/guide.js` and `git diff --check` are clean. The walkthrough (`start`, `history`, `preview`, `finish`) still works with the simulated Codex.
- **Art.** `site/assets/tengu.webp` is 1536x1024 and `media/tengu-cover.webp` is 1280x370, the same sizes as Kagami's. The alt text matches the picture. The guide renders correctly in headless Chrome at 1280 px and 500 px.
- **Size.** Helpers 374 lines (was 375), tests 175 (unchanged), skill and packet 1,013 words (was 1,011).

Notes, none blocking:

1. `improve/research/cycle-0/README.md:20,25` and `improve/LEDGER.md:8` still say 375 lines and 1,011 words; the tree now has 374 and 1,013.
2. 967e758 is also authored by `Codex <codex@localhost>`; re-author both commits before push.
3. Still unverified, because I made no request to GitHub and the clone has no remote: the hosted `family` job's checkout of `killabayte/kurama` at 1b0da77, and a real `make publish-site`.
