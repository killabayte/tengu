# Tengu pass 2 · GO

No blockers in `470dc5f..083abd6`. All seven tests passed on Python 3.9.6 and 3.14.4. `make test-callers FAMILY=..` passed, including Kurama `doctor` and `optimize` and Shinobi’s read experiment.

The six-pin `start → preview → finish` walk matched the prompt and schema. Simulated Codex returned coverage and two decisions, excluding the failed trial. Both report headings matched the history keys. A 2.26 MB fixture returned the requested two lines. Counts verified at 373 helper lines, 175 test lines and 1,013 skill and packet words. No live model calls.

## Non-blocking notes

- `docs/integration.md:7–13` — Cut the sample JSON. It repeats the Claude ID in a fourth file omitted from the update list.
- `README.md:28` — Say “model” instead of “profile.” [Claude Code](https://code.claude.com/docs/en/skills) limits model switching to a user-invoked turn and may retain the session model in plan or auto mode. Effort and tool denials also apply when Claude invokes the skill.
- `skills/tengu/scripts/tengu.py:110` — A citation with `target: "Shinobi"` yields `Missing field 'Shinobi'` from `collect.py:39`. “Missing key” fits both lookup failures and absent fields.
