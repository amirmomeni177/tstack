# Load the active playbook

Every skill that judges a setup reads the trader's own playbook first. Do this before any grading.

1. **Find it.** In the trader's journal, open the Playbooks database (see [journal schema](journal-schema.md#playbooks)). Take the pages with `Status = Active` whose Instruments cover the traded instrument.
   - One match: use it.
   - Several: ask which one, once.
   - The trader named one in the request: use that one, even if it is not Active, and say so.
   - For a past trade, use the version whose Effective From is on or before the trade date, or the version already stored on the trade.
2. **None found.** Say there is no playbook yet and offer the `setup` skill to write one. Until then, review only what needs no playbook: the facts, R, research, and execution against the trader's own stated plan. Leave the setup grade and rule checks open. Use an example playbook from this repository only if the trader picks it.
3. **Read it fully.** Note its name and version, the rule IDs per section, the grading criteria, the risk rules and every UNKNOWN.
4. **Apply it.** Check each relevant rule by ID as pass, fail, unknown or not applicable, citing the evidence. The grade comes from the playbook's grading section. Risk comes only from its Risk section; if that is UNKNOWN, ask the trader once, never assume a number, and give the result in R until they answer.
5. **Store the link.** The Trade record links to the playbook page and stores the version and the rule checks.

Without Notion, the playbook is a Markdown file in the same template; ask the trader to paste or upload it.
