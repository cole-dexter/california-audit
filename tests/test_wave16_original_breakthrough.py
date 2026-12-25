"""Regression tests for Wave 16 skeptic-verified original breakthroughs:
exact totals, Sutter Mutual Water exclusion, verbatim skeptic caveats,
non-additive policy, zero duplicates, zero dangling references, src==public sync,
and strict non-confirmed_fraud taxonomy discipline."""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from forensic_wave16_original_breakthrough import (
    build_wave16_cases,
    build_wave16_forensics,
)


class Wave16OriginalBreakthroughTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.src_dataset = json.loads((ROOT / "src/data/audit-dataset.json").read_text(encoding="utf-8"))
        cls.public_dataset = json.loads((ROOT / "public/data/audit-dataset.json").read_text(encoding="utf-8"))
        cls.wave16_output = json.loads((ROOT / "src/data/forensic_wave16_output.json").read_text(encoding="utf-8"))
        cls.wave16_case_ids = {c["id"] for c in build_wave16_cases()}

    def test_exact_wave16_totals_and_sync(self):
        self.assertEqual(self.src_dataset, self.public_dataset)
        st = self.src_dataset["meta"]["stats"]
        self.assertGreaterEqual(st["total_cases"], 294)
        self.assertEqual(len(self.src_dataset["cases"]), st["total_cases"])
        self.assertEqual(st["corruption_cases"], 135)
        self.assertEqual(len(self.src_dataset["politics"]["corruption_cases"]), 135)
        self.assertGreaterEqual(len(self.src_dataset["entity_directory"]), 313)
        self.assertGreaterEqual(st["timeline_events"], 269)
        self.assertEqual(len(self.src_dataset["timeline_events"]), st["timeline_events"])
        self.assertEqual(st["statement_checks"], 78)
        self.assertEqual(len(self.src_dataset["statement_checks"]), 78)
        self.assertGreaterEqual(st["forensic_discoveries"], 94)
        self.assertGreaterEqual(len(self.src_dataset["forensic_lab"]["featured_discoveries"]), 79)
        self.assertGreaterEqual(len(self.src_dataset["forensic_lab"]["summary"]["scripts"]), 14)
        self.assertIn(
            "scripts/forensic_wave16_original_breakthrough.py",
            self.src_dataset["forensic_lab"]["summary"]["scripts"],
        )
        self.assertEqual(st["unique_sources"], len(self.src_dataset["all_sources"]))

    def test_rejected_sutter_mutual_water_strictly_excluded(self):
        for rel_path in (
            "src/data/audit-dataset.json",
            "public/data/audit-dataset.json",
            "src/data/forensic_wave16_output.json",
            "public/llms-full.txt",
            "README.md",
        ):
            raw = (ROOT / rel_path).read_text(encoding="utf-8").lower()
            for forbidden in ("sutter mutual water", "94-1145434", "941145434", "w16-revoked-06"):
                self.assertNotIn(forbidden, raw, f"Rejected hit '{forbidden}' leaked into {rel_path}")

    def test_all_four_mandatory_skeptic_caveats_preserved(self):
        cases_by_id = {c["id"]: c for c in self.src_dataset["cases"]}
        fds_by_id = {f["id"]: f for f in self.src_dataset["forensic_lab"]["featured_discoveries"]}

        # 1. LAPL -> Golden Star: OPEN ORDER, BO202517, Charter §371 caveat, 315 distinct POs (not 322)
        lapl_case = cases_by_id["w16-lapl-golden-star-sub100k-open-order-clustering-2020-2026"]
        lapl_text = lapl_case["summary"] + " " + (lapl_case.get("overlap_note") or "")
        self.assertIn("OPEN ORDER", lapl_text)
        self.assertIn("BO202517", lapl_text)
        self.assertIn("315", lapl_text)
        self.assertNotIn("322", lapl_text)
        self.assertIn("Charter §371", lapl_text)
        lapl_fd = fds_by_id["fd-wave16-lapl-sub100k-and-muni-bond-anomalies"]
        self.assertIn("OPEN ORDER", lapl_fd["summary"])
        self.assertIn("BO202517", lapl_fd["summary"])
        self.assertIn("315", lapl_fd["summary"])

        # 2. Men's Health Foundation: $14.39M Part IV + $4.25M Part II insider loans + CPOM friendly PC caveat
        mhf_case = cases_by_id["w16-mens-health-foundation-insider-reconciliation-loans-2025"]
        mhf_text = mhf_case["summary"] + " " + (mhf_case.get("overlap_note") or "")
        self.assertIn("14,393,013", mhf_text)
        self.assertIn("13,060,453", mhf_text)
        self.assertIn("4,253,771", mhf_text)
        self.assertIn("CPOM", mhf_text)
        self.assertIn("friendly PC", mhf_text)
        self.assertIn("non-cash", mhf_text.lower())

        # 3. Eviction Defense Collaborative: 2024-07-01 timing caveat (2 yrs BEFORE 2026-07-27)
        edc_case = cases_by_id["w16-eviction-defense-collaborative-hub-cities-fac-2024-2026"]
        edc_text = edc_case["summary"] + " " + (edc_case.get("overlap_note") or "")
        self.assertIn("2024-07-01", edc_text)
        self.assertIn("2026-07-27", edc_text)
        self.assertIn("BEFORE", edc_text)

        # 4. Issuance fees: Fairfield CFD 2025-0525 (16.77%) lead + CSCDA Open PACE 2024-0185 C-PACE caveat
        debt_case = cases_by_id["w16-calexico-truckee-donner-mello-roos-defaults-2022-2026"]
        debt_text = debt_case["summary"] + " " + (debt_case.get("overlap_note") or "")
        self.assertIn("2025-0525", debt_text)
        self.assertIn("16.77%", debt_text)
        self.assertIn("2024-0185", debt_text)
        self.assertIn("C-PACE", debt_text)
        self.assertIn("OtherIssuanceExpenses", debt_text)

    def test_non_additive_policy_across_all_wave16_tracks(self):
        live = build_wave16_forensics()
        self.assertEqual(live["metadata"]["aggregation_policy"], "non_additive")
        self.assertEqual(self.wave16_output["metadata"]["aggregation_policy"], "non_additive")
        mod = self.src_dataset["forensic_lab"]["wave16_original_breakthrough"]
        self.assertEqual(mod["metadata"]["aggregation_policy"], "non_additive")
        self.assertEqual(len(mod["headline_discoveries"]), 4)
        for track_key in (
            "fac_unreported_single_audits",
            "irs_xml_diversions_and_insider_loans",
            "revoked_delinquent_grantees",
            "lapl_sub100k_and_muni_bond_anomalies",
        ):
            self.assertEqual(mod[track_key]["aggregation_policy"], "non_additive", track_key)

    def test_zero_wave16_cases_tagged_confirmed_fraud(self):
        cases_by_id = {c["id"]: c for c in self.src_dataset["cases"]}
        self.assertEqual(len(self.wave16_case_ids), 12)
        for cid in self.wave16_case_ids:
            self.assertIn(cid, cases_by_id, f"Missing Wave 16 case {cid}")
            tid = cases_by_id[cid]["taxonomy_id"]
            self.assertNotEqual(tid, "confirmed_fraud", f"Wave 16 case {cid} must never be confirmed_fraud")
            self.assertIn(tid, {"improper_payments", "unverified_spending"}, f"Unexpected taxonomy on {cid}: {tid}")

    def test_zero_duplicates_and_zero_dangling_references(self):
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


if __name__ == "__main__":
    unittest.main()
