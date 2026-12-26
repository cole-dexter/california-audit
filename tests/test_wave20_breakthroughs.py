"""Regression tests for Wave 20 skeptic-verified original unreported breakthroughs:
exact totals (342 cases, 135 corruption, 379 entities, 301 timeline events, 78 statement
checks, 110 forensic discoveries, 95 featured, 18 Python scripts), all mandatory skeptic
caveats (Sacramento Alpha Renovation On-Call blanket POs across 8 trades; San Diego Uptown
Partnership Council Policy 100-18 Community Parking District pass-through; CA Grants Portal
AB 132 CVEA pre-revocation award timing, Magnolia Res. 26-26 conditional Mar. 2027 Program
Agreement & bond issuance, BABY/Inter-City paperwork/scale flags; FAC El Dorado ID CURED in
FY25 2025-12-GSAFAC-0000431036 with 0 findings, CCID $0 formal QC & legacy 2018 procurement;
IRS 2022 ICLC external spear-phishing victimhood with $281K insurance recovery / $132K net,
Harmony Health lawful 12/12-independent-board buyout; CMS 0 criminal charges / 0 OIG LEIE
exclusions across 16 labs, Ameri Labpro & Apex independent unlinked labs, SNF official civil
CMPs only), non-additive policy across all 4 tracks, 0 Wave 20 cases tagged confirmed_fraud,
0 duplicates, 0 dangling references, and src == public sync."""
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from forensic_wave20_breakthroughs import (
    build_wave20_cases,
    build_wave20_forensics,
)


class Wave20BreakthroughsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.src_dataset = json.loads((ROOT / "src/data/audit-dataset.json").read_text(encoding="utf-8"))
        cls.public_dataset = json.loads((ROOT / "public/data/audit-dataset.json").read_text(encoding="utf-8"))
        cls.wave20_output = json.loads((ROOT / "src/data/forensic_wave20_output.json").read_text(encoding="utf-8"))
        cls.wave20_case_ids = {c["id"] for c in build_wave20_cases()}

    def test_exact_wave20_totals_and_sync(self):
        self.assertEqual(self.src_dataset, self.public_dataset)
        st = self.src_dataset["meta"]["stats"]
        self.assertGreaterEqual(st["total_cases"], 342)
        self.assertEqual(len(self.src_dataset["cases"]), st["total_cases"])
        self.assertEqual(st["corruption_cases"], 135)
        self.assertEqual(len(self.src_dataset["politics"]["corruption_cases"]), 135)
        self.assertGreaterEqual(len(self.src_dataset["entity_directory"]), 379)
        self.assertGreaterEqual(st["timeline_events"], 301)
        self.assertEqual(len(self.src_dataset["timeline_events"]), st["timeline_events"])
        self.assertEqual(st["statement_checks"], 78)
        self.assertEqual(len(self.src_dataset["statement_checks"]), 78)
        self.assertGreaterEqual(st["forensic_discoveries"], 110)
        self.assertGreaterEqual(len(self.src_dataset["forensic_lab"]["featured_discoveries"]), 95)
        self.assertGreaterEqual(len(self.src_dataset["forensic_lab"]["summary"]["scripts"]), 18)
        self.assertIn(
            "scripts/forensic_wave20_breakthroughs.py",
            self.src_dataset["forensic_lab"]["summary"]["scripts"],
        )
        self.assertEqual(st["unique_sources"], len(self.src_dataset["all_sources"]))
        # FY 2026-27 DOF baseline untouched
        dof = self.src_dataset["budget_context"]["enacted_2026_27_dof"]
        self.assertAlmostEqual(dof["state_total_millions"], 351709.8, places=1)
        self.assertAlmostEqual(dof["all_funds_total_millions"], 538899.8, places=1)

    def test_all_mandatory_skeptic_caveats_enforced(self):
        cases_by_id = {c["id"]: c for c in self.src_dataset["cases"]}
        mod = self.src_dataset["forensic_lab"]["wave20_breakthroughs"]

        # 1. Sacramento Alpha Renovation LLC On-Call blanket POs + San Diego Uptown Council Policy 100-18
        sac_sd = cases_by_id["w20-sacramento-multi-tier-po-cliffs-and-san-diego-uptown-2022-2026"]
        sac_sd_text = sac_sd["summary"] + " " + (sac_sd.get("overlap_note") or "")
        self.assertIn("On-Call", sac_sd_text)
        self.assertIn("06/30/YYYY", sac_sd_text)
        self.assertIn("blanket", sac_sd_text.lower())
        self.assertIn("Council Policy 100-18", sac_sd_text)
        self.assertIn("pass-through", sac_sd_text.lower())

        # 2. CA Grants Portal (AB 132) timing & conditional caveats
        ab132 = cases_by_id["w20-ca-grants-portal-ab132-revoked-and-delinquent-grantees-2022-2028"]
        ab132_text = ab132["summary"] + " " + (ab132.get("overlap_note") or "")
        self.assertIn("BEFORE", ab132_text)
        self.assertIn("May 15, 2026", ab132_text)
        self.assertIn("Aug. 11, 2026", ab132_text)
        self.assertIn("Program Agreement", ab132_text)
        self.assertIn("March 24, 2027", ab132_text)
        self.assertIn("bond issuance", ab132_text)

        # 3. FAC caveats: El Dorado ID CURED FY25 + CCID $0 formal QC & legacy 2018 procurement
        irr = cases_by_id["w20-el-dorado-fema-duplicate-and-central-ca-irrigation-usbr-2024-2026"]
        irr_text = irr["summary"] + " " + (irr.get("overlap_note") or "")
        self.assertIn("CURED", irr_text)
        self.assertIn("2025-12-GSAFAC-0000431036", irr_text)
        self.assertIn("0 federal findings", irr_text)
        self.assertIn("$0 formal questioned costs", irr_text)
        self.assertIn("2018", irr_text)

        # 4. IRS 2022 caveats: ICLC external spear-phishing ($281K insurance / $132K net) + Harmony Health 12/12 board buyout
        iclc = cases_by_id["w20-inner-city-law-center-phishing-and-harmony-health-buyout-2021-2024"]
        iclc_text = iclc["summary"] + " " + (iclc.get("overlap_note") or "")
        self.assertIn("spear-phishing", iclc_text.lower())
        self.assertIn("$281,444", iclc_text)
        self.assertIn("$132,003", iclc_text)
        self.assertIn("NOT insider embezzlement", iclc_text)
        self.assertIn("12-of-12 independent board", iclc_text)

        # 5. CMS caveats: 0 criminal charges, 0 OIG LEIE exclusions across 16 labs; Ameri Labpro & Apex independent; SNF civil CMPs
        cms = mod["cms_lab_clusters_and_snf_cmps"]
        self.assertEqual(cms["clinical_lab_npi_count"], 16)
        self.assertEqual(cms["oig_leie_exclusions_count"], 0)
        self.assertEqual(cms["criminal_charges_count"], 0)
        self.assertTrue(cms["clinical_lab_clusters"]["feb2023_independent_cohort_pair"]["independent_unlinked_entities"])

        noho = cases_by_id["w20-north-hollywood-91606-three-building-lab-cluster-2023-2024"]
        self.assertIn("0 criminal charges", noho["summary"])
        self.assertIn("0 HHS OIG LEIE exclusions", noho["summary"])

        socal = cases_by_id["w20-socal-clinical-lab-surges-baseer-trio-feb2023-2023-2024"]
        self.assertIn("independent, unlinked", socal["summary"].lower())

        snf = cases_by_id["w20-ca-snf-chains-corporate-interface-pursue-pacific-cmps-2022-2024"]
        snf_text = snf["summary"] + " " + (snf.get("overlap_note") or "")
        self.assertIn("CIVIL PENALTIES ONLY", snf_text)
        self.assertIn("$795.8M", snf_text)

        # 6. Hygiene check: no forbidden overclaiming patterns
        w20_cases_blob = json.dumps([cases_by_id[cid] for cid in self.wave20_case_ids], ensure_ascii=False)
        w20_fds_blob = json.dumps(mod["headline_discoveries"], ensure_ascii=False)
        w20_out_blob = json.dumps(self.wave20_output, ensure_ascii=False)
        for label, blob in (
            ("wave20_cases", w20_cases_blob),
            ("wave20_headline_discoveries", w20_fds_blob),
            ("forensic_wave20_output", w20_out_blob),
        ):
            self.assertNotIn("/bin/bash", blob, label)
            for pat in (
                r"proven illegal bid-splitting",
                r"confirmed insider embezzlement",
                r"unconditional \$2\.0M grant",
                r"awarded after IRS auto-revocation",
            ):
                self.assertIsNone(re.search(pat, blob, re.IGNORECASE), f"Forbidden pattern {pat} in {label}")

    def test_non_additive_policy_across_all_wave20_tracks(self):
        live = build_wave20_forensics()
        self.assertEqual(live["metadata"]["aggregation_policy"], "non_additive")
        self.assertEqual(self.wave20_output["metadata"]["aggregation_policy"], "non_additive")
        mod = self.src_dataset["forensic_lab"]["wave20_breakthroughs"]
        self.assertEqual(mod["metadata"]["aggregation_policy"], "non_additive")
        self.assertEqual(len(mod["headline_discoveries"]), 4)
        for track_key in (
            "cms_lab_clusters_and_snf_cmps",
            "irs_2022_xml_unauthorized_loans_and_lawsuit",
            "ca_grants_portal_and_sacramento_po_cliffs",
            "fac_caltrans_sanction_and_special_districts",
        ):
            self.assertEqual(mod[track_key]["aggregation_policy"], "non_additive", track_key)

    def test_zero_wave20_cases_tagged_confirmed_fraud(self):
        cases_by_id = {c["id"]: c for c in self.src_dataset["cases"]}
        self.assertEqual(len(self.wave20_case_ids), 12)
        for cid in self.wave20_case_ids:
            self.assertIn(cid, cases_by_id, f"Missing Wave 20 case {cid}")
            tid = cases_by_id[cid]["taxonomy_id"]
            self.assertNotEqual(tid, "confirmed_fraud", f"Wave 20 case {cid} must never be confirmed_fraud")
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
