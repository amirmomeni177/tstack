"""Draw candles and the levels from levels.py as an SVG picture, with no chart connector.

    python scripts/levels.py input.json --output levels.json
    python scripts/render_chart.py input.json levels.json --output chart.png [--title "..."]

The last rung of the chart ladder: when no chart connector can render a
picture, the bars from any data source (Alpaca, OpenMarket points, a broker)
still become an annotated chart. It is also how a picture reaches the chat
when the app cannot show the screenshot tool's image itself. `.png` output
needs Pillow (in the Claude apps' code sandbox); `.svg` needs only the
standard library. `--bars N` keeps the newest N bars (default 160).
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


def shapes(bars_raw, levels: dict, title: str = "", keep: int = 160) -> list[tuple]:
    """The picture as plain shapes, so it can be written as SVG or PNG."""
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

    # ("rect", x, y, w, h, fill, opacity, stroke, dashed) ("line", x1, y1, x2, y2, color, dashed)
    # ("text", x, y, text, color, size, bold, anchor)
    out = [("rect", 0, 0, W, H, "#FFFFFF", 1.0, None, False)]
    for k in range(6):
        p = lo + (hi - lo) * k / 5
        out.append(("line", PAD_L, y(p), PAD_L + plot_w, y(p), GRID, False))
        out.append(("text", PAD_L + plot_w + 6, y(p) + 4, f"{p:,.2f}", "#777777", 12, False, "start"))
    for d in drawn:
        style = d.get("style", {})
        color = style.get("borderColor", style.get("color", "#4DA3FF"))[:7]
        dash = style.get("lineStyle") == "dashed"
        a = {x["role"]: x for x in d["anchors"]}
        if d["tool"] == "Rectangle":
            x0, x1 = x_at(a["from"]["time"]), x_at(a["to"]["time"])
            y0, y1 = sorted((y(a["from"]["price"]), y(a["to"]["price"])))
            out.append(("rect", min(x0, x1), y0, abs(x1 - x0) or 2, y1 - y0 or 1, color, 0.13, color, dash))
        elif d["tool"] == "TrendLine":
            x0 = x_at(a["start"]["time"])
            x1 = PAD_L + plot_w if "right" in style.get("extendSides", []) else x_at(a["end"]["time"])
            yy = y(a["start"]["price"])
            out.append(("line", x0, yy, x1, yy, color, dash))
            label_x, align = (x0 - 3, "end") if x0 > W - PAD_R - 105 else (x0 + 3, "start")
            label = d.get("text", "")
            offset = 12 if label.startswith("exit ") else 4
            out.append(("text", label_x, yy - offset, label, color, 12, False, align))
        elif d["tool"] == "VerticalLine":
            xx = x_at(a["point"]["time"])
            out.append(("line", xx, PAD_T, xx, PAD_T + plot_h, color, dash))
            out.append(("text", xx + 3, PAD_T + 12, d.get("text", ""), color, 12, False, "start"))
        elif d["tool"] in ("LongPosition", "ShortPosition"):
            x0, x1 = x_at(a["entry"]["time"]), x_at(a["stop"]["time"])
            x1 = min(max(x1, x0 + slot * 4), W - PAD_R)
            label_x, align = (x1 - 3, "end") if x1 > W - PAD_R - 105 else (x1 + 3, "start")
            entry = a["entry"]["price"]
            for role, fill in (("target", UP), ("stop", DOWN)):
                if role in a:
                    y0, y1 = sorted((y(entry), y(a[role]["price"])))
                    out.append(("rect", x0, y0, x1 - x0, y1 - y0, fill, 0.2, None, False))
                    out.append(("text", label_x, y(a[role]["price"]) + 4, f'{role} {a[role]["price"]:,.2f}',
                                fill, 12, False, align))
            out.append(("line", x0, y(entry), x1, y(entry), TEXT, False))
            out.append(("text", label_x, y(entry) + 4, f"entry {entry:,.2f}", TEXT, 12, False, align))
    for i, b in enumerate(bars):
        cx = PAD_L + slot * (i + 0.5)
        color = UP if b.c >= b.o else DOWN
        top, bot = y(max(b.o, b.c)), y(min(b.o, b.c))
        out.append(("line", cx, y(b.h), cx, y(b.l), color, False))
        out.append(("rect", cx - slot * 0.35, top, slot * 0.7, max(bot - top, 1), color, 1.0, None, False))
    for i in range(0, len(bars), (len(bars) + 7) // 8):
        cx = PAD_L + slot * (i + 0.5)
        align = "start" if cx < 50 else "middle"
        out.append(("text", cx, H - 8, f'{bars[i].t.strftime("%m-%d %H:%M")}Z', "#777777", 12, False, align))
    out.append(("text", PAD_L, 20, title, TEXT, 15, True, "start"))
    return out


def to_svg(items: list[tuple]) -> str:
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
           f'font-family="Helvetica,Arial,sans-serif" font-size="12">']
    for s in items:
        if s[0] == "rect":
            _, x, y, w, h, fill, op, stroke, dash = s
            extra = (f' fill-opacity="{op}"' if op < 1 else "") + (f' stroke="{stroke}"' if stroke else "")
            extra += ' stroke-dasharray="5,4"' if dash else ""
            out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}"{extra}/>')
        elif s[0] == "line":
            _, x1, y1, x2, y2, color, dash = s
            extra = ' stroke-dasharray="5,4"' if dash else ""
            out.append(f'<line x1="{x1:.1f}" x2="{x2:.1f}" y1="{y1:.1f}" y2="{y2:.1f}" stroke="{color}"{extra}/>')
        else:
            _, x, y, text, color, size, bold, anchor = s
            extra = (f' font-size="{size}"' if size != 12 else "") + (' font-weight="bold"' if bold else "")
            extra += f' text-anchor="{anchor}"' if anchor != "start" else ""
            out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}"{extra}>{escape(text)}</text>')
    out.append("</svg>")
    return "\n".join(out)


def to_png(items: list[tuple], path: str, scale: int = 2) -> None:
    """Write the picture as a PNG with Pillow, which the chat apps show as an image."""
    from PIL import Image, ImageDraw, ImageFont

    def font(size, bold):
        names = ("DejaVuSans-Bold.ttf", "Arial Bold.ttf", "arialbd.ttf") if bold else \
                ("DejaVuSans.ttf", "Arial.ttf", "arial.ttf")
        for name in names:
            try:
                return ImageFont.truetype(name, size * scale)
            except OSError:
                continue
        return ImageFont.load_default()

    def rgb(hex_color, alpha=255):
        h = hex_color.lstrip("#")
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (alpha,)

    img = Image.new("RGBA", (W * scale, H * scale), (255, 255, 255, 255))
    text_anchors = {"start": "ls", "middle": "ms", "end": "rs"}
    for s in items:
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        draw = ImageDraw.Draw(layer)
        k = scale
        if s[0] == "rect":
            _, x, y, w, h, fill, op, stroke, dash = s
            draw.rectangle([x * k, y * k, (x + w) * k, (y + h) * k], fill=rgb(fill, int(op * 255)),
                           outline=rgb(stroke) if stroke else None, width=k)
        elif s[0] == "line":
            _, x1, y1, x2, y2, color, dash = s
            if dash and x1 != x2:
                xs = x1
                while xs < x2:
                    draw.line([xs * k, y1 * k, min(xs + 5, x2) * k, y2 * k], fill=rgb(color), width=k)
                    xs += 9
            else:
                draw.line([x1 * k, y1 * k, x2 * k, y2 * k], fill=rgb(color), width=k)
        else:
            _, x, y, text, color, size, bold, anchor = s
            draw.text((x * k, y * k), text, fill=rgb(color), font=font(size, bold),
                      anchor=text_anchors[anchor])
        img = Image.alpha_composite(img, layer)
    img.convert("RGB").save(path, "PNG")


def render(bars_raw, levels: dict, title: str = "", keep: int = 160) -> str:
    return to_svg(shapes(bars_raw, levels, title, keep))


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
    items = shapes(data["bars"], levels, args.title, args.bars)
    if args.output.lower().endswith(".png"):
        to_png(items, args.output)
    else:
        Path(args.output).write_text(to_svg(items), encoding="utf-8")
    print(args.output)
    return 0


if __name__ == "__main__":
    sys.exit(main())
