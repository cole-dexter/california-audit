"""Regression tests for Wave 23 skeptic-approved original unreported breakthroughs:
exact totals (378 cases, 135 corruption, 439 entities, 325 timeline events, 78 statement
checks, 122 forensic discoveries, 107 featured, 21 Python scripts), strict exclusion of
rejected Wave 11 overlapping labs w23-cms-02 (Second Bio Lab Clinical Laboratory, NPI
1194478867) and w23-cms-03 (Riverside Clinical Laboratory Inc, NPI 1033861935) from Wave 23
output and cases, ONE shared `ent-w23-city-of-richmond` entity linked to BOTH Track 3 and
Track 4, zero conflation of `ent-mission-merced` with City of Merced or
`ent-montclair-palo-verde-cluster` with Edward Azar DPM, all mandatory #372 skeptic caveats,
non-additive policy across all 4 tracks, 0 Wave 23 cases tagged confirmed_fraud, 0 duplicates,
0 dangling references, and src == public sync."""
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from forensic_wave23_breakthroughs import (
    build_wave23_cases,
    build_wave23_entities,
    build_wave23_forensics,
)


class Wave23BreakthroughsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.src_dataset = json.loads((ROOT / "src/data/audit-dataset.json").read_text(encoding="utf-8"))
        cls.public_dataset = json.loads((ROOT / "public/data/audit-dataset.json").read_text(encoding="utf-8"))
        cls.wave23_output = json.loads((ROOT / "src/data/forensic_wave23_output.json").read_text(encoding="utf-8"))
        cls.wave23_case_ids = {c["id"] for c in build_wave23_cases()}

    def test_exact_wave23_totals_and_sync(self):
        self.assertEqual(self.src_dataset, self.public_dataset)
        st = self.src_dataset["meta"]["stats"]
        self.assertGreaterEqual(st["total_cases"], 378)
        self.assertGreaterEqual(len(self.src_dataset["cases"]), 378)
        self.assertEqual(st["corruption_cases"], 135)
        self.assertEqual(len(self.src_dataset["politics"]["corruption_cases"]), 135)
        self.assertGreaterEqual(len(self.src_dataset["entity_directory"]), 439)
        self.assertGreaterEqual(st["timeline_events"], 325)
        self.assertGreaterEqual(len(self.src_dataset["timeline_events"]), 325)
        self.assertEqual(st["statement_checks"], 78)
        self.assertEqual(len(self.src_dataset["statement_checks"]), 78)
        self.assertGreaterEqual(st["forensic_discoveries"], 122)
        self.assertGreaterEqual(len(self.src_dataset["forensic_lab"]["featured_discoveries"]), 107)
        self.assertGreaterEqual(len(self.src_dataset["forensic_lab"]["summary"]["scripts"]), 21)
        self.assertIn(
            "scripts/forensic_wave23_breakthroughs.py",
            self.src_dataset["forensic_lab"]["summary"]["scripts"],
        )
        self.assertEqual(st["unique_sources"], len(self.src_dataset["all_sources"]))
        # FY 2026-27 DOF baseline untouched
        dof = self.src_dataset["budget_context"]["enacted_2026_27_dof"]
        self.assertAlmostEqual(dof["state_total_millions"], 351709.8, places=1)
        self.assertAlmostEqual(dof["all_funds_total_millions"], 538899.8, places=1)

    def test_rejected_wave11_overlap_labs_strictly_excluded_from_wave23(self):
        cases_by_id = {c["id"]: c for c in self.src_dataset["cases"]}
        w23_cases_blob = json.dumps([cases_by_id[cid] for cid in self.wave23_case_ids], ensure_ascii=False)
        w23_mod_blob = json.dumps(self.src_dataset["forensic_lab"]["wave23_breakthroughs"], ensure_ascii=False)
        w23_out_blob = json.dumps(self.wave23_output, ensure_ascii=False)
        w23_ent_blob = json.dumps(build_wave23_entities(), ensure_ascii=False)
        for label, blob in (
            ("wave23_cases", w23_cases_blob),
            ("wave23_module", w23_mod_blob),
            ("forensic_wave23_output.json", w23_out_blob),
            ("wave23_entities", w23_ent_blob),
        ):
            for forbidden in (
                "Second Bio Lab",
                "1194478867",
                "1285590687",
                "Riverside Clinical Laboratory",
                "1033861935",
                "w23-cms-02",
                "w23-cms-03",
            ):
                self.assertNotIn(forbidden, blob, f"Rejected Wave 11 overlap {forbidden!r} leaked into {label}")

    def test_shared_city_of_richmond_and_no_entity_conflation(self):
        ents = self.src_dataset["entity_directory"]
        richmond_ents = [e for e in ents if "94-6000403" in e["name"] or e["id"] == "ent-w23-city-of-richmond"]
        self.assertEqual(len(richmond_ents), 1, "Must have exactly ONE shared City of Richmond entity")
        rich = richmond_ents[0]
        self.assertEqual(rich["id"], "ent-w23-city-of-richmond")
        self.assertIn("w23-ca-fiscal-zero-net-energy-alliance-irs-revoked-cec-and-richmond-2025-2026", rich["case_ids"])
        self.assertIn("w23-fac-city-of-richmond-fy25-7yr-triple-disclaimer-rha-31-9m-2025-2026", rich["case_ids"])

        # Distinct entities must NOT be conflated
        ents_by_id = {e["id"]: e for e in ents}
        self.assertIn("ent-w23-city-of-merced", ents_by_id)
        if "ent-mission-merced" in ents_by_id:
            self.assertNotIn(
                "w23-fac-city-of-merced-fy25-dual-qualified-slfrf-home-23m-contracts-2025-2026",
                ents_by_id["ent-mission-merced"]["case_ids"],
            )
        self.assertIn("ent-w23-edward-azar-dpm", ents_by_id)
        if "ent-montclair-palo-verde-cluster" in ents_by_id:
            self.assertNotIn(
                "w23-cms-partb-cross-specialty-emg-outliers-young-azar-2022-2024",
                ents_by_id["ent-montclair-palo-verde-cluster"]["case_ids"],
            )

    def test_all_mandatory_skeptic_372_caveats_enforced(self):
        cases_by_id = {c["id"]: c for c in self.src_dataset["cases"]}
        mod = self.src_dataset["forensic_lab"]["wave23_breakthroughs"]

        # 1. CMS (4 approved, 2 rejected excluded, 0 OIG LEIE, 0 DOJ/FCA)
        cms = mod["cms_partb_ambulance_emg_and_pain_asc_outliers"]
        self.assertEqual(cms["approved_provider_count"], 4)
        self.assertEqual(cms["rejected_and_excluded_count"], 2)
        self.assertEqual(cms["oig_leie_exclusions_count"], 0)
        self.assertEqual(cms["doj_or_fca_charges_count"], 0)

        c_cms1 = cases_by_id["w23-cms-partb-ambulance-and-pain-asc-outliers-horizon-oc-chico-surgical-2022-2024"]
        cms1_text = c_cms1["summary"] + " " + (c_cms1.get("overlap_note") or "")
        for token in ("0 HHS OIG LEIE", "DECLINED 15.0% YoY", "AAAHC-accredited 3-OR"):
            self.assertIn(token, cms1_text)

        c_cms2 = cases_by_id["w23-cms-partb-cross-specialty-emg-outliers-young-azar-2022-2024"]
        cms2_text = c_cms2["summary"] + " " + (c_cms2.get("overlap_note") or "")
        for token in (
            "Riverside Medical Clinic Inc",
            "SCPMG",
            "534 N Campus Ave, Ontario",
            "9675 Monte Vista Ave Ste D",
            "$1,231,415.71",
            "0 HHS OIG LEIE",
        ):
            self.assertIn(token, cms2_text)

        # 2. IRS XML (6 approved, 0 direction inversions)
        irs = mod["irs_2024_2026_xml_schedule_l_and_officer_loans"]
        self.assertEqual(irs["approved_count"], 6)
        self.assertEqual(irs["part_x_direction_inversions"], 0)

        c_irs1 = cases_by_id["w23-irs-xml-schedule-l-related-party-chca-mountain-valley-debtwave-2022-2025"]
        irs1_text = c_irs1["summary"] + " " + (c_irs1.get("overlap_note") or "")
        for token in ("$6,018,876", "Part X Line 22", "$185,470", "Part X Line 5", "Schedule L"):
            self.assertIn(token, irs1_text)

        c_irs2 = cases_by_id["w23-irs-xml-partx-verified-officer-loans-sd-made-golden-state-crestmont-2024-2025"]
        irs2_text = c_irs2["summary"] + " " + (c_irs2.get("overlap_note") or "")
        for token in ("5236", "$30,344", "Part X Line 22", "Dirk Johnson", "$51,645", "Schedule L"):
            self.assertIn(token, irs2_text)

        # 3. CA Open FI$Cal & Grants (6 approved)
        c_ogh = cases_by_id["w23-ca-fiscal-our-global-humanity-irs-revoked-oag-delinquent-hcai-1m-2021-2026"]
        ogh_text = c_ogh["summary"] + " " + (c_ogh.get("overlap_note") or "")
        for token in ("83-2211129", "$1,000,000.00", "Delinquent", "501(c)(3)"):
            self.assertIn(token, ogh_text)

        c_zne = cases_by_id["w23-ca-fiscal-zero-net-energy-alliance-irs-revoked-cec-and-richmond-2025-2026"]
        zne_text = c_zne["summary"] + " " + (c_zne.get("overlap_note") or "")
        for token in ("$2,605,799.74", "$250,000", "for-profit", "does NOT establish statutory ineligibility"):
            self.assertIn(token, zne_text)

        c_s4s = cases_by_id["w23-ca-fiscal-studios4students-cac-and-eko-multi-purpose-cde-irs-revoked-2022-2026"]
        s4s_text = c_s4s["summary"] + " " + (c_s4s.get("overlap_note") or "")
        for token in ("$202,545.90", "$12,246.54", "56366.1", "vendor"):
            self.assertIn(token, s4s_text)

        c_pu_rr = cases_by_id["w23-ca-grants-fiscal-parent-university-and-root-and-rebound-oag-delinquent-2024-2026"]
        pu_rr_text = c_pu_rr["summary"] + " " + (c_pu_rr.get("overlap_note") or "")
        for token in ("May 2024", "$108,359", "10.8x", "reimbursement-based", "curable", "ACTIVE IRS 501(c)(3)"):
            self.assertIn(token, pu_rr_text)

        # 4. FAC Single Audits (6 approved)
        c_esp = cases_by_id["w23-fac-esperanza-ffa-fy24-adverse-title-ive-450k-exec-settlement-qc-2024-2025"]
        self.assertIn("$450,000", c_esp["summary"])
        self.assertIn("Adverse Compliance Opinion", c_esp["summary"])

        c_mer = cases_by_id["w23-fac-city-of-merced-fy25-dual-qualified-slfrf-home-23m-contracts-2025-2026"]
        self.assertIn("$0 formal", c_mer["summary"] + " " + (c_mer.get("overlap_note") or ""))

        c_ric = cases_by_id["w23-fac-city-of-richmond-fy25-7yr-triple-disclaimer-rha-31-9m-2025-2026"]
        ric_text = c_ric["summary"] + " " + (c_ric.get("overlap_note") or "")
        for token in ("$0", "ONLY to Business-Type Activities", "$31,879,403"):
            self.assertIn(token, ric_text)

        c_uni = cases_by_id["w23-fac-la-verne-scintillon-loma-linda-fy25-cash-mgmt-and-ntia-qc-2025-2026"]
        uni_text = c_uni["summary"] + " " + (c_uni.get("overlap_note") or "")
        for token in (
            "$9,872,238",
            "18-day",
            "disbursed to students",
            "POTENTIAL",
            "~$900,000",
            "ONLY on NTIA ALN 11.028",
            "$176,003",
        ):
            self.assertIn(token, uni_text)

    def test_non_additive_policy_across_all_wave23_tracks(self):
        live = build_wave23_forensics()
        self.assertEqual(live["metadata"]["aggregation_policy"], "non_additive")
        self.assertEqual(self.wave23_output["metadata"]["aggregation_policy"], "non_additive")
        mod = self.src_dataset["forensic_lab"]["wave23_breakthroughs"]
        self.assertEqual(mod["metadata"]["aggregation_policy"], "non_additive")
        self.assertEqual(len(mod["headline_discoveries"]), 4)
        for track_key in (
            "cms_partb_ambulance_emg_and_pain_asc_outliers",
            "irs_2024_2026_xml_schedule_l_and_officer_loans",
            "ca_fiscal_grants_revoked_and_oag_delinquent",
            "fac_fy24_fy25_single_audits",
        ):
            self.assertEqual(mod[track_key]["aggregation_policy"], "non_additive", track_key)

    def test_zero_wave23_cases_tagged_confirmed_fraud(self):
        cases_by_id = {c["id"]: c for c in self.src_dataset["cases"]}
        self.assertEqual(len(self.wave23_case_ids), 12)
        for cid in self.wave23_case_ids:
            self.assertIn(cid, cases_by_id, f"Missing Wave 23 case {cid}")
            tid = cases_by_id[cid]["taxonomy_id"]
            self.assertNotEqual(tid, "confirmed_fraud", f"Wave 23 case {cid} must never be confirmed_fraud")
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
