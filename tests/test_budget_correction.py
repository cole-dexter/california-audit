"""Independent July 2026 Chart B/F transcription, budget display and drift regressions."""
import copy
import json
import sys
import unittest
from decimal import Decimal as D
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_dataset import build_sankey_views, validate_dataset
from forensic_longitudinal_2000_2026 import build_historical_budget_2000_2026

# Official July 2026 DOF Chart B p. 2, Chart F p. 9, $ millions.
EXPECTED = {
    "general": (52996.8, 198000.0, 480.4),
    "special": (24614.3, 67289.1, 3225.7),
    "bond": (348.3, 3936.2, 819.0),
    "federal": (14874.7, 168100.1, 4215.2),
}
FUND_TOTALS = {"general": 251477.2, "special": 95129.1, "bond": 5103.5, "federal": 187190.0}
CHARACTERS = {"operations": 92834.1, "assistance": 437325.4, "capital": 8740.3}

class BudgetCorrection(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = json.loads((ROOT / "data/budget_context.json").read_text())
        cls.dataset = json.loads((ROOT / "src/data/audit-dataset.json").read_text())
        cls.official = cls.source["enacted_2026_27_dof"]

    def test_chart_b(self):
        self.assertEqual(self.official["fund_totals_millions"], FUND_TOTALS)
        self.assertEqual(self.official["state_total_millions"], 351709.8)
        self.assertEqual(self.official["all_funds_total_millions"], 538899.8)
        self.assertEqual(sum(D(str(v)) for v in FUND_TOTALS.values()), D("538899.8"))

    def test_chart_f_all_cells(self):
        for fund, values in EXPECTED.items():
            self.assertEqual(self.official["fund_by_character_millions"][fund], dict(zip(CHARACTERS, values)) | {"not_classified": 0.0})
        self.assertEqual(self.official["character_totals_millions"], CHARACTERS | {"not_classified": 0.0})

    def test_generated_chart_exact_links(self):
        view = self.dataset["sankey_views"]["overview"]
        self.assertEqual(view, build_sankey_views(self.source)["overview"])
        links = {(v["source"], v["target"]): v["value_m"] for v in view["links"]}
        expected = {("ov_total", "ov_"+f): a for f,a in FUND_TOTALS.items()}
        expected.update({("ov_"+f, "ov_"+c): v for f,vals in EXPECTED.items() for c,v in zip(CHARACTERS, vals)})
        self.assertEqual(links, expected)
        self.assertTrue(all(not x["case_ids"] for x in view["links"] + view["nodes"]))

    def test_longitudinal_and_denominators(self):
        bc = self.dataset["budget_context"]
        self.assertEqual(bc["historical_budgets"][-1]["total_all_funds_billions"], 538.9)
        self.assertEqual(bc["historical_budgets"][-1]["federal_funds_billions"], 187.2)
        self.assertEqual(bc["historical_budgets"][-1]["total_state_funds_billions"], 351.7)
        series = build_historical_budget_2000_2026({"budget_context": self.source})
        self.assertEqual(series, bc["historical_budget_2000_2026"])
        self.assertEqual(series, self.dataset["forensic_lab"]["longitudinal_26yr"]["historical_budget_2000_2026"])
        self.assertEqual(series["summary_metrics"]["all_funds_26yr_growth_pct"], 291.4)
        macro = bc["macro_context"]
        q = macro["per_capita_and_gdp_ratios"]["fy2026_27_enacted"]
        self.assertEqual(q["all_funds_incl_federal_per_capita_dollars"], round(538899800000 / macro["population"]["july_2026"]))
        self.assertEqual(q["all_funds_pct_of_2025_gdp"], round(538899800000 / (macro["gdp_2025_trillions"]*1e12)*100, 2))
        self.assertEqual(macro["scale_benchmarks"]["one_pct_of_fy2026_27_all_funds_billions"], 5.39)
        self.assertEqual(self.dataset["headline_metrics"][-1]["value_display"], "$351.7B / $538.9B")

    def test_stale_or_invented_values_fail(self):
        stale = copy.deepcopy(self.dataset)
        stale["budget_context"]["historical_budgets"][-1]["total_all_funds_billions"] = 507.5
        with self.assertRaises(AssertionError):
            validate_dataset(stale)
        invalid = copy.deepcopy(self.source)
        invalid["enacted_2026_27_dof"]["fund_by_character_millions"]["federal"]["operations"] += 1
        with self.assertRaises(AssertionError):
            build_sankey_views(invalid)
        drift = copy.deepcopy(self.dataset)
        drift["sankey_views"]["overview"]["links"][0]["value_m"] += 1
        with self.assertRaises(AssertionError):
            validate_dataset(drift)

    def test_other_diagrams(self):
        for name, total in {"fraud": 27297, "waste": 53344, "politics": 3329}.items():
            self.assertEqual(sum(x["value_m"] for x in self.dataset["sankey_views"][name]["nodes"] if x["col"] == 0), total)
        validate_dataset(self.dataset)

if __name__ == "__main__":
    unittest.main()
