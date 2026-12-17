# Tengu · 天狗

*The mountain teacher asks what the apprentice can put down.*

Tengu is an independent reviewer for the Kusanagi DevOps skills. Claude Code investigates useful upgrades and work that can be retired safely. Codex challenges the evidence and can veto each proposal. A report with no changes is a successful outcome. Tengu leaves the reviewed projects untouched.

[Quick start](#quick-start) · [Review instructions](skills/tengu/SKILL.md) · [Packet format](skills/tengu/packet.md) · [Frontier pair](#frontier-pair)

| Project | Inspect | Challenge |
| --- | --- | --- |
| Shogun | Planning and independent review | Redundant context, consultations and review loops |
| Niten | Two-agent implementation and verification | Repeated full reviews, stale compatibility paths, duplicate checks |
| Shinobi | Research, evidence and handoff | Redundant reads, overlapping searches, unnecessary context |
| Kagami | Independent acceptance | False passes and repeated work |
| Tengu | Quality of recommendations and their outcomes | Noisy feeds, stale rules and reviewer overhead |

## Quick start

Use macOS or Linux with Git, Python 3.9+ and authenticated Claude Code and Codex clients. From the directory containing [shogun](https://github.com/killabayte/shogun), [niten](https://github.com/killabayte/niten), [shinobi](https://github.com/killabayte/shinobi) and [kagami](https://github.com/killabayte/kagami), run the following commands. Missing clones are recorded as coverage gaps.

```sh
git clone https://github.com/killabayte/tengu.git
python3 tengu/install.py
python3 tengu/session.py --show
python3 tengu/session.py
```

The installer links `skills/tengu` into the Claude Code skills directory. Keep the checkout. Use `python3 tengu/install.py --uninstall` to remove only this link. The launcher checks the Codex catalog and starts Claude Code with the configured pair. Confirm the active Claude model and effort before asking for the review.

> /tengu Compare all five projects with current public alternatives. Check unnecessary work first. Use only public evidence and the five local clones. Respond in Russian.

> /tengu Also use the authorized platform team's run summaries under the alias team-metrics. Keep private details local. Check whether the previously suggested change reduced repeated tool calls.

The [skill](skills/tengu/SKILL.md) directs the agent's searches, comparison and skeptical second pass. Native web tools and authorized connectors provide broader research. The Python helper inventories Git revisions, can sample public GitHub releases, validates citations and trial data, and keeps local history. The helper cannot judge whether an argument is true. No background daemon or scheduled job is installed. An external scheduler can issue the same brief.

## Evidence and cost

- Review the actual version. Git reads are pinned to local HEAD and ignore worktree edits. Check divergence from the remote when possible. The helper reads only file types listed in collect.py. Inspect other formats separately, and document scope limits.
- Look beyond [seed peers](skills/tengu/targets.json). Verify release dates, upstream changes and counterexamples in the original sources. The optional feed sampler makes unauthenticated public requests for one page of up to 30 releases per peer. Rate limits and failures are surfaced. No network access is needed for local validation.
- Group duplicates by cause. The ledger enforces stable keys across completed reviews. Semantic duplicate checks against earlier reports and project backlogs are the agent's responsibility. Reopening needs a newer source, changed evidence and an explanation.
- Report a new step only when simpler options are inadequate. For simplification and removal, test the same fixtures with and without the step or verify retirement and the absence of consumers. Preserve review independence, data boundaries, compatibility and rollback. Judge replacements on both sides. Failed paired checks block publication of the proposal. A trial is never permission to change a target.
- Store state outside all projects at `~/.local/state/tengu` or an explicit `TENGU_HOME`. Run directories are owner-only, unencrypted. Authorize private scopes explicitly. An alias is a reference, not a permission grant or automatic redaction. Keep internal material out of queries, third-party tools and tracked files. Hosted models may receive what their client reads. Use approved clients and data only.

## Reproduce locally

From the Tengu checkout, run the offline suite with simulated clients.

```sh
python3 -m unittest discover -s tests -v
```

For a review, run these commands from the Tengu checkout **inside the session started by `session.py`**. The `start` and `finish` commands require the same launcher environment. Omit `--feeds` for a local inventory without public release requests.

```sh
T=skills/tengu/scripts/tengu.py
python3 "$T" start .. --feeds
python3 "$T" history
```

Use the returned run path as RUN. See the [packet format](skills/tengu/packet.md). The agent prepares coverage and evidence for that exact inventory. Use `preview RUN` and `finish RUN` with the packet on standard input. Finish writes report.md and result.json exactly once. Each future run reads previous results from the same state directory. Use a separate TENGU_HOME for experiments.

### A removal experiment

[The optional example](examples/shinobi_reads.py) imports Python from a trusted local Shinobi checkout. It runs against temporary data and scopes the proposed cache to one validation pass. Run it only on a trusted checkout. It does not edit Shinobi.

```sh
python3 examples/shinobi_reads.py ../shinobi/skills/shinobi/scripts | python3 skills/tengu/scripts/tengu.py compare
```

On Shinobi b0dfbd9, 1, 4 and 12 references to the same file took 1, 4 and 12 full reads. A per-pass prototype took one read in each case. Both detected a subsequent edit. This measures reads only. Actual latency, cache memory and workload frequency still need measurement. The [example packet](examples/packet.json) is a synthetic isolated review with only Shinobi available. Do not reuse its coverage claims in a live report.

## Frontier pair

Install and sign in to both CLIs. From the common parent, run python3 tengu/session.py --show for a Codex catalog check, then launch without --show. Verify Claude model and max in the client before /tengu. The launcher records requested settings, not vendor attestation. Do not change models mid-run. The author must use the launcher environment for start and finish. Preview is provisional. Finish sends the filtered packet and cited excerpts to Codex, including on weeks with no candidates. Use only data approved for both providers. A drop vetoes an idea. No reviewer means no final result.

The approved frontier IDs live in frontier.json. For a new generation test --config PATH on a clean control, a regression and an unnecessary change. Confirm both clients support the model and maximum reasoning. Codex uses ultra when listed, otherwise max. Claude uses max. Promote by replacing the config after testing. Keep the old file for rollback. No silent provider or model substitution. The weekly review flags newer candidates. Model names and catalog order alone cannot establish frontier status.
