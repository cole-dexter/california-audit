"""Regression tests for Wave 25 skeptic-approved original unreported breakthroughs:
exact totals (402 cases, 135 corruption, 486 entities, 341 timeline events, 78 statement
checks, 130 forensic discoveries, 115 featured, 23 Python scripts, 1,709 unique sources),
all mandatory #404 skeptic caveats across all 24 approved hits (Aguiluz DAB CR6964 / CR6879
Dec. 15, 2024 revocation under 42 CFR § 424.535(a)(19), 10-yr bar & CMS Preclusion List;
Tan ~40 LTC/psych facilities; Honzel HIV-focused panel & retirement-consistent NPPES
deactivation; Lifescan/Labtech & DJ/DVT uncharged clusters; First Choice homebound vs. SNF
R0070 mix; New Earth sole owner of Emergence post-2018 & TY24 recovery; Hollywood Cap Park
prior civic press distinction & June 2025 revocation; Jawbone Canyon solvent $2.10M & active;
Sunburst Projects Part X Line 22 $42,383 ED loan TO charity & TY24 recovery; RTI International
statutory fee-for-service consulting distinction; Friends of Watts Towers municipal festival
contracts & 2015 reinstatement entry; 3C Capital Fund live Dec. 26, 2026 OAG snapshot; Target
Eight Res. 2026-43 vote/minutes unpublished & pending CDE approval; Academy & Wild Things
7 CFR § 226.2 + $12,977.96 pre-posting vs. $4,352.12 post-posting split; San Diego Christian
College 2017–2019 inewsource/KPBS/CBS8 press disclosure + 4th consecutive Going Concern
FY22–FY25, -1.0 score, $562K AR restatement, $705K insider loan forgiveness, $0 assessed QC;
Valley Health 'unknown' QC; Manteca FY25 Unmodified & doc-gap basis; Ventura $0 FY25 QC,
Unmodified GAAP, cured FY24 FEMA; Our Lady of Guadalupe no theft alleged / 29-unit expansion
predevelopment / disputed pending 241(a) loan / dual EIN; Concord Unmodified GAAP/Highway),
non-additive policy across all 4 tracks, 0 Wave 25 cases tagged confirmed_fraud, 0 duplicates,
0 dangling references, and src == public sync."""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from forensic_wave25_breakthroughs import (
    build_wave25_cases,
    build_wave25_entities,
    build_wave25_forensics,
)


class Wave25BreakthroughsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.src_dataset = json.loads((ROOT / "src/data/audit-dataset.json").read_text(encoding="utf-8"))
        cls.public_dataset = json.loads((ROOT / "public/data/audit-dataset.json").read_text(encoding="utf-8"))
        cls.wave25_output = json.loads((ROOT / "src/data/forensic_wave25_output.json").read_text(encoding="utf-8"))
        cls.wave25_case_ids = {c["id"] for c in build_wave25_cases()}

    def test_exact_wave25_totals_and_sync(self):
        self.assertEqual(self.src_dataset, self.public_dataset)
        st = self.src_dataset["meta"]["stats"]
        self.assertEqual(st["total_cases"], 402)
        self.assertEqual(len(self.src_dataset["cases"]), 402)
        self.assertEqual(st["corruption_cases"], 135)
        self.assertEqual(len(self.src_dataset["politics"]["corruption_cases"]), 135)
        self.assertEqual(len(self.src_dataset["entity_directory"]), 486)
        self.assertEqual(st["timeline_events"], 341)
        self.assertEqual(len(self.src_dataset["timeline_events"]), 341)
        self.assertEqual(st["statement_checks"], 78)
        self.assertEqual(len(self.src_dataset["statement_checks"]), 78)
        self.assertEqual(st["forensic_discoveries"], 130)
        self.assertEqual(len(self.src_dataset["forensic_lab"]["featured_discoveries"]), 115)
        self.assertEqual(len(self.src_dataset["forensic_lab"]["summary"]["scripts"]), 23)
        self.assertIn(
            "scripts/forensic_wave25_breakthroughs.py",
            self.src_dataset["forensic_lab"]["summary"]["scripts"],
        )
        self.assertEqual(st["unique_sources"], len(self.src_dataset["all_sources"]))
        self.assertEqual(st["unique_sources"], 1709)
        # FY 2026-27 DOF baseline untouched
        dof = self.src_dataset["budget_context"]["enacted_2026_27_dof"]
        self.assertAlmostEqual(dof["state_total_millions"], 351709.8, places=1)
        self.assertAlmostEqual(dof["all_funds_total_millions"], 538899.8, places=1)
        # SCHEMA.md & index.html updated
        schema_md = (ROOT / "src/data/SCHEMA.md").read_text(encoding="utf-8")
        self.assertIn("23 forensic modules", schema_md)
        self.assertIn("wave25_breakthroughs", schema_md)
        index_html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn("104 structured research dossiers", index_html)
        self.assertIn("23 reproducible Python forensic scripts", index_html)

    def test_all_24_new_wave25_entities_present(self):
        ents_by_id = {e["id"]: e for e in self.src_dataset["entity_directory"]}
        expected = build_wave25_entities()
        self.assertEqual(len(expected), 24)
        for ent in expected:
            self.assertIn(ent["id"], ents_by_id)

    def test_all_24_hits_and_mandatory_skeptic_404_caveats_enforced(self):
        cases_by_id = {c["id"]: c for c in self.src_dataset["cases"]}
        mod = self.src_dataset["forensic_lab"]["wave25_breakthroughs"]
        sv = mod["metadata"]["skeptic_verdict_summary"]
        self.assertEqual(sv["total_audited"], 24)
        self.assertEqual(sv["confirmed_unreported_breakthrough"], 6)
        self.assertEqual(sv["confirmed_with_caveat"], 18)
        self.assertEqual(sv["rejected_and_excluded"], 0)
        self.assertEqual(sv["approved_for_integration"], 24)

        # 1. CMS Part D & Part B (6 approved, 0 OIG LEIE, 0 DOJ/FCA)
        cms = mod["cms_partd_prescribers_and_partb_imaging_clusters"]
        self.assertEqual(cms["approved_provider_count"], 6)
        self.assertEqual(cms["oig_leie_exclusions_count"], 0)
        self.assertEqual(cms["doj_or_fca_charges_count"], 0)

        c_cms1 = cases_by_id["w25-cms-partd-prescriber-outliers-tan-aguiluz-honzel-2023-2026"]
        cms1_text = c_cms1["summary"] + " " + (c_cms1.get("overlap_note") or "")
        for token in (
            "DAB CR6964",
            "DAB CR6879",
            "Dec. 15, 2024",
            "42 CFR § 424.535(a)(19)",
            "10-year reenrollment bar",
            "CMS Preclusion List",
            "Karpus Medical Group",
            "Summit Neurology",
            "~40",
            "HIV-focused",
            "FDA-approved for HIV",
            "retirement",
            "0 HHS OIG LEIE",
        ):
            self.assertIn(token, cms1_text)

        c_cms2 = cases_by_id["w25-cms-partb-twin-idtf-clusters-and-portable-xray-outliers-2023-2024"]
        cms2_text = c_cms2["summary"] + " " + (c_cms2.get("overlap_note") or "")
        for token in (
            "Lifescan",
            "Labtech",
            "DJ Diagnostic",
            "DVT Diagnostic",
            "uncharged",
            "First Choice Mobile Radiology",
            "homebound",
            "SNF",
            "R0070",
        ):
            self.assertIn(token, cms2_text)

        # 2. IRS 2020 XMLs (6 approved)
        irs = mod["irs_2020_xml_insider_loans_self_dealing_and_diversion"]
        self.assertEqual(irs["approved_count"], 6)

        c_irs1 = cases_by_id["w25-irs-xml-partx-line5-insider-loans-and-diversion-cvrc-new-earth-sunburst-2018-2024"]
        irs1_text = c_irs1["summary"] + " " + (c_irs1.get("overlap_note") or "")
        for token in (
            "$94,150",
            "sole owner",
            "Emergence Staffing",
            "+$207,105",
            "Part X Line 22",
            "$42,383",
            "TO the charity",
            "+$558,040",
        ):
            self.assertIn(token, irs1_text)

        c_irs2 = cases_by_id["w25-irs-xml-related-party-self-dealing-ivie-league-hollywood-cap-park-jawbone-2019-2025"]
        irs2_text = c_irs2["summary"] + " " + (c_irs2.get("overlap_note") or "")
        for token in (
            "$591,680",
            "$354,894",
            "36/36",
            "June 15, 2025",
            "civic/planning press",
            "remained solvent",
            "$2.10M",
            "active 501(c)(3)",
        ):
            self.assertIn(token, irs2_text)

        # 3. CA Open FI$Cal & Local (6 approved)
        c_rti = cases_by_id["w25-ca-fiscal-rti-international-oag-revoked-cdph-hcai-7-05m-contracts-2023-2026"]
        rti_text = c_rti["summary"] + " " + (c_rti.get("overlap_note") or "")
        for token in ("fee-for-service", "NOT charitable solicitations", "$1.40B", "#122260"):
            self.assertIn(token, rti_text)

        c_watts = cases_by_id["w25-la-city-friends-of-watts-towers-off-bmf-786k-festival-contracts-2017-2026"]
        watts_text = c_watts["summary"] + " " + (c_watts.get("overlap_note") or "")
        for token in ("festival-production service contracts", "June 15, 2015", "reinstatement", "2003"):
            self.assertIn(token, watts_text)

        c_del = cases_by_id["w25-ca-fiscal-oag-delinquent-3c-capital-fund-and-target-eight-advisory-council-2023-2026"]
        del_text = c_del["summary"] + " " + (c_del.get("overlap_note") or "")
        for token in ("#CT0272432", "Dec. 26, 2026", "Res. 2026-43", "not yet published", "pending CDE approval"):
            self.assertIn(token, del_text)

        c_cdss = cases_by_id["w25-ca-fiscal-cdss-childcare-vetting-gaps-academy-early-learning-and-wild-things-2023-2026"]
        cdss_text = c_cdss["summary"] + " " + (c_cdss.get("overlap_note") or "")
        for token in ("7 CFR § 226.2", "for-profit", "$12,977.96", "$4,352.12"):
            self.assertIn(token, cdss_text)

        # 4. FAC Single Audits (6 approved)
        c_vha = cases_by_id["w25-fac-valley-health-associates-fy24-medicaid-disclaimer-and-qualified-gaap-2024-2026"]
        self.assertIn("unknown", (c_vha["summary"] + " " + (c_vha.get("overlap_note") or "")).lower())

        c_mv = cases_by_id["w25-fac-city-of-manteca-660k-slfrf-qc-and-county-of-ventura-fy25-qualified-health-center-2024-2026"]
        mv_text = c_mv["summary"] + " " + (c_mv.get("overlap_note") or "")
        for token in ("returned to Unmodified", "staff departure", "$0", "Unmodified GAAP", "2024-005", "Implemented"):
            self.assertIn(token, mv_text)

        c_oc = cases_by_id["w25-fac-our-lady-of-guadalupe-285k-hud-diversion-and-city-of-concord-92k-ira-forestry-2025-2026"]
        oc_text = c_oc["summary"] + " " + (c_oc.get("overlap_note") or "")
        for token in ("no theft", "29-unit", "241(a)", "94-3453210", "95-4345526", "Highway", "37.1%"):
            self.assertIn(token, oc_text)

        c_sdcc = cases_by_id["w25-fac-san-diego-christian-college-fy25-4th-going-concern-composite-minus-1-restatement-2022-2026"]
        sdcc_text = c_sdcc["summary"] + " " + (c_sdcc.get("overlap_note") or "")
        for token in (
            "inewsource",
            "KPBS",
            "CBS8",
            "2017–2019",
            "4th consecutive Going Concern",
            "FY2022–FY2025",
            "-$3,854,109",
            "-1.0",
            "$562,186",
            "$705,000",
            "$0",
        ):
            self.assertIn(token, sdcc_text)

    def test_non_additive_policy_across_all_wave25_tracks(self):
        live = build_wave25_forensics()
        self.assertEqual(live["metadata"]["aggregation_policy"], "non_additive")
        self.assertEqual(self.wave25_output["metadata"]["aggregation_policy"], "non_additive")
        mod = self.src_dataset["forensic_lab"]["wave25_breakthroughs"]
        self.assertEqual(mod["metadata"]["aggregation_policy"], "non_additive")
        self.assertEqual(len(mod["headline_discoveries"]), 4)
        for track_key in (
            "cms_partd_prescribers_and_partb_imaging_clusters",
            "irs_2020_xml_insider_loans_self_dealing_and_diversion",
            "ca_fiscal_and_la_city_oag_and_bmf_gaps",
            "fac_fy24_fy25_single_audits",
        ):
            self.assertEqual(mod[track_key]["aggregation_policy"], "non_additive", track_key)

    def test_zero_wave25_cases_tagged_confirmed_fraud(self):
        cases_by_id = {c["id"]: c for c in self.src_dataset["cases"]}
        self.assertEqual(len(self.wave25_case_ids), 12)
        for cid in self.wave25_case_ids:
            self.assertIn(cid, cases_by_id, f"Missing Wave 25 case {cid}")
            tid = cases_by_id[cid]["taxonomy_id"]
            self.assertNotEqual(tid, "confirmed_fraud", f"Wave 25 case {cid} must never be confirmed_fraud")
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
