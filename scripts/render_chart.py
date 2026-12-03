"""Draw candles and the levels from levels.py as an SVG picture, with no chart connector.

    python scripts/levels.py input.json --output levels.json
    python scripts/render_chart.py input.json levels.json --output chart.svg [--title "..."]

The last rung of the chart ladder: when no chart connector can render a
picture, the bars from any data source (Alpaca, OpenMarket points, a broker)
still become an annotated chart. It needs only the Python standard library.
Show the SVG in the chat (an image or artifact where the app supports it) or
give the file. `--bars N` keeps the newest N bars (default 160).
"""

from __future__ import annotations

import argparse
import json
import sys
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from levels import parse_bars, parse_time  # noqa: E402

W, H, PAD_L, PAD_R, PAD_T, PAD_B = 1200, 560, 10, 90, 34, 28
UP, DOWN, TEXT, GRID = "#26A69A", "#EF5350", "#333333", "#E6E6E6"


def render(bars_raw, levels: dict, title: str = "", keep: int = 160) -> str:
    bars = parse_bars(bars_raw)[-keep:]
    t0, t1 = bars[0].t, bars[-1].t
    span = (t1 - t0).total_seconds() or 1
    drawn = [d for d in levels.get("drawings", [])]
    prices = [b.h for b in bars] + [b.l for b in bars]
    lo, hi = min(prices), max(prices)
    for d in drawn:
        for a in d["anchors"]:
            if d["tool"] != "VerticalLine" and lo - (hi - lo) * 0.3 <= a["price"] <= hi + (hi - lo) * 0.3:
                lo, hi = min(lo, a["price"]), max(hi, a["price"])
    pad = (hi - lo) * 0.04 or 1
    lo, hi = lo - pad, hi + pad
    plot_w, plot_h = W - PAD_L - PAD_R, H - PAD_T - PAD_B
    # Candles sit on an even grid by index, so session breaks do not leave holes.
    slot = plot_w / len(bars)

    def x_at(ms: int) -> float:
        t = ms / 1000
        if t <= bars[0].t.timestamp():
            return PAD_L
        for i, b in enumerate(bars):
            if b.t.timestamp() >= t:
                return PAD_L + slot * (i + 0.5)
        extra = (t - t1.timestamp()) / (span / max(len(bars) - 1, 1))
        return min(PAD_L + slot * (len(bars) - 0.5 + extra), PAD_L + plot_w)

    def y(p: float) -> float:
        return PAD_T + (hi - p) / (hi - lo) * plot_h

    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
           f'font-family="Helvetica,Arial,sans-serif" font-size="12">',
           f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>']
    for k in range(6):
        p = lo + (hi - lo) * k / 5
        out.append(f'<line x1="{PAD_L}" x2="{PAD_L + plot_w}" y1="{y(p):.1f}" y2="{y(p):.1f}" stroke="{GRID}"/>')
        out.append(f'<text x="{PAD_L + plot_w + 6}" y="{y(p) + 4:.1f}" fill="#777">{p:,.2f}</text>')
    for d in drawn:
        style = d.get("style", {})
        color = style.get("borderColor", style.get("color", "#4DA3FF"))[:7]
        dash = ' stroke-dasharray="5,4"' if style.get("lineStyle") == "dashed" else ""
        a = {x["role"]: x for x in d["anchors"]}
        if d["tool"] == "Rectangle":
            x0, x1 = x_at(a["from"]["time"]), x_at(a["to"]["time"])
            y0, y1 = sorted((y(a["from"]["price"]), y(a["to"]["price"])))
            out.append(f'<rect x="{min(x0, x1):.1f}" y="{y0:.1f}" width="{abs(x1 - x0) or 2:.1f}" height="{y1 - y0 or 1:.1f}" '
                       f'fill="{color}" fill-opacity="0.13" stroke="{color}"{dash}/>')
        elif d["tool"] == "TrendLine":
            x0 = x_at(a["start"]["time"])
            x1 = PAD_L + plot_w if "right" in style.get("extendSides", []) else x_at(a["end"]["time"])
            yy = y(a["start"]["price"])
            out.append(f'<line x1="{x0:.1f}" x2="{x1:.1f}" y1="{yy:.1f}" y2="{yy:.1f}" stroke="{color}"{dash}/>')
            out.append(f'<text x="{x0 + 3:.1f}" y="{yy - 4:.1f}" fill="{color}">{escape(d.get("text", ""))}</text>')
        elif d["tool"] == "VerticalLine":
            xx = x_at(a["point"]["time"])
            out.append(f'<line x1="{xx:.1f}" x2="{xx:.1f}" y1="{PAD_T}" y2="{PAD_T + plot_h}" stroke="{color}"{dash}/>')
            out.append(f'<text x="{xx + 3:.1f}" y="{PAD_T + 12}" fill="{color}">{escape(d.get("text", ""))}</text>')
        elif d["tool"] in ("LongPosition", "ShortPosition"):
            x0, x1 = x_at(a["entry"]["time"]), x_at(a["stop"]["time"])
            x1 = max(x1, x0 + slot * 4)
            entry = a["entry"]["price"]
            for role, fill in (("target", UP), ("stop", DOWN)):
                if role in a:
                    y0, y1 = sorted((y(entry), y(a[role]["price"])))
                    out.append(f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{x1 - x0:.1f}" height="{y1 - y0:.1f}" '
                               f'fill="{fill}" fill-opacity="0.2"/>')
                    out.append(f'<text x="{x1 + 3:.1f}" y="{y(a[role]["price"]) + 4:.1f}" fill="{fill}">'
                               f'{role} {a[role]["price"]:,.2f}</text>')
            out.append(f'<line x1="{x0:.1f}" x2="{x1:.1f}" y1="{y(entry):.1f}" y2="{y(entry):.1f}" stroke="{TEXT}"/>')
            out.append(f'<text x="{x1 + 3:.1f}" y="{y(entry) + 4:.1f}" fill="{TEXT}">entry {entry:,.2f}</text>')
    for i, b in enumerate(bars):
        cx = PAD_L + slot * (i + 0.5)
        color = UP if b.c >= b.o else DOWN
        top, bot = y(max(b.o, b.c)), y(min(b.o, b.c))
        out.append(f'<line x1="{cx:.1f}" x2="{cx:.1f}" y1="{y(b.h):.1f}" y2="{y(b.l):.1f}" stroke="{color}"/>')
        out.append(f'<rect x="{cx - slot * 0.35:.1f}" y="{top:.1f}" width="{slot * 0.7:.1f}" '
                   f'height="{max(bot - top, 1):.1f}" fill="{color}"/>')
    for i in range(0, len(bars), max(len(bars) // 8, 1)):
        cx = PAD_L + slot * (i + 0.5)
        out.append(f'<text x="{cx:.1f}" y="{H - 8}" fill="#777" text-anchor="middle">'
                   f'{bars[i].t.strftime("%m-%d %H:%M")}Z</text>')
    out.append(f'<text x="{PAD_L}" y="20" font-size="15" font-weight="bold" fill="{TEXT}">{escape(title)}</text>')
    out.append("</svg>")
    return "\n".join(out)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("input", help="the levels.py input (holds the bars)")
    parser.add_argument("levels", help="the levels.py output (holds the drawings)")
    parser.add_argument("--output", required=True)
    parser.add_argument("--title", default="")
    parser.add_argument("--bars", type=int, default=160)
    args = parser.parse_args()
    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    levels = json.loads(Path(args.levels).read_text(encoding="utf-8"))
    Path(args.output).write_text(render(data["bars"], levels, args.title, args.bars), encoding="utf-8")
    print(args.output)
    return 0


if __name__ == "__main__":
    sys.exit(main())
