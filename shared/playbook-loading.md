# Load the active playbook

Every skill that judges a setup reads the trader's own playbook first. Do this before any grading.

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
