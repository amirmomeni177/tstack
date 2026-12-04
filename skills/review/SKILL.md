---
name: review
description: Review weekly or monthly trading results, rule adherence, habits and replay scenarios. Use for /tstack:review, “weekly review,” or “monthly review.”
argument-hint: "[week | month] [dates]"
---

# Review

Scope dates, timezone, trader, account aliases, markets and live/demo/paper-replay mode. Read all matching [Trades and Sessions](../../shared/journal-schema.md). Deduplicate by account/source and position ID, or by the verified fallback identity. Never mix live outcomes with a synthetic journal. Leave Trade records intact. Save a single period record only on request, upserting by period and scope.

- **Results.** Report trades, sessions, wins, losses, zeroes, total/average R and missing R. Use net when known and label gross-only cases so mixed bases are visible. List Needs Input records and screenshot-derived numbers. Split by market, version/setup, grade, direction and session.
- **Behavior and adherence.** Use stored [mistake labels](../../shared/record-rules.md#mistakes-and-rule-changes) and [playbook versions](../../shared/playbook-loading.md). Count once per trade and per distinct session. Group rule IDs by playbook/version and report applicable, pass, fail, unknown and R when broken. Rank by frequency and signed R with denominators. Count all four decision/outcome classes. One or two sessions are exploratory.
- **Replay.** Run the same `what-if` scenarios for comparable trades with M1 bars. Sum settled alternatives and show coverage per scenario. Flag ambiguous exits and exclude still-open valuations from settled totals. Use replay for outcome analysis.
- **Change candidates.** Show each mistake's session count. At the playbook's threshold (default 10 distinct sessions), propose a version through `setup` after approval. Below threshold keep an observation.

In the trader's language return a three-line headline, compact tables, best/worst habits with trade links, candidates and one measurable focus. Compare monthly against saved weekly reviews within the period. Reopen requested saves and link the verified record.
