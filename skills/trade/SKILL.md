---
name: trade
description: Journal one trade end to end from a screenshot or a position ID. Pulls the fills from MT5 or cTrader, candles from 1m to 1D, runs the research pass, grades it against the trader's playbook, saves it to the journal and returns a receipt. Use for /tstack:trade or "journal this trade".
argument-hint: "[screenshot, position ID, or notes] [playbook]"
---

# Trade

Turn one trade into a verified journal record. This skill is the pipeline. The rules for what a good record is live in the `trading-journaling` skill (from the trading-journaling plugin, installed beside tstack), so read it and its references first and follow them where this page is silent.

Labels: **CONFIRMED** comes from a fill, a chart you read, or the trader. **UNKNOWN** has no evidence yet. Never fill an UNKNOWN with a guess, a default, or a price you did not read.

## The trade packet

Build one packet as you go, and keep it in the conversation until the save step. Every later step reads it.

| Field | Source | Notes |
| --- | --- | --- |
| `instrument` | fill, else screenshot | Exact broker symbol, such as `NAS100.cash` or `NQZ6`. A futures contract, a broker CFD and an ETF are different instruments. |
| `account_alias` | trader | Never the account number. |
| `side`, `entry_time`, `entry_price`, `exit_time`, `exit_price`, `volume` | fill | Times in UTC with the source clock noted. MT5 uses the broker server clock. |
| `position_id`, `deal_tickets` | fill | The stable key for matching and deduplication. |
| `stop`, `targets`, `partials`, `stop_moves` | orders, else trader | The original stop decides 1R. Without it Actual R is UNKNOWN. |
| `fees`, `broker_pnl` | fill | Gross and net kept apart. |
| `charts` | step 3 | One row per timeframe: provider, symbol, bars or image, `original` or `reconstruction`. |
| `research` | step 4 | Sources with publish time and Known before entry, Published after entry, or Later interpretation. |
| `playbook` | trader | Name and version, such as `ict-models-b-a v1`. |
| `thesis`, `mindset` | trader | Their words, quoted. Never inferred from a chart. |
| `gaps` | every step | What is missing and which step needs it. |

## Steps

Each step ends at a gate. When a gate fails, record the gap in `gaps` and keep going with what you have, unless the step says stop.

1. **Read the input.** For a screenshot, read the symbol, side, prices, times, P/L, timeframe and any drawn levels. Mark every value read from an image as `screenshot`, because it is a lower grade than a fill. Ask the trader only for what no source can give: account alias, playbook, thesis, and the original stop when no order shows it.
   *Gate:* instrument, side and an approximate entry time are known.

2. **Pull the fills.** Use the read-only tools only.
   - MT5 (`tpp-mt5-readonly`): `get_trading_history_positions` to find the position near the entry time, then `get_trading_history_orders` for the stop, targets and stop moves. `get_trading_open_positions` if the trade is still open.
   - cTrader: no tstack connection exists yet. Use the trader's export or statement and mark the fill source `ctrader-export`. If there is none, the fill stays at `screenshot` grade and the gap is named.
   - Match by position ID. When several positions fit, show them and ask which one. Never pick by closeness alone.
   *Gate:* fills are CONFIRMED from a broker, or the packet says why not.

3. **Pull the charts.** Timeframes 1D, 4H, 1H, 15m, 5m and 1m, covering at least the prior trading day through the exit.
   - MT5 broker symbol: `get_chart_history` from `tpp-mt5-readonly` for bars. For images, the trader runs `TradeChartCapture.mq5` (see trading-integrations) and you read the PNGs and manifest. Its `open_entry` and `past_entry` images are reconstructions that show bars after the entry, so they never grade the pre-entry decision.
   - US ETF proxy: `get_stock_bars` from `tpp-alpaca-data` for QQQ, SPY or DIA when the trader trades NQ, ES or YM. Label it `proxy` and never quote its prices as the futures price.
   - OpenMarket (`tpp-openmarket`): chart inspection and screenshots of a chart the trader picks. It gives no CME prices, so it cannot source NQ, ES or YM levels.
   - Keep the 1m bars as JSON for step 6.
   *Gate:* the Daily chart and at least one trigger timeframe (1H or 15m) are available before the entry. Without the Daily, bias is UNKNOWN and the setup grade waits.

4. **Research.** Follow the research contract in the `trading-journaling` skill's `references/ai-research-layer.md`: the calendar and news for the trade date, the pre-session briefing if one exists, and cross-market checks for the instrument. `get_news` from `tpp-alpaca-data` covers headlines. Use web search for dated official calendars and reporting. Grade the decision only with what was known before entry.

5. **Review against the playbook.** Default to [ict-models-b-a v1](../../playbooks/ict-models-b-a-v1.md) when the trader names no other.
   - Read the HTF narrative yourself before you read the trader's thesis, then compare as Agree, Disagree or Mixed with one reason.
   - Grade the setup (A+, A, B, C, Skip), then review execution and management separately.
   - Classify decision and outcome: good/good, good/bad, bad/good or bad/bad.
   - Order the review: what went right, what went wrong, likely cognitive bias labeled as inference.
   - A rule the playbook marks UNKNOWN stays an open question. Do not invent thresholds or risk percentages.

6. **What-if.** Run the [what-if skill](../what-if/SKILL.md) on the 1m bars with the default scenarios, plus any the trader asked for. Put its table in the review as outcome analysis, never as proof the decision was right or wrong.

7. **Save.** For the Trading Harness, follow the Notion binding in the `trading-journaling` skill's `references/trading-harness-notion.md`: search by position ID before creating, write the Session, Trade and AI Research Layer records, attach images by role, then reopen each record and count the attached files. If the journal is out of reach, write the same content as a labeled draft and name the blocker. Do not retry a write whose result is unclear until a search by position ID shows it did not land.

8. **Receipt.** Reply in the trader's language with: the records changed and their links, setup grade, decision and outcome class, Actual R or why it is UNKNOWN, the what-if headline, image counts expected and verified, the AI Research Check (PASS, PARTIAL or BLOCKED per item), and the one next action.

## Tired mode

When the trader says they are tired or overloaded, skip to a five-bullet answer: Clear Long, Clear Short, Mixed or No Trade, with no new rules. Offer to finish the full record later.
