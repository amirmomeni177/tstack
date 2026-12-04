"""Compute chart levels from candles and turn them into chart drawings.

    python scripts/levels.py input.json [--output levels.json]

The input holds the bars and what the trader's playbook asks to mark:

    {
      "bars": [{"t": "2026-12-03T14:30:00Z", "o": 27252, "h": 27405,
                "l": 27224, "c": 27339}, ...],
      "tz": "America/New_York",
      "day_start": "18:00",
      "sessions": {"Asia": "20:00-00:00", "London": "02:00-05:00"},
      "fvg": {"min_size": "auto", "max": 4},
      "events": [{"t": "2026-12-03T15:00:00Z", "text": "ISM Services"}],
      "trade": {"side": "long", "entry_time": "...", "entry_price": 27300,
                "stop": 27250, "target": 27400, "exit_time": "...",
                "exit_price": 27380, "basis": 0},
      "label": "proxy xyz:XYZ100",
      "visible_bars": 200
    }

Bars may also be OpenMarket `points` rows ([t, o, h, l, c, v]) or Alpaca bars
({"t", "o", "h", "l", "c"}); `t` is the bar open, ISO 8601 or epoch ms.
Every key but "bars" is optional. Sessions and day_start are wall-clock times
in `tz`; a session whose end is before its start runs past midnight. "fvg":
false skips gaps; min_size "auto" ignores gaps under a tenth of the median bar
range. A trade's "basis" shifts its marks onto a stand-in chart: the
stand-in's price minus the traded instrument's. "visible_bars" is about how
many bars the screenshot shows; lines that formed earlier start at its edge.

The output lists each level with the bars it came from, and a "drawings" list
whose items are ready for OpenMarket `chart_drawing_add` (tool, anchors in
epoch milliseconds, text, style). Nothing is invented: a level appears only
when the bars hold the whole window it is measured on.
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass
from datetime import datetime, time, timedelta, timezone
from zoneinfo import ZoneInfo

BLUE, GREEN, RED, AMBER, GREY = "#4DA3FF", "#26A69A", "#EF5350", "#F5B700", "#9E9E9E"


@dataclass
class Bar:
    t: datetime
    o: float
    h: float
    l: float
    c: float


def parse_time(value) -> datetime:
    if isinstance(value, (int, float)) or (isinstance(value, str) and value.isdigit()):
        n = int(value)
        return datetime.fromtimestamp(n / 1000 if n > 10**11 else n, timezone.utc)
    return datetime.fromisoformat(str(value).replace("Z", "+00:00")).astimezone(timezone.utc)


def parse_bars(raw) -> list[Bar]:
    # A whole OpenMarket `points` response, or one of its series, is accepted as is.
    if isinstance(raw, dict):
        raw = raw.get("data", raw)
        raw = raw["series"][0] if isinstance(raw.get("series"), list) else raw
        raw = raw.get("rows", raw.get("points", raw.get("bars", raw.get("candles", []))))
    bars = []
    for row in raw:
        if isinstance(row, (list, tuple)):
            t, o, h, l, c = row[:5]
        else:
            t = row.get("t", row.get("time", row.get("timestamp")))
            o, h, l, c = (row.get(k, row.get(n)) for k, n in (("o", "open"), ("h", "high"), ("l", "low"), ("c", "close")))
        bars.append(Bar(parse_time(t), float(o), float(h), float(l), float(c)))
    bars.sort(key=lambda b: b.t)
    if len(bars) < 3:
        raise ValueError("need at least three bars")
    return bars


def ms(t: datetime) -> int:
    return int(t.timestamp() * 1000)


def clock(text: str) -> time:
    hh, mm = text.split(":")
    return time(int(hh), int(mm))


def step(bars: list[Bar]) -> timedelta:
    return min(b.t - a.t for a, b in zip(bars, bars[1:]) if b.t > a.t)


def window(bars, start, end, interval):
    """Bars inside [start, end) and whether the bars cover that whole window."""
    inside = [b for b in bars if start <= b.t < end]
    covered = bool(inside) and bars[0].t <= start and bars[-1].t + interval >= end
    return inside, covered


def high_low(name, inside, start, end, color):
    hi = max(inside, key=lambda b: b.h)
    lo = min(inside, key=lambda b: b.l)
    return {
        "name": name,
        "high": hi.h, "high_time": hi.t.isoformat(),
        "low": lo.l, "low_time": lo.t.isoformat(),
        "from": start.isoformat(), "to": end.isoformat(),
        "color": color,
    }


def prior_day(bars, tz, day_start, interval):
    now = bars[-1].t.astimezone(tz)
    boundary = datetime.combine(now.date(), day_start, tz)
    if boundary > now:
        boundary -= timedelta(days=1)
    start = boundary - timedelta(days=1)
    while start.weekday() == 5 or (start + timedelta(days=1)).weekday() == 5:  # skip a Saturday-only day
        start -= timedelta(days=1)
    inside, covered = window(bars, start.astimezone(timezone.utc), boundary.astimezone(timezone.utc), interval)
    if not covered:
        return None, boundary
    return high_low("Previous day", inside, start, boundary, BLUE), boundary


def sessions(bars, tz, spec, interval):
    """The latest complete occurrence of each session."""
    found = []
    last = bars[-1].t + interval
    for name, span in spec.items():
        a, b = (clock(x) for x in span.split("-"))
        day = last.astimezone(tz).date()
        for back in range(0, 8):
            d = day - timedelta(days=back)
            start = datetime.combine(d, a, tz)
            end = datetime.combine(d if b > a else d + timedelta(days=1), b, tz)
            if end.astimezone(timezone.utc) > last:
                continue
            inside, covered = window(bars, start.astimezone(timezone.utc), end.astimezone(timezone.utc), interval)
            if covered:
                found.append(high_low(name, inside, start, end, GREY))
                break
    return found


def fvgs(bars, interval, min_size=0.0, keep=4):
    """Three-bar fair value gaps, with how far later bars have filled them.

    Only three consecutive bars count: a gap across a session break (an ETF's
    overnight, a weekend) is a price gap, not a fair value gap.
    """
    gaps = []
    for i in range(1, len(bars) - 1):
        a, c = bars[i - 1], bars[i + 1]
        if c.t - a.t != interval * 2:
            continue
        if c.l > a.h and c.l - a.h > min_size:
            gaps.append({"side": "bullish", "top": c.l, "bottom": a.h, "i": i})
        elif a.l > c.h and a.l - c.h > min_size:
            gaps.append({"side": "bearish", "top": a.l, "bottom": c.h, "i": i})
    result = []
    for g in gaps:
        later = bars[g["i"] + 2:]
        if g["side"] == "bullish":
            deepest = min((b.l for b in later), default=g["top"])
            filled = (g["top"] - max(deepest, g["bottom"])) / (g["top"] - g["bottom"])
        else:
            deepest = max((b.h for b in later), default=g["bottom"])
            filled = (min(deepest, g["top"]) - g["bottom"]) / (g["top"] - g["bottom"])
        filled = max(0.0, min(1.0, filled))
        if filled >= 1.0:
            continue
        mid = bars[g["i"]]
        result.append({
            "side": g["side"], "top": g["top"], "bottom": g["bottom"],
            "time": mid.t.isoformat(), "filled": round(filled, 2),
            "status": "open" if filled == 0 else "partly filled",
        })
    return result[-keep:] if keep else result


def line(price, at, right, text, color, dashed=False):
    """A flat line from where the level formed, extended to the right edge.

    A TrendLine with two equal prices is used because the chart refuses a
    one-anchor HorizontalRay even though its schema lists one anchor.
    """
    return {"tool": "TrendLine", "anchors": [{"role": "start", "time": ms(at), "price": price},
                                             {"role": "end", "time": ms(right), "price": price}],
            "text": text, "style": {"color": color, "fontColor": color, "lineWidth": 1,
                                     "lineStyle": "dashed" if dashed else "solid", "textPosition": "left",
                                     "extendSides": ["right"]}}


def box(t0, p0, t1, p1, color, dashed=False):
    return {"tool": "Rectangle", "anchors": [{"role": "from", "time": ms(t0), "price": p0},
                                             {"role": "to", "time": ms(t1), "price": p1}],
            "style": {"color": color + "22", "borderColor": color + "AA", "lineWidth": 1,
                      "lineStyle": "dashed" if dashed else "solid"}}


def fmt(x: float) -> str:
    return f"{x:,.2f}".rstrip("0").rstrip(".")


def drawings(levels, bars, interval, events, trade, label, visible_bars=200):
    """Drawings for chart_drawing_add.

    A screenshot shows roughly the newest `visible_bars` bars, so a line that
    formed earlier starts at the left edge of that view instead; its label sits
    at the line's left end and would otherwise be cut off.
    """
    out = []
    tag = f" ({label})" if label else ""
    right = bars[-1].t + interval * 3
    left = bars[-1].t - interval * visible_bars

    def ray(price, at, text, color, dashed=False):
        return line(price, max(at, left), right, text, color, dashed)

    if levels.get("previous_day"):
        d = levels["previous_day"]
        out.append(ray(d["high"], parse_time(d["high_time"]), f"PDH {fmt(d['high'])}{tag}", BLUE))
        out.append(ray(d["low"], parse_time(d["low_time"]), f"PDL {fmt(d['low'])}{tag}", BLUE))
    for s in levels.get("sessions", []):
        out.append(box(parse_time(s["from"]), s["high"], parse_time(s["to"]), s["low"], GREY))
        out.append(ray(s["high"], parse_time(s["high_time"]), f"{s['name']} high {fmt(s['high'])}", GREY, True))
        out.append(ray(s["low"], parse_time(s["low_time"]), f"{s['name']} low {fmt(s['low'])}", GREY, True))
    for g in levels.get("fvgs", []):
        color = GREEN if g["side"] == "bullish" else RED
        out.append(box(parse_time(g["time"]) - interval, g["top"], right, g["bottom"], color, g["status"] != "open"))
    for e in events or []:
        t = parse_time(e["t"])
        out.append({"tool": "VerticalLine", "anchors": [{"role": "point", "time": ms(t), "price": bars[-1].c}],
                    "text": e["text"], "style": {"color": AMBER, "fontColor": AMBER, "lineWidth": 1, "lineStyle": "dashed"}})
    if trade:
        side = trade["side"].lower()
        shift = float(trade.get("basis", 0))  # stand-in chart price minus the traded instrument's
        t0 = parse_time(trade["entry_time"])
        exit_time = parse_time(trade["exit_time"]) if trade.get("exit_time") else None
        end = max(exit_time or t0 + interval * 6, t0 + interval * 2)
        entry = float(trade["entry_price"])
        if trade.get("stop") is None:
            out.append(line(entry + shift, t0, end, f"entry {fmt(entry)}", BLUE))
            out[-1]["style"]["extendSides"] = []
            if trade.get("target") is not None:
                target = float(trade["target"])
                out.append(line(target + shift, t0, end, f"target {fmt(target)}", GREEN))
                out[-1]["style"]["extendSides"] = []
        else:
            anchors = [{"role": "entry", "time": ms(t0), "price": entry + shift},
                       {"role": "stop", "time": ms(end), "price": float(trade["stop"]) + shift}]
            if trade.get("target") is not None:
                anchors.append({"role": "target", "time": ms(end), "price": float(trade["target"]) + shift})
            out.append({"tool": "LongPosition" if side in ("long", "buy") else "ShortPosition", "anchors": anchors})
        if trade.get("exit_price") is not None and exit_time is not None:
            px = float(trade["exit_price"])
            out.append(line(px + shift, exit_time, exit_time + interval * 2, f"exit {fmt(px)}", AMBER))
            out[-1]["style"]["extendSides"] = []
    return out


def run(data: dict) -> dict:
    bars = parse_bars(data["bars"])
    tz = ZoneInfo(data.get("tz", "America/New_York"))
    interval = step(bars)
    levels: dict = {"bars": len(bars), "first": bars[0].t.isoformat(), "last": bars[-1].t.isoformat(),
                    "interval_minutes": interval.total_seconds() / 60, "last_close": bars[-1].c, "gaps": []}
    day, _ = prior_day(bars, tz, clock(data.get("day_start", "18:00")), interval)
    if day:
        levels["previous_day"] = day
    else:
        levels["gaps"].append("previous day: bars do not cover the whole prior trading day")
    spec = data.get("sessions", {"Asia": "20:00-00:00", "London": "02:00-05:00"})
    levels["sessions"] = sessions(bars, tz, spec, interval)
    for name in set(spec) - {s["name"] for s in levels["sessions"]}:
        levels["gaps"].append(f"{name}: no complete session in the bars")
    f = data.get("fvg", {})
    if f is not False:
        ranges = sorted(b.h - b.l for b in bars)
        floor = f.get("min_size", "auto")
        floor = 0.1 * ranges[len(ranges) // 2] if floor == "auto" else float(floor)
        levels["fvgs"] = fvgs(bars, interval, floor, int(f.get("max", 4)))
    if data.get("trade"):
        levels["trade"] = data["trade"]
    levels["drawings"] = drawings(levels, bars, interval, data.get("events"), data.get("trade"),
                                  data.get("label", ""), int(data.get("visible_bars", 200)))
    return levels


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("input")
    parser.add_argument("--output")
    args = parser.parse_args()
    with open(args.input, encoding="utf-8") as fh:
        result = run(json.load(fh))
    text = json.dumps(result, indent=2)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as fh:
            fh.write(text)
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
