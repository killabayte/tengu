Round 2. The reviewer, Fable 5.2 at xhigh, gave GO with no blocking findings. Its report is `r1-fable.md` in your working folder. Apply its non-blocking notes in `tengu/` on the same branch, under the same owner rules (no growth without need, minimal tests, Kurama unchanged):

1. Note 1: change T5 so that Shinobi drops its CI step and Makefile line for `examples/shinobi_reads.py`; Tengu's own `make test-callers` keeps running it. Update `docs/integration.md` to match. Do not change Shinobi.
2. Note 2: drop the `METRICS` whitelist; accept any non-empty metric name. Update `packet.md`.
3. Note 3: remove the `.gitignore` leftovers. The art is now in place, untracked: `site/assets/tengu.webp` (1536 x 1024) and `media/tengu-cover.webp` (the README banner, 1280 x 370). Commit both and remove the missing-art fallback from `site/index.html`, `site/guide.js` and `site/style.css`, as in Kagami.
4. Note 4: surface Codex's own failure message from `panel.py`, as the reviewer suggests.
5. Note 5: reword the Codex prompt so it asks for one decision for each entry in `ideas` and names only what Codex can see.
6. Note 6: fix the README line about corrections: a finished review is final; a redo needs the run folder removed or another `TENGU_HOME`.
7. Note 7: say in `SKILL.md` that `finish` takes minutes and runs in the background, as Kagami's skill does; add Shinobi's hint for a whole session with the pinned model and effort to the README if it fits in one line.
8. Note 8: in `packet.md`, say that a fix for a handoff mismatch is an `add`, and drop or fix the example link that breaks through the installed skill link.
9. Note 9: add `publish-site` to the `Makefile` (copy Kagami's), the gh-pages link that Kagami's README uses for the offline guide, and Kagami's preview and publish line in the README's development section. Do not run `publish-site`.

Keep the commit identity you used. Run the tests and `make test-callers` against the clones next to you. Commit, then append a short "Round 2" section to `REVIEW.md` with what changed and the new line counts of code and tests.
