# tstack

Trade stack: your own strategy, journal and coach in your own Notion. Write your strategy once as a playbook, get a briefing before the session, journal a trade from a screenshot and a short note (or from broker fills), and get weekly and monthly reviews that measure how well you follow your own rules. Any method works, not only ICT.

The same skills run on the computer in Claude Code and in the Claude phone, desktop and web apps.

## Skills

| Skill | Claude Code | What it does |
| --- | --- | --- |
| setup | `/tstack:setup` | Creates the journal in your Notion and writes your strategy as a playbook, from your notes or by interview. Changes make a new version. |
| brief | `/tstack:brief` | Checks setup first. Shows six bullets with charts and two ranked slots across all markets. Ask for Full to expand the evidence. |
| trade | `/tstack:trade` | Journals one trade from a screenshot and a note, or a position ID. Checks it rule by rule against your playbook, researches the day, saves it and returns a receipt. |
| what-if | `/tstack:what-if` | Replays a closed trade with other stops, targets, breakeven or time rules, in R, with [scripts/whatif.py](scripts/whatif.py). From a screenshot alone it gives a labeled estimate. |
| review | `/tstack:review` | Weekly or monthly review: results in R, adherence per playbook rule, habits, what-if totals, and rule candidates. |

In the Claude apps, ask in plain words ("journal this trade", "daily briefing", "weekly review"); the skill is picked by its description.

## Install

**Claude Code (computer):**

```
/plugin marketplace add amirmomeni177/tstack
/plugin install tstack@tstack
```

**Claude apps (phone, desktop, web):** build the ZIPs, then on claude.ai go to Settings → Capabilities, turn on code execution, and under Skills upload each `tstack-*.zip`. Account skills belong to the account, so they should also appear in the phone app; this is not yet tested.

```
python scripts/build_skills.py
```

## First briefing

Run `/tstack:setup` or start with `/tstack:brief`. Bring notes or one example of a trade you would take. Setup asks up to three related questions at a time, tests a near miss and waits for your approval. Use Notion or a confirmed Markdown playbook. Existing complete strategies skip the interview.

The default briefing shows day rating and bias, key drivers, strongest and weakest markets, two setups total, their grades, risk and invalidation, and annotated charts. Both setups may point the same way. An empty slot says No Trade with zero risk. A missing image is flagged in the chart bullet. The selected playbook controls terminology and sizing. See [briefing readiness](shared/playbook-loading.md#briefing-readiness).

## Explain your decisions

- `/tstack:setup Grill me on my setup.` Walk through a valid signal and a near miss.
- `/tstack:trade Grill me on this trade.` Reconstruct what you knew at entry and why you managed it as you did. Add “journal it” to save the trade.
- `/tstack:brief Challenge my session thesis.` Explain your evidence and what would change your mind. Add “then give me the briefing” for the six-bullet report.

The interview is built into TStack and works in the standalone skill packages.

## Where things live

| Piece | Where |
| --- | --- |
| Skills | [skills/](skills/), one folder each. The plugin and the ZIPs are built from the same folders. |
| Shared rules | [shared/](shared/): journal schema, playbook template, how the active playbook is loaded, evidence and review rules, and the [chart pack](shared/chart-pack.md) (which chart to open, what to draw, how to screenshot). Packed into every ZIP. |
| Chart scripts | [scripts/levels.py](scripts/levels.py) computes levels, session ranges, FVGs and trade marks from candles and turns them into chart drawings; [scripts/render_chart.py](scripts/render_chart.py) draws them as a PNG (or SVG) for the chat when the app cannot show the screenshot or no chart connector renders; [scripts/relstrength.py](scripts/relstrength.py) ranks the trader's correlated markets (leader, laggard) and checks them for SMT. |
| Example playbooks | [ICT Models B/A v1](playbooks/ict-models-b-a-v1.md) and [LCP v1](playbooks/lcp-v1.md). Used only when a trader picks one. |
| Your journal and playbooks | Your Notion: Playbooks, Trading Sessions, Trades, Trade Research, Trading Reviews. See [journal schema](shared/journal-schema.md). |

## Optional connections

None is required; each one upgrades the evidence.

| Connection | Gives | Where |
| --- | --- | --- |
| MT5 bridge (`tpp-mt5-readonly`) | Exact fills, stops and candles | Claude Code on Windows only, from [trading-integrations](https://github.com/TheProfitProphets/trading-integrations) (private) |
| OpenMarket | Charts the skills draw on and screenshot. CME charts do not render, so NQ, ES and YM use the index CFD charts (`US100`, `US500`, `US30`) or 24-hour index contracts such as `xyz:XYZ100`. | Claude Code and the Claude apps |
| Alpaca market data | US ETF bars and news as proxy context | Use read-only tools only |
| `trading-journaling` | The owner's stricter journaling rules | `/plugin install trading-journaling@tstack` (private repository) |

## Not connected yet

- cTrader has no connection, so cTrader trades use an exported statement.
- OpenMarket gives no CME prices or pictures. Exact NQ, ES and YM prices come from MT5 or the trader; the charts show the same index on a CFD or 24-hour contract, labeled as such.

## Tests

```
python -m unittest discover -s tests
```

Python 3.11 or later.
