"""Regression tests for the independent source review of Wave 14 official claims."""
import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from forensic_wave14_statement_crosschecks import compute_official_statement_comparisons, normalize_statement_checks

SOURCE = ROOT / "research/wave14_official_claims.json"
ID = "fd-wave14-official-claims-vs-ledgers"

class Wave14Comparisons(unittest.TestCase):
    def setUp(self):
        self.raw = json.loads(SOURCE.read_text())
        self.result = compute_official_statement_comparisons(self.raw)
        self.macro = self.raw["forensic_discovery"]["reproducible_data"]["macro_fiscal_and_program_group"]

    def test_primary_record_values_and_unknown(self):
        # Independent transcription: LAO report 4825 and 2009 spending plan,
        # Dkt. 991 p.25, LA Controller 2024 audit, OCA-22-002 exhibits 10/16.
        expected = {
            "STMT-W14-OFF-01": [37860000000, 58000000000, 68000000000],
            "STMT-W14-OFF-02": [41700000000, 40000000000, 12500000000],
            "STMT-W14-OFF-05": [2300000000, None, 218000000],
            "STMT-W14-OFF-06": [136000000, 9400000],
        }
        self.assertEqual(self.result["aggregation_policy"], "non_additive")
        self.assertEqual({r["statement_id"]: [m["amount_usd"] for m in r["measures"]]
                          for r in self.result["comparisons"]}, expected)
        self.assertEqual(self.result["sworn_filing_group_count"], 6)

    def test_reject_aggregation_and_false_precision(self):
        for key, value in (("combined_fiscal_or_program_gap_usd", 74285400000),
                           ("direct_statutory_fines_usd", 0),
                           ("component_gaps_usd", {})):
            self.macro[key] = value
            with self.assertRaises(AssertionError):
                compute_official_statement_comparisons(self.raw)
            del self.macro[key]
        self.macro["aggregation_policy"] = "sum"
        with self.assertRaises(AssertionError):
            compute_official_statement_comparisons(self.raw)
        self.macro["aggregation_policy"] = "non_additive"
        self.macro["comparisons"][2]["measures"][1]["amount_usd"] = 2300000000
        with self.assertRaises(AssertionError):
            compute_official_statement_comparisons(self.raw)

    def test_reject_duplicate_or_untyped_measure(self):
        self.macro["comparisons"][0]["measures"].append(copy.deepcopy(self.macro["comparisons"][0]["measures"][0]))
        with self.assertRaises(AssertionError):
            compute_official_statement_comparisons(self.raw)
        self.macro["comparisons"][0]["measures"].pop()
        self.macro["comparisons"][3]["measures"][0]["measure_type"] = "realized_loss"
        with self.assertRaises(AssertionError):
            compute_official_statement_comparisons(self.raw)

    def test_generated_data_and_reviewed_card(self):
        output = json.loads((ROOT / "src/data/forensic_wave14_output.json").read_text())
        self.assertEqual(output["official_statement_comparisons"], self.result)
        checks = normalize_statement_checks()
        self.assertEqual(len(checks), 39)
        self.assertEqual({r["id"] for r in checks if r["verdict_tier"] == "contextual_comparison"},
                         {"STMT-W14-OFF-01", "STMT-W14-OFF-02", "STMT-W14-OFF-05", "STMT-W14-OFF-06"})
        src = json.loads((ROOT / "src/data/audit-dataset.json").read_text())
        public = json.loads((ROOT / "public/data/audit-dataset.json").read_text())
        self.assertEqual(src, public)
        for dataset in (src, public):
            lab = dataset["forensic_lab"]
            card = next(x for x in lab["featured_discoveries"] if x["id"] == ID)
            self.assertEqual(card["summary"], self.raw["forensic_discovery"]["summary"])
            self.assertIn("not an Inside Safe loss total", card["summary"])
            rows = lab["wave14_statement_crosschecks"]["official_statement_comparisons"]["comparisons"]
            self.assertEqual([(r["statement_id"], [m["amount_usd"] for m in r["measures"]]) for r in rows],
                             [(r["statement_id"], [m["amount_usd"] for m in r["measures"]]) for r in self.result["comparisons"]])
            self.assertEqual(len([x for x in dataset["statement_checks"] if x["id"].startswith("STMT-W14-")]), 39)
        for path in ("README.md", "public/llms-full.txt", "src/data/audit-dataset.json",
                     "public/data/audit-dataset.json", "src/data/forensic_wave14_output.json"):
            data = (ROOT / path).read_text()
            for forbidden in ("74.29B", "74,285,400,000", "74285400000", "unsanctioned_macro_combined_gap_usd"):
                self.assertNotIn(forbidden, data, path)

if __name__ == "__main__":
    unittest.main()
