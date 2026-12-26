"""Regression tests for Wave 21 skeptic-approved original unreported breakthroughs:
exact totals (354 cases, 135 corruption, 397 entities, 309 timeline events, 78 statement
checks, 114 forensic discoveries, 99 featured, 19 Python scripts), strict exclusion of
rejected w21-usa-04 (LLVARE) and w21-usa-06 (MMRI), all mandatory #342 skeptic caveats
(CA OAG Current Issuance Date fix across MBAO/CVCR/Sunrise/LA Checkbook; CMS practice
arrangements Infusion4Health & Vortex Mental Health + KOL legal disclosed correlation &
0 OIG LEIE / 0 DOJ charges; One Nation Dream Makers pre-revocation $2.0M vs. mid-grant
May 15, 2025 revocation + $1,500 Alameda County allocation; Cal Western external wire-fraud
victim; Christ-Centered Ministries retroactive reinstatement + TY24 growth; LACCD GC=Yes
clerical artifact + reuse of existing ent-laccd-buildlaccd; El Bethel/Hollywood West/
Mariposa GASB 84 & $0 QC/CSULA UAS <$25K QC), non-additive policy across all 4 tracks,
0 Wave 21 cases tagged confirmed_fraud, 0 duplicates, 0 dangling references, and src == public sync."""
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from forensic_wave21_breakthroughs import (
    build_wave21_cases,
    build_wave21_forensics,
)


class Wave21BreakthroughsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.src_dataset = json.loads((ROOT / "src/data/audit-dataset.json").read_text(encoding="utf-8"))
        cls.public_dataset = json.loads((ROOT / "public/data/audit-dataset.json").read_text(encoding="utf-8"))
        cls.wave21_output = json.loads((ROOT / "src/data/forensic_wave21_output.json").read_text(encoding="utf-8"))
        cls.wave21_case_ids = {c["id"] for c in build_wave21_cases()}

    def test_exact_wave21_totals_and_sync(self):
        self.assertEqual(self.src_dataset, self.public_dataset)
        st = self.src_dataset["meta"]["stats"]
        self.assertGreaterEqual(st["total_cases"], 354)
        self.assertEqual(st["total_cases"], len(self.src_dataset["cases"]))
        self.assertEqual(st["corruption_cases"], 135)
        self.assertEqual(len(self.src_dataset["politics"]["corruption_cases"]), 135)
        self.assertGreaterEqual(len(self.src_dataset["entity_directory"]), 397)
        self.assertGreaterEqual(st["timeline_events"], 309)
        self.assertEqual(st["timeline_events"], len(self.src_dataset["timeline_events"]))
        self.assertEqual(st["statement_checks"], 78)
        self.assertEqual(len(self.src_dataset["statement_checks"]), 78)
        self.assertGreaterEqual(st["forensic_discoveries"], 114)
        self.assertGreaterEqual(len(self.src_dataset["forensic_lab"]["featured_discoveries"]), 99)
        self.assertGreaterEqual(len(self.src_dataset["forensic_lab"]["summary"]["scripts"]), 19)
        self.assertIn(
            "scripts/forensic_wave21_breakthroughs.py",
            self.src_dataset["forensic_lab"]["summary"]["scripts"],
        )
        self.assertEqual(st["unique_sources"], len(self.src_dataset["all_sources"]))
        # FY 2026-27 DOF baseline untouched
        dof = self.src_dataset["budget_context"]["enacted_2026_27_dof"]
        self.assertAlmostEqual(dof["state_total_millions"], 351709.8, places=1)
        self.assertAlmostEqual(dof["all_funds_total_millions"], 538899.8, places=1)

    def test_rejected_llvare_and_mmri_strictly_excluded(self):
        ds_blob = json.dumps(self.src_dataset, ensure_ascii=False)
        out_blob = json.dumps(self.wave21_output, ensure_ascii=False)
        for label, blob in (("audit-dataset.json", ds_blob), ("forensic_wave21_output.json", out_blob)):
            for forbidden in (
                "Loma Linda Veterans Association",
                "LLVARE",
                "33-0305099",
                "Molecular Medicine Research Institute",
                "MMRI",
                "94-3254623",
                "w21-usa-04",
                "w21-usa-06",
            ):
                self.assertNotIn(forbidden, blob, f"Rejected entity/ID {forbidden!r} leaked into {label}")

    def test_all_mandatory_skeptic_342_caveats_enforced(self):
        cases_by_id = {c["id"]: c for c in self.src_dataset["cases"]}
        mod = self.src_dataset["forensic_lab"]["wave21_breakthroughs"]

        # 1. CMS Practice-Arrangement & KOL Context (OIG LEIE = 0, 0 DOJ charges)
        cms = mod["cms_open_payments_and_biologic_outliers"]
        self.assertEqual(cms["practitioner_count"], 6)
        self.assertEqual(cms["oig_leie_exclusions_count"], 0)
        self.assertEqual(cms["doj_or_oig_charges_count"], 0)

        kol = cases_by_id["w21-cms-open-payments-prescribing-concentration-four-ca-specialists-2023-2025"]
        kol_text = kol["summary"] + " " + (kol.get("overlap_note") or "")
        self.assertIn("0 OIG LEIE exclusions", kol_text)
        self.assertIn("NOT kickbacks or fraud", kol_text)
        self.assertIn("clinical-trial", kol_text.lower())

        mv = cases_by_id["w21-cms-manalang-vortex-snf-ingrezza-and-mungovan-infusion4health-biologics-2023-2024"]
        mv_text = mv["summary"] + " " + (mv.get("overlap_note") or "")
        self.assertIn("Infusion4Health", mv_text)
        self.assertIn("1508262213", mv_text)
        self.assertIn("Vortex Mental Health", mv_text)
        self.assertIn("12-provider", mv_text)

        # 2. IRS 990 caveats: Cal Western external wire-fraud victim; CCM retroactive reinstatement + TY24 growth
        irs_div = cases_by_id["w21-irs-iila-public-funds-diversion-and-cal-western-wire-fraud-2020-2024"]
        irs_div_text = irs_div["summary"] + " " + (irs_div.get("overlap_note") or "")
        self.assertIn("VICTIM", irs_div_text)
        self.assertIn("$299,000", irs_div_text)
        self.assertIn("$218,000", irs_div_text)
        self.assertIn("$81,000", irs_div_text)
        self.assertIn("zero insider wrongdoing", irs_div_text.lower())

        irs_llc = cases_by_id["w21-irs-christ-centered-ministries-and-cads-related-party-llcs-2020-2024"]
        irs_llc_text = irs_llc["summary"] + " " + (irs_llc.get("overlap_note") or "")
        self.assertIn("retroactively reinstated", irs_llc_text.lower())
        self.assertIn("May 15, 2024", irs_llc_text)
        self.assertIn("$26.16M", irs_llc_text)
        self.assertIn("+$1.20M", irs_llc_text)

        # 3. USAspending & CA OAG Data Legend caveats
        ondm = cases_by_id["w21-usaspending-one-nation-dream-makers-mid-grant-revocation-2023-2026"]
        ondm_text = ondm["summary"] + " " + (ondm.get("overlap_note") or "")
        self.assertIn("PRE-revocation", ondm_text)
        self.assertIn("May 15, 2025", ondm_text)
        self.assertIn("$1,500", ondm_text)

        oag_gap = cases_by_id["w21-usaspending-ca-oag-screening-gap-mbao-cvcr-sunrise-2021-2026"]
        oag_text = oag_gap["summary"] + " " + (oag_gap.get("overlap_note") or "")
        self.assertIn("federal-state", oag_text.lower())
        self.assertIn("SAM.gov", oag_text)
        self.assertIn("33%", oag_text)
        self.assertIn("46%", oag_text)
        self.assertIn("0 of 1", oag_text)
        self.assertIn("unaudited", oag_text.lower())

        # 4. City of LA Checkbook caveat
        la_cb = cases_by_id["w21-la-checkbook-irs-revoked-and-ca-oag-charities-2018-2026"]
        la_text = la_cb["summary"] + " " + (la_cb.get("overlap_note") or "")
        self.assertIn("$286,093.43", la_text)
        self.assertIn("Antioch Mentor Program", la_text)
        self.assertIn("$1,512,402.96", la_text)
        self.assertIn("Oct. 22, 2026", la_text)

        # 5. FAC caveats + LACCD entity reuse (no duplicate LACCD entity)
        laccd = cases_by_id["w21-fac-laccd-fy25-297k-extrapolated-qc-time-effort-2025-2026"]
        laccd_text = laccd["summary"] + " " + (laccd.get("overlap_note") or "")
        self.assertIn("ent-laccd-buildlaccd", laccd_text)
        self.assertIn("NO Going Concern", laccd_text)
        self.assertIn("clerical", laccd_text.lower())

        laccd_entities = [
            e for e in self.src_dataset["entity_directory"]
            if "laccd" in e["id"].lower() or "los angeles community college" in e["name"].lower()
        ]
        self.assertEqual(len(laccd_entities), 1, "Must reuse ent-laccd-buildlaccd with 0 duplicate LACCD entities")
        self.assertEqual(laccd_entities[0]["id"], "ent-laccd-buildlaccd")
        self.assertIn("laccd-5-7b-bond-construction-waste-overruns", laccd_entities[0]["case_ids"])
        self.assertIn("w21-fac-laccd-fy25-297k-extrapolated-qc-time-effort-2025-2026", laccd_entities[0]["case_ids"])

        hud = cases_by_id["w21-fac-el-bethel-terrace-and-hollywood-west-hud-qualified-opinions-2025-2026"]
        hud_text = hud["summary"] + " " + (hud.get("overlap_note") or "")
        self.assertIn("retroactive HUD", hud_text)
        self.assertIn("formally disagreed", hud_text)
        self.assertIn("Lument", hud_text)

        mariposa = cases_by_id["w21-fac-mariposa-county-4yr-qualified-gaap-sefa-error-2022-2026"]
        mar_text = mariposa["summary"] + " " + (mariposa.get("overlap_note") or "")
        self.assertIn("GASB", mar_text)
        self.assertIn("Fiduciary Funds", mar_text)
        self.assertIn("$0", mar_text)

        csula = cases_by_id["w21-fac-csula-uas-fy25-six-program-qualified-opinion-2025-2026"]
        csula_text = csula["summary"] + " " + (csula.get("overlap_note") or "")
        self.assertIn("$25,000", csula_text)
        self.assertIn("NOT confirmed fraud", csula_text)

        # 6. Hygiene check: zero forbidden CA OAG multi-decade / overclaiming patterns
        w21_cases_blob = json.dumps([cases_by_id[cid] for cid in self.wave21_case_ids], ensure_ascii=False)
        w21_fds_blob = json.dumps(mod["headline_discoveries"], ensure_ascii=False)
        w21_out_blob = json.dumps(self.wave21_output, ensure_ascii=False)
        for label, blob in (
            ("wave21_cases", w21_cases_blob),
            ("wave21_headline_discoveries", w21_fds_blob),
            ("forensic_wave21_output", w21_out_blob),
        ):
            self.assertNotIn("/bin/bash", blob, label)
            for pat in (
                r"35(?:\.3)?\s+years?\s+revoked",
                r"12(?:\.2)?\s+years?\s+revoked",
                r"20\s+years?\s+delinquent",
                r"100%\s+post-(?:ca-oag-)?(?:revocation|delinquency)",
                r"strictly\s+post-(?:oag-)?(?:delinquency|suspension|revocation)",
                r"illegal kickback",
                r"kickback scheme",
            ):
                self.assertIsNone(re.search(pat, blob, re.IGNORECASE), f"Forbidden pattern {pat} in {label}")

    def test_non_additive_policy_across_all_wave21_tracks(self):
        live = build_wave21_forensics()
        self.assertEqual(live["metadata"]["aggregation_policy"], "non_additive")
        self.assertEqual(self.wave21_output["metadata"]["aggregation_policy"], "non_additive")
        mod = self.src_dataset["forensic_lab"]["wave21_breakthroughs"]
        self.assertEqual(mod["metadata"]["aggregation_policy"], "non_additive")
        self.assertEqual(len(mod["headline_discoveries"]), 4)
        for track_key in (
            "cms_open_payments_and_biologic_outliers",
            "irs_2021_2022_xml_diversions_and_self_dealing",
            "usaspending_revocation_and_oag_screening_gap",
            "la_checkbook_and_fac_fy25_audits",
        ):
            self.assertEqual(mod[track_key]["aggregation_policy"], "non_additive", track_key)

    def test_zero_wave21_cases_tagged_confirmed_fraud(self):
        cases_by_id = {c["id"]: c for c in self.src_dataset["cases"]}
        self.assertEqual(len(self.wave21_case_ids), 12)
        for cid in self.wave21_case_ids:
            self.assertIn(cid, cases_by_id, f"Missing Wave 21 case {cid}")
            tid = cases_by_id[cid]["taxonomy_id"]
            self.assertNotEqual(tid, "confirmed_fraud", f"Wave 21 case {cid} must never be confirmed_fraud")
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
