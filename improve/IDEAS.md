# Ideas

Use one T number per cause. Keep the owner, status, evidence and next check. A candidate is local until merged. Sibling work belongs in separate pull requests.

## T1. Check both ends of a handoff (done, cycle 0)

The original five targets omitted the orchestrator. Include Kurama, let one proposal cite multiple pins, and check the members' decisions first. Shinobi S16 already holds the old example. Check for duplicate proposals after five reviews.

## T2. Reduce weekly overhead (done, cycle 0)

Start with the skill, keep the default pair at max, drop catalog ranking and release polling. Replace repeated declarations in the packet with evidence and a single trade-off. Keep the trial checks, one independent veto, and histories of both keeps and drops. See [cycle 0](research/cycle-0/README.md).

## T3. Retire the launch bridge (done, Kurama follow-up)

Kurama handed off to the native skill, so `session.py`, `frontier.json` and `TENGU_PAIR` went. Kurama 1.1.0 then removed `optimize` (Kurama R16): the user starts `/tengu`, and `make test-callers` no longer calls Kurama.

## T4. Match the skill’s denied tools (done, Kurama follow-up)

Only the native skill starts the review. Kurama no longer pastes instructions or starts Claude. Both suites isolate their environment.

## T5. Run the read experiment in Tengu alone (done, Kurama follow-up)

Shinobi’s follow-up drops the duplicate job. Retain the trial here while Shinobi S16 tracks the measurement.

## T6. Check the cost of a quiet week (watch)

After five authorized reviews, count empty packets where Codex identified an actionable omission. Compare effort and cost before considering a cheaper profile. The independent veto stays mandatory. First data, 2026-12-19: two reviews of the same seven commits had no ideas. Both Codex replies said that a packet without ideas carries no excerpts, so the coverage notes cannot be checked.

## T7. Adversarial fixtures (deferred)

Planted links, shell tricks and hostile Git objects are outside the honest-user model. Revisit only with a changed threat model or a reproduction in ordinary use. Pass 2 removed the 2 MB limit on a cited file for this reason.

## T8. Keep the review profile past one turn (watch)

The skill sets the model, effort and denied tools for one turn that the user starts with `/tengu`. [Claude Code](https://code.claude.com/docs/en/skills) keeps the session's model when Claude starts the skill itself, and can keep it in plan mode or auto mode. The summary after the background veto can be a new turn. The README now opens the session with the profile, and the skill reports another model. After five reviews, count those that ran on another model. A forked skill context is untested. First data, 2026-12-19: one of two reviews ran on another model, because a request in words started it and the skill set no model.

## T9. Start from the last reviewed commits (idea)

`start` records a window of seven days and no code reads it. A late review gets no hint about older commits. Each result already holds the reviewed pins, so `start` could return them for `git log OLD..HEAD`. After five reviews, count those that started more than seven days after the previous one. First data, 2026-12-19: a second review started 21 minutes after the first report, on the same commits, and `start` did not say that they were already reviewed. Count such repeats too.

## T10. Review Omokage as the seventh target (done)

The owner made Omokage a member of the weekly review. `targets.json` lists it with its focus and three memory peers. The packet, the skill, the caller check and CI cover seven pins. Tengu reads the Omokage clone only, never a store or a packet. A review that started with six targets needs a fresh start. Check after five reviews that the Omokage coverage notes name a real limit.

## T11. Name the tool that stops a review (done, Codex 0.178 follow-up)

From Codex 0.178.0-alpha.5 a call of a tool that has no item type of its own arrives as `tool_call` with the tool's name, and `gpt-6.3-astra` in Code Mode runs every command through the tool `exec`. The reviewer's turn stays free of tools, so every `tool_call` stops the review, as a command did before. The error of `finish` now names the item type and the tool. Open for the owner: a note (`send_message_to_user_async`) and a wait (`sleep`) read nothing, and they also stop the review. No review sent one. After five reviews, count the stops by tool name before allowing any tool.

## T12. The reviewer gets no app and no agent tool (done, account tools follow-up)

A live listing with Kagami's flags, which Tengu's reviewer shares apart from `--ephemeral` (Codex 0.178.0-alpha.5, `gpt-6.3-astra`), held the six `collaboration` tools, although both multi-agent feature flags were off, and the tools of each app that the Codex account connects. A call of one stops the review, but only after the call: by the Codex source at that tag, an app tool that the app marks as read-only needs no approval, so `codex exec` would run it. No app tool was called to confirm that. The Codex call now carries `--disable apps` and `-c agents.enabled=false`. With them the same listing holds five direct tools and 13 tools inside the `exec` cell, all Codex's own. The key `agents.enabled` exists from Codex 0.145.0, so the README asks for that version. Watch: a newer Codex can bring another group of tools. After a Codex upgrade, repeat the listing.

## T13. Only the documented fields of a trial pair go on (done, issue #9)

The helper checked the pairs of a trial field by field and then forwarded them whole. A field that the packet format does not know, such as a local path or a log from a measurement export, went into the preview, to Codex and into the saved result. The outgoing pairs are now built from the five documented fields, with the values that `compare` has checked. Another field of a pair is dropped, not refused, so a trial that an export wrote with more columns still works. The output of the `compare` command is as it was.

## T14. A review requires an explicit `/tengu` (done, issue #10)

Tengu is the most expensive skill of the family: Claude Fable at effort `max` and one Codex call at `max`. Claude could start it on its own from a request in plain words. The header now sets `disable-model-invocation: true`, as Kurama, Omokage and `/add-skill` do. By the documentation of Claude Code, Claude then cannot start the skill on its own and does not see its description, and `/tengu` runs it as before. The warning about the profile in step 1 is unchanged. The README, the guide and the integration notes name `/tengu` as the way in. Whether the other model in one of the two reviews of 2026-12-19 came from the way of starting is a separate observation, and this change does not rest on it.

## T15. Only the checked fields of the reviewer's response go on (done, issue #13)

The helper checked the reviewer's response field by field and then stored it whole as the review of the run. Codex is asked for a closed schema, and the helper did not hold it to that. A member that the schema does not know, beside `coverage` or in a decision, went into `result.json` and into what `finish` and a later `preview` return. The review is now built from what was checked: `coverage`, and `key`, `decision` and `reason` of each decision, in the order and with the values of the response. Another member is dropped, not refused. A result that was saved before this change is returned as it is. T13 closed the same gap for the pairs of a trial.
