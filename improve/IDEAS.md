# Ideas

Use one T number per cause. Keep the owner, status, evidence and next check. A candidate is local until merged. Sibling work belongs in separate pull requests.

## T1. Check both ends of a handoff (candidate 0)

The original five targets omitted the orchestrator. Include Kurama, let one proposal cite multiple pins, and check the members' decisions first. Shinobi S16 already holds the old example. Check for duplicate proposals after five reviews.

## T2. Reduce weekly overhead (candidate 0)

Start with the skill, keep the default pair at max, drop catalog ranking and release polling. Replace repeated declarations in the packet with evidence and a single trade-off. Keep the trial checks, one independent veto, and histories of both keeps and drops. See [cycle 0](research/cycle-0/README.md).

## T3. Retire the launch bridge (open, owner Kurama)

`musubi/clients.py` and `musubi/cli.py` require `session.py --show`, `frontier.json` and `TENGU_PAIR`. Today's calls work. In Kurama's own change, move `optimize` to the native skill or pass the agreed profile directly. Preserve the public and local scope. Update `doctor`, the provider double and the documented pins together. Only then can Tengu remove the bridge.

## T4. Match the skill's denied tools (open, owner Kurama)

`optimize` inserts the skill as plain text and denies only Agent and Task. Also deny Edit, Write and NotebookEdit in its Claude command. Check the flags and skill path substitution in `tests/provider.py`. Clear inherited `TENGU_*` in tests before exercising real helpers. A text prompt alone cannot enforce the tool list.

## T5. Run the read experiment in Tengu alone (open, owner Shinobi)

In a Shinobi pull request, remove the CI step and Makefile line that run `examples/shinobi_reads.py`. Tengu's `make test-callers` already runs it against a pinned Shinobi checkout. Adapt the example in Tengu when updating that pin. Shinobi S16 still owns the caching decision. After that, decide here whether the example and the `compare` command stay.

## T6. Check the cost of a quiet week (watch)

After five authorized reviews, count empty packets where Codex identified an actionable omission. Compare effort and cost before considering a cheaper profile. The independent veto stays mandatory.

## T7. Adversarial fixtures (deferred)

Planted links, shell tricks and hostile Git objects are outside the honest-user model. Revisit only with a changed threat model or a reproduction in ordinary use. Pass 2 removed the 2 MB limit on a cited file for this reason.

## T8. Keep the review profile past one turn (watch)

The skill sets the model, effort and denied tools for one turn that the user starts with `/tengu`. [Claude Code](https://code.claude.com/docs/en/skills) keeps the session's model when Claude starts the skill itself, and can keep it in plan mode or auto mode. The summary after the background veto can be a new turn. The README now opens the session with the profile, and the skill reports another model. After five reviews, count those that ran on another model. A forked skill context is untested.

## T9. Start from the last reviewed commits (idea)

`start` records a window of seven days and no code reads it. A late review gets no hint about older commits. Each result already holds the reviewed pins, so `start` could return them for `git log OLD..HEAD`. After five reviews, count those that started more than seven days after the previous one.
