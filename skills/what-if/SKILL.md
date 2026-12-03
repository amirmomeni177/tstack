---
name: what-if
description: Replay a closed trade on its candles under other stops, targets, breakeven or time rules and compare the results in R. Use for /tstack:what-if, "what if my stop was wider", or the what-if step of /tstack:trade.
argument-hint: "[trade or position ID] [scenario, such as 'stop 1.5x' or 'target 2R']"
---

# What-if

The replay is done by a script, never by eye, so the same input always gives the same answer.

1. **Assemble the input.** From the trade packet (see the `trade` skill) take `side`, `entry_time`, `entry_price`, the original `stop`, and the actual exit. Take bars from the entry through the end of the session at the finest timeframe available, 1m when possible. Use the instrument the trade was on. Bars come from a broker connection or a file the trader uploads. A proxy such as QQQ for NQ does not replay an NQ trade; without real bars, use the estimate in step 5.

2. **Pick scenarios.** With none named, the script runs a default set: original stop with no target, stops at 0.5x and 1.5x the risk, targets at 1R, 2R and 3R, and breakeven at 1R with a 3R target. Translate the trader's request into the fields below.

   | Field | Meaning |
   | --- | --- |
   | `stop` or `stop_r` | Stop price, or distance in multiples of the original risk. |
   | `target` or `target_r` | Target price, or reward in multiples of the original risk. |
   | `breakeven_at_r` | Move the stop to entry once price has reached this many R. Takes effect from the next bar. |
   | `max_hold_minutes` | Exit at the open of the first bar at or after this time in the trade. |

3. **Run it.** Write the JSON to a scratch file and run:

   ```bash
   python "${CLAUDE_PLUGIN_ROOT}/scripts/whatif.py" input.json   # Claude Code
   python scripts/whatif.py input.json                           # Claude apps, from this skill's folder
   ```

   The Claude apps need code execution turned on. The input format is at the top of [whatif.py](../../scripts/whatif.py). Exit code 2 means the input was rejected, and stderr says why. Fix the input, never the result.

4. **Report.** A table of scenario, exit reason, exit price, R, MFE and MAE, with the actual trade first. Then read it for the trader in two or three sentences.
   - Every result is in R of the original risk, so a wider stop shows as a bigger loss when it is hit.
   - Copy each flag beside its row. `ambiguous` means one bar reached both the stop and the target, and the script took the stop. A flag inside the entry bar means the order of prints is unknown.
   - Results are gross. Fees and slippage are not included.
   - A better what-if result is outcome analysis. It does not show the original decision was wrong. A rule change still needs the same mistake in 10 or more separate sessions.

5. **Estimate from a screenshot.** With no bars, read the highest and lowest prices after entry from the picture and say only what it settles, such as "2R was reached before the stop" or "the picture does not show which came first". Label it `estimate from screenshot` and never present it as a replay.
