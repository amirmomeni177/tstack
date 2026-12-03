---
name: brief
description: Chart-first, evidence-led intraday briefing before a session, built on the trader's own playbook from their journal (with full ICT Models B/A rules for NQ, ES and YM), with a combined Reuters/primary, News Corp, Bloomberg/FT and cross-asset research stack, event risk, setup grades and a Market Now card. Never invents levels or confirmations. Use for /tstack:brief, "daily briefing", "premarket brief" or "brief me for the session"; do not run on a schedule.
argument-hint: "[session] [chart screenshots, levels, notes]"
---

## Output language

Reply in the trader's language as set in [trader settings](../../shared/journal-schema.md#trader-settings); without a setting, use the language the trader writes in. Keep market terms, tickers, identifiers, code and source quotations as written.

# Brief

## Invocation

Run this skill only when the user asks for a briefing: `/tstack:brief` in Claude Code, or "daily briefing", "premarket brief" or "brief me" in the Claude apps. Do not schedule it.

Example:

```text
/tstack:brief
Build today's NQ, ES, and YM briefing. Here are the Daily, 4H, 15m, and M5 screenshots, plus PDH/PDL and overnight-range levels.
```

If the user sends only the skill name, build the news and cross-asset sections from reliable public data and mark chart-dependent sections as `Not provided`. Do not ask unnecessary questions. Keep the same report structure on the computer, phone and web; adapt only to the tools and evidence actually available in that session.

## The trader's playbook comes first

Load the trader's active playbook as in [load the active playbook](../../shared/playbook-loading.md) before any setup analysis. The setup, grading and risk sections below (from Chart-first HTF hierarchy through Scenarios and risk control) are written for the ICT Models B/A playbook. When the active playbook is different, keep everything else in this skill (research stack, Big Picture, cross-asset checks, event risk, presentation, Market Now card, AI Research Check) and replace those sections with the playbook's own timeframes, bias rules, setup checklist, grading, risk and pre-session routine. Name the playbook and version in the session card. Never mix rules from two playbooks. With no playbook, give the research and context, mark setup readiness `Not assessed — no playbook`, and offer the `setup` skill.

## Purpose and output style

Produce a decision-focused, mobile-friendly briefing that complements the user's analysis rather than narrating every candle. Focus on Weekly/Daily bias, regime, market causality, institutional narrative, leaders/laggards, multi-day changes, and forward scenarios. Write the fundamental section like an independent financial journalist: compare sources, separate fact from interpretation, challenge the dominant narrative, explain what the market appears to price and may be mispricing, and identify evidence that could change the view.

Make the outlook forward-aware, with clear horizons, drivers, confirmation, and invalidation. Give an actionable, signal-style directional read through the Market Now card, while distinguishing market direction from entry readiness. Never present a prediction as certain or bypass the model gate. Deliver the briefing directly in chat; journal creation and export are outside this skill.

Use the user-approved Option B presentation. Read [Briefing Presentation](references/briefing-presentation.md) before rendering any briefing: preserve every field in **YOUR SESSION AT A GLANCE**, combine market state and overnight/today's narrative into one compact reporter-style **THE BIG PICTURE**, and use purposeful stickers, bold highlights, and compact tables throughout. Presentation changes never change the evidence, grade, risk, or trade permission.

### Full research, easy reading — default reader contract

Every manual invocation produces the Full Briefing unless the user explicitly asks for a compact report. The combined research hierarchy below is mandatory on every manually invoked Full Briefing; never select a single publisher bundle as a fallback mode. The reader should not need to request the missing research or open source articles to understand the story. Lead with the session card, Market Now, and The Big Picture; place the detailed source/freshness ledger at the end, with citations beside material claims throughout.

- Keep verdict cards, calendar, cross-asset readings, HTF map, grade, risk and final check compact, while retaining all required fields and consequential gaps.
- Give the causal explanation room to breathe: what changed overnight/today, which news or data matters, how rates/USD/earnings/valuation transmit it, and why NQ/ES/YM respond differently. Explain jargon at first use when it affects understanding.
- Explicitly assess technology/semiconductor/mega-cap leadership and breadth: whether it leads, lags or disagrees with the wider market, the supported explanation, and the implication for NQ. Unknown remains Unknown; do not invent a tech driver to complete the story.
- State an independent directional lean with its reason, horizon, confidence and strongest counter-case. Separate this macro/news lean from the Daily chart bias and entry readiness. Missing entry confirmation can mean No Trade while a supported directional view remains useful.
- Do not require a historical analogy, long-term forecast, named columnist or a fixed article count when relevant readable evidence is absent. Preserve the research attempts and disclose material gaps; do not pad the report with repeated headlines, licensing rosters, source-by-source summaries or process narration.

The user's desire for easy reading is a presentation preference, not tired mode. Activate the five-bullet tired-mode override only when the user explicitly says they are tired, overloaded or unable to focus; never use it merely because they want a readable big picture.

## Market Now — actionable directional card

Immediately after YOUR SESSION AT A GLANCE and before THE BIG PICTURE, show a compact `📡 MARKET NOW` card in both Full and Compact briefings. Preserve the full research and the forward outlook; this card makes the result immediately usable rather than replacing analysis.

- `State:` choose one: `🟩 Clear Long`, `🟥 Clear Short`, `🟨 Mixed`, or `⛔ No Trade`. Clear Long/Short requires a complete, currently verified Model B or Model A setup, no active veto, and a supported invalidation/target. A directional lean with incomplete entry evidence is Mixed or No Trade, with the lean stated separately.
- `Doing now:` one concrete sentence describing the observed behavior of the actual chart instrument, with source timestamp. If only an older screenshot is available, say `At the screenshot time` and state that current futures/CFD behavior is unverified; fresh ETF data cannot refresh its technical state.
- `Best market + model:` select one instrument and Model B first; use Model A only after its full reversal gate. Say unconfirmed when comparison evidence is insufficient.
- `Expected next move:` one preferred, falsifiable path for the current session, naming the next verified liquidity objective and the condition that keeps the path valid. Use `I favor X while Y holds`; never `X will definitely happen`. If the draw is unclear, say `Unresolved — wait for confirmation`.
- `Action:` use `Ready — complete setup`, `Wait for [specific confirmation]`, or `No Trade`. When ready, show the verified entry zone/trigger, structural invalidation, first realistic target, grade and recommended risk. Otherwise risk is 0%; do not invent numeric levels to fill the card.
- `Flips / cancels if:` one concrete evidence-backed invalidation or cancellation condition, followed by the next relevant event in ET and local time.

Keep the card to at most six short lines. Favor a single best path and one failure condition, not equally weighted alternatives. Mark the same levels and conditional route on the user's annotated picture. Keep Daily bias, current intraday behavior, forecast confidence and execution permission distinct. The card does not authorize orders or account changes.

## Chart pack — mandatory

Every briefing shows its points on charts. Follow [the chart pack](../../shared/chart-pack.md): read what the playbook wants marked, open the charts with the chart connector (OpenMarket) on the playbook's timeframes, draw the levels, zones, session ranges and the day's key releases, take screenshots and put them in the reply next to the section they support. Do not give up on the first refusal: CME futures do not render on OpenMarket, so use the 24-hour index contract for the same market from the chart ladder and say which one and why. Only when every rung fails, give the levels as text and name each failure in Data Gaps.

- Shoot at least the playbook's bias timeframe and its session or entry timeframe (by default 1H and 15m). Each picture gets a caption: instrument or stand-in and why, timeframe, data time, and one or two lines on what to notice.
- Draw only levels the bars or a named source support; [`levels.py`](../../scripts/levels.py) computes them. Solid lines for observed levels, dashed for session references; scenario paths are described in text, not drawn as if confirmed.
- A stand-in chart is location context: it does not prove a futures sweep, SMT or entry. Label any bias read from it `Proxy-based`.
- Every picture reaches the chat as an image file, never only inside the tool call: in Claude Code or Cowork copy the screenshot's saved PNG to the outputs; in the web or phone app render the same bars to PNG with [`render_chart.py`](../../scripts/render_chart.py) and present it ([chart pack step 6](../../shared/chart-pack.md#6-put-the-pictures-in-the-reply)).

### Annotating the trader's own pictures

When the trader sends chart pictures, also return annotated copies of those same pictures in both Full and Compact modes, alongside the chart pack.

- Mark evidence-backed liquidity levels, HTF swings, visible FVG/IFVG/Order Block zones, and setup invalidation/targets when their locations are actually established. Label exact prices only when readable or otherwise verified for the same instrument. Never invent missing PDH/PDL, overnight levels, zones, stops or targets.
- Check and display the playbook's setups in its own order. Distinguish confirmed chart evidence from conditional paths: solid marks for observed levels, dashed arrows/zones for hypothetical scenarios. Label incomplete setups `Conditional — No trade yet`; when no setup qualifies, label the picture `No qualified setup — No Trade` and show only supported reference levels and the missing confirmation.
- Preserve the original candles, axes, symbols, timeframes, timestamps and existing annotations. Never transfer levels between CFDs, cash indices and futures without a verified mapping. Use a compact legend: green bullish scenario, red bearish scenario, yellow caution, blue reference level.
- If image editing is unavailable, say so and rely on the chart pack pictures; do not claim that an annotated image was produced.

## Responsibilities

- The user owns the live intraday tape, M1/M5 details, entry timing, and updates to intraday levels.
- The skill owns Weekly/Daily context, 4H regime, macro/news synthesis, institutional narrative, cross-asset confirmation, leaders/laggards, event risk, 1–5 day scenarios, and evidence-backed behavioral reminders.
- A normal input may be one screenshot of a chart or trade plus 2–5 lines of rough context. Extract visible timestamps, symbols, timeframes, structure, and annotations; research the remaining public context.
- Do not ask the user for data that can be recovered from the web, Alpaca, official calendars, or screenshots. Put only genuinely unrecoverable evidence in Data Gaps.
- Keep microstructure analysis to a short readiness gate unless the user asks for a detailed M1/M5 review or a completed trade needs an execution audit.

## Journal integration

A briefing is analysis only. It reads the trader's journal when one is connected (see Notion Coach Memory below) and never writes to it unless the trader asks to save or lock it.

- When the trader asks to save, find or create the matching session in the journal described in [the journal schema](../../shared/journal-schema.md) and store the briefing on that Session record. Never create a Trade to hold a briefing.
- Risk per grade comes only from the trader's playbook. This skill has no default risk.
- A later `/tstack:trade` review of the same session reads this briefing as the pre-session prediction. Keep its timestamp.
- Never treat QQQ/SPY/DIA or another stock proxy as NQ/ES/YM technical evidence. Proxies belong only in labeled cross-market context.
- If futures evidence is absent, still render every Full Briefing section with explicit data-gap labels and `No Trade`; do not substitute a shorter report.

## Tone and terminology

- Write human-facing explanations in the trader's language, directly and coach-like.
- Market-heavy lines may keep English market terms for readability.
- Keep names and terms such as S&P 500, NQ, ES, YM, BTC, ETH, CPI, NFP, FOMC, DXY, VIX, FVG, IFVG, Order Block, CISD, MSS, SMT, BOS, CHoCH, and Leader/Laggard unchanged.
- Do not teach generic ICT, add motivational filler, or include decorative analysis.
- Provide a concise signal-style directional read with the Market Now card. Complete model confirmation is required for Clear Long/Short readiness; use Mixed or No Trade when evidence is incomplete. Never promise a future move.

## Inputs and defaults

### User inputs

- Date and session under review.
- One chart/trade screenshot and a few lines of rough context are enough. If Daily/Weekly evidence is absent from the image, retrieve it from a connected source when possible; otherwise state the gap.
- The user's HTF narrative, if provided.
- Visible levels and annotations: PDH, PDL, PWH, PWL, ONH, ONL, BSL, SSL, HTF swing, and Daily invalidation.
- Risk constraints, open positions, or trade-count limits, if provided.

### Briefing defaults

- Default report timezone: use the timezone in [trader settings](../../shared/journal-schema.md#trader-settings) or the conversation; if none is known, ask once and use `America/New_York` until answered. Show the corresponding ET time.
- Use the actual observation cutoff; do not label an older screenshot or an assumed morning time as the current time.
- Overnight window: previous US cash close to briefing generation time. State the comparison basis for each move.
- Primary markets: NQ, ES, and YM.
- Minimum cross-market context: US 2Y, US 10Y, DXY, VIX, BTC, ETH, Gold, WTI, and major Asia/Europe indices.

State the timezone assumption in the report header. Apply DST using the named timezone, not a fixed offset.

## Evidence discipline

Classify every observation as one of:

1. `Trader-reported`: explicitly stated by the user.
2. `Chart-observed`: directly visible in a screenshot.
3. `Interpretation`: an evidence-based analytical conclusion.

When evidence is insufficient, use only one of these labels:

- `Not provided`
- `Not clear`
- `Cannot verify from screenshot`
- `Insufficient evidence`
- `No chart evidence provided`

Never invent an entry, stop, target, R, SMT, sweep, CISD, MSS, structure shift, emotional state, trade permission, or news catalyst. User screenshots are the primary technical evidence. First form an independent view, then compare it with the user's conclusion and state any disagreement directly.

## Data sources

### Mandatory combined research hierarchy — every manual Full Briefing

Read and apply [Research Stack](references/research-stack.md) before research and again at the AI Research Check. Complete these passes in this fixed order; the user never needs to repeat the source list:

1. **Reuters + official/primary:** establish hard facts, breaking events, calendars and event times. Primary records settle factual disputes; Reuters establishes timely reporting, not chart bias.
2. **Full News Corp bundle:** deliberately check WSJ, Barron's, MarketWatch, IBD and relevant other News Corp titles when retrievable. Cover U.S. market/tape, rates/Fed, sectors/leadership and institutional context. Multiple outlets in this family are not independent confirmations.
3. **Bloomberg + FT challenge:** deliberately check both, test the emerging thesis and search for mispricing, financing/accounting weaknesses and global structural risks. A reasoned confirmation after challenge is valid; do not manufacture disagreement.
4. **Cross-asset verification:** test U.S. 2Y/10Y yields, DXY, direct VIX, oil, gold, BTC/ETH, major Asia/Europe/global indices and the actual NQ/ES/YM charts when provided or retrievable. Record timestamp, feed/delay and comparison basis; stock/ETF proxies cannot establish futures structure.
5. **One independent synthesis:** weight facts, mechanisms, counter-evidence and observed prices; form one causal narrative and conditional verdict. Never publish source-by-source summaries or decide by outlet vote count.

Do not omit Reuters, any retrievable core News Corp outlet, either retrievable Bloomberg/FT challenge pass or an available cross-asset check. Complete every remaining pass when a source is inaccessible; mark only that missing family/component and its actual reason in the Research Stack/source ledger. No silent switch to News Corp-only or outside-desk-only research. An unattempted layer is incomplete, not Unavailable; finish accessible work before ending.

These research roles do not reorder trading authority: the timestamped actual instrument chart determines Daily bias, 4H context and model proof. Capture supplied charts at intake and keep them available for pass 4. Read-only Alpaca IEX/SIP, structured financial data and other credible desks supplement the required passes within their evidence roles; they cannot replace or mark an inaccessible named family as completed. Primary fact checks apply throughout. Delayed Nasdaq/FMP data cannot override live context or Daily chart authority. An announced partnership does not establish current article access.

Place a short **Research Stack** line/card immediately before the detailed source/freshness ledger, showing completed, partial and unavailable layers/components as specified in the reference. Missing publisher access does not cancel the other layers or the supported market outlook; missing setup proof retains No Trade and 0% risk.

### Verified source tiers (reviewed 2026-09-28)

Use these tiers as provenance and access labels, not as a promise that every source is available in the current session. Recheck access and article timestamps on every run.

- OpenAI's public announcements do not establish that every partnership is a paid license, covers every article or archive, or is callable in this session. No public exhaustive ledger of all commercial contracts was found. Describe the list below as **publicly announced partnerships and financial data listings**, not as every paid source OpenAI has.
- Mark each source during a run as `Partner announced`, `Tool available`, `Opened/read`, `Headline/snippet only`, or `Unavailable`. Only content actually opened or returned by a connected tool may support a substantive claim. A partnership announcement alone does not prove article access.
- Use ordinary authorized web access. Do not bypass a paywall, reuse credentials, or reconstruct unseen article text. Attribute accessible summaries/excerpts; label headline-only evidence and cross-check important facts independently.

#### Tier 1 — OpenAI-announced publisher and media partnerships

OpenAI's published roster names: **Associated Press (AP), Axel Springer, Axios, Condé Nast, Dotdash Meredith, Financial Times (FT), Future, GEDI, Hearst, Le Monde, News Corp, Prisa Media, Reuters, The Atlantic, TIME, and Vox Media**. Later OpenAI announcements add **Schibsted Media, Guardian Media Group, The Washington Post, Grupo Folha, and Grupo UOL**. The announced scope differs by partner; do not label the full roster a set of paid full-text licenses.

Examples explicitly named in partnership announcements include:

- **News Corp:** The Wall Street Journal (WSJ), Barron's, MarketWatch, Investor's Business Daily (IBD), FN, New York Post, The Times, The Sunday Times, The Sun, The Australian, and other named mastheads. OpenAI's announcement describes access to current and archived content from named publications; it excludes other News Corp businesses.
- **Axel Springer:** POLITICO, Business Insider, BILD, and WELT; the announcement describes selected summaries, including otherwise paid content, with attribution and links.
- **Condé Nast:** WIRED, The New Yorker, Vogue, Vanity Fair, GQ, Bon Appétit, and other named brands.
- **Vox Media:** Vox, The Verge, Eater, New York Magazine, The Cut, Vulture, and SB Nation.
- **GEDI:** La Repubblica and La Stampa. **Schibsted:** VG, Aftenposten, Aftonbladet, and Svenska Dagbladet. **Guardian Media Group:** The Guardian. **Grupo Folha / Grupo UOL:** Folha de S.Paulo and UOL.
- Other publisher organizations above are confirmed partners, but their precise titles and rights must be taken from the applicable announcement or source itself; do not expand a parent-company list by assumption.

#### Tier 2 — Financial Services partner data (product-gated)

OpenAI's **Financial Services Terms**, updated 2026-09-16, list these Partner Data sources and scopes:

| Provider | Listed data / access note |
|---|---|
| Fiscal AI | Company financials, fundamentals, ratios, and operating metrics |
| Quartr | Earnings-call transcripts, investor presentations, and company filings |
| PitchBook | Private-company profiles and financing activity |
| Nasdaq | U.S. equity pricing and market data supplied through FMP; Nasdaq Basic/NLS Plus data is delayed at least 15 minutes |
| LSEG / Reuters News | Financial and business news; Reuters Ready News is restricted to eligible professional users at U.S.-based financial firms |
| Financial Modeling Prep (FMP) | U.S. equity pricing and market data |
| Crunchbase | Private-company profiles and funding data |
| Daloopa | Financial statements and selected company metrics; 24-hour delay |

These listings apply to OpenAI Financial Services / financial plugins subject to their terms and account or workspace access. They are **not evidence that those feeds are enabled in an ordinary session**. Verify source timestamp, delay, and entitlement before use.

**Alpaca is a separate connected data provider, not one of the OpenAI Financial Services partners listed above.** Use its read-only market-data tools only when callable. If SIP access is denied, try an available feed such as IEX and label it; do not imply SIP coverage. Alpaca stock/ETF proxies such as QQQ, SPY, and DIA are cross-market context only, never futures technical evidence or proof of NQ/ES/YM SMT. They are not the cash VIX index, Treasury yields, DXY, or spot oil.

#### Tier 3 — Independent newsroom research and web-visible reporting

Use WSJ, Bloomberg, Reuters, FT, Barron's, MarketWatch, AP, CNBC, and other reputable desks for reporting and analysis only when the relevant item is actually searchable/readable in the current session. Partner status does not unlock a publisher's paywall. Treat Reuters web reporting separately from the LSEG / Reuters Ready News financial feed. Bloomberg and CNBC are not in the OpenAI publisher roster cited above; do not describe them as OpenAI-licensed sources without a current primary announcement.

#### Tier 4 — Primary market data, official releases, and user charts

Prefer official sources for scheduled data and facts: Cboe for the cash VIX index; CME/ICE and the relevant exchange for listed-market data; U.S. Treasury/FRED for rates; Federal Reserve, BEA, BLS, EIA, and other responsible agencies for releases. Use the user's NQ/ES/YM/VIX charts as the primary technical evidence. If any instrument or required timeframe is absent, state the gap; never replace futures structure with QQQ/SPY/DIA.

Official references checked for this roster: [OpenAI publisher-partner overview](https://openai.com/index/partnering-with-axios-expands-openai-work-with-the-news-industry/), [News Corp announcement](https://openai.com/index/news-corp-and-openai-sign-landmark-multi-year-global-partnership/), [Financial Services Terms](https://openai.com/policies/financial-services-terms/), [Financial Services product announcement](https://openai.com/index/introducing-chatgpt-financial-services/), [Schibsted](https://openai.com/index/openai-partners-with-schibsted-media-group/), [Guardian Media Group](https://openai.com/index/openai-and-guardian-media-group-launch-content-partnership/), [The Washington Post](https://openai.com/global-affairs/the-washington-post-partners-with-openai/), and [Grupo Folha / UOL](https://openai.com/index/grupo-folha-grupo-uol-partnership/). Recheck the access and freshness of sources actually used in each briefing. Refresh the partnership roster only when its status is relevant to a source-access question; licensing research is not a daily briefing requirement. The review date is not a permanent access guarantee.

For the current date or a real historical date, check the web before building the narrative.

### Alpaca — required reasoning input, optional report output

For every current briefing, if the Alpaca connector is available and connected, use its read-only market data before reaching conclusions:

- At minimum, retrieve the market clock and snapshots for `QQQ`, `SPY`, and `DIA` to cover Nasdaq, S&P 500, and Dow proxy context.
- When needed to determine context or relative strength, retrieve suitable recent Daily and intraday bars. Choose the timeframe to fit the briefing and avoid unnecessarily large retrievals.
- After the minimum set, formulate a specific analytical question for each material uncertainty. Examples: Is weakness coming from semiconductors? Does mega-cap leadership confirm the move? Does breadth diverge from index levels? Are duration-sensitive assets sending a different message? Does crypto or sector ETF behavior confirm risk appetite?
- To answer the question, select any relevant symbol supported by Alpaca and retrieve its snapshot or bars. Possible examples, not a required list: `SMH` / `SOXX` and semiconductor leaders for NQ; `RSP` / `IWM` and sector ETFs for breadth; mega-cap stocks for leadership; `TLT` / `IEF` for duration proxies; `VIXY` / `UVXY` for volatility-product context; and crypto or commodity ETFs for risk context.
- Keep any additional selection hypothesis-driven: state what you want to confirm or falsify before retrieval, choose the smallest useful set, and stop when the question is answered. Do not perform market-wide scans, collect symbols, or repeat requests without an analytical question.
- Normally inspect no more than 5 additional symbols. Exceed this limit only when a specific catalyst or divergence needs more evidence, and retain the reason in the analysis.
- This requirement is for **use in reasoning**, not mandatory display in the report. A section, table, quoted price, or Alpaca mention is optional.
- Show Alpaca data in the relevant report section only when it materially confirms, contradicts, or clarifies the narrative. If shown, state symbol, feed, and timestamp.
- Use Alpaca only for read-only market data. Orders, draft trades, trading permissions, and account changes are prohibited.
- QQQ/SPY/DIA are equity proxies and cross-market context only. Do not use them to infer NQ/ES/YM Daily bias, SMT, sweep, CISD/MSS, IFVG/OB, or setup permission.
- Do not treat the cash VIX index as equivalent to VIXY or UVXY. If Alpaca does not support the `VIX` symbol, obtain VIX from Cboe or another reliable direct source. `VIXY` / `UVXY` are VIX-futures products and only secondary evidence. Explicitly label the exact proxy symbol.
- If the connector is unavailable or retrieval fails, do not stop the briefing. Continue with other sources and mention the gap only when it affects the conclusion.

### Newsroom research — required

For each current briefing, execute the mandatory combined hierarchy and Research Stack reference in order. Reuters/primary facts precede the full News Corp pass, Bloomberg/FT challenge, cross-asset verification and independent synthesis. The user does not need to name sources. One query or one market wrap is not enough; optional voice selection never makes a required family optional.

For writer selection, causal mapping, and linking the day's news to month- and year-scale horizons, read and apply [Big-Picture Desk](references/big-picture-desk.md) in full.

#### Breaking-news pass — first

- Search or retrieve current Reuters coverage across the relevant market, macro, policy, energy, and geopolitical topics. Use an eligible LSEG/Reuters feed only when it is callable in this session; otherwise use retrievable Reuters web reporting or the next credible current desk.
- Record publication/update time, event time when available, what is confirmed, and what remains an interpretation. Check official releases for material facts. Do not call a headline the cause of a price move without timing and price evidence.
- Use this scan to identify the day's active questions before slower editorial research. If Reuters is unavailable after an actual attempt, retain official/primary facts, continue every remaining layer and always mark Reuters unavailable in Research Stack/source ledger; explain its confidence impact only when consequential.

#### Full News Corp bundle pass — second

Build a topic map from the breaking scan and run separate searches on `wsj.com`:

1. `Markets / live coverage / market wrap`: what was priced overnight and this week?
2. `Economy / Federal Reserve / Treasury / rates`: growth, inflation, labor, policy path, issuance, and the yield curve.
3. `Technology / semiconductors / mega-cap / earnings`: NQ-specific drivers and concentration/leadership risk.
4. `Global / China / Europe / Japan / geopolitics / energy`: how external events transmit through yields, USD, commodities, and risk appetite.
5. `Heard on the Street / analysis / archive`: valuation, positioning, second-order effects, historical analogies, and counter-theses, only when relevant to the day's question.

Search at least four relevant lanes, then examine in depth the 3–6 readable articles or live items with the highest information gain. Deliberately check Barron's, MarketWatch and IBD as well as WSJ, plus other relevant retrievable News Corp titles. Track each core outlet's retrieved, headline-only or unavailable status. “Full bundle” means coverage of all core outlets and the relevant market questions, not an exhaustive archive or forced article quota. Continue each layer until two consecutive searches add no material insight, but this stop rule never skips the next mandatory family/pass. Shared ownership, syndication and repeated underlying reports are one evidence lineage, not independent confirmation. An announced partnership alone does not count as article access.

#### Bloomberg + FT challenge pass — third

Deliberately search both Bloomberg and FT for the same causal questions after the News Corp pass. Test the strongest counter-thesis, priced expectations/mispricing, financing/refinancing and accounting risks, and global structural constraints. Retain the material claim, mechanism, horizon, supporting evidence and falsifier in research notes. If one is inaccessible, use the other and all remaining layers while naming only the missing component; do not drop the challenge pass or mark both completed. Other credible desks can supplement but cannot impersonate Bloomberg/FT access.

#### Cross-asset verification pass — fourth

Apply the complete cross-asset checklist in Research Stack. Test confirmation and contradictions before final synthesis, including supplied actual NQ/ES/YM charts; timestamps and instrument identity govern what can be concluded. A checked but unconfirming asset is useful counter-evidence, not an unavailable source.

For each selected editorial item, record in reasoning its publication/update time, desk, main claim, evidence, implication, contradiction, and relevant horizon. Do not count the same headline repeated across multiple items as independent evidence.

#### Independent synthesis and cross-check — fifth

1. Cross-check hard facts such as data releases, Fed language, Treasury schedules, earnings, and inventory with official sources. Editorial analysis is a narrative lens, not a substitute for primary sources.
2. Use only articles whose headlines, timestamps, and retrievable content were actually seen. If only a snippet or headline was visible, label it `Headline/snippet only` and cross-check material conclusions with an official or independent source.
3. Extract editorial theses, disagreements, historical analogies, positioning concerns, and second-order effects; then test them against current charts, price, yields, USD, volatility, breadth, and leadership.
4. The skill owns the final judgment. If breaking reporting, premium analysis, and the tape tell different stories, make that disagreement visible, explain which evidence carries more weight, and state what would change the verdict.
5. Do not imitate one article or summarize publisher by publisher. Produce an independent synthesis.

Always record missing layers/components and retrieval quality in Research Stack/source ledger. In Data Gaps, expand only gaps that affected the verdict. Do not spend the main report explaining paywalls or access limitations; keep attention on usable insight.

Fact and narrative source priority:

1. Official sources: Federal Reserve, BLS, BEA, U.S. Department of Labor, U.S. Treasury, ECB, BoE, BoJ, Eurostat, ONS, SEC, EIA, IEA, and OPEC.
2. Exchanges and issuers: CME, ICE, Cboe, Nasdaq, NYSE, LME, and the official company or fund site.
3. Reporting roles: Reuters breaking facts → full News Corp market/institutional context → Bloomberg + FT challenge → cross-asset test → independent synthesis. AP and other credible desks supplement these passes. This is the required combined stack, not a menu of interchangeable publisher bundles.
4. Secondary calendars: Nasdaq Economic Calendar, Trading Economics, Investing, Econoday, and Forex Factory. Match releases against official sources when available.

Source rules:

- For each current number or news item, record a direct link, timestamp, timezone, unit, and comparison basis.
- For calendars, include Actual / Forecast / Previous / Revised Previous only when the source provides them.
- Do not mix delayed data with real-time data. Nasdaq/FMP data known to be delayed at least 15 minutes must never override live intraday context or the user's Daily chart bias.
- Do not interpret a headline without reading the article or a primary source.
- If an OpenAI product returns a cited summary or excerpt from WSJ or another paid publisher, use only the visible, attributed content. Do not assume full paywall access, bypass the paywall, or reconstruct missing text.
- When sources conflict, prefer the official source and the newer timestamp; disclose the disagreement.
- Include only events relevant to the user's session and assets.
- Do not state that a news item caused a move unless event timing and price action support that claim.

## Required workflow

### 1. Day Sync

- Establish the date, weekday, session, observation cutoff in the user's named timezone and the corresponding ET time.
- Check whether the market is open and whether there is a holiday.
- Retrieve today's and the next 24 hours' calendar. Briefly mention high-impact events over the next 5 days under Risks.
- Classify the session as `News-driven`, `Headline-driven`, `Technical-driven`, or `Mixed`.

### 2. Build the macro and overnight narrative independently

- Review growth, inflation, labor, central banks, yields, curve, USD, liquidity, and financial conditions.
- Keep Asia, Europe, and U.S. premarket separate.
- Do not mix the previous cash close, futures settlement, and 24-hour change.
- When evidence supports it, label the regime as Trend, Range, Expansion, Bullish Continuation, Bearish Continuation, Reversal, News-driven, Headline-driven, or Mixed.
- State the scalping stance as Aggressive, Selective, Defensive, No Trade, or Not enough information.
- Assess growth, inflation, policy path, rates, USD, volatility, liquidity, and equity leadership, then integrate the decision-relevant findings into **THE BIG PICTURE** alongside overnight and today's causal narrative. Keep remaining readings and consequential gaps in the dashboard/ledger; do not repeat a separate Market State Card.
- Treat precision as verified facts, clear timestamps, and falsifiable scenarios; do not present market direction as certain.
- Keep horizons separate: `Today / next session`, `1–5 trading days`, and `Weekly`. Do not turn an intraday move into Weekly bias without evidence.
- Evaluate each narrative using three prompts: `What changed`, `Why it matters`, and `What the market may be underpricing`.
- Build one base case and at least one alternative. Give probability ranges only when cross-asset evidence and the event path support them; avoid false precision.

### 3. Prioritize news and catalysts

Score each item:

| Component | Score |
|---|---:|
| Potential price impact | 0–3 |
| Time urgency | 0–3 |
| Surprise versus consensus | 0–3 |
| Cross-asset reach | 0–3 |
| Source quality | 0–2 |

- 11–14: Critical
- 8–10: High
- 5–7: Medium
- 0–4: omit from the main text

For tied scores, prioritize central banks, inflation/labor, systemic/geopolitical risk, mega-cap earnings/guidance, then flows or rumors. Explain each catalyst only once.

### 3A. Notion Coach Memory — read-only

If Notion is connected, review recent weekly or monthly reviews, the playbook, and at most three relevant trade/model reviews in read-only mode. Include in the Coach Memory Card only repeated weaknesses or confirmed rules directly relevant to today's conditions:

- Write no more than 3 short reminders; do not repeat the whole journal history.
- Do not turn one trade outcome into a universal rule or create a same-session rule.
- Current personal priorities: continuation first; a reversal must prove exhaustion and pass the full gate; relative weakness alone is not bearish structure; an M1 CISD cannot override M5/HTF alignment.
- If current Notion evidence conflicts with these priorities, newer evidence and confirmed rules take precedence.
- A standalone briefing never changes Notion.

### 4. Chart-first HTF hierarchy

Keep this order:

`Day Sync → Daily Bias → 4H Location → 1H/15m Trigger Context → Liquidity → Instrument → M5 Confirmation → M1 Entry`

- Daily is the sole authority for bias.
- 4H is context and a zone filter only.
- 1H/15m define trigger context and execution location.
- M5 confirmation is required.
- M1 is execution only and cannot override HTF evidence.
- Treat a 4H move against Daily as a retracement unless price closes through a pre-marked Daily invalidation swing with displacement and an FVG.

### 5. Location, EQ, and liquidity

- Define EQ only as the midpoint of a defined Dealing Range.
- 4H EQ is macro context; 1H EQ is permission/context; 15m EQ is scalping location; M1 EQ is micro-execution only.
- Measure Fibonacci only from the Protected Swing that started displacement to the extreme of that expansion.
- Identify nearest upside/downside liquidity, primary draw, invalidation liquidity, and the mid-range no-trade zone.
- If the draw or range is unclear, use `WAIT` or `No Trade`.

### 6. Relative strength: leader, laggard and SMT — mandatory

Follow [relative strength](../../shared/relative-strength.md) every briefing, for whatever the trader trades:

- The comparison group comes from the playbook's "Related markets", then the trader's settings, then the defaults for their instrument (indices: NQ/ES/YM; gold: silver, platinum, inverse DXY; EURUSD: GBPUSD, inverse DXY; BTC: ETH, SOL; and so on). Never a fixed list.
- Pull the same interval for every market through the chart connector's own tools, run [`scripts/relstrength.py`](../../scripts/relstrength.py), and report the leader, the laggard, the spread and every SMT row. A thin market is left out and named.
- In a bullish environment, prefer the stronger/cleaner market after a valid pullback; in a bearish one, the weaker/cleaner market after a failed rally. Do not short the strongest without a complete bearish reversal, or long the weakest without a complete bullish reversal.
- SMT confirms a thesis; it does not create one.

Location-Strength Matrix:

- Stronger + Discount: preferred long candidate
- Stronger + Premium: wait for a pullback or complete reversal
- Weaker + Discount: wait for proof of strength
- Weaker + Premium: preferred short candidate only with bearish confirmation
- Conflict: `WAIT`

### 7. Use only two setup models

Always check Model B first.

**Model B — Continuation**

- Daily bias aligns with the trade.
- A key HTF high/low has broken with displacement and BOS.
- External liquidity in the active-leg direction remains owed.
- No serious opposing FVG/PD Array lies in the path.
- Pullback reaches a valid IFVG or Order Block.
- M5 confirmation forms, followed by an M1 trigger.

**Model A — Sweep Reversal**

Consider it only when the HTF move is objectively exhausted at a pre-marked level:

- Sweep of PDH/PDL or a marked HTF swing.
- Valid SMT Divergence.
- M5 displacement and CISD/MSS.
- Failed reclaim/acceptance or a relative-strength shift.
- Clear opposing liquidity draw, invalidation, and target.

`No CISD/MSS = No Entry`. A sweep, SMT, or M1 CISD alone is only a pullback warning, not a reversal setup. Do not use RSI, MACD, EMA crosses, or any other setup model.

### 8. Standards Gate and setup grade

Grade the current opportunity, not an imagined future setup. Score only information available before entry:

| Category | Weight |
|---|---:|
| Day Sync and Daily alignment | 15 |
| Location | 15 |
| Liquidity narrative/event | 15 |
| Instrument/Relative Strength | 15 |
| M5 Confirmation | 20 |
| M1 Trigger | 10 |
| Invalidation/Target/Event Safety | 10 |

Allowed grades:

- A+: 95–100
- A: 85–94
- B: 75–84
- C: 60–74; incomplete/conditional and no entry
- Skip: 0–59 or any veto

Vetoes:

- Active high-impact news/testimony window.
- Counter-Daily setup without the full Reversal Gate.
- Re-entry without a fresh liquidity event, location, M5 confirmation, invalidation, and target.
- Unclear invalidation.
- Daily-loss rule or two-stop rule active.

Caps:

- Without M5 confirmation: maximum C and No Entry.
- Wrong instrument versus Relative Strength: maximum C.
- Mid-range without a clear draw: downgrade by at least one grade.
- SMT alone: cannot score above C.

Risk per grade comes only from the trader's playbook (its Risk section). This skill never assumes a percentage. If the playbook sets none, ask the trader once; until they answer, show the grade and R-multiples and write `Risk: not set in playbook`. C or Skip always means no new entry.

Do not calculate dollar risk without account size; use R-multiples.

### 9. Scenarios and risk control

Build only two conditional execution scenarios: Long and Short. Each must include trigger zone, liquidity event, M5 confirmation, M1 entry model, first target, invalidation, cancel condition, and expected grade. If incomplete, write `No trade yet`.

Risk rules:

- Near a high-impact event, default to no new entries from 5 minutes before until at least 10 minutes after, or until M5 stabilizes. Extend the window for FOMC, CPI, NFP, Fed testimony, and abnormal volatility.
- Add only after fresh evidence: CISD/MSS, displacement, valid PD Array, and preserved invalidation.
- After two consecutive stops, stop for the day or take at least a 30-minute cooldown. The next trade requires every gate and full alignment.
- For a complete setup, address partial profit-taking, scaling out, stop management, profit protection, realistic targets, and signs of fading momentum.

## Default report structure — Full Briefing

For this user, a manually invoked daily briefing is **full by default**. A general preference for short answers applies to ordinary questions, not to this briefing. Use the Compact Brief below only when the user explicitly requests a short or compact briefing. Keep the report scannable, but do not omit required research, evidence gaps, or setup gates merely to meet a word limit.

Use the following sections in order. Mark unsupported items with the evidence labels above; never fill a missing field by inference from an ETF proxy or a stale screenshot.

1. **🎯 YOUR SESSION AT A GLANCE:** preserve the approved card's heading and every field in order: Bias, Preferred approach, Location, Permission, Grade, Risk, Next caution. Use the stickers and one-line layout in Briefing Presentation. Add date/time/session, observation cutoff, Daily confidence and regime without removing fields. Populate current values; never reuse a sample verdict as a default.
2. **📰 THE BIG PICTURE:** one combined Market State + overnight/today's causal dispatch. Explain material growth, inflation, policy, rates/curve, USD, volatility, oil, liquidity and leadership drivers through connected plain-language reporting. Follow Briefing Presentation: today's tension → useful sourced historical mechanism and differences (only when relevant) → today's system/counter-case → independent conditional outlook → observable signposts and trading implication. Distinguish Asia, Europe, U.S. premarket and cash session, fact from interpretation, and older observations from current data. Keep it compact but explained; do not repeat a separate Market State Card. Place secondary readings/gaps in the dashboard/ledger.
3. **Catalysts and event calendar:** today's actual versus forecast/previous when verified, next 24 hours, and the most relevant events in the next five days. Score material catalysts with the 14-point rubric; state the exact source and event time.
4. **Cross-asset dashboard:** QQQ/SPY/DIA and hypothesis-driven leadership checks from Alpaca when available; direct VIX, yields, DXY, oil, gold, BTC/ETH, and major Asia/Europe context when verified. State comparison bases. Never use a stock/ETF proxy as futures technical evidence.
5. **NQ / ES / YM HTF map, with the chart pack pictures:** Weekly context, Daily bias authority, 4H location, 1H/15m trigger context, protected swing, dealing range/EQ, premium/discount, liquidity draws, invalidation, and source screenshot timestamp. Separate each instrument; do not silently substitute broker CFDs for CME futures.
6. **Relative strength — Leader / Laggard and SMT:** the table, SMT line and side-by-side picture from [relative strength](../../shared/relative-strength.md) for the trader's correlated group (not only NQ/ES/YM: gold traders get silver and platinum, FX traders their related pairs). State the anchor, any stand-in contract, markets left out as thin, and what cannot be verified. ETF data only tests a broader thesis.
7. **Setup gate and grade:** evaluate Model B first, Model A second. Show category-by-category standards score, cap/veto, missing confirmations, current tradability, and risk percentage. When asked for before/after, lock the image-only baseline first and then show exactly which newly verified evidence changed the score; extra prose alone cannot change a grade.
8. **Two execution scenarios:** one conditional long and one conditional short with location, liquidity event, M5 confirmation, M1 entry trigger, invalidation, first realistic target, cancellation, expected grade, and management plan. If a required field is missing, write `No trade yet`.
9. **Forward outlook:** today/next session, 1–5 trading days, and Weekly. Give a base case, alternative, confirmation, invalidation, and confidence for each. Add a 3–12 month Long Arc only when a current causal bridge exists.
10. **Risk, coach memory, data gaps, and Word of Wisdom:** separate setup quality from execution/management; include only evidence-backed reminders, consequential gaps, the mandatory wisdom card, and 6–12 direct sources near claims.
11. **Research Stack + source and freshness ledger:** first show the compact layer-status receipt from Research Stack; then for every material input, give instrument/source, observation timestamp and timezone, feed or delay, access level, and whether it supports structure, cross-market context, news, or official fact. Distinguish a publisher partnership from article content actually retrieved.

Aim for a complete, readable report rather than a fixed word count. Preserve source timestamps and clear uncertainty. If WSJ or another premium source is inaccessible, say so once in the ledger and build the narrative from actually retrieved primary and independent sources.

## Compact Brief — only when explicitly requested

Research depth and output length are separate. The same combined research hierarchy and Research Stack receipt remain mandatory when the user explicitly asks for a fast, mobile-friendly briefing:

- Target about 600–900 words; soft cap 1,000.
- Maximum 7 sections, 2 tables, and 5 rows per table.
- No more than 3 sentences per paragraph; keep bullets to one line.
- Show only 3–5 material catalysts/sources in the report; keep the rest in reasoning.
- Remove numbers that cannot change a decision.
- Avoid repetitive Fact/Interpretation labels; use them only for ambiguity or conflict.
- Expand full research, source ledger, cross-asset dump, and secondary scenarios only when the user asks for `deep dive` or `full report`.

Use this order:

### 1) 🎯 YOUR SESSION AT A GLANCE

Keep all seven approved card fields, exact labels and visual order from Briefing Presentation. Add only decision-relevant cutoff, confidence and regime information; do not remove card fields to meet the compact target.

### 2) 📰 THE BIG PICTURE

Combine market state and causal narrative using Briefing Presentation in about 4 short paragraphs:

1. Where the market came from and what changed today.
2. The causal chain through rates/USD/liquidity to NQ/ES/YM.
3. One synthesis of Reuters/primary facts, full News Corp context, Bloomberg/FT challenge and cross-asset tests, with the strongest counter-case and independent verdict.
4. `The Long Arc`: 3–12 month or 1–3 year effects only when a credible causal bridge exists; maximum 3 signposts.

Do not summarize articles one by one or narrate the research process.

### 3) Forward Outlook

Use only three horizons: Today/next session, 1–5 days, and Weekly. For each, give a short bullet with base case, invalidation, and confidence. Add an alternative only when it is materially different.

### 4) Leader / Laggard

The relative-strength table from [relative strength](../../shared/relative-strength.md) for the trader's correlated group, at most 5 rows, strongest first:

| Market | Since day open | Range position | Role |
|---|---|---|---|

Then one SMT line, one line on what it means for the trader's instrument, and the side-by-side picture with its caption.

### 5) HTF + Setup Grade

- The chart pack pictures (at least the bias and the session timeframe), each with its one-line caption.
- Weekly/Daily/4H context and liquidity draw in no more than 5 bullets.
- M5/M1 gets one readiness line; no candle-by-candle detail unless explicitly requested.
- Check Model B first, then Model A.
- Keep Raw Score / 100, Grade, Veto/Cap, and Decision in one short block.

### 6) Scenario + Watchlist

Write the preferred and counter-scenario in no more than 3 lines each: trigger, confirmation, invalidation. Then provide a Watchlist table of no more than 5 rows with level/event, why it matters, and status. Without full confirmation, use only `Monitor` or `No Trade`.

### 7) Risk + Coach Note + Word of Wisdom + Sources

- Include no more than 3 risks: event, narrative break, and positioning/liquidity.
- Include no more than 2 relevant reminders from Notion/confirmed playbook.
- Show only data gaps that limited the verdict or grade.
- Before Sources, add a short, memorable Word of Wisdom card derived from that day's verdict. It must never change the analysis, grade, risk, or trade permission.
- Put citations beside claims; list only 3–6 material sources at the end. Immediately before them, include the compact Research Stack receipt; output brevity cannot erase a missing layer.

If the user asks for `deep dive` or `full report`, use the Full Briefing structure above. The decision and grade must not change just because the format changed.

## Word of Wisdom — mandatory closing card

This section should provide a short moment of clarity and discipline, not decoration. Finalize the verdict and the day's real constraint first, then choose the wisdom. The card order is:

1. A quote of no more than 25 words in a blockquote, or one original sentence labeled `Coach's line`.
2. `Deeper meaning:` one sentence that explains the human/philosophical idea without generalities.
3. `Today's discipline:` one concrete behavior for the session, such as wait for M5 close, accept No Trade, do not chase, or respect the stop.
4. `Carry this:` an original, memorable mantra of no more than 15 words.

Rules:

- Maximum 90 words; one card and one quote, not a quote dump.
- Match the wisdom to the report's actual conflict: patience for incomplete confirmation, restraint for headline risk, adaptability for invalidation, humility for uncertainty, or courage to execute a stop.
- A quote is never thesis or setup evidence and must not explain a market move.
- Include attribution, work, and section only when verifiable. Name the translator when a modern translation's wording matters.
- Do not put paraphrases in quotation marks. If a quote or attribution is uncertain, omit it and write an original Coach's line.
- When using Marcus Aurelius, Cyrus the Great, Xenophon, Tacitus, Thucydides, Burke, or Acton, read [Wisdom Desk](references/wisdom-desk.md) and preserve that source's caveat.
- Do not call the Cyrus Cylinder the “first human-rights charter”; do not hide its royal inscription and imperial context. Cyrus in the Cyropaedia is Xenophon's literary portrait, not a historical transcript.
- Do not use wisdom to praise conquest, domination, or violence. Focus on self-command, legitimacy, restraint, justice, and responsibility in the use of power.
- If briefing history is available, do not repeat quotes used in the last ten briefings; otherwise, do not claim that a quote is a repeat.
- Keep the presentation attractive with one blockquote and no more than two highlights such as `🟨` or `🧠`. Typography must not overshadow the decision.

## Trade review behavior

If the invocation includes a completed trade, add this review after the briefing and only for that trade:

1. What was done correctly.
2. What was done incorrectly.
3. Likely cognitive bias.
4. Add a new rule only after the same mistake occurs more than 10 times, and never during that session.

Separate analysis quality, execution quality, and management quality. Record one of: Good Trade + Good Result, Good Trade + Bad Result, Bad Trade + Good Result, or Bad Trade + Bad Result. Lock the Setup Grade using pre-entry information; the outcome must not change it.

## Tired or overloaded mode

If the user says they are tired or overloaded, stop deep analysis. Use no more than 5 bullets and only one of these labels: `Clear Long`, `Clear Short`, `Mixed`, or `No Trade`. Do not add new rules.

## AI Research Check — mandatory final gate

Reconcile the Research Stack receipt with actual retrieved evidence: no skipped accessible pass, no false completion or independent-confirmation count. All applicable passes completed with retained evidence permits PASS; an attempted inaccessible required component retains PARTIAL with the exact gap, and unavailable research tools may be BLOCKED. Source coverage never changes trading permission by itself.

Read and apply [the AI Research Layer contract](references/ai-research-layer.md) for every briefing and substantive trade review. Verify independent analysis, actual dated news/macro research, direct sources and cutoffs, the counter-case, evidence notes and remaining gaps before ending. A compact response, missing chart, or No Trade verdict does not excuse skipping accessible public research.

Standalone briefings remain analysis-only: include the research/source ledger in the output and mark persistence N/A — not requested. When the trader asks to save, verify the saved Session record by reopening it.

End the response with a compact **AI Research Check**: independent analysis; briefing/news/macro; chart pack (pictures shown, chart used and any stand-in); evidence/notes; research persistence and verified links. Label each PASS / PARTIAL / BLOCKED; N/A requires a scope reason. Any omitted applicable requirement makes overall completion PARTIAL or BLOCKED. In tired mode, include one compact check within the five-bullet limit and state any deferred work.
