# Mandatory AI research and completion gate

Contract revision: 2026-10-10. Output brevity does not reduce research or verification work.

## Scope and authorization

Run this gate for trade journaling, substantive trade/session review, dated backtests, weekly research, and market briefings. A simple terminology question does not trigger a journal. Preserve a read-only request: audit and report gaps without writing. Standalone briefings remain analysis-only; saving requires an explicit save/lock request. A request to journal a trade includes its matching session and AI Research Layer sample when accessible; it is not permission to change schemas, trade accounts, or unrelated records. A narrow factual correction does not require repeating valid research, but must re-check its completeness and retain unresolved gaps.

Apply each requirement to the actual task. When authoring a new standalone briefing, use the briefing's observation cutoff; do not require a trade entry, cTrader execution, a previously existing same-day briefing, trade review features or Notion records. The new report itself is the briefing reference. Searching for a prior pre-session briefing is required when reviewing/journaling a trade or comparing a prior forecast with an outcome. Research and source evidence remain mandatory in standalone briefings; absence of unrelated trade records is not a research failure.

## Required research pass

1. Establish the trading date, instrument, session and decision cutoff from evidence. Do not use record creation time as trade time. Resolve date conflicts before assigning same-day news. When entry time is absent, use evidenced date/session bounds, mark the cutoff uncertain, and leave time-sensitive pre-entry conclusions unverified.
2. Form an independent view in the order and timeframe roles defined by the active playbook. Record observed facts separately from trader claims and interpretation; compare with the trader using Agree, Disagree or Mixed. Missing charts mean independent confirmation is unavailable, not permission to repeat the trader's thesis as verified fact. When a user's cTrader session is accessible, inspect the actual executed trade and historical chart window before requesting duplicate screenshots; never infer unseen candles or place orders.
3. Search for a same-date, relevant pre-session Daily Briefing. Preserve its actual timestamp, source and predictions separately from post-session observation. Match instrument/session, do not transfer NQ context to GBPUSD without justification, and record a found, ambiguous, missing or inaccessible reference. Never create a retrospective premarket forecast or prediction lock.
4. Research contemporaneous scheduled events and material headlines using tools available in the session. Use Reuters/reliable reporting plus official releases for hard facts, and relevant readable independent editorial context for competing explanations. For GBPUSD or another supplied instrument, research its actual currencies/markets, not an equity-only template. Follow the briefing specialist's source-quality rules when available. Missing chart/execution inputs do not excuse skipping accessible public research.
5. For material sources, retain the direct URL, publisher, publication/update time, event time and timezone when available, information cutoff, retrieval quality and the supported fact. Separate Known before entry, Published after entry and Later interpretation. Actual/Forecast/Previous/Revised values require source evidence. Headline-only access is labeled; duplicate coverage is not independent confirmation. A generic High Impact tag, named publisher, unchecked news box or empty Research Note is not a news audit. No major event requires a checked calendar and source; lack of research is Unknown.
6. Record the independent synthesis, strongest counter-case, relevant cross-market evidence, what the trader noticed/missed, and analysis versus execution/management limitations. Capture timing, invalidation, management and strategy-specific features only when relevant and supported. Research observations cannot silently become live rules. Unchecked checkboxes are not proof that an unobserved feature was absent.

## Standalone and integrated briefing source gate

For all real-market briefings, also read [Research Stack](research-stack.md) and execute its mandatory combined sequence: Reuters/primary facts → full News Corp (WSJ, Barron's, MarketWatch, IBD and relevant retrievable other titles) → both Bloomberg and FT challenge → cross-asset verification → one independent synthesis. Complete all retrievable passes; a missing component never drops the other layers or permits a single-bundle mode. Deduplicate News Corp/syndicated evidence and retain the short Research Stack receipt immediately before the source ledger. Reconcile statuses with readable dated evidence, actual attempts and chart inputs. Accessible omitted work must be completed before ending. Missing required components retain PARTIAL/BLOCKED, never a false PASS. This briefing-specific gate does not require an equity publisher stack for unrelated FX-only trade reviews, and does not authorize journal writes.

## Persist and verify when journaling is authorized

- Use the journal described in [the journal schema](../../../shared/journal-schema.md) and its live property names. Search before creating anything, and never create duplicates.
- Keep session context in Sessions, execution facts in Trades, and detailed research in the linked research record. A briefing saved without a trade goes on the Session record.
- Reopen every changed record. A save response or a checked box alone is not proof.
- Missing expected images or critical evidence keeps the record at Needs Input. If the journal cannot be reached, return the research as a labeled draft and name the blocker.

## Final self-check

For Default and Compact briefings run these checks internally. Disclose consequential gaps and citations in the affected bullets. Only Full briefings and other substantive workflows show a separate receipt.

Before ending a substantive workflow, compare the actual output and saved records with the requirements above. Complete any accessible omitted work. Check these items and, when a visible receipt is required, end with a compact **AI Research Check**:

- Independent analysis and comparison: PASS / PARTIAL / BLOCKED.
- Same-day briefing and news/macro sources: PASS / PARTIAL / BLOCKED, with reference or gap.
- Evidence and research notes: PASS / PARTIAL / BLOCKED, including image counts when relevant.
- Research sample/session links and re-fetch: PASS / PARTIAL / BLOCKED; include direct record links. Use N/A only for persistence outside authorized scope, such as an analysis-only briefing or read-only audit, and state the reason.

Overall PASS requires every applicable required item to be verified. A documented limitation is transparent but does not make missing independent analysis or research persistence complete. Report PARTIAL or BLOCKED with the next missing input/action, never Done or Fully journaled. Keep the visible receipt brief; store detailed evidence in the authorized records. In tired mode disclose deferred research within the five bullets.
