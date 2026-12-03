---
name: review
description: Weekly or monthly coaching review of the trader's journal. Rolls up results in R, ranks recurring behaviors, checks playbook compliance, runs what-ifs across trades, and proposes one focus for the next period. Use for /tstack:review, "weekly review", or "monthly review".
argument-hint: "[week | month] [dates]"
---

# Review

A review reads the journal. It does not change past records. It saves one review record only when the trader asks.

1. **Set the sample.** Period (week or month, with dates and timezone), trader, account aliases, markets and mode (live, demo, paper replay). Pull every Trade and Session record in the period from the journal through the Notion binding in the `trading-journaling` skill's `references/trading-harness-notion.md`. Deduplicate by position ID. List records still at Needs Input, because their numbers are incomplete.

2. **Roll up results.** Trades, sessions, wins, losses, total R, average R, and missing-R count. Use net R where fees are known and say which basis each number uses. Keep real zero apart from missing. Split by market, model (B or A), setup grade, direction and session.

3. **Behavior patterns.** Follow Behavior and performance review in the `trading-journaling` skill's `references/behavior-patterns.md`. Count each pattern once per trade and once per session. Rank by signed total R with sample sizes. Call anything from one or two sessions exploratory.

4. **Playbook compliance.** For each trade, was the Daily bias followed, was Model B checked before Model A, did a Model A entry have sweep, SMT and CISD or MSS, and was No Trade chosen when the edge was unclear. Count the decision classes: good/good, good/bad, bad/good, bad/bad.

5. **What-if across trades.** For trades with 1m bars, run the [what-if skill](../what-if/SKILL.md) with the same scenarios on every trade and sum R per scenario. Report how many trades each total covers. This shows whether a stop or target habit is costing R. It is not a rule.

6. **Rule candidates.** List each mistake with the number of separate sessions it appeared in. At 10 or more sessions, propose it as a candidate for the next playbook version for the trader to approve. Below 10, keep it as an observation with its count.

7. **Deliver.** In the trader's language: the headline in three lines, the tables, the best and worst habit each with one example trade link, the rule candidate list, and one focus for the next period. For a monthly review, compare against the weekly reviews in that month.
