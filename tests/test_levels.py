import sys
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import levels  # noqa: E402
import render_chart  # noqa: E402

START = datetime(2026, 12, 1, 23, 0, tzinfo=timezone.utc)  # 18:00 New York, a trading-day start


def hourly(n, price=100.0, start=START):
    """Flat hourly bars: open = close = price, range 1."""
    return [{"t": (start + timedelta(hours=i)).isoformat(), "o": price, "h": price + 0.5,
             "l": price - 0.5, "c": price} for i in range(n)]


def by_name(result, tool):
    return [d for d in result["drawings"] if d["tool"] == tool]


class PreviousDay(unittest.TestCase):
    def test_high_and_low_of_the_prior_trading_day(self):
        bars = hourly(40)
        bars[5]["h"] = 120  # inside the prior day (Dec 1 18:00 to Dec 2 18:00 New York)
        bars[10]["l"] = 80
        bars[30]["h"] = 200  # today, must not count
        day = levels.run({"bars": bars, "sessions": {}})["previous_day"]
        self.assertEqual((day["high"], day["low"]), (120, 80))
        self.assertEqual(day["high_time"], bars[5]["t"])

    def test_missing_history_is_a_gap_not_a_guess(self):
        result = levels.run({"bars": hourly(30, start=START + timedelta(hours=10)), "sessions": {}})
        self.assertNotIn("previous_day", result)
        self.assertTrue(any("previous day" in g for g in result["gaps"]))


class Sessions(unittest.TestCase):
    def test_session_across_midnight(self):
        bars = hourly(40)
        bars[2]["h"] = 140  # the earlier Asia session (Dec 1, 20:00 New York)
        bars[26]["h"] = 130  # 2026-12-03 01:00Z = 20:00 New York on Dec 2, the latest Asia open
        result = levels.run({"bars": bars, "sessions": {"Asia": "20:00-00:00"}})
        asia = result["sessions"][0]
        self.assertEqual(asia["high"], 130)
        self.assertEqual((asia["from"], asia["to"]), ("2026-12-02T20:00:00-05:00", "2026-12-03T00:00:00-05:00"))

    def test_incomplete_session_is_reported(self):
        result = levels.run({"bars": hourly(3), "sessions": {"London": "02:00-05:00"}})
        self.assertEqual(result["sessions"], [])
        self.assertIn("London: no complete session in the bars", result["gaps"])


class FairValueGaps(unittest.TestCase):
    def test_bullish_gap_and_its_fill(self):
        candles = [(100, 101, 99, 100), (100, 110, 100, 109), (109, 112, 105, 111),
                   (111, 112, 103, 104), (104, 105, 103, 104)]
        bars = [{"t": (START + timedelta(minutes=i)).isoformat(), "o": o, "h": h, "l": lo, "c": c}
                for i, (o, h, lo, c) in enumerate(candles)]
        gaps = levels.run({"bars": bars, "sessions": {}, "fvg": {"min_size": 0}})["fvgs"]
        self.assertEqual(len(gaps), 1)
        g = gaps[0]
        self.assertEqual((g["side"], g["bottom"], g["top"]), ("bullish", 101, 105))
        self.assertEqual((g["status"], g["filled"]), ("partly filled", 0.5))

    def test_gap_across_a_session_break_is_ignored(self):
        bars = hourly(3)
        bars[2]["t"] = (START + timedelta(hours=20)).isoformat()
        bars[2]["l"] = bars[2]["o"] = bars[2]["c"] = 150
        bars[2]["h"] = 151
        bars.append({"t": (START + timedelta(hours=21)).isoformat(), "o": 150, "h": 151, "l": 149, "c": 150})
        self.assertEqual(levels.run({"bars": bars, "sessions": {}})["fvgs"], [])

    def test_filled_gap_is_dropped(self):
        candles = [(100, 101, 99, 100), (100, 110, 100, 109), (109, 112, 105, 111), (111, 112, 100, 101)]
        bars = [{"t": (START + timedelta(minutes=i)).isoformat(), "o": o, "h": h, "l": lo, "c": c}
                for i, (o, h, lo, c) in enumerate(candles)]
        self.assertEqual(levels.run({"bars": bars, "sessions": {}, "fvg": {"min_size": 0}})["fvgs"], [])


class Drawings(unittest.TestCase):
    def test_levels_are_flat_two_anchor_lines_in_milliseconds(self):
        bars = hourly(40)
        result = levels.run({"bars": bars, "sessions": {}})
        lines = by_name(result, "TrendLine")
        self.assertEqual([d["text"] for d in lines], ["PDH 100.5", "PDL 99.5"])
        for d in lines:
            start, end = d["anchors"]
            self.assertEqual((start["role"], end["role"]), ("start", "end"))
            self.assertEqual(start["price"], end["price"])
            self.assertEqual(len(str(start["time"])), 13)

    def test_old_levels_start_at_the_visible_edge(self):
        bars = hourly(40)
        bars[1]["h"] = 120
        result = levels.run({"bars": bars, "sessions": {}, "visible_bars": 10})
        pdh = by_name(result, "TrendLine")[0]
        edge = levels.ms(levels.parse_time(bars[-1]["t"]) - timedelta(hours=10))
        self.assertEqual(pdh["anchors"][0]["time"], edge)

    def test_trade_position_with_basis(self):
        bars = hourly(40)
        trade = {"side": "short", "entry_time": bars[30]["t"], "entry_price": 100, "stop": 102,
                 "target": 96, "exit_time": bars[33]["t"], "exit_price": 97, "basis": 10}
        result = levels.run({"bars": bars, "sessions": {}, "fvg": False, "trade": trade})
        pos = by_name(result, "ShortPosition")[0]
        prices = {a["role"]: a["price"] for a in pos["anchors"]}
        self.assertEqual(prices, {"entry": 110, "stop": 112, "target": 106})
        exit_line = [d for d in by_name(result, "TrendLine") if d["text"].startswith("exit")][0]
        self.assertEqual((exit_line["text"], exit_line["anchors"][0]["price"]), ("exit 97", 107))

    def test_unknown_stop_keeps_verified_entry_and_exit(self):
        bars = hourly(40)
        trade = {"side": "long", "entry_time": bars[30]["t"], "entry_price": 100,
                 "exit_time": bars[31]["t"], "exit_price": 101}
        result = levels.run({"bars": bars, "sessions": {}, "fvg": False, "trade": trade})
        trade_lines = [d for d in by_name(result, "TrendLine") if d["text"].startswith(("entry", "exit"))]
        self.assertEqual([d["text"] for d in trade_lines], ["entry 100", "exit 101"])
        self.assertEqual(trade_lines[1]["anchors"][0]["time"], levels.ms(levels.parse_time(bars[31]["t"])))
        self.assertEqual(by_name(result, "LongPosition"), [])

    def test_events_become_vertical_lines(self):
        bars = hourly(40)
        result = levels.run({"bars": bars, "sessions": {}, "events": [{"t": bars[35]["t"], "text": "CPI 08:30 ET"}]})
        self.assertEqual(by_name(result, "VerticalLine")[0]["text"], "CPI 08:30 ET")

    def test_points_rows_are_accepted(self):
        rows = [[b["t"], b["o"], b["h"], b["l"], b["c"], 1.0] for b in hourly(5)]
        self.assertEqual(levels.run({"bars": rows, "sessions": {}})["bars"], 5)


class Render(unittest.TestCase):
    def test_position_labels_and_shading_stay_left_of_price_axis(self):
        bars = hourly(10)
        trade = {"side": "long", "entry_time": bars[-2]["t"], "entry_price": 100,
                 "stop": 99, "target": 102, "exit_time": bars[-1]["t"], "exit_price": 99}
        result = levels.run({"bars": bars, "sessions": {}, "trade": trade})
        shapes = render_chart.shapes(bars, result)
        right = render_chart.W - render_chart.PAD_R
        shade = [s for s in shapes if s[0] == "rect" and s[6] == 0.2]
        self.assertEqual(len(shade), 2)
        self.assertTrue(all(s[1] + s[3] <= right for s in shade))
        labels = [s for s in shapes if s[0] == "text" and s[3].startswith(("stop", "entry", "target", "exit"))]
        self.assertEqual(len(labels), 4)
        self.assertTrue(all(s[1] <= right and s[-1] == "end" for s in labels))

    def test_svg_holds_candles_levels_and_position(self):
        bars = hourly(40)
        trade = {"side": "long", "entry_time": bars[30]["t"], "entry_price": 100, "stop": 99, "target": 102}
        result = levels.run({"bars": bars, "sessions": {"Asia": "20:00-00:00"}, "trade": trade})
        svg = render_chart.render(bars, result, "test & title")
        self.assertTrue(svg.startswith("<svg"))
        self.assertIn("PDH 100.5", svg)
        self.assertIn("entry 100.00", svg)
        self.assertIn("test &amp; title", svg)
        self.assertEqual(svg.count('fill="#26A69A"/>') + svg.count('fill="#EF5350"/>'), 40)

    def test_png_is_written(self):
        import tempfile
        try:
            import PIL  # noqa: F401
        except ImportError:
            self.skipTest("Pillow not installed")
        bars = hourly(40)
        result = levels.run({"bars": bars, "sessions": {}})
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / "chart.png"
            render_chart.to_png(render_chart.shapes(bars, result, "t"), str(out))
            self.assertEqual(out.read_bytes()[:8], b"\x89PNG\r\n\x1a\n")


if __name__ == "__main__":
    unittest.main()
