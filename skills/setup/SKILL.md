---
name: setup
description: Set up a Notion trading journal and turn any strategy into a versioned playbook. Use for /tstack:setup, journal setup, or creating or changing a playbook.
argument-hint: "[journal | playbook] [strategy text or notes]"
---

# Setup

Use the [trader's language](../../shared/journal-schema.md#trader-settings) or the request language. Preserve rule IDs and market terms.

1. **Journal.** [Find and inspect it](../../shared/journal-schema.md#find-the-journal). Reuse its schema and show proposed additions before asking for approval. Never rename or delete existing properties. On authorization, create the parent and five related databases from the [schema](../../shared/journal-schema.md#setup). An explicit request to create a named test journal authorizes its creation. Reopen each database and confirm its fields and relations. If Notion is unavailable, supply the Markdown starter from the schema.
2. **Settings.** In one message collect reply language, timezone and account currency. Optionally collect preferred chart symbols and related markets, suggesting the [comparison defaults](../../shared/relative-strength.md#1-pick-the-group). Accept “same as I write.” Store the settings on the journal page.
3. **Playbook.** Read all supplied notes, rules and charts. Map them to the [template](../../shared/playbook-template.md) with stable rule IDs. Ask for gaps in this order: markets/timeframes, bias, setup sequence, exact entry, stop/invalidation, target/management, per-grade and daily risk, grades, vetoes and preparation. Keep undecided fields UNKNOWN. Tighten wording only to make rules testable and show changes. Never supply the trader's rules or risk. Offer [ICT Models B/A](../../playbooks/ict-models-b-a-v1.md) or [LCP](../../playbooks/lcp-v1.md) as examples if selected. Show the draft and UNKNOWNs before saving. For explicitly requested synthetic trials, write and label the fixture rules and risk inside the designated sandbox.
4. **Versions.** After approval, create the playbook with status (Active or requested Draft), Version, Instruments and Effective From. For changes, read the current version and confirm the reason. Count distinct sessions against its change rule when based on recurring errors. Below threshold, record an observation unless the trader explicitly overrides it. Save Version + 1 with Supersedes and a changelog, then retire the prior version when the new one becomes active. Preserve the old rule body and historical trade links. Reopen both versions.

Return links, playbook version, rule count and open UNKNOWNs.
