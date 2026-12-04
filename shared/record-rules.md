# Record rules

## Evidence

- Every value has a source: `broker`, `screenshot`, `trader`, `chart` or `synthetic`. A broker fill beats a screenshot; a screenshot beats memory. Synthetic evidence applies only within its labeled replay.
- Keep observed facts, the trader's words and your interpretation apart.
- Never infer the trader's mental state from a chart. Ask, or leave it UNKNOWN.
- A chart captured after the trade shows the outcome. It cannot prove the entry trigger was visible at the time.

## Research

1. Fix the decision cutoff: the entry time. If it is unknown, use the session window and mark time-sensitive claims unverified.
2. Read the chart yourself in the playbook's order (Daily, then 4H, then 1H or 15m) before reading the trader's thesis.
3. Check the economic calendar for the date. Write "no material event" only after you checked it. For an explicitly synthetic session use its fixture calendar and record the real-world calendar as N/A.
4. Use dated official releases for hard numbers and reliable dated reporting for the story. Note the strongest competing explanation and what would have disproved the thesis.
5. Label each source *Known before entry*, *Published after entry* or *Later interpretation*. Grade the decision with the first group only.
6. End with an **AI Research Check**: independent read, calendar and news, sources, saved links. Each is PASS, PARTIAL or BLOCKED, or N/A with a reason.

## Review

1. What the trader did right.
2. What went wrong.
3. Likely cognitive bias, marked as inference.
4. Setup: grade from pre-entry evidence only. If the playbook's gates are not visible, the grade stays open.
5. Execution and management, graded apart from the setup: entry timing, stop placement and moves, partials, profit protection, target realism, exit.
6. Decision and outcome class, only when both are supported.
7. One measurable exercise for the next session.

## Mistakes and rule changes

- Give each repeated mistake a short stable label and store it on the trade.
- Count a mistake at most once per session.
- Use the playbook's change threshold (default 10 distinct sessions). Below it, keep an observation. At or above it, propose a new version for approval. Old trades keep their stored version.
