# ICT Models B/A briefing rules

Apply only when the trader uses ICT Models B/A. The active playbook governs its own setup, risk and permission. Use [Relative Strength](../../../shared/relative-strength.md) for all playbooks. Within ICT Models B/A, prefer a stronger market on a valid bullish pullback and a weaker market after a failed rally in a bearish environment. A short in the strongest market or a long in the weakest requires the full corresponding reversal.

## Chart-first HTF hierarchy

Keep this order:

`Day Sync → Daily Bias → 4H Location → 1H/15m Trigger Context → Liquidity → Instrument → M5 Confirmation → M1 Entry`

- Daily is the sole authority for bias.
- 4H is context and a zone filter only.
- 1H/15m define trigger context and execution location.
- M5 confirmation is required.
- M1 is execution only and cannot override HTF evidence.
- Treat a 4H move against Daily as a retracement unless price closes through a pre-marked Daily invalidation swing with displacement and an FVG.

## Location, EQ, and liquidity

- Define EQ only as the midpoint of a defined Dealing Range.
- 4H EQ is macro context; 1H EQ is permission/context; 15m EQ is scalping location; M1 EQ is micro-execution only.
- Measure Fibonacci only from the Protected Swing that started displacement to the extreme of that expansion.
- Identify nearest upside/downside liquidity, primary draw, invalidation liquidity, and the mid-range no-trade zone.
- If the draw or range is unclear, use `WAIT` or `No Trade`.

## Use only two setup models

Always check Model B first.

**Model B — Continuation**

- Daily bias aligns with the trade.
- A key HTF high/low has broken with displacement and BOS.
- External liquidity in the active-leg direction remains owed.
- No serious opposing FVG/PD Array lies in the path.
- Pullback reaches a valid IFVG or Order Block.
- M5 confirmation forms, followed by an M1 trigger.

**Model A — Sweep Reversal**

Consider it only when the HTF move is objectively exhausted at a pre-marked level:

- Sweep of PDH/PDL or a marked HTF swing.
- Valid SMT Divergence.
- M5 displacement and CISD/MSS.
- Failed reclaim/acceptance or a relative-strength shift.
- Clear opposing liquidity draw, invalidation, and target.

`No CISD/MSS = No Entry`. A sweep, SMT, or M1 CISD alone is only a pullback warning, not a reversal setup. Do not use RSI, MACD, EMA crosses, or any other setup model.

## Standards Gate and setup grade

Grade the current opportunity, not an imagined future setup. Score only information available before entry:

| Category | Weight |
|---|---:|
| Day Sync and Daily alignment | 15 |
| Location | 15 |
| Liquidity narrative/event | 15 |
| Instrument/Relative Strength | 15 |
| M5 Confirmation | 20 |
| M1 Trigger | 10 |
| Invalidation/Target/Event Safety | 10 |

Allowed grades:

- A+: 95–100
- A: 85–94
- B: 75–84
- C: 60–74; incomplete/conditional and no entry
- Skip: 0–59 or any veto

Vetoes:

- Active high-impact news/testimony window.
- Counter-Daily setup without the full Reversal Gate.
- Re-entry without a fresh liquidity event, location, M5 confirmation, invalidation, and target.
- Unclear invalidation.
- Daily-loss rule or two-stop rule active.

Caps:

- Without M5 confirmation: maximum C and No Entry.
- Wrong instrument versus Relative Strength: maximum C.
- Mid-range without a clear draw: downgrade by at least one grade.
- SMT alone: cannot score above C.

Risk per grade comes only from the trader's playbook (its Risk section). This skill never assumes a percentage. If the playbook sets none, ask the trader once; until they answer, show the grade and R-multiples and write `Risk: not set in playbook`. C or Skip always means no new entry.

Do not calculate dollar risk without account size; use R-multiples.

## Scenarios and risk control

Build only two conditional execution scenarios: Long and Short. Each must include trigger zone, liquidity event, M5 confirmation, M1 entry model, first target, invalidation, cancel condition, and expected grade. If incomplete, write `No trade yet`.

Risk rules:

- Near a high-impact event, default to no new entries from 5 minutes before until at least 10 minutes after, or until M5 stabilizes. Extend the window for FOMC, CPI, NFP, Fed testimony, and abnormal volatility.
- Add only after fresh evidence: CISD/MSS, displacement, valid PD Array, and preserved invalidation.
- After two consecutive stops, stop for the day or take at least a 30-minute cooldown. The next trade requires every gate and full alignment.
- For a complete setup, address partial profit-taking, scaling out, stop management, profit protection, realistic targets, and signs of fading momentum.
