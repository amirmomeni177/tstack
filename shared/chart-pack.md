# Chart pack: draw the playbook on real charts and show the pictures

The trader should *see* each point the skill makes. Whenever a chart connector or a market-data connector is available, open the charts the playbook uses, draw what the playbook cares about, take screenshots and put them in the reply. A text-only levels table is the last fallback, never the plan.

Never place, change or cancel an order, even when a connector offers it. Never edit or delete drawings on the trader's own named workspaces; work on scratch charts you create.

## 1. Decide what to draw from the playbook

Read the active playbook first (see [load the active playbook](playbook-loading.md)). It decides the charts and the marks:

| Playbook section | What it gives the chart pack |
| --- | --- |
| 1. Markets and timeframes | The instruments and the timeframes to shoot, such as Daily for bias and 15m for entry. |
| 2. Bias and context | The higher-timeframe marks: previous day or week high and low, swing points, HTF fair value gaps or order blocks. |
| 3. Setups | The zones the setups use: session ranges, liquidity pools, FVGs, opening ranges. |
| 9. Pre-session routine: "Levels to mark", "Sessions to box", "Charts to show" | The exact level list, the session boxes and the timeframes to shoot. Draw every item the bars can support. |

Add the day's important fundamentals as time markers: each high-impact release or speech in the session (from the research step), labeled with its time and, when published, the consensus and prior, for example `CPI 08:30 ET · cons 0.3% · prior 0.4%`. Add a level the trader or a reliable source named (a weekly open, a gamma level) only with its source in the label.

Without a playbook, draw only neutral references: previous day high and low, the Asia and London ranges, open FVGs on the entry timeframe, and the event markers. Say that the marks are not playbook-specific.

## 2. Pick the instrument: the chart ladder

Try each rung in order and stop at the first one that renders. Never stop at the first refusal. OpenMarket refuses both data and screenshots for CME, Cboe and OPRA markets such as NQ, ES and YM (`license_display_only`): do not retry them, take the next rung.

1. **The trader's preferred chart**, when their settings name one (see [trader settings](journal-schema.md#trader-settings), `Preferred charts`, such as their broker's NAS100 CFD), and the connector can render it.
2. **The trader's own instrument**, when the connector can render it (crypto, a stock, a broker symbol the connector lists).
3. **The index CFD chart (`INDICES_OTC`).** OpenMarket's Indices tab carries CFD-style index charts: `US100`, `US500`, `US30`, `US2000`, `UK100`, `DE40`, `EU50` and more. The agent tools do not list this venue, but the chart takes it when the pane's market is set with `transformations`: create a scratch chart on any market, then `chart_symbol` with `exchange: "FX_OTC"`, `symbol: "US100"`, `transformations` and `displayTransformations` both `"INDICES_OTC|US100"`. Screenshots work. Candles do not come through `points`; read them with `chart_read` (`bars`: up to 300) while the trader has this chart open in the OpenMarket web app, signed in on a computer. Without that tab, the levels on this chart would have to come from another market, so go to rung 4 instead of drawing borrowed prices on it.
4. **The same index as a 24-hour perpetual contract.** They trade around the clock like a broker CFD and have candles through `points`, so the Asia and London sessions, overnight highs and lows and FVGs all show. Do not use an ETF such as QQQ, SPY or DIA as the chart: it has no overnight session and its price is on another scale. Contracts that rendered on 2026-12-03, in order:

   | Futures | First | Next | Then |
   | --- | --- | --- | --- |
   | NQ (Nasdaq-100) | `HYPERLIQUID_HIP3` `xyz:XYZ100` | `OKEX_SWAP` `US100-USDT-SWAP` | `GATE_IO_FUTURES` `NAS100_USDT` |
   | ES (S&P 500) | `HYPERLIQUID_HIP3` `xyz:SP500` | `OKEX_SWAP` `US500-USDT-SWAP` | `VARIATIONAL_SWAP` `US500-SWAP` |
   | YM (Dow) | `GATE_IO_FUTURES` `US30_USDT` | `VARIATIONAL_SWAP` `US30-SWAP` | `symbol_resolve "US30"` |
   | GC (gold), CL (oil) | `HYPERLIQUID_HIP3` `xyz:GOLD`, `xyz:CL` | `OKEX_SWAP` `XAU-USDT-SWAP` | `symbol_resolve` |

   On 2026-12-03 `xyz:XYZ100` and the `INDICES_OTC` `US100` chart printed the same session high and low within 3 points, so the perpetual is a close stand-in for the index CFD.

   Listings change: confirm a contract with `symbol_resolve` or `markets` (`symbolFilter`) before using it, and if it is gone, search `markets` for the index name (`US100`, `NAS100`, `US500`, `US30`) and take the most liquid row.
5. **No chart connector, or every rung refused:** pull the bars from any data source (a broker such as MT5, OpenMarket `points`) and draw the picture yourself with [`scripts/render_chart.py`](../scripts/render_chart.py) (step 5).
6. **No bars at all:** say which sources failed and why, give the levels as text, and mark the pictures `Not available`.

Every picture names its instrument in its caption. For a stand-in, also say which futures it stands for and why it was used, for example: *"Chart: xyz:XYZ100 (24-hour Nasdaq-100 contract) for NQ, because OpenMarket does not render CME charts. Prices differ from NQ by the basis; read the levels as places on the chart, not as NQ prices."* A proxy chart is location context. It does not prove a futures setup, sweep or SMT; any bias read from it is labeled `Proxy-based`.

## 3. Get the bars and compute the levels

- `chart_read` with `bars` reads the candles of the chart the trader has open (any market the chart shows, including `INDICES_OTC`), when their signed-in tab is open on that workspace.
- OpenMarket `points` reads crypto venues, including the index perpetuals above (`type: TRADE_SIDE_AGNOSTIC_AGG`). Ask for enough history to hold the previous trading day and the sessions (48h on 15m is usually enough).
- Run [`scripts/levels.py`](../scripts/levels.py) **once per timeframe you will shoot**, with that timeframe's bars. Pass the playbook's sessions (`"sessions": {"Asia": "20:00-00:00", "London": "02:00-05:00"}` in the playbook's time zone), the event markers, and for a trade the entry, stop, target and exit. Its `levels` are what you quote; its `drawings` are ready for `chart_drawing_add`; its `gaps` say what the bars could not support.
- Keep the higher timeframe clean: on 1H/4H/Daily draw only HTF marks (previous day or week, HTF FVGs); put session boxes and small FVGs on the entry timeframe.

## 4. Draw and shoot on OpenMarket

1. `chart_create` with `scratch: true`, the rung's `exchange` and `symbol`, and the timeframe. Use one scratch chart per timeframe. Keep each `url` for the reply.
2. `chart_drawing_add` for every item in `drawings`. If one is refused, fix the field the error names once. Known quirks: `HorizontalRay` wants two anchors although its schema lists one (levels.py uses a flat `TrendLine` instead); `ArrowMarker` takes no text.
3. `chart_screenshot` after all drawings, never between them. Three renders per 30 seconds: on `RATE_LIMITED` wait `retryAfterMs` and try once.
4. A screenshot shows about the newest 200 bars, and `chart_view` only moves an open browser tab. So pick the interval that puts what matters in view: 5m or 15m for the session, 1H or 4H for context, and for an older trade the smallest interval whose 200 bars reach back before its entry.
5. Look at every picture before sending it: right instrument, labels readable, marks where the numbers say, nothing implying a trade the grade does not allow. Fix and reshoot at most once.

## 5. The fallback picture

With bars but no chart that renders:

```
python scripts/levels.py input.json --output levels.json
python scripts/render_chart.py input.json levels.json --output chart.png --title "NQ via xyz:XYZ100 15m, 2026-12-03"
```

Use `.png` (Pillow) wherever possible; `.svg` only where Pillow is missing. Present it as in step 6 and caption it like a screenshot.

## 6. Put the pictures in the reply

`chart_screenshot` returns the PNG inside the tool result. Some apps show it there, but the reply itself cannot point at it, and in the Claude web and phone apps the image never becomes a file. So every picture must reach the chat as an image **file** you present or attach. Do this for each picture, by where you run:

| Where | How the picture reaches the chat |
| --- | --- |
| Claude Code, Cowork (the result names a saved file, such as `.../tool-results/...png`) | Copy that PNG into the outputs folder with a clear name (`nq-15m-levels.png`) and attach or present it. |
| Claude web or phone app with code execution | Get the same chart's bars (`points`, or `chart_read`), run `levels.py`, then `render_chart.py ... --output nq-15m.png` (needs Pillow, which the sandbox has) into the outputs folder, and present the PNG file. The screenshot stays in the tool call as the live-chart view; the rendered PNG is the picture in the reply. |
| No code execution | Say that the picture is in the expanded chart step above, and give the live chart link. |

Never tell the trader that a picture cannot be shown before trying the row that fits. Never paste base64 into the reply.

For each picture: the image file, a one-line caption (instrument or proxy and why, timeframe, data time), what the trader should notice in it (one or two lines that point at the drawn marks), and the live chart link (`openmarket.xyz/chart/<id>`) so the trader can open it. Report anything that failed in the evidence gaps, with the rung that finally worked.
