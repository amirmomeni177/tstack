# What-if

Replays a closed trade under other stops, targets, breakeven or time rules, in R of the original risk.

## Exact replay (needs code execution and bars)

Needs the side, entry time and price, original stop, and bars of the same instrument from entry to the session end, 1m when possible. Bars come from a broker connection or a file the trader uploads. A proxy such as QQQ for NQ does not replay an NQ trade: say so and use the estimate below instead.

Write the input JSON and run `python scripts/whatif.py input.json`. The input format is at the top of the script. With no scenarios it runs seven defaults: the original stop with no target, stops at 0.5x and 1.5x the risk, targets at 1R, 2R and 3R, and breakeven at 1R with a 3R target. Exit code 2 means the input was rejected; fix the input, never the result.

Rules the script applies: a bar touching both stop and target counts as the stop and is flagged `ambiguous`; a gap through the stop fills at the bar open; breakeven applies from the next bar; results are gross of fees.

## Estimate (screenshot only)

When the only evidence is a picture, read the highest and lowest prices after entry from the screenshot and say which scenarios the picture can settle: "2R target was reached before the stop", or "cannot tell, the picture does not show the order of the moves". Label it `estimate from screenshot`. Never present an estimate as a replay.

## Report

A table of scenario, exit reason, R and flags, actual trade first. Then two sentences for the trader. A better what-if is outcome analysis, not proof the decision was wrong.
