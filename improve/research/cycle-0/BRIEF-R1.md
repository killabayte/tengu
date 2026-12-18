# Tengu: review, design and implement the family alignment (round 1, you are the implementer)

## Context

Tengu is the owner's open-source periodic reviewer of the Kusanagi DevOps skill family:
https://github.com/killabayte/tengu. Your clone `tengu/` is at `main` 9b18387 (8 commits), on a new
branch `docs/family-alignment`. Today Tengu works like this:

- `session.py` (38 lines) reads `frontier.json` (`{"claude": "claude-fable-5-2", "codex": "gpt-6.3-astra"}`),
  checks the Codex catalog (`codex debug models`), picks Codex effort `ultra` if listed, else `max`, and
  execs `claude --model ... --effort max --disallowedTools Agent,Task` with `TENGU_PAIR` in the
  environment. `--show` only prints the pair.
- `skills/tengu/SKILL.md` tells Claude to inventory the sibling clones (`tengu.py start PARENT [--feeds]`),
  read history, research public peers and authorized private sources, run "add" and "retire" passes
  per target, and submit a JSON packet (`skills/tengu/packet.md`) to `preview` and `finish`.
- `skills/tengu/scripts/`: `tengu.py` (110, CLI and state in `~/.local/state/tengu`), `collect.py`
  (89, pinned Git inventory, line excerpts, optional GitHub releases sampler), `audit.py` (168, packet
  checks, paired-trial comparison, history and repeat rules, Russian Markdown report), `panel.py`
  (61, a mandatory Codex veto per idea at the pinned effort). `targets.json` lists five targets with
  focus and peers. `examples/` holds a synthetic packet and `shinobi_reads.py`, a paired experiment
  that imports Shinobi's internals.
- `tests/test_tengu.py` (175 lines) and `tests/fake.py` run offline.

The family, each repository cloned next to `tengu/`:

| Repository | Commit | Role | How it touches Tengu |
| --- | --- | --- | --- |
| shogun | e6a372e | Plan: Opus writes, Codex Astra reviews | A Tengu target |
| niten | b346afa | Implement a reviewed plan, Astra reviews each stage | A Tengu target |
| shinobi | 355d937 | Research before planning (aligned with the family) | A Tengu target. Its CI checks out Tengu 9b18387 and runs `examples/shinobi_reads.py skills/shinobi/scripts`; its `Makefile` target `test-callers` runs it too. The example imports Shinobi's `report.check_local`, `sources.read`, `sources.selection` and `sources.repository` |
| kagami | a686267 | Independent acceptance check (aligned yesterday, the newest member layout) | A Tengu target; `docs/integration.md` says Tengu reviews it |
| kurama | 1b0da77 | The orchestrator, formerly Murakumo (engine package `musubi/`) | Not a Tengu target today. `musubi/cli.py` `optimize` runs `tengu/session.py --show`, requires `claude_effort == "max"` and `codex_effort` in max/ultra, reads `tengu/skills/tengu/SKILL.md`, replaces `${CLAUDE_SKILL_DIR}` and starts `claude` with `TENGU_PAIR` and `--disallowedTools Agent,Task`. `doctor` requires `tengu/frontier.json`. `tests/provider.py` checks `TENGU_PAIR` |

Shogun, Niten, Shinobi and Kagami went through this alignment. Each holds the result in `improve/`
(`README.md` = the improvement cycle, `IDEAS.md`, `LEDGER.md`, `research/cycle-0/`) plus a project skill
`.claude/skills/improve-<name>/SKILL.md`. Kagami is the newest and closest template. Read in `kagami/`:
`README.md`, `skills/kagami/SKILL.md`, `install.py`, `Makefile`, `.github/workflows/ci.yml`, `LICENSE`,
`docs/integration.md`, `site/` (index.html, style.css, guide.js), `improve/README.md`, `improve/IDEAS.md`,
`improve/LEDGER.md`, `improve/research/cycle-0/README.md` (read "Simplification after round 10": it is
the owner's rule for this work) and `.claude/skills/improve-kagami/SKILL.md`. In `shinobi/` read
`README.md`, `skills/shinobi/SKILL.md` (frontmatter: model, effort, denied tools; Shinobi removed its
own launcher and `models.json`), `improve/README.md`. In `kurama/` read `README.md`, `docs/design.md`
and the Tengu paths named above.

The family presentation: a README that opens with the cover art linked to the GitHub Pages guide,
then a link bar, a quick start, a short "how it works" section with a mermaid chart, tables for
settings and outcomes, safety notes, the family table, development notes and a license line; plain,
short English sentences. A static guide in `site/` (DM Sans and Instrument Serif fonts in
`site/assets/fonts`, an indigo and vermilion ukiyo-e illustration, an interactive walkthrough in plain
JavaScript). MIT `LICENSE` (copy Kagami's). CI in `.github/workflows/ci.yml` with pinned sibling
commits. A `Makefile` with `test` and family targets. Tengu has none of these.

## The owner's rules (binding)

- Simple but very effective. Kagami's helper grew from 190 to 818 lines and its tests from 154 to 850
  during ten review rounds; the owner called that unacceptable. Tengu has about 430 lines of helper
  code and 175 lines of tests. The result must not be larger without a real need, and smaller is
  better. Prefer removing or simplifying a part over adding a guard.
- Threat model: an honest but fallible user and honest but fallible models. Do not guard against
  contrived adversarial inputs (planted links, shell tricks, hostile Git objects). Record such ideas
  in `improve/IDEAS.md` instead of building them.
- Tests: keep only the important behaviors. Stay at or below today's 175 lines of tests unless a
  removed part frees room. No test for every guard.
- Tengu only proposes. It never edits, commits or opens issues in a target.
- Do not change Kurama. Record any change Kurama needs as an item in Tengu's `improve/IDEAS.md`
  (owner "Kurama", open). Keep Kurama's current calls working when that is cheap; if a design
  change breaks one, say so plainly in the item.
- A change that breaks a sibling contract (for example Shinobi's CI running `examples/shinobi_reads.py`)
  needs an `IDEAS.md` item for that sibling; the sibling follows in its own pull request.

## Your task

Work alone and make no paid model call. Use disposable fixtures and the simulated clients for checks.
You may use the web and documentation for current facts (Claude Code skills and frontmatter, Codex
CLI `exec` options and `debug models`, GitHub Pages). Do not change any repository except `tengu/`.

1. Review Tengu. Decide at least these questions, each with a reason:
   - What Tengu is for now that every member has its own `improve/` cycle. What does a cross-family
     reviewer add, what overlaps, and what should Tengu read from each member (`improve/IDEAS.md`,
     `improve/LEDGER.md`, cycle research)? Who acts on Tengu's proposals?
   - Launch and models: `session.py` plus `TENGU_PAIR` versus the family pattern (skill frontmatter,
     `install.py` that only links, environment variables). `frontier.json` and the `ultra`-if-listed
     rule versus the family's efforts (Shogun and Niten reviewers `xhigh`, Kagami `max`). What must
     stay for Kurama's `optimize` and `doctor`?
   - Targets: Kurama is missing; the peers in `targets.json`; the GitHub releases sampler versus the
     web search Claude already has.
   - The packet and `audit.py`: which fields and rules earn their keep, which are ceremony. The
     paired-trial machinery and `examples/shinobi_reads.py`.
   - The Codex veto in `panel.py`: keep, simplify or change; how it calls Codex (compare with
     `kagami/skills/kagami/scripts/kagami.py`, which the family reviewed hard); a `TENGU_CODEX`
     override like `KAGAMI_CODEX`, `NITEN_CODEX`.
   - State, history and repeats in `~/.local/state/tengu`. The report language (today hard-coded
     Russian headings; the family is English and speaks the user's language at run time).
   - Anything dead, legacy or wrong in the docs.
2. Implement your decisions in `tengu/` on branch `docs/family-alignment`:
   - the code and skill changes, with the minimal tests;
   - the family presentation: `README.md`, `site/` (copy Kagami's structure and fonts, write Tengu's
     own text and walkthrough of one weekly review; reference the art as `site/assets/tengu.webp`
     and the README cover as `media/tengu-cover.webp`; the art is made separately, so leave those two
     files absent), `LICENSE`, `.github/workflows/ci.yml` with pinned sibling commits, `Makefile`,
     `install.py` that only links (if Tengu stays a skill), `docs/integration.md` if a sibling relies
     on Tengu;
   - `improve/README.md` (Tengu's own cycle, short; adapt Kagami's), `improve/IDEAS.md` (T1, T2, ...,
     including every sibling item: Kurama, Shinobi and others), `improve/LEDGER.md`,
     `improve/research/cycle-0/README.md` (what you found and decided, with sizes before and after),
     `.claude/skills/improve-tengu/SKILL.md`.
   Run `python3 -m unittest discover -s tests` and, if you add family targets, run them against the
   clones next to you. Commit on the branch with plain commit messages (several commits are fine).
   Do not push and do not add a remote. If the sandbox refuses Git writes, leave the changes uncommitted and say so in REVIEW.md.
3. Write `REVIEW.md` in your working folder (not in the repository): a one-paragraph summary, your
   decisions with reasons and evidence (`file:line`), what you removed, the line counts of code and
   tests before and after, the sibling contracts you changed and the `IDEAS.md` items for them, and
   what you did not do and why.

Keep everything as short as the content allows.
