"""Verify the completion status of a chart briefing from its JSON receipt."""

import json
import sys
from pathlib import Path


PROVIDERS = {"openmarket", "mt5", "ctrader", "tradingview", "alpaca", "notion"}
RESULTS = {"passed", "blocked", "unavailable"}


def check_receipt(receipt):
    gaps = []
    mode = receipt.get("mode", "live")
    if mode == "synthetic":
        fixture = receipt.get("fixture_id")
        if not isinstance(fixture, str) or not fixture.strip():
            return {"status": "BLOCKED", "gaps": ["Synthetic fixture ID missing"]}
    elif mode == "live":
        providers = receipt.get("providers", {})
        for name in sorted(PROVIDERS | providers.keys()):
            check = providers.get(name, {})
            if check.get("status") not in RESULTS or not check.get("detail"):
                gaps.append(f"{name}: provider check missing")
    else:
        return {"status": "BLOCKED", "gaps": ["Unknown chart receipt mode"]}

    instrument = receipt["execution_instrument"]
    timeframes = set(receipt["required_timeframes"])
    if not instrument or not timeframes:
        gaps.append("Exact instrument or required timeframes missing")

    charts = receipt["charts"]
    visible = [chart for chart in charts if chart.get("inline_verified") is True]
    if mode == "synthetic":
        verified_marks = [chart for chart in visible if chart.get("annotated") is True
                          and chart.get("marks_verified") is True and chart.get("instrument") == instrument]
        drawing_source = "synthetic"
        passed = "SYNTHETIC_PASS"
    else:
        verified_marks = [chart for chart in charts if chart.get("openmarket_readback") is True]
        drawing_source = "OpenMarket"
        passed = "PASS"
    exact_visible = {chart["timeframe"] for chart in visible if chart.get("instrument") == instrument}
    exact_drawn = {chart["timeframe"] for chart in verified_marks if chart.get("instrument") == instrument}
    gaps.extend(f"{frame}: exact-market image missing" for frame in sorted(timeframes - exact_visible))
    gaps.extend(f"{frame}: exact-market {drawing_source} drawings unverified" for frame in sorted(timeframes - exact_drawn))

    originals = set(receipt.get("originals_required", []))
    attachments = verified_marks if mode == "synthetic" else visible
    annotated = {chart.get("original_ref") for chart in attachments if chart.get("annotated") is True}
    gaps.extend(f"{original}: annotated original missing" for original in sorted(originals - annotated))

    if not visible:
        gaps.append("Visual briefing incomplete")
    status = passed if not gaps else "PARTIAL" if visible or verified_marks else "BLOCKED"
    return {"status": status, "gaps": gaps}


if __name__ == "__main__":
    receipt = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig"))
    print(json.dumps(check_receipt(receipt), ensure_ascii=False))
