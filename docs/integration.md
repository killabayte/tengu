# Integration

## Kurama

`doctor` needs `tengu/frontier.json` and `tengu/session.py`. For `optimize`, Kurama reads one JSON object from `python3 tengu/session.py --show`.

```json
{"claude":"claude-fable-5-2","codex":"gpt-6.3-astra","claude_effort":"max","codex_effort":"max"}
```

Kurama reads `skills/tengu/SKILL.md`, substitutes `${CLAUDE_SKILL_DIR}`, and launches Claude with this object in `TENGU_PAIR`. It allows public and local evidence only. Keep explicit instructions in the body. Kurama passes the file as text, so only its own CLI flags enforce tool restrictions. Its current flags deny Agent and Task.

Tengu accepts a supplied pair with Claude at `max` and Codex at `max` or `ultra`. Otherwise the skill requests the Claude profile and the helper uses the Codex default from `frontier.json` with optional environment overrides. Change the Claude ID in `frontier.json`, the skill and the README together. No catalog lookup or automatic promotion. The helper checks the profile again at finish.

## Shinobi and Kagami

Tengu's `make test-callers` runs the example against a trusted Shinobi checkout. Shinobi still runs it in CI and its Makefile pending [T5](../improve/IDEAS.md). The example imports `report.check_local`, `sources.repository`, `sources.selection` and `sources.read`. All experiment data lives in a temporary Git repository.

```sh
python3 -B examples/shinobi_reads.py ../shinobi/skills/shinobi/scripts
```

The output is a `file_reads` trial for `compare`. It tests fresh validation after an edit. It measures neither runtime nor frequency. When updating the Shinobi pin, adapt the example here if those imports change. Kagami refers to `skills/tengu/targets.json` for membership. Each key names the clone under PARENT. Peers are research leads.

## Local review

Run `python3 -B skills/tengu/scripts/tengu.py COMMAND` from this checkout. Success prints JSON. A rejected input or failed reviewer exits with 2.

| Command | Effect |
| --- | --- |
| `start PARENT [--since YYYY-MM-DD] [--private ALIAS ...]` | Save local HEADs, eligible paths, dates, aliases and requested models in RUN. Repeat the flag for each alias. |
| `show RUN TARGET PATH FIRST LAST` | Read a pinned text range. See [collect.py](../skills/tengu/scripts/collect.py) for the eligible paths. |
| `history` | Last keep or veto per cause across completed reviews in this state folder |
| `compare` | Summarize a paired trial from stdin |
| `preview RUN` | Check a [packet](../skills/tengu/packet.md) from stdin locally |
| `finish RUN` | Recheck, call Codex once and save the first successful result. Further preview or finish calls return that result. |

The reviewer receives the checked packet including pinned excerpts, never the whole history. The helper requests a tool-free ephemeral turn and rejects tool events, reported reroutes and incomplete verdicts. This checks events after the call. Global instructions can still influence the reviewer. Run only with trusted clients and approved data.

**Moving from 9b18387.** Start Claude Code and use `/tengu` directly. The old launcher, `--config` and `start --feeds` are gone. Start fresh for the six-member packet. Existing completed results still count. `history` now returns concise decisions.

## Offline checks

`make test-callers` links the current checkout and the following clones into a temporary family. It checks six Git pins, the Shinobi example and Kurama's real `doctor` and `optimize` with its simulated clients. It does not exercise the delivery pipeline. Update these pins and [CI](../.github/workflows/ci.yml) together after testing.

| Shogun | Niten | Shinobi | Kagami | Kurama |
| --- | --- | --- | --- | --- |
| e6a372e | b346afa | 355d937 | a686267 | 1b0da77 |
