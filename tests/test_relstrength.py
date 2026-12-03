import sys
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import relstrength  # noqa: E402

START = datetime(2026, 12, 1, 23, 0, tzinfo=timezone.utc)  # 18:00 New York


def path(n, drift, start=START, base=100.0):
    """Hourly bars that drift by `drift` per bar."""
    out = []
    for i in range(n):
        o = base + drift * i
        c = o + drift
        out.append({"t": (start + timedelta(hours=i)).isoformat(), "o": o,
                    "h": max(o, c) + 0.1, "l": min(o, c) - 0.1, "c": c})
    return out


class Ranking(unittest.TestCase):
    def test_leader_and_laggard_from_the_day_open(self):
        data = {"series": {"A": path(40, 0.5), "B": path(40, 0.1), "C": path(40, -0.2)}, "sessions": {}}
        r = relstrength.run(data)
        self.assertEqual(r["anchor"], "Day open")
        self.assertEqual([x["market"] for x in r["ranking"]], ["A", "B", "C"])
        self.assertEqual((r["leader"], r["laggard"]), ("A", "C"))

    def test_thin_market_is_left_out(self):
        thin = path(40, 1.0)
        thin = thin[:24] + thin[24::6]  # today mostly missing
        r = relstrength.run({"series": {"A": path(40, 0.5), "B": path(40, 0.1), "T": thin}, "sessions": {}})
        self.assertTrue(r["markets"]["T"]["thin"])
        self.assertNotIn("T", [x["market"] for x in r["ranking"]])
        self.assertTrue(any(n.startswith("T:") for n in r["notes"]))

    def test_inverse_market_falling_counts_as_strength(self):
        data = {"series": {"EURUSD": path(40, 0.1), "DXY": path(40, -0.5)}, "inverse": ["DXY"], "sessions": {}}
        r = relstrength.run(data)
        self.assertEqual(r["leader"], "DXY")

    def test_needs_two_markets(self):
        with self.assertRaises(ValueError):
            relstrength.run({"series": {"A": path(10, 1)}})

    def test_raw_points_response_is_accepted(self):
        rows = [[b["t"], b["o"], b["h"], b["l"], b["c"], 1.0] for b in path(40, 0.3)]
        raw = {"data": {"series": [{"columns": ["t", "open", "high", "low", "close", "volume"], "rows": rows}]}}
        r = relstrength.run({"series": {"A": raw, "B": path(40, 0.1)}, "sessions": {}})
        self.assertEqual(r["leader"], "A")


class Smt(unittest.TestCase):
    def test_one_market_takes_the_prior_high_and_the_other_does_not(self):
        a, b = path(40, 0.0), path(40, 0.0)
        a[30]["h"] = 200  # today, above the prior day high
        r = relstrength.run({"series": {"A": a, "B": b}, "sessions": {}})
        pdh = [s for s in r["smt"] if s["level"] == "Previous day high"][0]
        self.assertEqual((pdh["taken_by"], pdh["held_by"], pdh["divergence"]), (["A"], ["B"], True))

    def test_inverse_market_uses_its_low(self):
        a, dxy = path(40, 0.0), path(40, 0.0)
        a[30]["h"] = 200
        dxy[30]["l"] = 1  # the inverse market breaks its low: the same move
        r = relstrength.run({"series": {"A": a, "DXY": dxy}, "inverse": ["DXY"], "sessions": {}})
        pdh = [s for s in r["smt"] if s["level"] == "Previous day high"][0]
        self.assertFalse(pdh["divergence"])


if __name__ == "__main__":
    unittest.main()
