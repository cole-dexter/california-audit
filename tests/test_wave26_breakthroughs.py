"""Regression tests for Wave 26 skeptic-approved original unreported breakthroughs:
exact totals (414 cases, 135 corruption, 510 entities, 349 timeline events, 78 statement
checks, 134 forensic discoveries, 119 featured, 24 Python scripts, 1,723 unique sources),
all mandatory #420 skeptic caveats across all 24 approved hits, non-additive policy across
all 4 tracks, 0 Wave 26 cases tagged confirmed_fraud, 0 duplicates, 0 dangling references,
and src == public sync."""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from forensic_wave26_breakthroughs import (
    build_wave26_cases,
    build_wave26_entities,
    build_wave26_forensics,
)


class Wave26BreakthroughsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.src_dataset = json.loads((ROOT / "src/data/audit-dataset.json").read_text(encoding="utf-8"))
        cls.public_dataset = json.loads((ROOT / "public/data/audit-dataset.json").read_text(encoding="utf-8"))
        cls.wave26_output = json.loads((ROOT / "src/data/forensic_wave26_output.json").read_text(encoding="utf-8"))
        cls.wave26_case_ids = {c["id"] for c in build_wave26_cases()}

    def test_exact_wave26_totals_and_sync(self):
        self.assertEqual(self.src_dataset, self.public_dataset)
        st = self.src_dataset["meta"]["stats"]
        self.assertEqual(st["total_cases"], 414)
        self.assertEqual(len(self.src_dataset["cases"]), 414)
        self.assertEqual(st["corruption_cases"], 135)
        self.assertEqual(len(self.src_dataset["politics"]["corruption_cases"]), 135)
        self.assertEqual(len(self.src_dataset["entity_directory"]), 510)
        self.assertEqual(st["timeline_events"], 349)
        self.assertEqual(len(self.src_dataset["timeline_events"]), 349)
        self.assertEqual(st["statement_checks"], 78)
        self.assertEqual(len(self.src_dataset["statement_checks"]), 78)
        self.assertEqual(st["forensic_discoveries"], 134)
        self.assertEqual(len(self.src_dataset["forensic_lab"]["featured_discoveries"]), 119)
        self.assertEqual(len(self.src_dataset["forensic_lab"]["summary"]["scripts"]), 24)
        self.assertIn(
            "scripts/forensic_wave26_breakthroughs.py",
            self.src_dataset["forensic_lab"]["summary"]["scripts"],
        )
        self.assertEqual(st["unique_sources"], len(self.src_dataset["all_sources"]))
        self.assertEqual(st["unique_sources"], 1723)
        # FY 2026-27 DOF baseline untouched
        dof = self.src_dataset["budget_context"]["enacted_2026_27_dof"]
        self.assertAlmostEqual(dof["state_total_millions"], 351709.8, places=1)
        self.assertAlmostEqual(dof["all_funds_total_millions"], 538899.8, places=1)
        # SCHEMA.md, index.html, README.md updated
        schema_md = (ROOT / "src/data/SCHEMA.md").read_text(encoding="utf-8")
        self.assertIn("24 forensic modules", schema_md)
        self.assertIn("wave26_breakthroughs", schema_md)
        index_html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn("109 structured research dossiers", index_html)
        self.assertIn("24 reproducible Python forensic scripts", index_html)
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("24 forensic analyses", readme)
        self.assertIn("python3 scripts/forensic_wave26_breakthroughs.py", readme)

    def test_all_24_new_wave26_entities_present(self):
        ents_by_id = {e["id"]: e for e in self.src_dataset["entity_directory"]}
        expected = build_wave26_entities()
        self.assertEqual(len(expected), 24)
        for ent in expected:
            self.assertIn(ent["id"], ents_by_id)

    def test_all_24_hits_and_mandatory_skeptic_420_caveats_enforced(self):
        cases_by_id = {c["id"]: c for c in self.src_dataset["cases"]}
        mod = self.src_dataset["forensic_lab"]["wave26_breakthroughs"]
        sv = mod["metadata"]["skeptic_verdict_summary"]
        self.assertEqual(sv["total_audited"], 24)
        self.assertEqual(sv["confirmed_unreported_breakthrough"], 7)
        self.assertEqual(sv["confirmed_with_caveat"], 17)
        self.assertEqual(sv["rejected_and_excluded"], 0)
        self.assertEqual(sv["approved_for_integration"], 24)

        # 1. CMS Part B & Part D (6 approved, 0 OIG LEIE, 0 DAB ALJ, 0 DOJ/FCA)
        cms = mod["cms_partb_allergy_sleep_hbot_and_partd_outliers"]
        self.assertEqual(cms["approved_provider_count"], 6)
        self.assertEqual(cms["oig_leie_exclusions_count"], 0)
        self.assertEqual(cms["hhs_dab_alj_decisions_count"], 0)
        self.assertEqual(cms["doj_or_fca_charges_count"], 0)

        c_cms1 = cases_by_id["w26-cms-partb-allergy-sleep-hbot-outliers-waltrip-vn-sleep-sabo-2023-2024"]
        cms1_text = c_cms1["summary"] + " " + (c_cms1.get("overlap_note") or "")
        for token in (
            "2081S0010X",
            "drstevenwaltrip.com",
            "2023-09-25",
            "partial-year",
            "#2 statewide",
            "Central Coast Wound Care + Hyperbarics",
            "Spearman Md Inc",
            "uncharged",
        ):
            self.assertIn(token, cms1_text)

        c_cms2 = cases_by_id["w26-cms-partd-podiatry-optometry-ophthalmology-outliers-massihi-khanjian-murphy-2023-2024"]
        cms2_text = c_cms2["summary"] + " " + (c_cms2.get("overlap_note") or "")
        self.assertNotIn("2005-09-29", cms2_text)
        for token in (
            "2006-07-25",
            "$1,300",
            "CE",
            "unrelated to Medicare Part D",
            "multi-office",
            "FDA-approved",
            "uveitis",
            "80-provider",
            "Retina Institute",
            "1–10",
            "$279,664+",
        ):
            self.assertIn(token, cms2_text)

        # 2. IRS 2019 XMLs (6 approved)
        irs = mod["irs_2019_xml_diversion_partx_line5_and_self_dealing"]
        self.assertEqual(irs["approved_count"], 6)

        c_irs1 = cases_by_id["w26-irs-xml-diversion-and-partx-line5-turf-reese-alan-wilson-seic-2018-2025"]
        irs1_text = c_irs1["summary"] + " " + (c_irs1.get("overlap_note") or "")
        for token in (
            "Part X Line 22",
            "$80,668",
            "The Voice of San Francisco",
            "FY2021–FY2025",
            "$637,540",
            "$0 officer pay",
            "0/2",
            "44%",
            "#115394",
            "non-cash building depreciation",
            "0/1",
            "$31,446",
            "No documents available to the public",
        ):
            self.assertIn(token, irs1_text)

        c_irs2 = cases_by_id["w26-irs-xml-related-party-extraction-pi-shop-latino-kids-south-bay-vocational-2017-2025"]
        irs2_text = c_irs2["summary"] + " " + (c_irs2.get("overlap_note") or "")
        for token in (
            "$249,335",
            "$31,250",
            "CT0280073",
            "$457,527",
            "$3.22M",
            "non-additive",
            "$220,955",
            "#048282",
        ):
            self.assertIn(token, irs2_text)

        # 3. CA Open FI$Cal / Grants / Local (6 approved)
        c_ca1 = cases_by_id["w26-ca-fiscal-irs-auto-revoked-egia-caeatfa-and-match2hire-cpuc-2020-2026"]
        ca1_text = c_ca1["summary"] + " " + (c_ca1.get("overlap_note") or "")
        for token in (
            "81-4541439",
            "EGIA Foundation",
            "$62,839.43",
            "$0.00 paid post-posting",
            "$0.00 cash drawn",
            "D.22-05-029",
        ):
            self.assertIn(token, ca1_text)

        c_ca2 = cases_by_id["w26-ca-fiscal-oag-revoked-challenged-family-resource-ctr-and-inland-empire-conservation-corps-2023-2026"]
        ca2_text = c_ca2["summary"] + " " + (c_ca2.get("overlap_note") or "")
        self.assertNotIn("exceeds the $50,000 gross-receipts threshold", ca2_text)
        for token in (
            "#084568",
            "#088191",
            "FILING_REQ_CD=02",
            "TAX_PERIOD=202312",
            "3-year rolling average",
            "$88,425",
            "active federal 501(c)(3)",
        ):
            self.assertIn(token, ca2_text)

        c_ca3 = cases_by_id["w26-ca-local-and-fiscal-oag-standing-gaps-perf-and-workable-career-trends-2009-2026"]
        ca3_text = c_ca3["summary"] + " " + (c_ca3.get("overlap_note") or "")
        for token in (
            "#106466",
            "fee-for-service",
            "NOT charitable grants",
            "CT0272457",
            "9 CCR § 7330",
            "for-profit",
        ):
            self.assertIn(token, ca3_text)

        # 4. FAC Single Audits (6 approved)
        c_cvusd = cases_by_id["w26-fac-coachella-valley-usd-fy25-20-8m-restatement-qualified-cacfp-2025-2026"]
        cvusd_text = c_cvusd["summary"] + " " + (c_cvusd.get("overlap_note") or "")
        for token in ("FCMAT", "AD36", "Unmodified GAAP", "None reported", "$20,821,292"):
            self.assertIn(token, cvusd_text)

        c_scu = cases_by_id["w26-fac-santa-clara-university-fy25-qualified-rd-3-mws-2025-2026"]
        scu_text = c_scu["summary"] + " " + (c_scu.get("overlap_note") or "")
        for token in ("Unmodified GAAP", "$2,264", "$3,815,577", "no unauthorized use"):
            self.assertIn(token, scu_text)

        c_lp = cases_by_id["w26-fac-lone-pine-usd-fy24-dual-qualified-esser-elop-326k-qc-2024-2026"]
        lp_text = c_lp["summary"] + " " + (c_lp.get("overlap_note") or "")
        for token in ("$142,790", "$183,449", "separated"):
            self.assertIn(token, lp_text)

        c_werc = cases_by_id["w26-fac-worker-education-resource-center-fy24-qualified-wioa-edd-2024-2026"]
        werc_text = c_werc["summary"] + " " + (c_werc.get("overlap_note") or "")
        for token in ("$13,245", "scope limitations", "$325,977"):
            self.assertIn(token, werc_text)

        c_tr = cases_by_id["w26-fac-tule-river-indian-health-and-enterprise-rancheria-fy25-4yr-repeats-2022-2026"]
        tr_text = c_tr["summary"] + " " + (c_tr.get("overlap_note") or "")
        for token in (
            "$60,729",
            "$8,005,836",
            "debarred",
            "ERIHA",
            "EDA",
            "25 U.S.C. § 5310",
            "$0 QC",
        ):
            self.assertIn(token, tr_text)

    def test_non_additive_policy_across_all_wave26_tracks(self):
        live = build_wave26_forensics()
        self.assertEqual(live["metadata"]["aggregation_policy"], "non_additive")
        self.assertEqual(self.wave26_output["metadata"]["aggregation_policy"], "non_additive")
        mod = self.src_dataset["forensic_lab"]["wave26_breakthroughs"]
        self.assertEqual(mod["metadata"]["aggregation_policy"], "non_additive")
        self.assertEqual(len(mod["headline_discoveries"]), 4)
        for track_key in (
            "cms_partb_allergy_sleep_hbot_and_partd_outliers",
            "irs_2019_xml_diversion_partx_line5_and_self_dealing",
            "ca_fiscal_grants_and_local_oag_and_bmf_gaps",
            "fac_fy24_fy25_single_audits",
        ):
            self.assertEqual(mod[track_key]["aggregation_policy"], "non_additive", track_key)

    def test_zero_wave26_cases_tagged_confirmed_fraud(self):
        cases_by_id = {c["id"]: c for c in self.src_dataset["cases"]}
        self.assertEqual(len(self.wave26_case_ids), 12)
        for cid in self.wave26_case_ids:
            self.assertIn(cid, cases_by_id, f"Missing Wave 26 case {cid}")
            tid = cases_by_id[cid]["taxonomy_id"]
            self.assertNotEqual(tid, "confirmed_fraud", f"Wave 26 case {cid} must never be confirmed_fraud")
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
