"""Regression tests for Wave 27 skeptic-approved original unreported breakthroughs:
exact totals (426 cases, 135 corruption, 534 entities, 357 timeline events, 78 statement
checks, 138 forensic discoveries, 123 featured, 25 Python scripts, 1,743 unique sources),
all mandatory wave27_skeptic_verdict.json caveats and corrections across all 24 approved
hits (incl. w27-cms-05 #1 and #3 nationwide by cost correction & The Marsh strict Part X
Line 22 framing), non-additive policy across all 4 tracks, 0 Wave 27 cases tagged
confirmed_fraud, 0 duplicates, 0 dangling references, and src == public sync."""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from forensic_wave27_breakthroughs import (
    build_wave27_cases,
    build_wave27_entities,
    build_wave27_forensics,
)


class Wave27BreakthroughsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.src_dataset = json.loads((ROOT / "src/data/audit-dataset.json").read_text(encoding="utf-8"))
        cls.public_dataset = json.loads((ROOT / "public/data/audit-dataset.json").read_text(encoding="utf-8"))
        cls.wave27_output = json.loads((ROOT / "src/data/forensic_wave27_output.json").read_text(encoding="utf-8"))
        cls.wave27_case_ids = {c["id"] for c in build_wave27_cases()}

    def test_exact_wave27_totals_and_sync(self):
        self.assertEqual(self.src_dataset, self.public_dataset)
        st = self.src_dataset["meta"]["stats"]
        self.assertEqual(st["total_cases"], 426)
        self.assertEqual(len(self.src_dataset["cases"]), 426)
        self.assertEqual(st["corruption_cases"], 135)
        self.assertEqual(len(self.src_dataset["politics"]["corruption_cases"]), 135)
        self.assertEqual(len(self.src_dataset["entity_directory"]), 534)
        self.assertEqual(st["timeline_events"], 357)
        self.assertEqual(len(self.src_dataset["timeline_events"]), 357)
        self.assertEqual(st["statement_checks"], 78)
        self.assertEqual(len(self.src_dataset["statement_checks"]), 78)
        self.assertEqual(st["forensic_discoveries"], 138)
        self.assertEqual(len(self.src_dataset["forensic_lab"]["featured_discoveries"]), 123)
        self.assertEqual(len(self.src_dataset["forensic_lab"]["summary"]["scripts"]), 25)
        self.assertIn(
            "scripts/forensic_wave27_breakthroughs.py",
            self.src_dataset["forensic_lab"]["summary"]["scripts"],
        )
        self.assertEqual(st["unique_sources"], len(self.src_dataset["all_sources"]))
        self.assertEqual(st["unique_sources"], 1743)
        # FY 2026-27 DOF baseline untouched
        dof = self.src_dataset["budget_context"]["enacted_2026_27_dof"]
        self.assertAlmostEqual(dof["state_total_millions"], 351709.8, places=1)
        self.assertAlmostEqual(dof["all_funds_total_millions"], 538899.8, places=1)
        # SCHEMA.md, index.html, README.md updated
        schema_md = (ROOT / "src/data/SCHEMA.md").read_text(encoding="utf-8")
        self.assertIn("25 forensic modules", schema_md)
        self.assertIn("wave27_breakthroughs", schema_md)
        index_html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn("114 structured research dossiers", index_html)
        self.assertIn("25 reproducible Python forensic scripts", index_html)
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("25 forensic analyses", readme)
        self.assertIn("python3 scripts/forensic_wave27_breakthroughs.py", readme)

    def test_all_24_new_wave27_entities_present(self):
        ents_by_id = {e["id"]: e for e in self.src_dataset["entity_directory"]}
        expected = build_wave27_entities()
        self.assertEqual(len(expected), 24)
        for ent in expected:
            self.assertIn(ent["id"], ents_by_id)

    def test_all_24_hits_and_mandatory_skeptic_caveats_enforced(self):
        cases_by_id = {c["id"]: c for c in self.src_dataset["cases"]}
        mod = self.src_dataset["forensic_lab"]["wave27_breakthroughs"]
        sv = mod["metadata"]["skeptic_verdict_summary"]
        self.assertEqual(sv["total_audited"], 24)
        self.assertEqual(sv["confirmed_unreported_breakthrough"], 8)
        self.assertEqual(sv["confirmed_with_caveat"], 16)
        self.assertEqual(sv["rejected_and_excluded"], 0)
        self.assertEqual(sv["approved_for_integration"], 24)

        # 1. CMS Part B & Part D (6 approved, 0 OIG LEIE, 0 DAB ALJ, 0 DOJ/FCA)
        cms = mod["cms_partb_nerve_home_chiro_podiatry_and_partd_outliers"]
        self.assertEqual(cms["approved_provider_count"], 6)
        self.assertEqual(cms["oig_leie_exclusions_count"], 0)
        self.assertEqual(cms["hhs_dab_alj_decisions_count"], 0)
        self.assertEqual(cms["doj_or_fca_charges_count"], 0)

        c_cms1 = cases_by_id["w27-cms-partb-nerve-block-home-snf-chiro-podiatry-outliers-2023-2024"]
        cms1_text = c_cms1["summary"] + " " + (c_cms1.get("overlap_note") or "")
        for token in (
            "94-3410511",
            "174400000X",
            "Google Maps",
            "2.857",
            "2.978",
            "Optima Health Corp",
            "Skilled Provider Network",
            "two unrelated sole-proprietor chiropractors",
            "Fort Bragg",
            "active corrective subluxation",
            "-27.1%",
            "uncharged",
        ):
            self.assertIn(token, cms1_text)

        c_cms2 = cases_by_id["w27-cms-partd-dental-arestin-and-dermatology-outliers-gabriel-shirazi-ezra-2023-2024"]
        cms2_text = c_cms2["summary"] + " " + (c_cms2.get("overlap_note") or "")
        self.assertNotIn("#1 & #2 U.S. by cost", cms2_text)
        self.assertNotIn("#1 and #2 nationwide by Arestin Part D drug cost", cms2_text)
        for token in (
            "#1 and #2 nationwide by Arestin claim count",
            "#1 and #3 nationwide",
            "#1 and #2 in California",
            "Boris Kaylakov",
            "West Coast Dental of Lynwood",
            "California Dermatology Institute PC",
            "California Rheumatology Institute Inc",
            "1153895354",
            "Amcinonide",
            "Lofena",
        ):
            self.assertIn(token, cms2_text)

        # 2. IRS 2018–2020 XMLs (6 approved)
        irs = mod["irs_2018_2020_xml_diversions_partx_line5_and_self_dealing"]
        self.assertEqual(irs["approved_count"], 6)

        c_irs1 = cases_by_id["w27-irs-xml-sworn-diversions-wheels-for-humanity-and-the-marsh-2015-2024"]
        irs1_text = c_irs1["summary"] + " " + (c_irs1.get("overlap_note") or "")
        for token in (
            "$132,320",
            "$5,000",
            "+$4.10M",
            "Part X Line 22",
            "$25,500",
            "NOT a loan from the charity to an insider",
            "Part X Line 5 = $0",
            "+$1.02M",
        ):
            self.assertIn(token, irs1_text)

        c_irs2 = cases_by_id["w27-irs-xml-partx-line5-loans-semillas-and-cwag-2016-2024"]
        irs2_text = c_irs2["summary"] + " " + (c_irs2.get("overlap_note") or "")
        for token in (
            "+$181,549",
            "FY2022 Single Audit",
            "-$182,836",
            "-$428,908",
            "+$7,329,548",
            "No documents available to the public",
        ):
            self.assertIn(token, irs2_text)

        c_irs3 = cases_by_id["w27-irs-xml-related-party-extraction-ncrc-and-taylion-san-diego-2016-2024"]
        irs3_text = c_irs3["summary"] + " " + (c_irs3.get("overlap_note") or "")
        for token in (
            "rural forestry",
            "-$1,174,761",
            "FamilyOrBusinessRlnInd=false",
            "June 30, 2018",
            "EdData",
            "Taylion High Desert Academy",
        ):
            self.assertIn(token, irs3_text)

        # 3. CA Open FI$Cal / Grants / Local (6 approved)
        c_ca1 = cases_by_id["w27-ca-fiscal-cac-irs-auto-revoked-urbanists-alliance-alyse-marie-2020-2026"]
        ca1_text = c_ca1["summary"] + " " + (c_ca1.get("overlap_note") or "")
        for token in (
            "23701d",
            "$139,500.00",
            "$21,000.00",
            "$17,499.00",
            "106501",
            "Dec. 26, 2026",
            "$18,500.00",
        ):
            self.assertIn(token, ca1_text)

        c_ca2 = cases_by_id["w27-ca-fiscal-grants-local-oag-revoked-element-ed-lchaim-ias-2021-2026"]
        ca2_text = c_ca2["summary"] + " " + (c_ca2.get("overlap_note") or "")
        for token in (
            "47604",
            "12583",
            "$0 direct Open FI$Cal",
            "intermediaries",
            "for-profit ADHC",
            "fee-for-service",
            "501(c)(4)",
            "NOT charitable grants",
        ):
            self.assertIn(token, ca2_text)

        # 4. FAC Single Audits (6 approved)
        c_sj = cases_by_id["w27-fac-county-of-san-joaquin-fy25-qualified-cslfrf-17-8m-errors-2025-2026"]
        sj_text = c_sj["summary"] + " " + (c_sj.get("overlap_note") or "")
        for token in ("'None'", "Unmodified", "$29,104,904", "$9.2M", "$8.6M"):
            self.assertIn(token, sj_text)

        c_nf = cases_by_id["w27-fac-nations-finest-fy24-consecutive-going-concern-34-3m-va-2024-2026"]
        nf_text = c_nf["summary"] + " " + (c_nf.get("overlap_note") or "")
        for token in ("$2.90M", "$5.1M", "FY2025 Form 990", "$0", "Going Concern"):
            self.assertIn(token, nf_text)

        c_tul = cases_by_id["w27-fac-city-of-tulare-fy25-3yr-modified-cslfrf-12-4m-escrow-2023-2026"]
        tul_text = c_tul["summary"] + " " + (c_tul.get("overlap_note") or "")
        for token in ("$12.37M", "balance-sheet classification error", "'None'", "Unmodified"):
            self.assertIn(token, tul_text)

        c_chap = cases_by_id["w27-fac-chapman-university-fy26-qualified-130-3m-title-iv-2025-2026"]
        chap_text = c_chap["summary"] + " " + (c_chap.get("overlap_note") or "")
        for token in ("$130,329,972", "$0", "Unmodified", "1,747"):
            self.assertIn(token, chap_text)

        c_sa = cases_by_id["w27-fac-county-of-shasta-and-anderson-valley-usd-fy25-single-audits-2025-2026"]
        sa_text = c_sa["summary"] + " " + (c_sa.get("overlap_note") or "")
        for token in (
            "'None noted'",
            "not actually suspended or debarred",
            "$1,162,860",
            "20118.4",
            "$138,781",
            "Unmodified",
        ):
            self.assertIn(token, sa_text)

    def test_non_additive_policy_across_all_wave27_tracks(self):
        live = build_wave27_forensics()
        self.assertEqual(live["metadata"]["aggregation_policy"], "non_additive")
        self.assertEqual(self.wave27_output["metadata"]["aggregation_policy"], "non_additive")
        mod = self.src_dataset["forensic_lab"]["wave27_breakthroughs"]
        self.assertEqual(mod["metadata"]["aggregation_policy"], "non_additive")
        self.assertEqual(len(mod["headline_discoveries"]), 4)
        for track_key in (
            "cms_partb_nerve_home_chiro_podiatry_and_partd_outliers",
            "irs_2018_2020_xml_diversions_partx_line5_and_self_dealing",
            "ca_fiscal_grants_and_local_oag_and_bmf_gaps",
            "fac_fy24_fy26_single_audits",
        ):
            self.assertEqual(mod[track_key]["aggregation_policy"], "non_additive", track_key)

    def test_zero_wave27_cases_tagged_confirmed_fraud(self):
        cases_by_id = {c["id"]: c for c in self.src_dataset["cases"]}
        self.assertEqual(len(self.wave27_case_ids), 12)
        for cid in self.wave27_case_ids:
            self.assertIn(cid, cases_by_id, f"Missing Wave 27 case {cid}")
            tid = cases_by_id[cid]["taxonomy_id"]
            self.assertNotEqual(tid, "confirmed_fraud", f"Wave 27 case {cid} must never be confirmed_fraud")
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
            self.assertLessEqual(ev["date"], "2026-12-27", f"Timeline date after cutoff: {ev['id']}")
            for cid in ev["linked_case_ids"]:
                self.assertIn(cid, case_ids, f"Dangling timeline case_id on {ev['id']}: {cid}")
            for corid in ev["linked_corruption_ids"]:
                self.assertIn(corid, corr_ids, f"Dangling timeline corruption_id on {ev['id']}: {corid}")


if __name__ == "__main__":
    unittest.main()
