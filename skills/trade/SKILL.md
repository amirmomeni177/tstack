---
name: trade
description: Journal one trade end to end from a setup screenshot and a short note, or from a broker position ID. Reads the picture, pulls fills and candles when a broker or chart connection exists, researches the day, coaches it against the trader's playbook, saves it to the journal and returns a receipt. Works on the computer and in the Claude phone and web apps; a broker connection is optional. Use for /tstack:trade, "journal this trade", or a trade screenshot sent to journal.
argument-hint: "[screenshot, position ID, or notes] [playbook]"
---

# Trade

Turn one trade into a verified journal record. The shortest input is enough: a picture of the setup and a sentence or two. Every connection is optional and only upgrades the evidence.

Labels: **CONFIRMED** comes from a broker fill, a chart you read, or the trader. **UNKNOWN** has no evidence yet. Never fill an UNKNOWN with a guess, a default, or a price you did not read. Rules for evidence, research and review are in [record rules](../../shared/record-rules.md); the journal structure is in [journal schema](../../shared/journal-schema.md). If the `trading-journaling` skill is also installed, follow it where it is stricter.

Reply in the trader's language as set in [trader settings](../../shared/journal-schema.md#trader-settings); without a setting, use the language the trader writes in. Keep the reply short. Detail goes into the journal.

## The trade packet

Build one packet as you go and keep it until the save step.

| Field | Source | Notes |
| --- | --- | --- |
| `instrument` | fill, else screenshot | Exact symbol, such as `NAS100.cash` or `NQZ6`. A futures contract, a broker CFD and an ETF are different instruments. |
| `account_alias` | trader | Only if they use several accounts. Never the account number. |
| `side`, `entry_time`, `entry_price`, `exit_time`, `exit_price`, `volume` | fill, else screenshot or trader | Times with their timezone. MT5 uses the broker server clock. |
| `position_id`, `deal_tickets` | fill | The lookup key when available. |
| `stop`, `targets`, `partials`, `stop_moves` | orders, else screenshot or trader | The original stop decides 1R. Without it Actual R is UNKNOWN. |
| `fees`, `pnl` | fill | Gross and net kept apart. |
| `price_source` | every price | `broker`, `screenshot` or `trader`. |
| `charts` | step 3 | Per timeframe: provider, symbol, bars or image, `original` or `reconstruction`. |
| `research` | step 4 | Sources labeled *Known before entry*, *Published after entry* or *Later interpretation*. |
| `playbook` | journal | The active playbook page, its name and version (see step 5). |
| `rule_checks` | step 5 | Each rule ID as pass, fail, unknown or not applicable, with evidence. |
| `thesis`, `mindset` | trader | Their words, quoted. Never inferred from a chart. |
| `gaps` | every step | What is missing and which step needs it. |

## Steps

Each step ends at a gate. When a gate fails, write the gap into `gaps` and keep going with what you have.

1. **Read the input.** From a picture read the symbol, side, entry, stop, targets, exit, P/L, timeframe, times and drawn levels, each with `price_source = screenshot`. Read the note as the thesis. If the picture already shows the result, say the review is retrospective. Then ask **once**, in one short message, only for what nothing else can give: usually the original stop, the exit if the trade closed, the date and session, and which playbook if more than one could apply. Accept "don't know".
   *Gate:* instrument, side and an approximate entry time are known.

2. **Fills (optional).** Use only read tools; never place, change or cancel an order, even when a connector offers it.
   - MT5 bridge (`tpp-mt5-readonly`, computer only): `get_trading_history_positions` near the entry time, then `get_trading_history_orders` for the stop, targets and stop moves; `get_trading_open_positions` for an open trade.
   - cTrader: no connection yet. Use the trader's exported statement if they send one, as `ctrader-export`.
   - Match by position ID. When several positions fit, show them and ask. Never pick by closeness alone.
   - No broker connection: keep the screenshot values. This is a normal path, not a failure.
   *Gate:* prices are `broker`, or the packet says they come from the screenshot or the trader.

3. **Charts (optional).** The playbook's timeframes (by default 1D, 4H, 1H, 15m, 5m and 1m), from the prior day through the exit, as far as available.
   - MT5: `get_chart_history` for the broker symbol. Images from `TradeChartCapture.mq5`; its `open_entry` and `past_entry` images show bars after entry and never grade the pre-entry decision.
   - A chart connector such as OpenMarket: it gives no CME prices or pictures, so NQ, ES and YM prices come from MT5, the picture, or the trader. For pictures use the index CFD chart or a 24-hour index contract from the [chart ladder](../../shared/chart-pack.md#2-pick-the-instrument-the-chart-ladder).
   - Keep any 1m bars as JSON for step 6.
   - **Show the trade on a chart.** Follow [the chart pack](../../shared/chart-pack.md): on the entry timeframe draw the position (entry, original stop, first target as a `LongPosition` or `ShortPosition`), the exit, and the levels the playbook's rules for this setup refer to; on the bias timeframe draw the context levels. Run [`levels.py`](../../scripts/levels.py) with the `trade` block to get the drawings. Pick the interval so the entry sits inside the newest ~200 bars. On a stand-in chart, shift the trade onto it: `basis` = the stand-in's price at the entry time minus the trader's entry price, passed in the `trade` block; the caption names the basis and the labels keep the trader's own prices. Never draw a stop or target the packet marks UNKNOWN. Deliver the picture as an image file ([chart pack step 6](../../shared/chart-pack.md#6-put-the-pictures-in-the-reply)): the screenshot's saved PNG where the app saves one, otherwise the same bars rendered to PNG with `render_chart.py`.
   *Gate:* the playbook's bias timeframe and one of its entry timeframes, as they looked before entry. Without the bias timeframe, bias is UNKNOWN and the grade waits.

4. **Research.** Follow [record rules: research](../../shared/record-rules.md#research): calendar and news for the date, the pre-session briefing if one was saved (see the `brief` skill), and cross-market checks. Grade the decision only with what was known before entry.

5. **Review against the trader's playbook.** Load it as in [load the active playbook](../../shared/playbook-loading.md); there is no built-in default method. Follow [record rules: review](../../shared/record-rules.md#review):
   - Read the context yourself in the playbook's order (its timeframes and bias rules) before the trader's thesis, then compare as Agree, Disagree or Mixed with one reason.
   - Check each relevant rule by ID with its evidence, then grade with the playbook's own grading section. Review execution and management separately.
   - Classify decision and outcome: Good/Good, Good/Bad, Bad/Good or Bad/Bad, only where both are supported.
   - A rule the playbook marks UNKNOWN stays open. Never invent thresholds or risk percentages.

6. **What-if.** Follow the `what-if` skill. With 1m bars of the traded instrument, run the exact replay; from a screenshot alone, give the labeled estimate. It is outcome analysis, never proof the decision was right or wrong.

7. **R.** With entry, original stop and exit: `R = (exit − entry) / (entry − stop)` for a long, sign flipped for a short. Otherwise Actual R is UNKNOWN with the missing field named.

8. **Save.** Follow [journal schema: save](../../shared/journal-schema.md#save). If no journal is found, offer setup; if the journal cannot be reached, return the record as a labeled draft and name the blocker. Do not retry a write whose result is unclear until a search shows it did not land.

9. **Images.** Attach the trader's pictures by role (before, entry, after). If the connector cannot upload them, say so plainly and ask the trader to drop them on the record in the Notion app. Set `Images Expected`; set `Images Attached` only to the count you verified by reopening the record.

10. **Receipt.** The trade picture from step 3 with its caption first, then at most eight lines: records changed with links, playbook and version, setup grade, rules broken, decision/outcome class, Actual R or why it is UNKNOWN, the most useful coaching point and one exercise, the what-if headline, images expected and attached, and the AI Research Check (PASS, PARTIAL or BLOCKED per item).

## Tired mode

When the trader says they are tired or overloaded: at most five bullets with Clear Long, Clear Short, Mixed or No Trade, no new rules. Offer to finish the record later.
