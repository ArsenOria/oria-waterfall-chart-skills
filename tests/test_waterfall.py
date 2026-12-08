import copy
from decimal import Decimal
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "skills/waterfall-data-check/scripts/check_bridge.py"
BRIEF = ROOT / "skills/waterfall-chart-brief/scripts/build_brief.py"


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


checker = load_module("check_bridge", AUDIT)
writer = load_module("build_brief", BRIEF)


class WaterfallTests(unittest.TestCase):
    def setUp(self):
        self.input = json.loads((ROOT / "examples/june-september-bridge.json").read_text())

    def test_examples_are_exact_cli_outputs(self):
        for script, source, expected, options in [
            (AUDIT, "june-september-bridge.json", "data-check.md", ()),
            (AUDIT, "june-september-bridge.json", "checked-bridge.json", ("--format", "json")),
            (BRIEF, "checked-bridge.json", "chart-brief.md", ()),
        ]:
            with self.subTest(expected=expected):
                run = subprocess.run(
                    [sys.executable, "-B", str(script), str(ROOT / "examples" / source), *options],
                    text=True, capture_output=True, check=True,
                )
                self.assertEqual(run.stdout, (ROOT / "examples" / expected).read_text())

    def test_checkpoint_compares_the_running_balance_without_adding_it(self):
        report = checker.audit(self.input)
        checkpoint = report["steps"][3]
        self.assertEqual((checkpoint["before"], checkpoint["after"]), ("112.75", "112.75"))
        self.assertEqual((report["status"], report["computed_close"], report["net_change"]),
                         ("Ready", "120.00", "+20.00"))

    def test_independent_checkpoint_and_close_mismatches(self):
        self.input["rows"][3]["amount"] = "111.75"
        self.input["rows"][-1]["amount"] = "118.00"
        report = checker.audit(self.input)
        self.assertEqual(report["status"], "Hold")
        self.assertEqual(report["computed_close"], "120.00")
        self.assertIn("111.75", report["issues"][0])
        self.assertIn("118.00", report["issues"][1])
        with self.assertRaisesRegex(ValueError, "Ready audit"):
            writer.build_brief(report)

    def test_decimal_amounts_are_exact_and_nonfinite_and_overprecision_values_fail(self):
        self.assertEqual(checker.read_amount(Decimal("0.29"), "amount"), 29)
        self.assertEqual(checker.read_amount("-0.01", "amount"), -1)
        for value in (False, None, "NaN", "Infinity", "0.001", "1e2", "1,000"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                checker.read_amount(value, "amount")

    def test_units_and_evidence_are_required(self):
        wrong_unit = copy.deepcopy(self.input)
        wrong_unit["rows"][1]["unit"] = "USD"
        with self.assertRaisesRegex(ValueError, "differs from"):
            checker.audit(wrong_unit)
        self.input["rows"][1]["source"] = ""
        with self.assertRaisesRegex(ValueError, "Row 2 source"):
            checker.audit(self.input)

    def test_missing_and_out_of_order_totals_are_invalid(self):
        for rows, reason in [
            (self.input["rows"][1:], "must be open"),
            (self.input["rows"][:-1], "must be close"),
            (list(reversed(self.input["rows"])), "must be open"),
        ]:
            self.input["rows"] = rows
            with self.subTest(reason=reason), self.assertRaisesRegex(ValueError, reason):
                checker.audit(self.input)

    def test_chart_brief_crosses_zero_and_preserves_joint_leaders(self):
        path = ROOT / "tests/waterfall-chart-brief/evals/cases/crossing-zero/cash-bridge.json"
        report = checker.audit(json.loads(path.read_text()))
        brief = writer.build_brief(report)
        self.assertIn("| Supplier deposit | Decrease | 2.50 | -1.00 | -3.50 | Cash note line 2 |", brief)
        self.assertIn("| Overnight balance | Checkpoint | 0.00 | -1.00 | -1.00 |", brief)
        self.assertIn("Joint largest recorded changes", brief)
        self.assertIn("Delivery credit (+3.50 USD thousands, Cash note line 4)", brief)

    def test_chart_brief_rejects_contradictory_summary_or_running_balance(self):
        report = checker.audit(self.input)
        changed = copy.deepcopy(report)
        changed["computed_close"] = "120.01"
        with self.assertRaisesRegex(ValueError, "computed_close summary"):
            writer.build_brief(changed)
        report["steps"][3]["after"] = "112.74"
        with self.assertRaisesRegex(ValueError, "ending balance"):
            writer.build_brief(report)

    def test_chart_brief_requires_row_source(self):
        report = checker.audit(self.input)
        report["steps"][1]["source"] = None
        with self.assertRaisesRegex(ValueError, "invalid source"):
            writer.build_brief(report)

    def test_labels_are_trimmed_for_duplicate_detection_and_markdown(self):
        report = checker.audit(self.input)
        report["steps"][2]["label"] = " Volume\n"
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            writer.build_brief(report)
        report["steps"][2]["label"] = " Mix | B\n"
        brief = writer.build_brief(report)
        self.assertIn(r"| Mix \| B | Decrease", brief)
        self.assertNotIn(" B\n", brief)

    def test_duplicate_keys_are_invalid_in_both_clis(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "duplicate.json"
            path.write_text('{"label": "Start", "label": "Close"}')
            for script in (AUDIT, BRIEF):
                with self.subTest(script=script):
                    run = subprocess.run(
                        [sys.executable, "-B", str(script), str(path)], text=True, capture_output=True,
                    )
                    self.assertEqual(run.returncode, 2)
                    self.assertIn("Duplicate JSON key", run.stderr)
                    self.assertEqual(run.stdout, "")

    def test_no_nonzero_recorded_change_has_explicit_takeaway(self):
        self.input["rows"] = [
            self.input["rows"][0], {**self.input["rows"][1], "amount": "0.00"},
            {**self.input["rows"][-1], "amount": "100.00"},
        ]
        brief = writer.build_brief(checker.audit(self.input))
        self.assertIn("Every recorded change is zero.", brief)
        self.assertIn("| Volume | Zero change | 100.00 | 100.00 | 0.00 |", brief)


if __name__ == "__main__":
    unittest.main()
