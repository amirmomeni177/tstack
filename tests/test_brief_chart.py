import unittest

from scripts.check_brief_chart import PROVIDERS, check_receipt


class BriefChartTests(unittest.TestCase):
    def setUp(self):
        self.receipt = {
            "execution_instrument": "CME:NQ1!",
            "required_timeframes": ["1d", "5m"],
            "providers": {name: {"status": "passed", "detail": "Checked"} for name in PROVIDERS},
            "charts": [
                {"instrument": "CME:NQ1!", "timeframe": frame, "inline_verified": True,
                 "openmarket_readback": True}
                for frame in ("1d", "5m")
            ],
        }

    def test_exact_images_and_drawings_pass_even_when_native_capture_is_blocked(self):
        self.receipt["providers"]["openmarket"] = {"status": "blocked", "detail": "CME PNG license"}
        self.assertEqual(check_receipt(self.receipt), {"status": "PASS", "gaps": []})

    def test_rendered_stand_in_cannot_complete_the_requested_future(self):
        for chart in self.receipt["charts"]:
            chart["instrument"] = "HYPERLIQUID_HIP3:xyz:XYZ100"
        result = check_receipt(self.receipt)
        self.assertEqual(result["status"], "PARTIAL")
        self.assertIn("5m: exact-market image missing", result["gaps"])

    def test_missing_provider_or_original_blocks_pass(self):
        del self.receipt["providers"]["ctrader"]
        self.receipt["originals_required"] = ["supplied-1"]
        result = check_receipt(self.receipt)
        self.assertEqual(result["status"], "PARTIAL")
        self.assertIn("ctrader: provider check missing", result["gaps"])
        self.assertIn("supplied-1: annotated original missing", result["gaps"])

    def test_drawings_without_inline_images_remain_incomplete(self):
        for chart in self.receipt["charts"]:
            chart["inline_verified"] = False
        self.assertEqual(check_receipt(self.receipt)["status"], "PARTIAL")
        self.receipt["charts"] = []
        result = check_receipt(self.receipt)
        self.assertEqual(result["status"], "BLOCKED")
        self.assertIn("Visual briefing incomplete", result["gaps"])
