---
playbook: ict-models-b-a
version: 1
date: 2026-12-03
markets: [NQ, ES, YM]
status: coaching brief (not an executable strategy)
source: Owner instructions transcribed in the TradingHarness handoff, 03_TRADING_LOGIC.md and 02_DECISIONS.md (2026-12-03)
---

# ICT Models B / A playbook, v1

Decision-coaching rules for NQ, ES and YM using two ICT / Smart Money Concepts setups. Journal entries should cite this file as `ict-models-b-a v1` so a later reviewer applies the same rules.

Labels follow the owner's rule: **CONFIRMED** is stated by the owner; **UNKNOWN** has no owner-supplied value yet. Do not fill an UNKNOWN with a default. Treat it as an open question and say so in the review.

## 1. Scope

- **CONFIRMED** Markets: NQ, ES and YM.
- **CONFIRMED** Framework: ICT and Smart Money Concepts only. Allowed concepts: external/internal liquidity, FVG, IFVG, order blocks, breakers, CISD, MSS, AMD, SMT divergence, premium/discount and ICT macros.
- **CONFIRMED** Excluded: other models, RSI, MACD, EMA crosses and blind signals. Every call needs actual price evidence.
- **CONFIRMED** Price inputs: use only owner-supplied levels or explicitly available current data. Never invent price, PDH/PDL, overnight levels, or HTF/session levels.
- **UNKNOWN** Product scope beyond coaching (historical replay, paper or live execution).

## 2. Timeframes and bias

| Role | Timeframe | Rule |
|---|---|---|
| Bias | Daily | **CONFIRMED** Daily is the sole bias authority. |
| Context and zones | 4H | **CONFIRMED** Filters context and zones only. |
| Triggers | 1H, 15m | **CONFIRMED** Entry trigger timeframes. |

- **CONFIRMED** Determine the higher-timeframe narrative independently before reading the owner's conclusion. Compare as **Agree**, **Disagree** or **Mixed**, with one short reason.
- **CONFIRMED** A countertrend 4H move is a Daily retracement. It does not flip the Daily bias until price closes through a pre-marked Daily invalidation swing with displacement and an FVG.

## 3. Model order

**CONFIRMED** Evaluate Model B first. Consider Model A only after a sweep, SMT and CISD/MSS are all present. Reason: the owner reports a tendency to favor reversals too early, so a strong move is never faded on a sweep alone.

### Model B: continuation (primary)

1. **CONFIRMED** HTF level breaks in the Daily-bias direction.
2. **CONFIRMED** Displacement through the level.
3. **CONFIRMED** Pullback to an IFVG or order block, then continuation entry.

### Model A: sweep reversal (secondary)

1. **CONFIRMED** Sweep of key liquidity.
2. **CONFIRMED** SMT divergence.
3. **CONFIRMED** CISD or MSS confirms the reversal, then entry.
4. **CONFIRMED** No CISD/MSS means no entry.

### Machine-testable definitions

- **UNKNOWN** Thresholds for displacement, what counts as a valid HTF level, SMT pairing and timing, CISD/MSS, and the pullback entry trigger.
- **UNKNOWN** Session windows and macro times, continuous-contract roll rules, fees and slippage.

## 4. Grading and the trade decision

- **CONFIRMED** Grade each setup **A+**, **A**, **B**, **C** or **Skip**.
- **CONFIRMED** State whether it is tradable and the recommended risk %.
- **CONFIRMED** Choose **No Trade** when the edge is unclear.
- **UNKNOWN** Criteria that separate A+ from A, B and C.

## 5. Risk, sizing and loss limits

All values in this section are **UNKNOWN**. No default percentage is established. A review must not invent one; it should flag the gap.

| Item | Value |
|---|---|
| Risk % per grade (A+, A, B, C) | **UNKNOWN** |
| Position sizing formula | **UNKNOWN** |
| Contract limits per instrument | **UNKNOWN** |
| Account limits | **UNKNOWN** |
| Daily loss limit | **UNKNOWN** |
| Maximum drawdown | **UNKNOWN** |
| Max trades or losses per session | **UNKNOWN** |

## 6. Execution and exits

- **UNKNOWN** Stop trigger and distance.
- **UNKNOWN** Target formula and exit timing.
- **UNKNOWN** Partial quantities, scaling out, break-even and trailing logic.

These are reviewed (section 7) even though no numeric rule exists yet.

## 7. Review

- **CONFIRMED** Grade the setup and review execution separately. Execution review covers entry quality, stop placement, partial profits, scaling out, stop management, profit protection, target realism and loss of continuation momentum.
- **CONFIRMED** Classify each trade by decision and outcome: good/good, good/bad, bad/good or bad/bad. A winning trade does not prove a sound decision.
- **CONFIRMED** Review in this order: correct actions, mistakes, likely cognitive bias.

## 8. Tired mode

**CONFIRMED** When the owner reports fatigue or overload: answer **Clear Long**, **Clear Short**, **Mixed** or **No Trade**, in at most five bullets, with no new rules.

## 9. Changing this playbook

- **CONFIRMED** A permanent rule is added only after the same mistake appears in at least 10 different sessions. Count a mistake at most once per session.
- Any rule change, or any UNKNOWN filled in, produces a new file (`ict-models-b-a-v2.md`) with a changelog entry. Earlier versions stay unchanged so past journal entries remain reproducible.

## Changelog

- **v1, 2026-12-03** First versioned copy, transcribed from the TradingHarness handoff notes. No rules added or changed.
