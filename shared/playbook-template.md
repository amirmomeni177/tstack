# Playbook template

A playbook is the trader's own strategy, written so a reviewer can check a trade against it rule by rule. tstack works with any method: ICT, price action, supply and demand, indicators, options, anything. The skills never assume a method; they read the active playbook.

Give every rule a stable ID so reviews can track it across trades. Leave undecided fields **UNKNOWN**. Preserve the trader's terminology, scales and units.

## Strategy interview

Use short Grill Me rounds. Read the trader's notes, charts, settings and existing rules first. Ask one to three numbered questions per round, only about gaps whose prerequisites are settled. Wait for the reply, update the draft, then choose the next questions. Offer a yes/no interpretation only when the trader's own words support it. Never recommend a risk value or import another method.

1. **Start with one setup.** Ask what they trade, when, and how they recognize a valid example. Establish the method from their explanation. A strategy name alone is insufficient.
2. **Follow the setup in order.** Ask what determines the day rating and direction, what must happen first, and what permits entry. Unpack vague terms. For example, “Does a wick count, or must the bar close beyond the level? On which timeframe?”
3. **Test the boundary.** Walk through a valid example and a near miss that changes one condition. Ask which rule changes the decision. Resolve conflicting rules by asking which wins. Repeat for each distinct setup.
4. **Complete the plan.** Clarify cancellation, stop, exits, grading, ranking ties, risk, vetoes and preparation for the charts and comparisons. Ask only what remains open.
5. **Confirm.** Show the concise draft, any wording changes, unresolved decisions and how the examples grade. Ask the trader to correct or approve this version for activation. Silence is never approval. Keep incomplete work in Draft. Recheck [briefing readiness](playbook-loading.md#briefing-readiness) after activation.

## Versioned playbook

```markdown
# <Playbook name> v<version>

Status: Active | Draft | Retired
Effective from: YYYY-MM-DD
Supersedes: <previous version, or none>

## 1. Markets and timeframes
- Instruments: <such as NQ, ES; EURUSD; AAPL>
- Related markets: <comparison group, benchmark, inverse relationships or explicit opt-out>
- Timeframes and their roles: <such as Daily = bias, 15m = entry>
- Sessions traded: <such as NY AM 09:30–11:30 New York>

## 2. Bias and context
- B1 <how direction is decided>
- B2 <what location or context is required>
- D1 <day rating scale, observable criteria and disqualifiers>

## 3. Setups and entry checklist
### <Setup name and allowed sides, repeat with unique IDs for each setup>
- E1 <first condition, in the order it must appear>
- E2 <next condition>
- E3 <the trigger that permits the entry>

## 4. Stop and invalidation
- S1 <where the stop goes>
- S2 <what invalidates the idea before entry>

## 5. Targets and management
- T1 <target rule>
- M1 <partials, break-even, trailing, time exit>

## 6. Risk
- R1 <trader's risk per trade, units and any grade overrides>
- R2 <daily loss limit, max trades, stop-after rule>

## 7. Grading
- G1 <trader's setup grades, observable criteria and permission for each>
- G2 <ranking priority and tie-break across all instruments>

## 8. No-trade conditions
- N1 <news windows, conditions, mental state>

## 9. Pre-session routine
- Levels to mark: <such as previous day high and low, overnight range>
- Sessions to box, with times and timezone: <such as Asia 20:00-00:00 and London 02:00-05:00 New York time>
- Charts to show: <symbols, timeframes and marks needed to verify the setup>
- What the briefing should cover: <news, correlated markets>

## 10. Changing this playbook
- <how a rule is added; default: the same mistake in 10 separate sessions and the trader's approval>

## Changelog
- v1 YYYY-MM-DD: first version.
```

## Rules for the skills

- **Use the version in force at the trade.** A trade keeps the playbook name and version it was graded against. A later version is a separate comparison, never a regrade.
- **Changes make a new version.** Never edit an Active playbook in place. Write the new version, set the old one to Retired, and add a changelog line.
- **Grade only what the playbook defines.** If grading criteria are UNKNOWN, report the checklist result and leave the grade open.
- **Risk comes only from the playbook.** No skill assumes a risk percentage. If the Risk section is UNKNOWN, ask the trader once and give results in R until they answer.
- **Record checks by rule ID**, such as `E1 pass, E2 pass, E3 fail, S1 unknown`.
