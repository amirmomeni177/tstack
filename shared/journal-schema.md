# Journal schema

The journal holds five things: the trader's playbooks, sessions, trades, one research note per trade, and period reviews. Notion is the default. A trader without Notion gets the same structure as Markdown (see the end).

## Find the journal

1. Honor the requested journal or parent first. Scope all searches and writes to it. Keep synthetic sessions, trade identities and reviews inside the designated sandbox. Otherwise search for `Playbooks`, `Trading Sessions`, `Trades`, `Trade Research` and `Trading Reviews`, or their local equivalents.
2. Fetch each one's live schema. Use the property names you find, even when they differ from the table below. Map each field below to the closest existing property. Put anything with no matching property in the page body under a heading of the same name.
3. If none exists, offer the `setup` skill, which creates them after the trader says yes.

## Trader settings

A short `Settings` section on the `Trading Journal` page, set by the trader (the `setup` skill asks for it):

- Reply language: such as English, فارسی, or "same as I write".
- Timezone: a named zone such as `Europe/Berlin`.
- Account currency.
- Preferred charts (optional): the chart symbol the trader wants to see for each market, as the chart connector names it, such as `NQ: HYPERLIQUID_HIP3 xyz:XYZ100`. The [chart pack](chart-pack.md) tries it first.
- Related markets (optional): the correlated markets to compare each day for leader, laggard and SMT, with any that move inversely, such as `XAUUSD: XAGUSD, XPTUSD; inverse DXY`. A playbook's own list wins; without either, [relative strength](relative-strength.md) uses defaults for the instrument.

Skills reply in the set language; without one, in the language the trader writes in. Risk is not a setting here: it lives in each playbook's Risk section.

## Setup

Create a parent page `Trading Journal`, then the five databases under it with these properties. Select options are the starting set; the trader can add more.

### Playbooks

One page per playbook version. The page body follows the [playbook template](playbook-template.md).

| Property | Type | Options or note |
| --- | --- | --- |
| Name | title | such as `LCP v2` |
| Playbook | text | name without version, such as `LCP` |
| Version | number | |
| Status | select | Draft, Active, Retired |
| Instruments | multi-select | |
| Effective From | date | |
| Supersedes | relation | Playbooks |

### Trading Sessions

| Property | Type | Options or note |
| --- | --- | --- |
| Name | title | `YYYY-MM-DD — SESSION`, the lookup key |
| Date | date | |
| Session | select | Asia, London, NY AM, NY PM, Full Day |
| Timezone | text | |
| Daily Bias | select | Bullish, Bearish, Neutral, Conflicting |
| Game Plan | text | |
| Briefing | text | the pre-session briefing with its timestamp, saved only when the trader asks |
| News Risk | select | None, Medium, High, Unknown |
| Trades | number | |
| Total R | number | |
| Status | select | Needs Input, Ready for Review, Confirmed |

### Trades

| Property | Type | Options or note |
| --- | --- | --- |
| Name | title | `YYYY-MM-DD SESSION #n INSTRUMENT SIDE` |
| Session | relation | Trading Sessions |
| Account Alias | text | optional, use when the journal spans accounts |
| Position ID | text | Broker position ID when known, the lookup key |
| Instrument | text | Exact symbol as shown, such as `NQZ6` or `NAS100` |
| Direction | select | Long, Short |
| Entry Time | date | with time |
| Entry Price | number | |
| Original Stop | number | sets 1R |
| Target | number | |
| Exit Time | date | with time |
| Exit Price | number | |
| Size | number | |
| Fees | number | |
| P&L | number | in account currency |
| Actual R | number | |
| Price Source | select | screenshot, broker, trader, synthetic |
| Playbook | relation | Playbooks, the page in force at the trade |
| Playbook Version | number | stored so a later version never regrades it |
| Setup | text | the setup name from the playbook |
| Rule Checks | text | by rule ID, such as `E1 pass, E2 fail, S1 unknown` |
| Rules Broken | multi-select | rule IDs that failed, such as `E2` |
| Setup Grade | select | the playbook's own grades, such as A+, A, B, C, Skip |
| HTF Agreement | select | Agree, Disagree, Mixed |
| Decision / Outcome | select | Good/Good, Good/Bad, Bad/Good, Bad/Bad |
| Mistakes | multi-select | starts empty; add stable labels as they appear |
| Thesis | text | the trader's own words |
| Mindset | text | the trader's own words |
| What-if | text | one-line headline |
| Screenshot | files | |
| Images Expected | number | |
| Images Attached | number | verified count |
| Missing | text | what is still unknown |
| Status | select | Needs Input, Ready for Review, Confirmed |

### Trade Research

| Property | Type | Note |
| --- | --- | --- |
| Name | title | same as the trade |
| Trade | relation | Trades |
| Decision Cutoff | date | the entry time |
| Independent Read | text | your HTF read before the thesis |
| Competing Explanation | text | |
| Research Check | select | PASS, PARTIAL, BLOCKED |

The source list goes in the page body, one line per source: link, publisher, time, label (*Known before entry*, *Published after entry*, *Later interpretation*), and the fact it supports.

### Trading Reviews

| Property | Type | Note |
| --- | --- | --- |
| Name | title | `YYYY-Www` or `YYYY-MM`, the lookup key |
| Period | select | Week, Month |
| Start | date | |
| End | date | |
| Trades | number | |
| Total R | number | |
| Missing R | number | trades with Actual R unknown |
| Best Habit | text | |
| Worst Habit | text | |
| Rule Candidates | text | mistake and its session count |
| Rule Adherence | text | per rule ID: checked, passed, broken, R when broken |
| Next Focus | text | |

## Save

1. Find the Session by Name. Create it if missing.
2. Find the Trade by Position ID within its account/source, otherwise by Session, exact instrument, direction and entry time. When two could match, ask. Create only when none matches.
3. Write the Trade, then find or create its single Trade Research entry by the Trade relation.
4. Recalculate Session Trades and Total R from unique linked trades. Exclude unknown R from the sum and keep zero. If trades exist but none have known R, leave Total R blank.
5. Reopen every record you changed and check the values landed. If a write's result was unclear, search again before retrying, so nothing is created twice.
6. Status: `Needs Input` while the stop, the exit or an expected image is missing. `Ready for Review` when everything is in. Only the trader sets `Confirmed`.

## Without Notion

Use one Markdown file per month, `journal-YYYY-MM.md`, with one `## YYYY-MM-DD — SESSION` heading per session and one `### Trade n` block per trade holding the same fields as a list. The trader keeps the file; give it back as a downloadable file or a block to paste.
