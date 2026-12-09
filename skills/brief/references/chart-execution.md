# Briefing chart execution

Run this for every Ready briefing, including Default and Compact. News research may run concurrently. Chart evidence decides chart marks and setup readiness.

For an explicitly synthetic replay, use its designated journal and chart inputs only. Preserve the mark, instrument, cutoff and image checks. Mark actual market connectors and OpenMarket readback N/A with the reason. A rendered synthetic chart tests legibility and evidence handling, while the live MCP delivery receipt remains untested.

## 1. Lock the briefing inputs

- Read the confirmed active playbook in Notion or Markdown, including its version, instruments, relevant timeframes, setup gates, risk and pre-session marks. If the journal uses an explicitly designated active model page instead of a Playbooks database, use that page and its linked operating rules. If identity or version is unresolved, return to setup. Never fill gaps from an example or a retired model.
- Use an explicitly requested instrument first. With chart attachments, use the exact instruments, venues, feeds and timeframes visible in them. Compare any request/attachment conflict before drawing. Never substitute contracts, CFDs or feeds silently. With neither, use the playbook's primary execution instrument and correlated reference markets.
- For the approved LCP configuration, use the OpenMarket workspace named `Futures` if its pane is the intended CME NQ chart. Use the actual pane instrument, e.g. `CME:NQ1!`, and keep ES for comparison. Treat a named delivery contract and a continuous chart as different instruments. A requested or supplied chart has priority over this default.
- Freeze the session date, timezone and evidence cutoff. Require the playbook's bias, location and proof timeframes when specified. For LCP those are Daily, 4H and M5. M1 can refine a proven setup. Use the attached timeframe too. Keep this identity and cutoff in all drawing plans, captions and the provider record.

## 2. Check every relevant MCP

Inventory the current session's installed and callable connectors before drafting. For **each** available chart, broker or relevant market-data MCP, make one useful read-only check for the requested market or its stated context. Include OpenMarket, MT5, cTrader, TradingView and Alpaca when exposed, plus any other relevant provider. Check Notion when it holds the active playbook. Continue after a success until each relevant provider has a result. Skip unrelated connectors and write/order endpoints.

| Provider | First check | Evidence it can supply |
|---|---|---|
| OpenMarket | List/show the requested workspace and verify its pane. Check candle and PNG access independently. | Chart identity, exact same-market bars when permitted, native drawings and chart images |
| MT5/cTrader | Find the exact broker symbol and read the required historical bars or a supported chart image. | Technical evidence for that symbol/feed only |
| TradingView or another chart MCP | Resolve the exact venue, symbol and interval. Read chart data or capture if allowed. | Technical evidence for the resolved chart only |
| Alpaca | Request relevant supported bars/snapshots and record feed/time. | Stock/ETF/cross-market context for futures; exact evidence only when the requested instrument itself matches |
| Notion | Open the designated active playbook or model. | Strategy authority, not market prices |

Keep a provider record with `passed / blocked / unavailable`, exact instrument, timeframe, observed time or reason. When no relevant tool is exposed for a provider, mark it `unavailable`. When an exposed tool was never tried, mark it `not checked` and the run incomplete. A listing or screenshot on another instrument does not satisfy the exact-market check. Respect license restrictions.

## 3. Draw, read back and capture

1. Use exact-market evidence first. For each mark record label, venue/symbol, timeframe, source, timestamp, price or zone bounds and `observed` or `conditional`. Compute candidates with [levels.py](../../../scripts/levels.py) where applicable. Pass playbook sessions explicitly. Filter out generic sessions, FVGs and other defaults the playbook did not request or support. Freeze the mark list before drawing. Interpret, grade and name setups using only the active playbook.
2. Draw on the approved original OpenMarket pane when it matches the evidence. Named-workspace approval allows adding briefing marks there. Otherwise use a scratch workspace. List the drawings first and reuse identical briefing marks for the same instrument, timeframe, session and anchors. Use stable labels. Leave the trader's existing drawings intact. Wait for write results and verify pane identity, drawing IDs, prices and bounds by reading back the chart before every capture.
3. Use a horizontal line for observed liquidity/swing levels and a readable box for a supported entry area. Conditional boxes and paths are dashed or labeled `Conditional — no entry yet`. With incomplete gates, keep confirmed reference levels and clearly supported conditional zones. Do not plot fabricated targets, stops or executable entries. For LCP require the ordered liquidity event, observable M5 proof and subsequent pullback. Optional ICT observations remain research unless the playbook says otherwise.
4. Take the OpenMarket PNG after drawing. Inspect the returned image for the symbol, timeframe, visible marks and readable axes. A successful drawing write and a successful screenshot are separate checks. Retry a transient tool error using its guidance; a license refusal goes directly to the permitted chart ladder.
5. If the target cannot be captured, preserve any verified drawing on it and follow the [chart ladder](../../../shared/chart-pack.md#2-pick-the-instrument-the-chart-ladder). For Nasdaq-100, try the allowed `INDICES_OTC US100` chart when its own bars and PNG are accessible. Then resolve and test `HYPERLIQUID_HIP3:xyz:XYZ100`, `OKEX_SWAP:US100-USDT-SWAP` and `GATE_IO_FUTURES:NAS100_USDT` in order until one has its own bars, verified drawings and picture. Use that instrument's own marks and identify its venue and contract type. A rendered stand-in cannot establish CME levels, Daily direction, SMT or entry permission. Do not use ETF charts as Nasdaq-100 execution charts.
6. Follow [image delivery](../../../shared/chart-pack.md#6-put-the-pictures-in-the-reply) on the current ChatGPT or Claude surface. Keep native capture separate from visible delivery. If the trader supplied a usable chart image, return an annotated copy whenever an editor is available. Preserve candles, axes, time, symbol and earlier marks. When a verified exact-market image is available from another provider, deliver it alongside any OpenMarket context picture with its source. Use [render_chart.py](../../../scripts/render_chart.py) for a `Rendered from bars` fallback only if the request allows it. Embed the images in the Annotated charts bullet, before any optional Full analysis.

## 4. Finish with the chart receipt

Verify the same receipt in every mode. In Default and Compact, keep the receipt internal and surface only material gaps and image identification in the chart bullet. In Full, report `Playbook | Exact instrument and timeframe evidence | MCP attempts | OpenMarket drawings verified | Inline images delivered | Chart status`. Include the actual venue, symbol, timeframe and data time beside each image.

- `PASS`: the required chart inputs and expected original annotations are verified, relevant MCP checks are accounted for, required OpenMarket drawings are read back, and the required chart images are visible in chat. A blocked CME native screenshot is compatible with PASS only when equivalent exact-market visual evidence is delivered via an authorized source or the supplied original image, and the OpenMarket drawing requirement was met.
- `PARTIAL`: at least one usable image or verified drawing is present, but a required check, exact-market input, drawing, original annotation or inline image is missing. A stand-in without exact-market chart evidence is PARTIAL at best.
- `BLOCKED`: neither usable images nor verified drawings are available. If there is no image, explicitly mark `Visual briefing incomplete` and state which action failed. Market context may still be given under that status. Keep setup readiness unassessed when evidence is missing.

When code execution is available, pass the actual JSON receipt to [check_brief_chart.py](../../../scripts/check_brief_chart.py). Otherwise apply the checklist above. Verify the chart, marks and inline attachment before setting the flags. Record one chart row per instrument and timeframe. Use the same interval spelling in each row and in `required_timeframes`. An annotated attachment also needs its `original_ref` and `annotated: true`, after inspecting the image.

```json
{
  "execution_instrument": "CME:NQ1!",
  "required_timeframes": ["1d", "4h", "5m"],
  "providers": {
    "openmarket": {"status": "blocked", "detail": "CME PNG license; XYZ100 capture checked"},
    "mt5": {"status": "unavailable", "detail": "No connector in this session"},
    "ctrader": {"status": "unavailable", "detail": "No connector in this session"},
    "tradingview": {"status": "unavailable", "detail": "No connector in this session"},
    "alpaca": {"status": "passed", "detail": "QQQ IEX snapshot for context"},
    "notion": {"status": "passed", "detail": "Active LCP page read"}
  },
  "originals_required": [],
  "charts": [
    {"instrument": "HYPERLIQUID_HIP3:xyz:XYZ100", "timeframe": "5m",
     "openmarket_readback": true, "inline_verified": true}
  ]
}
```

The sample is PARTIAL because it shows only a stand-in. Add every other relevant discovered provider to `providers`. Record a missing provider as unavailable with the reason.

Use one receipt per execution instrument. Omitted `mode` means live. Only an explicitly synthetic replay may set `mode` to `synthetic` and name a nonempty `fixture_id`. Omit live providers and OpenMarket readback in that mode. Each required timeframe needs an exact-symbol image with `inline_verified`, `annotated` and `marks_verified` all true on that same row. Set the last flag only after comparing the visible marks with the fixture bars and playbook. A complete replay returns `SYNTHETIC_PASS`. It never verifies live delivery.
