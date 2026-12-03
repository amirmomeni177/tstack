# tstack handoff · 2026-12-03

For the next AI (Claude Code, Codex or Hermes) picking up tstack. Labels follow the owner's rule: **CONFIRMED** has evidence, **UNKNOWN** has none. Read `00_OVERVIEW.md` and `03_TRADING_LOGIC.md` first for the trading rules. This file covers what was built on 2026-12-03 and where it sits.

## Goal

[CONFIRMED] tstack ("trade stack") is a pstack-like Claude Code plugin for one trader. `/tstack:trade` takes a trade screenshot or position ID, pulls the fills from MT5 or cTrader, pulls 1m to 1D candles, researches the day, grades the trade against the playbook, saves it to the Notion journal, and coaches with weekly and monthly reviews and what-if analysis.

## What exists now

| Item | Where | State |
| --- | --- | --- |
| tstack v0.1.0 repo | https://github.com/amirmomeni177/tstack (private), cloned on the PC at `TradingHarness\tstack\tstack-repo` | [CONFIRMED] Pushed 2026-12-03. 18 tests pass. `claude plugin validate` passes with warnings for no icon and no LICENSE. |
| GitHub home for tstack | `amirmomeni177/tstack` (private) | [CONFIRMED] Created 2026-12-03 in the owner's personal account, because the Claude cloud session cannot create repos. Can be transferred to TheProfitProphets later. Local clone on the PC: `TradingHarness\tstack\tstack-repo`. |
| `TheProfitProphets/journaling` | GitHub `main` at `80c9161` | [CONFIRMED] Unchanged by tstack work. Keeps the `trading-journaling` skill that tstack follows. This handoff is also on branch `claude/project-thread-tcfug6` as `HANDOFF-tstack.md`. |
| `TheProfitProphets/trading-integrations` | GitHub `main` at `1dfcd32` | [CONFIRMED] Unchanged. Provides the read-only MT5, Alpaca and OpenMarket MCP connections tstack calls. |
| ICT Models B/A playbook v1 | `tstack/playbooks/ict-models-b-a-v1.md` | [CONFIRMED] Transcribed from `03_TRADING_LOGIC.md`. No rules added. Every UNKNOWN there stays UNKNOWN. |
| Held patches (not pushed, owner's choice) | Claude project: `patches/0001-Add-evidence-record-schema-and-MT5-capture-manifest-.patch` (trading-integrations), `ci-drafts/*.patch` (both repos) | [CONFIRMED] Apply with `git am` when the owner approves. |

## tstack layout

```
tstack/
  .claude-plugin/plugin.json        name tstack, version 0.1.0
  .claude-plugin/marketplace.json   lists tstack (./) and trading-journaling (from TheProfitProphets/journaling)
  skills/trade/SKILL.md             /tstack:trade   8-step pipeline with a gate per step
  skills/what-if/SKILL.md           /tstack:what-if runs scripts/whatif.py
  skills/review/SKILL.md            /tstack:review  weekly or monthly coaching review
  scripts/whatif.py                 deterministic replay engine, Python 3.11+, stdlib only
  tests/test_whatif.py              18 unittest cases
  playbooks/ict-models-b-a-v1.md    default playbook
  README.md
```

### /tstack:trade steps

1. Read the input (screenshot values are graded `screenshot`, lower than a fill).
2. Pull fills: MT5 `get_trading_history_positions` and `get_trading_history_orders` through `tpp-mt5-readonly`. cTrader has no connection, so it uses an exported statement.
3. Pull charts 1D, 4H, 1H, 15m, 5m, 1m: MT5 `get_chart_history` for the broker symbol, Alpaca `get_stock_bars` for QQQ/SPY/DIA labeled `proxy`, OpenMarket for screenshots only.
4. Research per the `trading-journaling` research contract.
5. Review against the playbook: independent HTF read, grade, execution separately, decision/outcome class.
6. What-if on 1m bars.
7. Save to Notion via the `trading-journaling` Notion binding, search by position ID first, reopen and count attachments.
8. Receipt in the trader's language.

### What-if engine rules (scripts/whatif.py)

- [CONFIRMED] Input: `trade` (side, entry_time, entry_price, stop, optional exit), `bars` (UTC open times, OHLC), optional `scenarios` (`stop` or `stop_r`, `target` or `target_r`, `breakeven_at_r`, `max_hold_minutes`). Without scenarios it runs seven defaults.
- [CONFIRMED] All results are in R of the original risk. A bar reaching both stop and target counts as a stop and is flagged `ambiguous`. A gap through the stop fills at the bar open. Breakeven takes effect from the next bar. Hits inside the entry bar are flagged. Results are gross of fees and slippage.
- [CONFIRMED] A mutation check (taking the target in an ambiguous bar) made a test fail, so the tests catch that rule.

## Decisions made

| Decision | Alternative rejected | Reason |
| --- | --- | --- |
| [CONFIRMED] tstack in its own private repo | Plugin inside journaling | Owner's choice on 2026-12-03. |
| [CONFIRMED] What-if done by a script | Model estimating from charts | Same input gives the same answer, and it can be tested. |
| [CONFIRMED] Reuse `trading-journaling` through the marketplace | Copy it into tstack | One source of truth for journaling rules. |
| [CONFIRMED] Nothing pushed without owner review | Push branches directly | Owner preference. |

## Known gaps

- [CONFIRMED] No cTrader connection. A local uncommitted cTrader MCP change exists in the PC clone of trading-integrations (see `tstack-inventory-and-plan.md` in the Claude project). Not reviewed.
- [CONFIRMED] OpenMarket gives no CME prices. Alpaca gives US ETFs only. NQ/ES/YM levels must come from MT5 or the trader.
- [CONFIRMED] The Notion connector failed from the Claude cloud session (proxy 403). The save step has not been tested against the live journal.
- [CONFIRMED] Codex already built a separate plugin `trade-journal-coach` 0.1.1 at `C:\Users\User\plugins\trade-journal-coach` (skills `after-trade`, `trade-decision-coach`, `trade-research-layer`, `journal-period-review` with `scripts/rollup.py`). It is not in git. tstack v0.1.0 does not merge it yet. Its `learning-loop.md`, `notion-map.md` and `rollup.py` are candidates to fold in.
- [UNKNOWN] Risk % per grade, stop/target formulas and machine-testable thresholds. The playbook keeps them UNKNOWN. Do not invent them.
- [UNKNOWN] Whether `/tstack:trade` works end to end on a real trade. It has not been run on one.

## Next steps

1. Done 2026-12-03: `amirmomeni177/tstack` exists and `main` holds this code. Work from `TradingHarness\tstack\tstack-repo` on the PC, or clone it from GitHub.
2. Install in Claude Code: `/plugin marketplace add amirmomeni177/tstack`, then `/plugin install tstack@tstack` and `/plugin install trading-journaling@tstack`.
3. Add the trading-integrations MCP servers to the project's `.mcp.json` (its `clients/claude.mcp.json.example`).
4. Run `/tstack:trade` on one real closed MT5 trade and record what broke.
5. Decide which parts of `trade-journal-coach` to fold into tstack, and whether to add a Codex manifest (`.codex-plugin/plugin.json`).
6. Build a cTrader connection, or confirm the statement-export route.

## Checks

```powershell
python -m unittest discover -s tests   # expect: Ran 18 tests ... OK
claude plugin validate .               # expect: Validation passed with warnings
```

## 2026-12-03 update: one set of skills for computer and phone (branch `claude/account-skill-mobile`)

- [CONFIRMED] Skills are `setup`, `brief`, `trade`, `what-if`, `review` under `skills/`. Claude Code loads them as the plugin; `scripts/build_skills.py` packs the same folders as `tstack-<skill>.zip` account skills for the Claude apps, with `shared/`, `playbooks/` and `whatif.py` inside and links rewritten. Tests check every ZIP link resolves.
- [CONFIRMED] Strategy is user-defined: a Playbooks database in the trader's Notion, one page per version, in `shared/playbook-template.md` with rule IDs. `trade`, `review` and `brief` load it with `shared/playbook-loading.md`; no built-in default method. ICT B/A and LCP are examples only.
- [CONFIRMED] `brief` is ported from the owner's `market-daily-briefing` (Library copy). Removed: sync-maintenance section, Trading Performance OS hand-off, personal Notion URLs, fixed Europe/Berlin timezone. Kept: English-only output and the 0.50/0.35/0.20% fallback risk schedule, which conflicts with the UNKNOWN risk in the ICT playbook; owner to decide.
- [CONFIRMED] tstack no longer depends on the private `trading-journaling` skill; it is optional and followed where stricter.
- [UNKNOWN] Account skills on the phone, and Notion image upload from chat, are untested.
