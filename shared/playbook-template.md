# Playbook template

A playbook is the trader's own strategy, written so a reviewer can check a trade against it rule by rule. tstack works with any method: ICT, price action, supply and demand, indicators, options, anything. The skills never assume a method; they read the active playbook.

Every playbook has the sections below, in this order. Each rule gets a short stable ID (`B1`, `E1`, `S1`…) so trades can record which rules passed or broke, and reviews can count adherence per rule. A section the trader has not decided stays **UNKNOWN**; never fill it with a default.

```markdown
# <Playbook name> v<version>

Status: Active | Draft | Retired
Effective from: YYYY-MM-DD
Supersedes: <previous version, or none>

## 1. Markets and timeframes
- Instruments: <such as NQ, ES; EURUSD; AAPL>
- Related markets: <the correlated markets to compare for leader/laggard and SMT, such as NQ: ES, YM; XAUUSD: XAGUSD, XPTUSD, inverse DXY>
- Timeframes and their roles: <such as Daily = bias, 15m = entry>
- Sessions traded: <such as NY AM 09:30–11:30 New York>

## 2. Bias and context
- B1 <how direction is decided>
- B2 <what location or context is required>

## 3. Setups and entry checklist
### <Setup name>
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
- R1 <risk per trade for each grade, such as `A+ x%, A y%`, with the trader's own numbers>
- R2 <daily loss limit, max trades, stop-after rule>

## 7. Grading
- A+: <what makes a setup A+>
- A: <…>
- B: <…>
- C: <…>
- Skip: <when not to trade>

## 8. No-trade conditions
- N1 <news windows, conditions, mental state>

## 9. Pre-session routine
- Levels to mark: <such as previous day high and low, overnight range>
- Sessions to box, with times and timezone: <such as Asia 20:00-00:00 and London 02:00-05:00 New York time>
- Charts to show: <timeframes, such as 4H for context and 15m for the session>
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
