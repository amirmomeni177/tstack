---
name: what-if
description: Replay trades on their candles under alternative stops, targets, breakeven or time rules. Use for /tstack:what-if or “what if my stop was wider.”
argument-hint: "[trade or position ID] [scenario]"
---

# What-if

1. Take side, zoned entry time/price, original stop, and actual exit from the trade packet. Get same-instrument candles covering entry through session end at the finest interval (prefer M1). Set `bar_minutes` to the verified interval. A proxy cannot replay the traded instrument. Mark supplied synthetic bars as a simulation.
2. Run [whatif.py](../../scripts/whatif.py) with a JSON scratch file. Use `python "${CLAUDE_PLUGIN_ROOT}/scripts/whatif.py" input.json` in Claude Code or `python scripts/whatif.py input.json` in Claude apps with code execution. Read its input contract. Translate requested settings to `stop`/`stop_r`, `target`/`target_r`, `breakeven_at_r` (effective next bar), or `max_hold_minutes` (first eligible bar open). With none requested, use the seven built-ins: original stop/no target, 0.5x and 1.5x stops, 1R/2R/3R targets, and breakeven at 1R with target 3R.
3. Report actual first, then scenario, exit reason/price, gross R, MFE, MAE and flags. Measure all alternatives in original-risk R. Same-bar stop/target takes the stop and keeps the ambiguity flag. Report partial entry bars, gap fills and datasets ending with the scenario still open. Keep fees separate. Keep a last-close valuation distinct from a settled exit. Interpret in two or three sentences.
4. Exit 2 means invalid input. Fix the data if possible. Without continuous coverage, use a labeled screenshot estimate only for what the visible sequence establishes, or report replay unavailable. Never claim an inferred fill order. A replay result does not regrade the decision or qualify a rule change by itself.
