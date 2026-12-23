# Integration

## Kurama

Kurama does not start Tengu. The user starts `/tengu` in Claude Code from the family folder. The skill sets `disable-model-invocation`, so Claude does not start it on its own. The skill owns the denied tools and Claude profile. Keep the requested Claude model in the skill, README and `panel.py` together. The helper chooses Codex and rechecks the pair at finish.

## Shinobi and Kagami

Tengu's `make test-callers` runs the example against a trusted Shinobi checkout. The example belongs to Tengu. The example imports `report.check_local`, `sources.repository`, `sources.selection` and `sources.read`. All experiment data lives in a temporary Git repository.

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

**Moving from 9b18387.** Start Claude Code and use `/tengu` directly. The old launcher, `--config` and `start --feeds` are gone. Start fresh for the seven-member packet. Existing completed results still count. `history` now returns concise decisions.

**Omokage as the seventh target.** A review that started with six targets stops with `Targets changed`. Start a fresh review. Completed results still count.

## Offline checks

`make test-callers` links the current checkout and the following clones into a temporary family. It checks seven Git pins and the Shinobi example without model clients. It does not exercise the delivery pipeline. Update these pins and [CI](../.github/workflows/ci.yml) together after testing.

| Shogun | Niten | Shinobi | Kagami | Kurama | Omokage |
| --- | --- | --- | --- | --- | --- |
| 27ab7a9 | e03879c | cf2015c | b13b404 | ad59dec | d6be38e |
