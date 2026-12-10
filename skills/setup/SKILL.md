---
name: setup
description: Interview a trader about any strategy and confirm a versioned playbook before the first briefing. Use for /tstack:setup, journal setup, “grill me on my setup,” or creating, completing or changing a playbook in Notion or Markdown.
argument-hint: "[journal | playbook] [strategy text or notes]"
---

# Setup

Use the [trader's language](../../shared/journal-schema.md#trader-settings) or the request language. Preserve rule IDs and market terms.

1. **Journal.** [Find and inspect it](../../shared/journal-schema.md#find-the-journal). Reuse its schema and show proposed additions before asking for approval. Never rename or delete existing properties. On authorization, create the parent and five related databases from the [schema](../../shared/journal-schema.md#setup). An explicit request to create a named test journal authorizes its creation. Reopen each database and confirm its fields and relations. If Notion is unavailable, supply the Markdown starter from the schema.
2. **Settings.** Reuse known preferences. For a new journal, ask for missing reply language, timezone and account currency. Accept “same as I write.” Save approved settings on the journal page. A playbook-only request can use Markdown without creating a journal.
3. **Playbook.** Start or resume the [Grill Me strategy interview](../../shared/playbook-template.md#strategy-interview). Map answers to the [versioned playbook](../../shared/playbook-template.md#versioned-playbook). Keep the trader's method, whether ICT, Al Brooks, harmonic patterns, other price action or a custom approach. Use examples from this repository only when selected. For an explicitly requested synthetic trial, simulate the answers and confirmation. Label the fixture and keep its rules, risk and activation inside the designated sandbox.
4. **Versions.** Save a Draft only on request. Activate a complete version only after explicit confirmation. Record Status, Version, Instruments and Effective From. For changes, read the current version and confirm the reason. Count distinct sessions against its change rule when based on recurring errors. Below threshold, record an observation unless the trader explicitly overrides it. Save Version + 1 with Supersedes and a changelog. Retire the prior version only when the replacement takes effect. Preserve the old rule body and historical trade links. Reopen each saved version and verify its status and rules.

Return links or the Markdown copy, version, rule count, open UNKNOWNs and [briefing readiness](../../shared/playbook-loading.md#briefing-readiness). If setup interrupted a briefing, resume it only when Ready. Do not append setup details to the briefing.
