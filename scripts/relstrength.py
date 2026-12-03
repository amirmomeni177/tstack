"""Rank related markets by relative strength and check them for SMT divergence.

    python scripts/relstrength.py input.json [--output result.json]

The input holds candles for two or more related markets on the same interval,
such as NAS100, SP500 and US30, or gold, silver and platinum:

    {
      "series": {"NAS100": [...bars...], "SP500": [...], "US30": [...]},
      "tz": "America/New_York",
      "day_start": "18:00",
      "anchors": {"Day open": "18:00", "Midnight": "00:00", "NY open": "09:30"},
      "sessions": {"Asia": "20:00-00:00", "London": "02:00-05:00"},
      "min_coverage": 0.8,
      "inverse": []
    }

Bars take the same forms as levels.py (OpenMarket `points` rows, `chart_read`
candles, or {"t","o","h","l","c"} objects). Only "series" is required.

For each market the output gives the percent change from each anchor of the
current trading day to the last close, where the last close sits in the day's
range, and how many of the day's bars are present. Markets with fewer bars
than `min_coverage` of the expected count are marked thin and left out of the
ranking, because a thinly traded contract's last print is not a price. The
ranking uses the first anchor that every ranked market has; the leader is the
strongest and the laggard the weakest.

SMT: for the previous day's high and low and each finished session's high and
low, the output says which markets have traded beyond that level since and
which have not. When some have and some have not, it is a divergence.

Any group of correlated markets works: index CFDs, metals, FX pairs, crypto,
an energy complex, or a stock against its sector. List a market that moves
against the others (DXY next to EURUSD and GBPUSD, USDJPY next to gold) in
"inverse": its change is flipped for the ranking and its low stands in for the
others' high in the SMT check, so a divergence still means the same thing.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parent))
from levels import clock, parse_bars, prior_day, sessions, step  # noqa: E402

DEFAULT_ANCHORS = {"Day open": "18:00", "Midnight": "00:00"}


def day_start_of(last: datetime, tz, start) -> datetime:
    local = last.astimezone(tz)
    boundary = datetime.combine(local.date(), start, tz)
    return boundary if boundary <= local else boundary - timedelta(days=1)


def anchor_times(day_open: datetime, tz, anchors: dict) -> dict:
    """Each anchor's latest occurrence inside the current trading day."""
    out = {}
    for name, hhmm in anchors.items():
        t = clock(hhmm)
        for d in (day_open.date(), day_open.date() + timedelta(days=1)):
            moment = datetime.combine(d, t, tz)
            if day_open <= moment < day_open + timedelta(days=1):
                out[name] = moment.astimezone(timezone.utc)
                break
    return out


def pct(a: float, b: float) -> float:
    return round((b - a) / a * 100, 3)


def market(bars, tz, start, anchors, interval_hint):
    last = bars[-1]
    day_open = day_start_of(last.t, tz, start)
    today = [b for b in bars if b.t >= day_open.astimezone(timezone.utc)]
    interval = interval_hint
    elapsed = (last.t + interval - day_open.astimezone(timezone.utc)) / interval
    row = {"last": last.c, "last_time": last.t.isoformat(), "bars_today": len(today),
           "coverage": round(len(today) / elapsed, 2) if elapsed > 0 else 0.0, "change_pct": {}}
    for name, moment in anchor_times(day_open, tz, anchors).items():
        if moment > last.t:
            continue
        ref = next((b for b in bars if b.t >= moment), None)
        if ref and ref.t - moment < interval * 4:
            row["change_pct"][name] = pct(ref.o, last.c)
    if today:
        hi, lo = max(b.h for b in today), min(b.l for b in today)
        row["day_high"], row["day_low"] = hi, lo
        row["range_position"] = round((last.c - lo) / (hi - lo) * 100) if hi > lo else 50
    return row


def references(bars, tz, start, session_spec, interval):
    """The previous day's and each finished session's high and low, with when they ended."""
    refs = []
    day, _ = prior_day(bars, tz, start, interval)
    if day:
        refs.append(("Previous day", day))
    for s in sessions(bars, tz, session_spec, interval):
        refs.append((s["name"], s))
    return refs


def taken(bars, level: dict, side: str) -> bool:
    end = datetime.fromisoformat(level["to"]).astimezone(timezone.utc)
    after = [b for b in bars if b.t >= end]
    if side == "high":
        return any(b.h > level["high"] for b in after)
    return any(b.l < level["low"] for b in after)


def flip(side: str) -> str:
    return "low" if side == "high" else "high"


def run(data: dict) -> dict:
    tz = ZoneInfo(data.get("tz", "America/New_York"))
    start = clock(data.get("day_start", "18:00"))
    anchors = data.get("anchors", DEFAULT_ANCHORS)
    spec = data.get("sessions", {"Asia": "20:00-00:00", "London": "02:00-05:00"})
    floor = float(data.get("min_coverage", 0.8))
    inverse = set(data.get("inverse", []))
    series = {name: parse_bars(raw) for name, raw in data["series"].items()}
    if len(series) < 2:
        raise ValueError("need at least two markets to compare")
    interval = min(step(b) for b in series.values())

    rows = {name: market(bars, tz, start, anchors, interval) for name, bars in series.items()}
    for name, row in rows.items():
        row["thin"] = row["coverage"] < floor
        row["inverse"] = name in inverse
    ranked = [n for n, r in rows.items() if not r["thin"]]
    basis = next((a for a in anchors if all(a in rows[n]["change_pct"] for n in ranked)), None)
    result = {"markets": rows, "anchor": basis, "ranking": [], "smt": [], "notes": []}
    for n, r in rows.items():
        if r["thin"]:
            result["notes"].append(f"{n}: only {r['coverage']:.0%} of today's bars traded; left out of the ranking")
    def score(n):  # an inverse market's fall counts as strength for the group
        v = rows[n]["change_pct"][basis]
        return -v if n in inverse else v

    if basis and len(ranked) >= 2:
        order = sorted(ranked, key=score, reverse=True)
        result["ranking"] = [{"market": n, "change_pct": rows[n]["change_pct"][basis], "score": score(n)}
                             for n in order]
        result["leader"], result["laggard"] = order[0], order[-1]
        result["spread_pct"] = round(score(order[0]) - score(order[-1]), 3)
    else:
        result["notes"].append("fewer than two markets with enough bars and a shared anchor; no ranking")

    # SMT: compare the same reference level across the ranked markets.
    refs = {n: dict(references(series[n], tz, start, spec, interval)) for n in ranked}
    names = sorted(set.intersection(*(set(r) for r in refs.values()))) if refs else []
    for ref in names:
        for side in ("high", "low"):
            took = [n for n in ranked if taken(series[n], refs[n][ref], flip(side) if n in inverse else side)]
            held = [n for n in ranked if n not in took]
            result["smt"].append({"level": f"{ref} {side}", "taken_by": took, "held_by": held,
                                  "divergence": bool(took) and bool(held)})
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("input")
    parser.add_argument("--output")
    args = parser.parse_args()
    with open(args.input, encoding="utf-8") as fh:
        result = run(json.load(fh))
    text = json.dumps(result, indent=2)
    if args.output:
        Path(args.output).write_text(text, encoding="utf-8")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
