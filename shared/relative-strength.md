# Relative strength: leader, laggard and SMT across correlated markets

For a briefing, use only the confirmed comparison policy. An explicit opt-out ends this check with N/A. A missing or stale peer leaves the comparison unknown unless enough comparable markets remain. Use the playbook's anchor, interval and rules for ties. Never infer a trade from a ranking.

## 1. Pick the group

Use the first source that gives one:

1. **The playbook.** Section 1 "Related markets" (see [the playbook template](playbook-template.md)), such as `NQ: ES, YM` or `XAUUSD: XAGUSD, XPTUSD; inverse DXY`.
2. **Trader settings.** `Related markets` in [trader settings](journal-schema.md#trader-settings).
3. **Defaults from the instrument.** Offer these during setup. In briefings use defaults only when the trader accepts them.

| Trader's instrument | Compare with | Inverse |
| --- | --- | --- |
| NQ / NAS100 / US100 | ES (US500), YM (US30), optionally RTY (US2000) | |
| ES or YM | the other two US indices | |
| DAX (DE40) | EU50, UK100, NQ | |
| Gold | silver, platinum | DXY |
| Silver or platinum | gold and the other metal | DXY |
| WTI crude | Brent, natural gas | |
| EURUSD | GBPUSD, AUDUSD | DXY |
| GBPUSD | EURUSD | DXY |
| USDJPY | USDCHF, US10Y yield | |
| BTC | ETH, SOL | |
| ETH or SOL | BTC and the other | |
| A stock | its sector ETF and its two largest peers | |

Two to five markets. A market listed as inverse moves against the others (DXY against EURUSD); [`relstrength.py`](../scripts/relstrength.py) flips it so that leader, laggard and SMT keep their meaning.

## 2. Get the bars

- One bar series per market, **the same interval** (15m is the default) and enough history for the previous trading day (48h).
- Use the [chart ladder](chart-pack.md#2-pick-the-instrument-the-chart-ladder) for each market, and keep the whole group on one rung where possible (all HIP-3 perps, or all `INDICES_OTC` through `chart_read`), so prices are compared like with like. Index perps that worked: `HYPERLIQUID_HIP3` `xyz:XYZ100`, `xyz:SP500`; metals `xyz:GOLD`, `xyz:SILVER`, `xyz:PLATINUM`. Confirm a listing with `symbol_resolve` or `markets` first.
- A thin contract is not a price. `GATE_IO_FUTURES` `US30_USDT` printed 43 bars in 48 hours on 2026-12-03: the script marks such a market `thin` and leaves it out of the ranking. Try the next rung for it (`INDICES_OTC` `US30` through `chart_read` when the trader's tab is open) and otherwise say it is missing.
- Never use an ETF (QQQ, SPY, DIA, GLD) to rank futures or CFDs: no overnight session and another scale.

## 3. Run the script

```
python scripts/relstrength.py rs.json --output rs-out.json
```

`rs.json`:

```json
{"series": {"NAS100": <bars or the whole points response>, "SP500": ..., "US30": ...},
 "tz": "America/New_York", "day_start": "18:00",
 "anchors": {"Day open": "18:00", "Midnight": "00:00", "NY open": "09:30"},
 "sessions": {"Asia": "20:00-00:00", "London": "02:00-05:00"},
 "inverse": []}
```

Take the anchors and sessions from the playbook when it names them (for an FX trader, perhaps the London open). The result gives, per market, the % change from each anchor, where price sits in today's range, and coverage; the `ranking` with `leader`, `laggard` and `spread_pct` on the first anchor every ranked market has; and `smt`, one row per reference level (previous day and finished sessions, high and low) with who has taken it and who has held it.

## 4. Read it

- **Leader / laggard** are today's facts, not a trade. Use only the trader's minimum spread if set. Report exact ties as ties. If the requested anchor is unavailable, report Unknown rather than changing the comparison.
- **Location-Strength** applies only if the trader defines that relationship. Follow their own entry rules.
- **SMT** applies only when the playbook uses it. Check simultaneous reference levels with both taken_by and held_by present. Never infer a signal from this alone.
- Bars from a stand-in (perp or CFD) make the result `Proxy-based`; say which contract stood in for which market.

## 5. The picture

When the playbook needs a comparison image, use a scratch layout with synchronized panels. Draw only the trader's reference levels. Verify the marks and follow [image delivery](chart-pack.md#6-put-the-pictures-in-the-reply). Identify the exact symbols, stand-ins, interval and time.

## 6. In the reply

For Default and Compact, put the leader, laggard, basis and any material limitation in bullet three. Put images under bullet six. Stop here. Full may include a table of up to five rows, strongest first.

| Market | Chart | Since day open | Since NY open | Range position | Role |
| --- | --- | --- | --- | --- | --- |

Explain any material exclusions. Add a divergence line only when the method uses it.
