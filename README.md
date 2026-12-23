[![Tengu weekly review guide](media/tengu-cover.webp)](https://killabayte.github.io/tengu/)

# Tengu

Tengu reviews the seven DevOps skills of the family together. Claude looks for gaps between projects and work they could stop doing. Codex can veto each proposal. You decide what to take to the maintainers. Tengu never changes a project.

[Interactive guide](https://killabayte.github.io/tengu/#walkthrough) · [Offline guide](https://github.com/killabayte/tengu/archive/refs/heads/gh-pages.zip) · [Quick start](#quick-start) · [Settings](#settings) · [Integration](docs/integration.md)

## Quick start

Use macOS or Linux, Git, Python 3.9 or later and signed-in Claude Code and Codex clients, with Codex 0.145 or later. From the folder containing your trusted family clones, run

```sh
git clone https://github.com/killabayte/tengu.git
python3 tengu/install.py
```

The installer links `skills/tengu` under `~/.claude/skills` or `$CLAUDE_CONFIG_DIR/skills`. Keep the clone in place. To unlink it, run `python3 tengu/install.py --uninstall`.

Open Claude Code in that folder with the review profile, then start the review with `/tengu`. That is the only way in: Claude does not start a review on its own from a request in plain words.

```sh
claude --model claude-fable-5-2 --effort max
```

> /tengu Review this week’s handoffs. Check repeated work first. Use the local clones and public sources only.

The skill also requests this model, but only for a turn that starts with `/tengu`. In plan mode or auto mode the session can keep its own model. Claude tells you when it runs on another model.

You can limit research to local files. Both hosted models still take part. Each review uses one Codex turn, even on a quiet week. Nothing runs on a schedule.

## How it works

```mermaid
flowchart TD
    A["Pin the seven local commits"] --> B["Read history and member decisions"]
    B --> C["Trace handoffs and check peers"]
    C --> D["Preview evidence and trials"]
    D --> E{"Independent Codex review"}
    E -->|Complete| F["Local report with zero or more proposals"]
    E -->|Unavailable| G["Incomplete"]
    F --> H["You choose what to take to each owner"]
```

1. **Find the gap.** Claude checks both ends of a handoff, compares public alternatives and asks what could be added or retired. It checks each project's backlog and previous decisions first.
2. **Test the case.** Tengu reads the cited lines at the pinned commits. A removal needs paired checks or evidence that the old step has retired and has no consumers.
3. **Challenge it.** Codex sees the proposed changes, excerpts, trials and coverage. It can drop an idea or point out missing evidence. It cannot add work.

For example, the [Shinobi trial](examples/shinobi_reads.py) cuts twelve reads of one file to one. [Shinobi S16](https://github.com/killabayte/shinobi/blob/355d937a861812be1c30e3a17297c9030658be3e/improve/IDEAS.md#s16-read-each-file-once-per-validation-watch) already records that result. The open question is how often it matters. Repeating the trial alone earns no new proposal.

## Outcomes

| Result | What you get |
| --- | --- |
| Proposals | An owner, evidence, cost, check and rollback for each change. The owner can consider it in a separate improvement cycle. |
| No change | A short report explaining coverage and gaps. Missing clones get no proposals. |
| Incomplete | A failed check or missing reviewer. No final result. |

Each review has a private folder with `run.json`. A successful finish adds `report.md` and `result.json`. The report is in English. Claude summarizes it in your language. A finished review is final. To redo it without suppressing repeated ideas, use a fresh `TENGU_HOME` or remove the original run folder before starting again.

## Settings

| Setting | Default | How to change it |
| --- | --- | --- |
| Claude | `claude-fable-5-2` at `max` | The start line above. The [skill](skills/tengu/SKILL.md) requests it for one `/tengu` turn. |
| Codex | `gpt-6.3-astra` at `max` | `TENGU_MODEL`, `TENGU_EFFORT` (`high`, `xhigh`, `max`, `ultra`) |
| Codex client | `codex` on PATH | `TENGU_CODEX` with an absolute executable path |
| Records | `~/.local/state/tengu` | `TENGU_HOME` outside the clones |
| Window | Last seven calendar days | Ask for a start date |

Check access before a review. The records show requested settings only.

## Data and safety

- Use trusted clones without credentials. Tengu reads committed files, flags tracked edits and reports gaps. It never fetches, edits a target, commits or opens an issue. The skill still needs shell access.
- Public searches use public terms. Private evidence needs explicit scope and a neutral alias. Approve only material both providers may receive. Aliases do no redaction. Keep separate state folders for different audiences.
- Runs hold plain text, including cited excerpts. Keep them private. Codex runs from a temporary folder with a read-only sandbox, and with web search, delegation and the apps of your Codex account disabled. Review the [limits](docs/integration.md) before sharing evidence.

## The family

| Project | Role |
| --- | --- |
| [Shinobi](https://github.com/killabayte/shinobi) | Research and evidence |
| [Shogun](https://github.com/killabayte/shogun) | Plan: Opus writes, Codex Astra reviews |
| [Niten](https://github.com/killabayte/niten) | Implement: Opus builds each stage, Astra reviews it |
| [Kagami](https://github.com/killabayte/kagami) | Independent acceptance of the finished change |
| [Kurama](https://github.com/killabayte/kurama) | Runs the whole chain, with your approval of the plan |
| [Omokage](https://github.com/killabayte/omokage) | Reviewed project memory with limited context per skill |
| **Tengu** | Periodic review of all of the above |

## Development

- `make test` runs offline. `make test-family` also runs `make test-callers` against six trusted sibling clones next to this checkout. Set `FAMILY=/path` to point elsewhere. All model clients are simulated.
- Read the [packet](skills/tengu/packet.md) and [helper](skills/tengu/scripts/tengu.py).
- To improve Tengu itself, run `/improve-tengu` in this checkout. Follow [the cycle](improve/README.md).
- To preview the guide, run `python3 -m http.server 8000 --directory site` and open `http://localhost:8000/`. To publish the committed guide, run `make publish-site`. This updates `gh-pages`.

[MIT license](LICENSE) · Font licenses for [DM Sans](site/assets/fonts/dm-sans-LICENSE.txt) and [Instrument Serif](site/assets/fonts/instrument-serif-LICENSE.txt)
