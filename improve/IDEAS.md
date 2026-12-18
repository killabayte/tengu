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

## T5. Keep the read experiment reproducible (open, owner Shinobi)

Shinobi CI pins Tengu 9b18387. Move that pin after merge, run the same one-argument example and refresh the Murakumo references when moving to Kurama. Coordinate changes to the four imported functions with Tengu first. S16 already owns the decision on caching. Revisit only with evidence from real use.

## T6. Check the cost of a quiet week (watch)

After five authorized reviews, count empty packets where Codex identified an actionable omission. Compare effort and cost before considering a cheaper profile. The independent veto stays mandatory.

## T7. Adversarial fixtures (deferred)

Planted links, shell tricks and hostile Git objects are outside the honest-user model. Revisit only with a changed threat model or a reproduction in ordinary use.
