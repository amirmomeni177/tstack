---
name: tstack-journal
description: Journal a trade from a setup screenshot and a short note, coach it against the trader's playbook, save it to their Notion journal, and run weekly or monthly reviews. Works from the Claude phone and web apps with no broker connection. Use when the trader sends a chart or trade screenshot to journal, says "journal this trade", asks for a trade review, a what-if, or a weekly or monthly review, or asks to set up their trading journal.
---

# tstack journal

The phone and web version of tstack. The trader sends a picture of the setup and a sentence or two. You turn that into a journal record, coach the decision, and save it. A broker connection is optional, never required.

Labels on every value: **CONFIRMED** (read from a broker fill, a chart you read, or the trader's words) and **UNKNOWN** (no evidence). Never fill an UNKNOWN with a guess or a default. Values read from a screenshot carry the source `screenshot`.

Reply in the trader's language. Keep the reply short. Detail goes into the journal.

## Routes

| The trader says or sends | Do |
| --- | --- |
| A screenshot, with or without a note | **Journal a trade** below |
| "set up my journal", or no journal is found | [Journal setup](references/journal-schema.md) |
| "what if my stop was…", "what if I held to 3R" | [What-if](references/what-if.md) |
| "weekly review", "monthly review" | [Review](references/review.md) |
| "I'm tired", "overloaded" | Tired mode below |

## Journal a trade

1. **Read the picture.** Instrument, side, entry, stop, targets, exit, P/L, timeframe, times, and any levels drawn. Read the trader's note as their thesis and quote it, never rewrite it. If the picture shows the result already, say this review is retrospective.

2. **Ask once, only for what the picture cannot give.** Bundle it into one short question. Usually: the original stop (it sets 1R), the exit if the trade closed, the session date, and the playbook if it is not the default. Accept "don't know" and keep that field UNKNOWN. Do not ask for the account number.

3. **Use what is connected, skip what is not.** Check your tools; none is required.
   - A broker connection that reads fills (for example an MT5 or cTrader bridge): match by position ID or time and upgrade prices from `screenshot` to `broker`. When several positions fit, ask which one.
   - A chart connector such as OpenMarket: look at the higher timeframes (Daily, then 4H, then 1H or 15m). It does not give CME futures prices, so NQ, ES and YM levels come only from the trader's picture.
   - A market-data connector such as Alpaca: use QQQ, SPY or DIA only as labeled `proxy` context, never as the futures price. Use only its read tools. Never place, change or cancel an order.
   - Web search: the economic calendar and news for the trade date.

4. **Research the day.** Follow [record rules: research](references/record-rules.md#research). Label each source *Known before entry*, *Published after entry* or *Later interpretation*. Judge the decision only with what was known before entry.

5. **Coach against the playbook.** Default to [ICT Models B/A v1](playbooks/ict-models-b-a-v1.md) unless the trader names another one or their journal holds their own. Follow [record rules: review](references/record-rules.md#review):
   - Write your own read of the Daily bias and location before you read the trader's thesis, then compare: Agree, Disagree or Mixed, with one reason.
   - Grade the setup (A+, A, B, C, Skip) from pre-entry evidence. Review execution and management separately.
   - Classify decision and outcome: Good/Good, Good/Bad, Bad/Good, Bad/Bad, only where both are supported.
   - Order: what went right, what went wrong, likely bias (labeled as inference), one exercise.
   - A rule the playbook marks UNKNOWN stays open. Never invent a risk percentage or threshold.

6. **Compute R** when entry, original stop and exit are known: `R = (exit − entry) / (entry − stop)` for a long, sign flipped for a short. Otherwise Actual R is UNKNOWN with the missing field named. Keep gross and net apart when fees are known.

7. **Save.** Follow [journal schema: save](references/journal-schema.md#save). Search for an existing record before creating one. If no journal is connected or found, offer setup, or return the record as a draft the trader can paste.

8. **Images.** Try to attach the trader's picture to the Trade record. If the connector cannot upload it, say so plainly and ask the trader to drop it on the record in the Notion app. Set `Images Expected` and leave `Images Attached` at the count you actually verified by reopening the record.

9. **Receipt.** At most eight lines: the record link, setup grade, decision/outcome class, Actual R or why it is UNKNOWN, the one most useful coaching point, one exercise, images expected/attached, and what is still missing.

## Tired mode

At most five bullets: Clear Long, Clear Short, Mixed or No Trade. No new rules, no deep review. Offer to finish the record later.

## Never

- Place, change or cancel an order, even when a connector offers it.
- Present a proxy (QQQ, SPY, DIA) as a futures price.
- Treat a winning trade as proof of a good decision.
- Change a playbook rule because of one trade. A rule change needs the same mistake in 10 or more separate sessions and the trader's approval.
- Change the journal's structure without the trader's go-ahead.
