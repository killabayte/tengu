# Tengu · Round 1

I committed `1a1704c` on `docs/family-alignment` from `9b18387`. Tengu now checks the handoffs among six projects, including Kurama, and sends the user only proposals that survive an independent veto. Each member still owns its improvements. Both existing sibling callers passed offline. The four scripts shrank by 53 lines, and the complete test tree fits in 175 lines.

## Decisions and evidence

Paths below are relative to `tengu/` unless prefixed with a sibling name. Script names refer to `skills/tengu/scripts/`.

- **Purpose.** Check both sides of a contract, shared overhead and outside evidence. Read each backlog and latest ledger first. Consult cycle research only to resolve a decision. Kurama has design notes and tests instead. The user can take a proposal to one owner. Tengu never opens work there. Its own cycle is separate (`skills/tengu/SKILL.md:11-36`, `improve/README.md:3-9`).
- **Launch.** Use native frontmatter and keep the existing link-only installer (`skills/tengu/SKILL.md:1-7`, `install.py:12-27`). Retain the requested IDs. Shogun and Niten use xhigh for repeated reviews. For one weekly veto use Kagami's max default, with explicit effort, model and executable overrides. Catalog support alone cannot justify ultra (`shogun/README.md:53`, `niten/README.md:71`, `kagami/README.md:91`, `panel.py:11-24`).
- **Research.** Add Kurama for approval and recovery. Keep peers as leads. Remove the single-page release sampler because Claude already checks primary sources, including unreleased changes. Pin Git lines on both sides, including JSON configuration and Makefiles (`skills/tengu/targets.json:40-46`, `skills/tengu/SKILL.md:23-28`, `collect.py:7-9,20-51`).
- **Evidence.** Replace four coverage fields per member, self-awarded verdicts and overlapping prose with a coverage note and a short case. Keep dates, private aliases, stable causes, pinned excerpts, trade-offs, checks and rollback. Preserve paired costs and failed controls. Retirement needs proof. A mismatch visible in two repositories can justify an addition without a made-up benchmark (`skills/tengu/packet.md:5-20`, `audit.py:21-59,72-109`).
- **Challenge.** One read-only ephemeral Codex turn can veto each idea and flag gaps on an empty week. Borrow Kagami's configuration and event checks without its second turn, resume logic or inspection commands. Tools, reported reroutes and incomplete verdicts block completion (`kagami/skills/kagami/scripts/kagami.py:139-185,196-205`, `panel.py:41-75`).
- **History.** Keep private state in `~/.local/state/tengu` or `TENGU_HOME`, one final result per run. Remember vetoes too. Reopening takes newer evidence and a reason. English files replace Russian headings. Chat follows the user (`tengu.py:33-41,48-86`, `audit.py:88-93,112-135`).

## Compatibility

- **Kurama** still gets `frontier.json`, `session.py --show`, skill path substitution and precedence for `TENGU_PAIR`. The bridge now prints max/max without probing the catalog. Kurama passes the skill as text and denies only Agent and Task. T3 and T4 track retiring the bridge and matching the tool restrictions (`kurama/musubi/cli.py:52-63,88-100`, `session.py:7-12`, `improve/IDEAS.md:13-19`).
- **Shinobi** keeps the unchanged example and its imports. T5 tracks pin and naming updates. The trial at `355d937` confirmed 1, 4 and 12 reads fell to 1 each, and both variants detected a later edit. S16 already records this, so the guide withholds it. No latency or frequency claim (`shinobi/.github/workflows/ci.yml:47-52,64`, `shinobi/improve/IDEAS.md:104-106`, `improve/IDEAS.md:21-23`, `site/index.html:51-80`).
- **Kagami** still finds `targets.json` (`kagami/docs/integration.md:57`). No Shogun or Niten caller change. No sibling contract broke.
- **Direct users** switch from the launcher to `/tengu`. Removed `--config`, `--feeds`, the five-target packet and the mandatory weekly frontier check. Start a fresh run. The compact history still reads completed results (`docs/integration.md:25-40`).

## Size and checks

| Lines from wc -l | Before | After |
| --- | ---: | ---: |
| Four helper scripts | 428 | 375 |
| Session | 38 | 12 |
| Installer and example | 90 | 90 |
| All non-test Python | 556 | 477 |
| Main test file | 175 | 120 |
| All tests including doubles and family checks | 190 | 175 |

- Baseline 16 tests passed. Candidate `python3 -m unittest discover -s tests`, `make test-family` and `make test-callers` passed. Seven focused tests plus six real pins, the Shinobi example and Kurama doctor/optimize with simulated clients (`tests/family.py:13-35`). A synthetic result produced by the old helper suppressed a repeat in the new preview.
- Passed JavaScript syntax, simulated walkthrough navigation and counts, CI pin comparison, local links, license and font comparisons and Git whitespace checks. No browser rendering or hosted CI run. The two requested WebP paths remain empty for the artist.
- Worked alone. No paid calls, private reviews, sibling edits, remote, push or publication. Client access, model quality and production savings remain untested. No full delivery pipeline was needed for Tengu's caller paths. Adversarial fixtures stay deferred in T7 (`kagami/improve/research/cycle-0/README.md:129-136`). Used the local commit identity `Codex <codex@localhost>` to keep the configured work email out of this open-source change.

## Round 2

Commit `967e758` applies Fable’s nine notes and includes both WebP files. Tengu accepts any non-empty metric, shows Codex failure messages and asks for decisions only on submitted ideas. Updated the packet, background review and redo instructions. Removed stale ignores and the art fallback. Added Kagami’s guide publishing target. T5 now asks Shinobi to drop its duplicate example checks in a separate change. Tengu keeps the check.

The four scripts went from 375 to 374 lines and all non-test Python from 477 to 476. Tests stayed at 175 lines, including 120 in the main suite. All seven tests, `make test-callers`, JavaScript syntax and focused simulated failure checks passed. No sibling changes, paid calls, push or publication.
