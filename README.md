# tstack

Trade stack: a Claude Code plugin that journals a trade from a screenshot, pulls the fills and candles, researches the day, saves it to the journal, and coaches with weekly and monthly reviews and what-if replays.

## Install

```
/plugin marketplace add amirmomeni177/tstack
/plugin install tstack@tstack
/plugin install trading-journaling@tstack
```

All three repositories are private, so the machine needs GitHub access to amirmomeni177/tstack and TheProfitProphets (for example `gh auth login`).

## Commands

| Command | What it does |
| --- | --- |
| `/tstack:trade` | Journals one trade from a screenshot or position ID. Pulls fills and 1m to 1D candles, researches the day, grades it against the playbook, runs what-ifs, saves it to the journal, and returns a receipt. |
| `/tstack:what-if` | Replays a closed trade on its candles with other stops, targets, breakeven or time rules, in R. [scripts/whatif.py](scripts/whatif.py) does the replay. |
| `/tstack:review` | Weekly or monthly coaching review: results in R, ranked habits, playbook compliance, what-if totals, and rule candidates that meet the 10-session bar. |

## On the phone or web

The commands above need Claude Code. For the Claude phone, desktop and web apps, upload the `tstack-journal` account skill: it journals from a screenshot and a short note, with no broker connection. See [account-skills](account-skills/README.md).

## How the pieces fit

| Repository | Role |
| --- | --- |
| tstack (this one) | The pipeline commands, the what-if engine, and the default playbook [ict-models-b-a v1](playbooks/ict-models-b-a-v1.md). |
| [journaling](https://github.com/TheProfitProphets/journaling) | The `trading-journaling` skill: what a complete record is, the research contract, and the Notion binding. tstack follows it. |
| [trading-integrations](https://github.com/TheProfitProphets/trading-integrations) | Read-only MCP connections to MT5, Alpaca and OpenMarket. Add them to the project's `.mcp.json` with its Claude example. |

The journal is Notion through its connector.

## Not connected yet

- cTrader has no connection, so cTrader trades use an exported statement.
- OpenMarket gives no CME prices and Alpaca covers US ETFs such as QQQ. NQ, ES and YM levels come from MT5 or the trader.

## Tests

```
python -m unittest discover -s tests
```

Python 3.11 or later.
