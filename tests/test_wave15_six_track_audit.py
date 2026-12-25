"""Regression tests for Wave 15 six-track forensic audit, statement checks expansion (39 -> 78),
cross-reference integrity, non-additive typing, and evidentiary rigor."""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from forensic_wave15_six_track_audit import (
    VALID_STATEMENT_CATEGORIES,
    VALID_VERDICT_TIERS,
    build_wave15_forensics,
    normalize_wave15_statement_checks,
)

EXPECTED_STATEMENT_KEYS = {
    "id",
    "category",
    "speaker_or_org",
    "role_or_affiliation",
    "party_or_sector",
    "claim_date",
    "verbatim_claim",
    "claim_context",
    "claim_source_url",
    "claim_source_title",
    "contradiction_summary",
    "primary_record_evidence",
    "contradiction_source_url",
    "contradiction_source_title",
    "verdict_tier",
    "dollar_impact_or_gap",
    "previously_unreported",
    "linked_case_id",
    "linked_corruption_id",
}

NO_ADMISSION_CIVIL_CASE_IDS = {
    "clearlake-oaks-water-district-fema-fca-settlement-2023",
    "sce-wildfire-cpuc-doj-enforcement-settlements-2021-2024",
    "san-simeon-csd-conflict-of-interest-and-dissolution-2016-2026",
    "ca-fppc-dhcs-christopher-lewis-revolving-door-87406-2018",
    "ca-fppc-mhsoac-james-mayer-revolving-door-87406-2026",
    "ca-fppc-sloat-higgins-lobbyist-gifts-and-nonfiling-2014-2024",
    "ca-fppc-california-strategies-shadow-lobbying-11-850-2013",
    "ca-quest-labcorp-medi-cal-fca-2011",
    "ca-bp-energy-dgs-natural-gas-fca-2018",
    "ca-office-depot-schools-procurement-fca-2015",
    "tenet-redding-medical-center-unnecessary-cardiac-fca-2003-2006",
}


class Wave15SixTrackAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.src_dataset = json.loads((ROOT / "src/data/audit-dataset.json").read_text(encoding="utf-8"))
        cls.public_dataset = json.loads((ROOT / "public/data/audit-dataset.json").read_text(encoding="utf-8"))
        cls.wave15_output = json.loads((ROOT / "src/data/forensic_wave15_output.json").read_text(encoding="utf-8"))

    def test_exact_wave15_totals_and_sync(self):
        self.assertEqual(self.src_dataset, self.public_dataset)
        st = self.src_dataset["meta"]["stats"]
        self.assertGreaterEqual(st["total_cases"], 282)
        self.assertEqual(st["total_cases"], len(self.src_dataset["cases"]))
        self.assertEqual(st["corruption_cases"], 135)
        self.assertEqual(len(self.src_dataset["politics"]["corruption_cases"]), 135)
        self.assertGreaterEqual(len(self.src_dataset["entity_directory"]), 299)
        self.assertGreaterEqual(st["timeline_events"], 261)
        self.assertEqual(st["timeline_events"], len(self.src_dataset["timeline_events"]))
        self.assertGreaterEqual(st["statement_checks"], 78)
        self.assertEqual(len(self.src_dataset["statement_checks"]), 78)
        self.assertGreaterEqual(st["forensic_discoveries"], 90)
        self.assertGreaterEqual(len(self.src_dataset["forensic_lab"]["featured_discoveries"]), 75)
        self.assertGreaterEqual(len(self.src_dataset["forensic_lab"]["summary"]["scripts"]), 13)
        self.assertEqual(st["regions"], 8)
        self.assertEqual(st["fiscal_years_tracked"], 27)
        self.assertEqual(st["unique_sources"], len(self.src_dataset["all_sources"]))

    def test_zero_duplicates_across_all_collections(self):
        ds = self.src_dataset
        for label, items, title_key in (
            ("cases", ds["cases"], "title"),
            ("corruption_cases", ds["politics"]["corruption_cases"], "name"),
            ("entity_directory", ds["entity_directory"], "name"),
            ("timeline_events", ds["timeline_events"], "title"),
            ("featured_discoveries", ds["forensic_lab"]["featured_discoveries"], "title"),
        ):
            ids = [x["id"] for x in items]
            titles = [x[title_key].strip().lower() for x in items]
            self.assertEqual(len(ids), len(set(ids)), f"Duplicate IDs in {label}")
            self.assertEqual(len(titles), len(set(titles)), f"Duplicate {title_key}s in {label}")

        sc_ids = [x["id"] for x in ds["statement_checks"]]
        self.assertEqual(len(sc_ids), len(set(sc_ids)), "Duplicate statement_checks IDs")

    def test_zero_dangling_cross_references(self):
        ds = self.src_dataset
        case_ids = {c["id"] for c in ds["cases"]}
        corr_ids = {c["id"] for c in ds["politics"]["corruption_cases"]}

        for ent in ds["entity_directory"]:
            for cid in ent["case_ids"]:
                self.assertIn(cid, case_ids, f"Dangling entity case_id on {ent['id']}: {cid}")
            for corid in ent["corruption_ids"]:
                self.assertIn(corid, corr_ids, f"Dangling entity corruption_id on {ent['id']}: {corid}")

        for ev in ds["timeline_events"]:
            for cid in ev["linked_case_ids"]:
                self.assertIn(cid, case_ids, f"Dangling timeline case_id on {ev['id']}: {cid}")
            for corid in ev["linked_corruption_ids"]:
                self.assertIn(corid, corr_ids, f"Dangling timeline corruption_id on {ev['id']}: {corid}")

        for sc in ds["statement_checks"]:
            if sc["linked_case_id"] is not None:
                self.assertIn(sc["linked_case_id"], case_ids, f"Dangling linked_case_id on {sc['id']}")
            if sc["linked_corruption_id"] is not None:
                self.assertIn(sc["linked_corruption_id"], corr_ids, f"Dangling linked_corruption_id on {sc['id']}")

    def test_statement_checks_schema_tiers_and_urls(self):
        w15_checks = normalize_wave15_statement_checks()
        self.assertEqual(len(w15_checks), 39)
        checks = self.src_dataset["statement_checks"]
        self.assertEqual(len(checks), 78)
        w14_count = sum(1 for c in checks if c["id"].startswith("STMT-W14-"))
        w15_count = sum(1 for c in checks if c["id"].startswith("STMT-W15-"))
        self.assertEqual(w14_count, 39)
        self.assertEqual(w15_count, 39)

        for sc in checks:
            self.assertEqual(set(sc.keys()), EXPECTED_STATEMENT_KEYS, f"Bad keys on {sc['id']}")
            self.assertIn(sc["category"], VALID_STATEMENT_CATEGORIES, f"Bad category on {sc['id']}")
            self.assertIn(sc["verdict_tier"], VALID_VERDICT_TIERS, f"Bad verdict_tier on {sc['id']}")
            self.assertTrue(sc["claim_source_url"].startswith(("http://", "https://")), sc["id"])
            self.assertTrue(sc["contradiction_source_url"].startswith(("http://", "https://")), sc["id"])

    def test_non_additive_policy_and_six_tracks(self):
        live = build_wave15_forensics()
        self.assertEqual(live["metadata"]["aggregation_policy"], "non_additive")
        self.assertEqual(self.wave15_output["metadata"]["aggregation_policy"], "non_additive")
        mod = self.src_dataset["forensic_lab"]["wave15_six_track_audit"]
        self.assertEqual(mod["metadata"]["aggregation_policy"], "non_additive")
        self.assertEqual(len(mod["headline_discoveries"]), 6)
        for track_key in (
            "ngo_insider_990_scan",
            "revolving_door_lobbying_asymmetry",
            "special_district_jpa_governance",
            "nobid_it_change_order_multipliers",
            "four_sector_statement_expansion",
            "pension_spiking_retired_annuitants",
        ):
            self.assertEqual(mod[track_key]["aggregation_policy"], "non_additive", track_key)

    def test_no_civil_no_admission_settlement_tagged_confirmed_fraud(self):
        cases_by_id = {c["id"]: c for c in self.src_dataset["cases"]}
        for cid in NO_ADMISSION_CIVIL_CASE_IDS:
            self.assertIn(cid, cases_by_id, f"Missing expected civil case {cid}")
            self.assertNotEqual(
                cases_by_id[cid]["taxonomy_id"],
                "confirmed_fraud",
                f"Civil no-admission settlement {cid} must not be tagged confirmed_fraud",
            )


if __name__ == "__main__":
    unittest.main()
