---
name: brief
description: Run a six-bullet daily or premarket briefing for any trading strategy. Require setup first, rank two setups across all markets and show annotated charts. Use for /tstack:brief or a request to explain or challenge a session thesis.
argument-hint: "[session] [markets or charts] [Full for details]"
---

# Brief

Use the [trader's language](../../shared/journal-schema.md#trader-settings) and their vocabulary. Run on request only. Never schedule a briefing. For explicit tired mode, skip the deep workflow and use the [short exception](references/briefing-presentation.md#explicitly-tired-or-overloaded) after the readiness check.

## Setup first

Before market work, check [Briefing readiness](../../shared/playbook-loading.md#briefing-readiness) for the requested session and instruments. Only **Ready** proceeds. For **Missing** or **Incomplete**, start the `setup` skill and ask only the next unresolved questions. For **Ambiguous**, ask which matching playbook to use and check it again. Stop before research, drawing, grading or printing a placeholder briefing. If setup is unavailable, run the embedded [strategy interview](../../shared/playbook-template.md#strategy-interview). Recheck after confirmation, then resume the original request.

When the trader asks to explain their own briefing or stress-test a session thesis, use the [briefing interview](../../shared/trader-interview.md#briefing). A request to explain TStack's published reasoning calls for a direct answer. Respect tired mode throughout.

## Build one decision

1. **Session.** Freeze trading date, hours, holiday status, named timezone, ET and evidence cutoff. Capture supplied charts at intake. Resolve symbols, venue and timeframe roles from the request and confirmed playbook. Never silently change instrument, comparison basis or strategy.
2. **Evidence.** Follow [chart execution](references/chart-execution.md). Verify exact bars, marks, drawing readback and inline delivery. Follow [Research Stack](references/research-stack.md), [Big-Picture Desk](references/big-picture-desk.md) and [source access](references/source-access.md) for actual catalysts, timing and counter-evidence. For an explicitly synthetic test, label it synthetic, use only its sandbox, charts and fixture ledger, and record live checks as N/A. Never mix test evidence into a real briefing.
3. **Comparison.** Use the configured [relative strength](../../shared/relative-strength.md) group and anchor with synchronous, comparable observations. Exclude stale or mismatched feeds. If disabled, skip peer discovery and report N/A. With insufficient evidence report Unknown. Use SMT only when the strategy specifies it. Proxies cannot establish exact-market direction or permission.
4. **Rules.** Apply the current playbook's day rating, bias, gates, grade, vetoes, risk limits and management by rule ID using only pre-entry evidence. Use [ICT Models B/A](references/ict-models-b-a.md) only for that playbook. Never impose its timeframes, terminology, grade scale or directions on other strategies. Check recent journal context when connected. Separate session quality, directional bias and permission. Missing evidence cannot earn a score, grade or entry.
5. **Rank once across all markets.** Deduplicate equivalent ideas. Use the trader's ranking, grading and tie-break rules. Flag ties and use stable symbol and setup-name order to display equals. Keep exactly two slots total, #1 and #2. Both may have the same direction. Never force a long and a short, repeat a setup or add runners-up. Show a conditional watch only if the playbook allows it, with its missing trigger and zero current risk. For each unused slot show `No Trade · 0%` and why. Apply aggregate limits across the pair. Do not present mutually exclusive alternatives as simultaneous permission.

## Deliver

Use [Briefing Presentation](references/briefing-presentation.md) as the sole output template. **Default and Compact are exactly six bullets** with annotated images under the last. Only an explicit Full or deep dive adds detail after the same six. Reference instructions for cards, tables, receipts, extra narrative or separate image sections never expand the default. Keep decision-changing gaps and source links inline.

Run the [research check](references/ai-research-layer.md) and chart checks before sending. Verify #1 and #2 match the terms, charts and cutoff. When explicitly tired or overloaded, stop deep work and use the five-bullet exception in the template. Save to the [Session record](../../shared/journal-schema.md#save) only on request, reopen to verify and link within the first bullet. Never create a trade from a briefing.
