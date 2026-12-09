# Load the active playbook

Every skill that judges a setup reads the trader's own playbook first. For a briefing, apply [Briefing readiness](#briefing-readiness) before any market analysis. The general fallback in step 2 applies only to other tasks.

1. **Find it.** Open [Playbooks](journal-schema.md#playbooks) in the designated journal.
   - For grading a saved trade, use its stored version. A requested comparison is separate and leaves the grade intact.
   - For an unsaved historical trade, use the latest effective version of the applicable playbook on or before the trade date, including Retired versions that were then in force. Exclude Drafts unless explicitly selected.
   - For a current unsaved decision, match Active pages by exact instrument or documented symbol mapping and effective date.
   - Honor a named playbook or version and report the selection. If several playbooks still qualify, ask once.
2. **None found.** Say there is no playbook yet and offer the `setup` skill to write one. Until then, review only what needs no playbook: the facts, R, research, and execution against the trader's own stated plan. Leave the setup grade and rule checks open. Use an example playbook from this repository only if the trader picks it.
3. **Read it fully.** Note its name and version, the rule IDs per section, the grading criteria, the risk rules and every UNKNOWN.
4. **Apply it.** Check each relevant rule by ID as pass, fail, unknown or not applicable, citing the evidence. The grade comes from the playbook's grading section. Risk comes only from its Risk section; if that is UNKNOWN, ask the trader once, never assume a number, and give the result in R until they answer.
5. **Store the link.** The Trade record links to the playbook page and stores the version and the rule checks.

Without Notion, the playbook is a Markdown file in the same template; ask the trader to paste or upload it.

## Briefing readiness

Check the designated journal or the trader's confirmed Markdown playbook on every request. Match the session date, traded symbols or approved aliases and named version. Comparison-only symbols need no trading rules. Never mix a synthetic sandbox with real records. Use the first matching state.

| State | Condition | Next action |
| --- | --- | --- |
| Ambiguous | Several eligible versions or journals remain | Ask which one to use and wait. Never merge rules. |
| Missing | No matching playbook or draft is available | Start the `setup` skill. If the journal is inaccessible, request its Markdown copy before creating a duplicate. |
| Incomplete | Only a draft, unconfirmed or inactive version matches, or a required rule is missing, vague or contradictory | Resume setup at the first unresolved decision. Preserve all settled answers. |
| Ready | One trader-confirmed Active version is effective for this session and covers all required decisions | Use it immediately. Never repeat the interview for unchanged rules. |

Check the meaning of existing rules regardless of their labels. Require the following decisions.

- Markets, session, timezone, timeframe roles, chart annotations and comparison group or explicit opt-out.
- Day rating criteria, directional bias or an explicit non-directional approach, and context.
- At least one setup with allowed sides, ordered conditions, observable entry, pre-entry invalidation, stop, target and management.
- Setup grades and ranking, risk per trade and daily limits, and no-trade conditions. Accept trader-defined qualitative scales and units.

Accept an explicit `N/A` with a reason where a concept does not apply. Never use it to bypass entry, invalidation, grading or risk decisions. Treat an unresolved required rule as `UNKNOWN`. Missing market data limits today's assessment, not the saved strategy.

Only **Ready** permits a briefing. Otherwise ask the next setup question and wait. If the separate setup skill is unavailable, use the [strategy interview](playbook-template.md#strategy-interview) and return a confirmed Markdown playbook. After setup, recheck readiness and resume the original request with a fresh cutoff.
