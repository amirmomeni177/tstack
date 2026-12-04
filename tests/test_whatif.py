import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import whatif  # noqa: E402


def bars(*ohlc, start_minute=30):
    return [{"t": f"2026-12-01T14:{start_minute + i:02d}:00Z", "o": o, "h": h, "l": l, "c": c}
            for i, (o, h, l, c) in enumerate(ohlc)]


LONG = {"side": "long", "entry_time": "2026-12-01T14:30:20Z", "entry_price": "100", "stop": "90"}
SHORT = {"side": "short", "entry_time": "2026-12-01T14:30:20Z", "entry_price": "100", "stop": "110"}


def scenario(trade, candles, **rule):
    rule.setdefault("name", "test")
    return whatif.run({"trade": trade, "bars": candles, "scenarios": [rule]})["scenarios"][0]


class Exits(unittest.TestCase):
    def test_long_reaches_target(self):
        result = scenario(LONG, bars((100, 105, 99, 104), (104, 121, 103, 120)), target_r="2")
        self.assertEqual((result["exit_reason"], result["exit_price"], result["r"]), ("target", "120", "2"))
        self.assertEqual(result["mae_r"], "-0.1")
        self.assertEqual(result["flags"], [])

    def test_long_stopped(self):
        result = scenario(LONG, bars((100, 102, 98, 99), (99, 100, 89, 90)), target_r="3")
        self.assertEqual((result["exit_reason"], result["r"]), ("stop", "-1"))

    def test_short_mirrors_long(self):
        result = scenario(SHORT, bars((100, 101, 95, 96), (96, 97, 79, 80)), target_r="2")
        self.assertEqual((result["exit_reason"], result["exit_price"], result["r"]), ("target", "80", "2"))

    def test_gap_through_stop_fills_at_open(self):
        result = scenario(LONG, bars((100, 101, 99, 100), (85, 86, 84, 85)))
        self.assertEqual((result["exit_price"], result["r"]), ("85", "-1.5"))
        self.assertIn("gapped", result["flags"][0])

    def test_stop_and_target_in_one_bar_takes_stop(self):
        result = scenario(LONG, bars((100, 101, 99, 100), (100, 125, 85, 100)), target_r="2")
        self.assertEqual(result["exit_reason"], "stop")
        self.assertTrue(any(f.startswith("ambiguous") for f in result["flags"]))

    def test_hit_in_entry_bar_is_flagged(self):
        result = scenario(LONG, bars((100, 101, 89, 95)))
        self.assertEqual(result["exit_reason"], "stop")
        self.assertTrue(any("entry bar" in f for f in result["flags"]))

    def test_bars_before_the_entry_bar_are_ignored(self):
        candles = bars((95, 96, 80, 95), (100, 101, 99, 100), (100, 121, 99, 120), start_minute=29)
        self.assertEqual(scenario(LONG, candles, target_r="2")["exit_reason"], "target")

    def test_breakeven_moves_stop_from_next_bar(self):
        candles = bars((100, 101, 99, 100), (100, 111, 99, 110), (110, 111, 99, 100))
        result = scenario(LONG, candles, breakeven_at_r="1", target_r="3")
        self.assertEqual((result["exit_reason"], result["r"], result["mfe_r"]), ("breakeven", "0", "1.1"))

    def test_time_stop_exits_at_open(self):
        candles = bars((100, 101, 99, 100), (100, 103, 99, 102), (102, 104, 101, 103))
        result = scenario(LONG, candles, max_hold_minutes="1")
        self.assertEqual((result["exit_reason"], result["exit_price"]), ("time", "102"))

    def test_open_when_data_ends(self):
        result = scenario(LONG, bars((100, 103, 99, 102)))
        self.assertEqual((result["exit_reason"], result["r"]), ("open", "0.2"))

    def test_stop_r_is_measured_from_original_risk(self):
        result = scenario(LONG, bars((100, 101, 94, 96)), stop_r="0.5")
        self.assertEqual((result["stop"], result["r"]), ("95", "-0.5"))


class Report(unittest.TestCase):
    def test_default_scenarios_and_actual(self):
        trade = {**LONG, "exit_time": "2026-12-01T14:31:00Z", "exit_price": "104"}
        result = whatif.run({"trade": trade, "bars": bars((100, 105, 99, 104), (104, 131, 103, 130))})
        self.assertEqual(result["actual"]["r"], "0.4")
        names = [s["name"] for s in result["scenarios"]]
        self.assertIn("target 3R", names)
        self.assertEqual(next(s for s in result["scenarios"] if s["name"] == "target 3R")["r"], "3")


class Validation(unittest.TestCase):
    def check(self, payload, message):
        with self.assertRaisesRegex(whatif.InputError, message):
            whatif.run(payload)

    def test_stop_on_wrong_side(self):
        self.check({"trade": {**LONG, "stop": "110"}, "bars": bars((100, 101, 99, 100))}, "losing side")

    def test_target_behind_entry(self):
        self.check({"trade": LONG, "bars": bars((100, 101, 99, 100)),
                    "scenarios": [{"name": "x", "target": "95"}]}, "target")

    def test_naive_time_rejected(self):
        self.check({"trade": {**LONG, "entry_time": "2026-12-01T14:30:00"}, "bars": []}, "timezone")

    def test_broken_bar_rejected(self):
        self.check({"trade": LONG, "bars": bars((100, 99, 98, 100))}, "high or low")

    def test_no_bars_after_entry(self):
        self.check({"trade": LONG, "bars": bars((100, 101, 99, 100), start_minute=10)}, "no bars")

    def test_late_bars_do_not_invent_first_exit(self):
        self.check({"trade": LONG, "bars": bars((100, 121, 99, 120), start_minute=34),
                    "scenarios": [{"target_r": 2}]}, "no bars cover the entry")

    def test_declared_interval_exposes_evenly_missing_bars(self):
        candles = bars((100, 101, 99, 100), (100, 101, 99, 100), (100, 121, 99, 120))
        self.check({"trade": LONG, "bars": [candles[0], candles[2]], "bar_minutes": 1},
                   "interval is inconsistent")


class Cli(unittest.TestCase):
    def test_reads_stdin_and_reports_errors(self):
        script = str(ROOT / "scripts" / "whatif.py")
        ok = subprocess.run([sys.executable, script, "-"], capture_output=True, text=True,
                            input=json.dumps({"trade": LONG, "bars": bars((100, 121, 99, 120))}))
        self.assertEqual(ok.returncode, 0, ok.stderr)
        self.assertEqual(len(json.loads(ok.stdout)["scenarios"]), 7)
        bad = subprocess.run([sys.executable, script, "-"], capture_output=True, text=True, input="{}")
        self.assertEqual(bad.returncode, 2)
        self.assertIn("trade and bars", bad.stderr)


if __name__ == "__main__":
    unittest.main()
