---
name: setup
description: Set up a trader's tstack journal in their own Notion and write their trading strategy as a playbook that every other tstack skill reads. Interviews the trader or turns a written strategy, notes or screenshots into the playbook template, with any method, not only ICT. Also changes an existing playbook as a new version. Use for /tstack:setup, "set up my journal", "add my strategy", "write my playbook", or "change my playbook".
argument-hint: "[journal | playbook] [strategy text or notes]"
---

# Setup

Everything lives in the trader's own Notion: the journal and the strategy. The other skills (`trade`, `review`, `brief`) read the strategy from there at run time, so the trader changes the strategy in one place.

Reply in the trader's language as set in [trader settings](../../shared/journal-schema.md#trader-settings); without a setting, use the language the trader writes in. Write the playbook in the language the trader wants it saved in; keep rule IDs and market terms as written.

## 1. Journal

1. Look for the journal as described in [journal schema](../../shared/journal-schema.md#find-the-journal).
2. If databases exist, list what is there and what tstack would add (for example Position ID, Exit Price, Playbook relation). Add properties only after the trader says yes, and never rename or delete theirs.
3. If none exist, ask once: "Shall I create the tstack journal in your Notion?" On yes, create the parent page and the five databases from [the schema](../../shared/journal-schema.md#setup), with their relations. Reopen each and confirm the properties.
4. Without Notion, explain the Markdown journal at the end of the schema and give the trader a starter file.

5. **Trader settings.** Ask once for the reply language, timezone and account currency, and which chart they want to see for each market they trade (optional; a broker CFD name or "you pick"), and which correlated markets to compare for leader/laggard and SMT (optional; suggest the defaults in [relative strength](../../shared/relative-strength.md#1-pick-the-group) for their instrument), and save them as in [trader settings](../../shared/journal-schema.md#trader-settings). Accept "same as I write" for the language.

## 2. Playbook

Goal: one page per playbook version in the Playbooks database, its body in the [playbook template](../../shared/playbook-template.md).

1. **Take what the trader already has.** A written strategy, notes, a course summary, screenshots of their rules, or an existing playbook page. Read it fully and map each statement into the template sections, giving each rule a stable ID.
2. **Interview for the gaps,** a few questions at a time, in this order: markets and timeframes, how direction is decided, the setup checklist in order, the exact entry trigger, stop and invalidation, targets and management, risk per trade for each grade and per day (a number the trader chooses; never suggest a default), how an A setup differs from a B or C, when not to trade, and what to prepare before a session. Accept "not decided yet"; that section stays **UNKNOWN**.
3. **Use the trader's words.** Tighten wording only to make a rule checkable, such as "a 15m close above the level", and show the trader every rule you reworded. Never add a rule, indicator, threshold or risk number they did not state.
4. **Show the draft** with its rule IDs and the UNKNOWN list. Save only after the trader approves it.
5. **Save** as a new page with `Status = Active` (or Draft if the trader says so), Version, Instruments and Effective From. Reopen it and confirm the body and properties.

Examples the trader may start from: [ICT Models B/A](../../playbooks/ict-models-b-a-v1.md) and [LCP](../../playbooks/lcp-v1.md). Copy one only when the trader picks it, then adapt it with them.

## 3. Changing a playbook

1. Open the Active version and ask what changes and why.
2. If the change comes from a repeated mistake, check the playbook's own change rule (section 10), such as 10 separate sessions, and show the count from the journal. If the bar is not met, record it as an observation and change nothing, unless the trader insists, which you note in the changelog.
3. Write the new version as a new page: Version + 1, Supersedes set to the old page, a changelog line. Set the old page to Retired. Never edit the old version, because past trades were graded against it.
4. Reopen both pages and confirm.

## Receipt

What was created or changed with links, the playbook name and version, the number of rules, and the UNKNOWN sections still open.
