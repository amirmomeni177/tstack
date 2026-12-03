---
name: review
description: Weekly or monthly coaching review of the trader's journal. Rolls up results in R, ranks recurring behaviors, checks playbook compliance, runs what-ifs across trades, and proposes one focus for the next period. Use for /tstack:review, "weekly review", or "monthly review".
argument-hint: "[week | month] [dates]"
---

# Review

A review reads the journal. It does not change past records. It saves one review record only when the trader asks.

1. **Set the sample.** Period (week or month, with dates and timezone), trader, account aliases, markets and mode (live, demo, paper replay). Pull every Trade and Session record in the period from the journal described in [journal schema](../../shared/journal-schema.md). Deduplicate by position ID. List records still at Needs Input, because their numbers are incomplete.

2. **Roll up results.** Trades, sessions, wins, losses, total R, average R, and missing-R count. Use net R where fees are known and say which basis each number uses. Keep real zero apart from missing. Split by market, playbook and setup, setup grade, direction and session.

3. **Behavior patterns.** Use the mistake labels stored on each trade (see [record rules](../../shared/record-rules.md#mistakes-and-rule-changes)). Say which numbers rest on screenshot prices. Count each pattern once per trade and once per session. Rank by signed total R with sample sizes. Call anything from one or two sessions exploratory.

4. **Playbook adherence.** Load each trade's playbook version as stored on the trade (see [load the active playbook](../../shared/playbook-loading.md)). Per rule ID: how many trades it applied to, passed, broke, and the total R of trades where it broke. Rank the rules broken most and the ones costing the most R. Count the decision classes: good/good, good/bad, bad/good, bad/bad. Keep trades graded under different playbooks or versions in separate tables.

5. **What-if across trades.** For trades with 1m bars, run the `what-if` skill with the same scenarios on every trade and sum R per scenario. Report how many trades each total covers. This shows whether a stop or target habit is costing R. It is not a rule.

6. **Rule candidates.** List each mistake with the number of separate sessions it appeared in. When it meets the playbook's own change rule (section 10; 10 sessions if it says nothing), propose it for the next playbook version and offer the `setup` skill to write that version after the trader approves. Below 10, keep it as an observation with its count.

7. **Deliver.** In the trader's language (see [trader settings](../../shared/journal-schema.md#trader-settings)): the headline in three lines, the tables, the best and worst habit each with one example trade link, the rule candidate list, and one focus for the next period. For a monthly review, compare against the weekly reviews in that month.
