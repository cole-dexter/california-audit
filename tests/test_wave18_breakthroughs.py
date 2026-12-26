"""Regression tests for Wave 18 skeptic-verified original unreported breakthroughs:
exact totals, all 5 skeptic precision fixes (45.0x, $60.42M, $84,072, 85.3x +
Desert Valley Hospital, 31.6:1 / 379 vs 12), all mandatory skeptic caveats,
non-additive policy across all 4 tracks, 0 Wave 18 cases tagged confirmed_fraud,
0 duplicates, 0 dangling references, and src == public sync."""
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from forensic_wave18_breakthroughs import (
    build_wave18_cases,
    build_wave18_forensics,
)


class Wave18BreakthroughsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.src_dataset = json.loads((ROOT / "src/data/audit-dataset.json").read_text(encoding="utf-8"))
        cls.public_dataset = json.loads((ROOT / "public/data/audit-dataset.json").read_text(encoding="utf-8"))
        cls.wave18_output = json.loads((ROOT / "src/data/forensic_wave18_output.json").read_text(encoding="utf-8"))
        cls.wave18_case_ids = {c["id"] for c in build_wave18_cases()}

    def test_exact_wave18_totals_and_sync(self):
        self.assertEqual(self.src_dataset, self.public_dataset)
        st = self.src_dataset["meta"]["stats"]
        self.assertGreaterEqual(st["total_cases"], 318)
        self.assertEqual(len(self.src_dataset["cases"]), st["total_cases"])
        self.assertGreaterEqual(st["corruption_cases"], 135)
        self.assertEqual(len(self.src_dataset["politics"]["corruption_cases"]), st["corruption_cases"])
        self.assertGreaterEqual(len(self.src_dataset["entity_directory"]), 343)
        self.assertGreaterEqual(st["timeline_events"], 285)
        self.assertEqual(len(self.src_dataset["timeline_events"]), st["timeline_events"])
        self.assertGreaterEqual(st["statement_checks"], 78)
        self.assertEqual(len(self.src_dataset["statement_checks"]), st["statement_checks"])
        self.assertGreaterEqual(st["forensic_discoveries"], 102)
        self.assertGreaterEqual(len(self.src_dataset["forensic_lab"]["featured_discoveries"]), 87)
        self.assertGreaterEqual(len(self.src_dataset["forensic_lab"]["summary"]["scripts"]), 16)
        self.assertIn(
            "scripts/forensic_wave18_breakthroughs.py",
            self.src_dataset["forensic_lab"]["summary"]["scripts"],
        )
        self.assertEqual(st["unique_sources"], len(self.src_dataset["all_sources"]))
        # FY 2026-27 DOF baseline untouched
        dof = self.src_dataset["budget_context"]["enacted_2026_27_dof"]
        self.assertAlmostEqual(dof["state_total_millions"], 351709.8, places=1)
        self.assertAlmostEqual(dof["all_funds_total_millions"], 538899.8, places=1)

    def test_all_five_skeptic_precision_fixes_enforced(self):
        mod = self.src_dataset["forensic_lab"]["wave18_breakthroughs"]
        cms = mod["cms_dmepos_partd_outliers"]
        pf = cms["precision_fixes_verified"]
        self.assertEqual(pf["thrive_medical_supplies_1851019988_yoy_multiple"], 45.0)
        self.assertEqual(pf["dr_michael_bazel_1598712978_3yr_partd_display"], "$60.42M")
        self.assertEqual(pf["dr_triet_nguyen_1306807789_acthar_per_claim_display"], "$84,072/claim")
        self.assertEqual(pf["np_seleaina_thomas_1871790444_2yr_surge_multiple"], 85.3)
        self.assertEqual(pf["np_seleaina_thomas_practice_facility"], "Desert Valley Hospital")

        sac = mod["ca_fiscal_sacramento_sandiego_checkbooks"]["sacramento_sub250k_cliff"]
        self.assertEqual(sac["band_240k_to_249999_count"], 379)
        self.assertEqual(sac["band_250001_to_260k_count"], 12)
        self.assertEqual(sac["cliff_ratio_display"], "31.6:1")
        self.assertEqual(sac["exact_249999_00_count"], 67)
        self.assertEqual(sac["exact_249999_99_count"], 13)

        # Ensure stale unfixed values never appear in Wave 18 output, cases, or featured discoveries
        cases_by_id = {c["id"]: c for c in self.src_dataset["cases"]}
        w18_cases_blob = json.dumps([cases_by_id[cid] for cid in self.wave18_case_ids], ensure_ascii=False)
        w18_fds_blob = json.dumps(mod["headline_discoveries"], ensure_ascii=False)
        w18_out_blob = json.dumps(self.wave18_output, ensure_ascii=False)

        for label, blob in (
            ("wave18_cases", w18_cases_blob),
            ("wave18_headline_discoveries", w18_fds_blob),
            ("forensic_wave18_output", w18_out_blob),
        ):
            self.assertIn("45.0", blob, label)
            self.assertIn("$60.42M", blob, label)
            self.assertIn("$84,072", blob, label)
            self.assertIn("85.3", blob, label)
            self.assertIn("Desert Valley Hospital", blob, label)
            self.assertIn("31.6:1", blob, label)
            for forbidden in (r"46\.4x", r"\$60\.43M", r"\$84,129", r"86\.5x"):
                self.assertIsNone(re.search(forbidden, blob), f"Stale value {forbidden} leaked into {label}")

    def test_all_mandatory_skeptic_caveats_preserved(self):
        cases_by_id = {c["id"]: c for c in self.src_dataset["cases"]}

        # 1. CMS DMEPOS & Part D: 0 criminal charges, 0 OIG LEIE exclusions, Estrin/Mobility unlinked, Coastal 0 complaints/sanctions
        oc_case = cases_by_id["w18-oc-8-supplier-orthotic-brace-cluster-2023-2024"]
        oc_text = oc_case["summary"] + " " + (oc_case.get("overlap_note") or "")
        self.assertIn("0 criminal", oc_text)
        self.assertIn("OIG LEIE", oc_text)
        self.assertIn("statistical", oc_text.lower())

        cath_case = cases_by_id["w18-ca-catheter-a4353-and-wheelchair-k0005-dmepos-outliers-2022-2024"]
        cath_text = cath_case["summary"] + " " + (cath_case.get("overlap_note") or "")
        self.assertIn("do NOT link Dr. Sara Estrin to Mobility Professionals", cath_text)
        self.assertIn("0 complaints", cath_text)
        self.assertIn("0 sanctions", cath_text)

        partd_case = cases_by_id["w18-la-partd-high-cost-generic-trio-and-acthar-outliers-2022-2024"]
        partd_text = partd_case["summary"] + " " + (partd_case.get("overlap_note") or "")
        self.assertIn("Desert Valley Hospital", partd_text)
        self.assertIn("0 OIG LEIE exclusions", partd_text)

        # 2. Sacramento sub-$250K cliff: lawfully delegated under City Code §§ 3.56/3.60, Council-oversight bypass, NOT illegal splitting
        sac_case = cases_by_id["w18-sacramento-sub250k-cliff-and-sandiego-sub25k-po-splitting-2022-2026"]
        sac_text = sac_case["summary"] + " " + (sac_case.get("overlap_note") or "")
        self.assertIn("3.56", sac_text)
        self.assertIn("3.60", sac_text)
        self.assertIn("lawfully", sac_text.lower())
        self.assertIn("Council-oversight bypass", sac_text)
        self.assertIn("NOT illegal", sac_text)

        # 3. Open FI$Cal sanctioned payees: Families United 71 days BEFORE posting, Sunshine ended 2024-12-24, § 312 != fraud
        fiscal_case = cases_by_id["w18-ca-open-fiscal-sanctioned-nonprofit-payees-2022-2026"]
        fiscal_text = fiscal_case["summary"] + " " + (fiscal_case.get("overlap_note") or "")
        self.assertIn("71 days BEFORE", fiscal_text)
        self.assertIn("2024-12-24", fiscal_text)
        self.assertIn("non-filing window", fiscal_text)
        self.assertIn("Current Issuance Date", fiscal_text)
        self.assertIn("§ 312", fiscal_text)

        # 4. IRS 2024: United Health Centers lawful, non-defaulted (DefaultInd=0), board-approved executive retention benefits
        uhc_case = cases_by_id["w18-la-cooperativa-sac-health-and-uhc-irs-2024-xml-disclosures-2022-2024"]
        uhc_text = uhc_case["summary"] + " " + (uhc_case.get("overlap_note") or "")
        self.assertIn("DefaultInd=0", uhc_text)
        self.assertIn("lawful", uhc_text.lower())
        self.assertIn("board-approved executive retention", uhc_text.lower())

        # 5. FAC 2025-2026: MRCA 35-day procedural ERR timing error (later certified Exempt); LA LGBT $775K max potential (known QC = null)
        fac_case = cases_by_id["w18-city-of-bakersfield-mrca-and-la-lgbt-center-fac-audits-2025-2026"]
        fac_text = fac_case["summary"] + " " + (fac_case.get("overlap_note") or "")
        self.assertIn("35-day procedural ERR timing error", fac_text)
        self.assertIn("Exempt", fac_text)
        self.assertIn("maximum potential", fac_text.lower())
        self.assertIn("known QC = null", fac_text)

    def test_non_additive_policy_across_all_wave18_tracks(self):
        live = build_wave18_forensics()
        self.assertEqual(live["metadata"]["aggregation_policy"], "non_additive")
        self.assertEqual(self.wave18_output["metadata"]["aggregation_policy"], "non_additive")
        mod = self.src_dataset["forensic_lab"]["wave18_breakthroughs"]
        self.assertEqual(mod["metadata"]["aggregation_policy"], "non_additive")
        self.assertEqual(len(mod["headline_discoveries"]), 4)
        for track_key in (
            "cms_dmepos_partd_outliers",
            "ca_fiscal_sacramento_sandiego_checkbooks",
            "irs_2024_xml_diversions_and_insider_defaults",
            "fac_2026_school_county_city_audits",
        ):
            self.assertEqual(mod[track_key]["aggregation_policy"], "non_additive", track_key)

    def test_zero_wave18_cases_tagged_confirmed_fraud(self):
        cases_by_id = {c["id"]: c for c in self.src_dataset["cases"]}
        self.assertEqual(len(self.wave18_case_ids), 12)
        for cid in self.wave18_case_ids:
            self.assertIn(cid, cases_by_id, f"Missing Wave 18 case {cid}")
            tid = cases_by_id[cid]["taxonomy_id"]
            self.assertNotEqual(tid, "confirmed_fraud", f"Wave 18 case {cid} must never be confirmed_fraud")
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
            self.assertLessEqual(ev["date"], "2026-12-26", f"Timeline date after cutoff: {ev['id']}")
            for cid in ev["linked_case_ids"]:
                self.assertIn(cid, case_ids, f"Dangling timeline case_id on {ev['id']}: {cid}")
            for corid in ev["linked_corruption_ids"]:
                self.assertIn(corid, corr_ids, f"Dangling timeline corruption_id on {ev['id']}: {corid}")


if __name__ == "__main__":
    unittest.main()
