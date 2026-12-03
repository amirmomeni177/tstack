# Relative strength: leader, laggard and SMT across correlated markets

Every briefing tells the trader which of their correlated markets is leading and which is lagging today, and whether they disagree at the key highs and lows (SMT). It works for any market, not only indices: the group is built from the trader's own instrument.

## 1. Pick the group

Use the first source that gives one:

1. **The playbook.** Section 1 "Related markets" (see [the playbook template](playbook-template.md)), such as `NQ: ES, YM` or `XAUUSD: XAGUSD, XPTUSD; inverse DXY`.
2. **Trader settings.** `Related markets` in [trader settings](journal-schema.md#trader-settings).
3. **Defaults from the instrument.** Say they are defaults and the trader can change them with `/tstack:setup`.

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

- **Leader / laggard** are today's facts, not a trade. A spread under about 0.2% between the leader and the laggard is `No clear leader`.
- **Location-Strength:** stronger + discount = preferred long candidate; stronger + premium = wait for a pullback; weaker + discount = wait for proof; weaker + premium = preferred short candidate only with bearish confirmation; conflict = `WAIT`.
- **SMT** is a divergence row where `taken_by` and `held_by` are both non-empty. It confirms a thesis the playbook already has; it never creates one, and a playbook that does not use SMT gets it as context only. Name the level and the markets: "NAS100 took the previous day high, SP500 held it: bearish SMT at PDH."
- Bars from a stand-in (perp or CFD) make the result `Proxy-based`; say which contract stood in for which market.

## 5. The picture

On a scratch chart, put the leader and the laggard side by side: `chart_create` (`scratch: true`) with the leader, `chart_layout` `2H` (the free plan allows 2 panes; use `3H` only if the account allows it), `chart_symbol` with `chartIndex: 1` for the laggard. On each pane draw the SMT level as a flat `TrendLine` (`chartIndex` per pane), with a short label such as `PDH taken` or `PDH held · SMT` and both `color` and `fontColor` set; long labels get cut off at the right edge. Then one `chart_screenshot`, delivered as an image file as in [chart pack step 6](chart-pack.md#6-put-the-pictures-in-the-reply) (in the web and phone apps, render the leader's and laggard's bars with `render_chart.py` to PNG instead). Caption: the two markets (and stand-ins), the interval, the time, and the leader's and laggard's change.

## 6. In the reply

A table of up to five rows, strongest first:

| Market | Chart | Since day open | Since NY open | Range position | Role |
| --- | --- | --- | --- | --- | --- |

Then one line for SMT (or `No SMT at the reference levels`), one line on what it means for the trader's instrument under their playbook, the picture, and any market left out and why.
