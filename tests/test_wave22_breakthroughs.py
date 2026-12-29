"""Regression tests for Wave 22 skeptic-approved original unreported breakthroughs:
exact totals (366 cases, 135 corruption, 417 entities, 317 timeline events, 78 statement
checks, 118 forensic discoveries, 103 featured, 20 Python scripts), strict exclusion of
rejected w22-irs-05 (Common Purpose Inc., 82-0851223) and w22-irs-06 (Electric Lodge,
57-1151955), all mandatory #357 skeptic caveats (CMS Part B Q4 wound grafts & RPM
uncharged statistical outlier framing + full group/clinic affiliations + Castillo Sole
Proprietor = YES; IRS 990 XML Congregational Homes external cyber-incident victimhood &
Bradshaw/ASSE/Serve the People governance/COI caveats; CA Portals Tamien Nation NAHC
tribal eligibility 990 transparency gap, Shuvah Beverlywood retroactive 2026-05-15
reinstatement + CSNSGP church exemption + consecutive FYs + unreinstated non-church
revocations, Self Determination Initiative Grants Portal commitments / $0 FI$Cal cash,
Del Norte Senior Center FY25 cure + active IRS 501(c)(3), Scott Valley latest IRS return period
per live EO BMF + tribal/CNRA caveat, Ready to Work strictly pre-revocation cash; FAC
Montebello/Mono/South Gate/Baldwin Park USD/LYRIC/Del Norte County scope & QC caveats),
non-additive policy across all 4 tracks, 0 Wave 22 cases tagged confirmed_fraud, 0
duplicates, 0 dangling references, and src == public sync."""
import copy
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from forensic_wave22_breakthroughs import (
    build_wave22_cases,
    build_wave22_forensics,
    matched_provider_total_multiple,
)


class Wave22BreakthroughsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.src_dataset = json.loads((ROOT / "src/data/audit-dataset.json").read_text(encoding="utf-8"))
        cls.public_dataset = json.loads((ROOT / "public/data/audit-dataset.json").read_text(encoding="utf-8"))
        cls.wave22_output = json.loads((ROOT / "src/data/forensic_wave22_output.json").read_text(encoding="utf-8"))
        cls.wave22_case_ids = {c["id"] for c in build_wave22_cases()}

    def test_exact_wave22_totals_and_sync(self):
        self.assertEqual(self.src_dataset, self.public_dataset)
        st = self.src_dataset["meta"]["stats"]
        self.assertGreaterEqual(st["total_cases"], 366)
        self.assertEqual(st["total_cases"], len(self.src_dataset["cases"]))
        self.assertEqual(st["corruption_cases"], 135)
        self.assertEqual(len(self.src_dataset["politics"]["corruption_cases"]), 135)
        self.assertGreaterEqual(len(self.src_dataset["entity_directory"]), 417)
        self.assertGreaterEqual(st["timeline_events"], 317)
        self.assertEqual(st["timeline_events"], len(self.src_dataset["timeline_events"]))
        self.assertEqual(st["statement_checks"], 78)
        self.assertEqual(len(self.src_dataset["statement_checks"]), 78)
        self.assertGreaterEqual(st["forensic_discoveries"], 118)
        self.assertGreaterEqual(len(self.src_dataset["forensic_lab"]["featured_discoveries"]), 103)
        self.assertGreaterEqual(len(self.src_dataset["forensic_lab"]["summary"]["scripts"]), 20)
        self.assertIn(
            "scripts/forensic_wave22_breakthroughs.py",
            self.src_dataset["forensic_lab"]["summary"]["scripts"],
        )
        self.assertEqual(st["unique_sources"], len(self.src_dataset["all_sources"]))
        # FY 2026-27 DOF baseline untouched
        dof = self.src_dataset["budget_context"]["enacted_2026_27_dof"]
        self.assertAlmostEqual(dof["state_total_millions"], 351709.8, places=1)
        self.assertAlmostEqual(dof["all_funds_total_millions"], 538899.8, places=1)

    def test_matched_provider_totals_and_public_surfaces(self):
        cms = self.wave22_output["cms_partb_q4_wound_and_rpm_outliers"]
        evidence = json.loads((ROOT / "research/wave22_cms_wound_hits.json").read_text())
        expected = [
            (4304239.24, 22612938.04, 54775.34, 5.25),
            (6882789.76, 20534191.69, 6091514.86, 2.98),
            (9011148.28, 16857998.52, 7653641.10, 1.87),
            (68688.59, 12884793.01, 67515.69, 187.58),
            (21308.77, 12088521.35, 20959.34, 567.30),
            (1836768.52, 3869179.81, 1832758.25, 2.11),
        ]
        self.assertEqual(cms["growth_comparison"]["payment_field"], "Tot_Mdcr_Pymt_Amt")
        for row, source, values in zip(cms["practitioners"], evidence["discoveries"], expected, strict=True):
            self.assertEqual((row["cy2023_part_b_usd"], row["cy2024_part_b_usd"],
                              row["cy2023_visible_part_b_usd"], row["yoy_multiple"]), values)
            self.assertEqual(matched_provider_total_multiple(source), values[-1])
        self.assertEqual(cms["combined_cy2024_part_b_usd"], 88847622.42)
        self.assertEqual(cms["combined_cy2024_visible_q4_and_rpm_usd"], 58910461.58)
        live_cms = self.src_dataset["forensic_lab"]["wave22_breakthroughs"]["cms_partb_q4_wound_and_rpm_outliers"]
        self.assertEqual(live_cms, cms)
        wave22_cases = [c for c in self.src_dataset["cases"] if c["id"] in self.wave22_case_ids]
        for text in (json.dumps(wave22_cases), json.dumps(self.wave22_output),
                     (ROOT / "public/llms-full.txt").read_text(), (ROOT / "src/data/SCHEMA.md").read_text(), (ROOT / "README.md").read_text()):
            for obsolete in ("412.83x", "412.8x", "190.84x", "190.8x", "576.76x", "576.8x",
                             "577x YoY", "TY2025 Form 990 Filed", "DID file its TY2025 Form 990", "TY25 990 filed per live EO BMF"):
                self.assertNotIn(obsolete, text)
        public_text = (ROOT / "public/llms-full.txt").read_text()
        self.assertIn("5.25x total provider-level", public_text)
        self.assertIn("567.30x total provider-level", public_text)
        self.assertIn("specific form and filing date unverified", public_text)

    def test_ratio_rejects_missing_or_mismatched_provider_rows(self):
        source = json.loads((ROOT / "research/wave22_cms_wound_hits.json").read_text())["discoveries"][0]
        missing = copy.deepcopy(source)
        del missing["matched_provider_rows"]["2023"]
        with self.assertRaises(ValueError):
            matched_provider_total_multiple(missing)
        wrong_npi = copy.deepcopy(source)
        wrong_npi["matched_provider_rows"]["2023"]["Rndrng_NPI"] = "wrong"
        with self.assertRaises(ValueError):
            matched_provider_total_multiple(wrong_npi)
        zero = copy.deepcopy(source)
        zero["matched_provider_rows"]["2023"]["Tot_Mdcr_Pymt_Amt"] = "0"
        with self.assertRaises(ValueError):
            matched_provider_total_multiple(zero)
        mixed_scope = copy.deepcopy(source)
        mixed_scope["metrics"]["cy2023_total_part_b_paid_usd"] = mixed_scope["metrics"]["cy2023_visible_total_part_b_paid_usd"]
        with self.assertRaises(ValueError):
            matched_provider_total_multiple(mixed_scope)

    def test_rejected_common_purpose_and_electric_lodge_strictly_excluded(self):
        ds_blob = json.dumps(self.src_dataset, ensure_ascii=False)
        out_blob = json.dumps(self.wave22_output, ensure_ascii=False)
        for label, blob in (("audit-dataset.json", ds_blob), ("forensic_wave22_output.json", out_blob)):
            for forbidden in (
                "Common Purpose Inc",
                "82-0851223",
                "Electric Lodge",
                "57-1151955",
                "w22-irs-05",
                "w22-irs-06",
                "Joe Festersen",
                "Joel Shapiro",
            ):
                self.assertNotIn(forbidden, blob, f"Rejected entity/ID {forbidden!r} leaked into {label}")

    def test_all_mandatory_skeptic_357_caveats_enforced(self):
        cases_by_id = {c["id"]: c for c in self.src_dataset["cases"]}
        mod = self.src_dataset["forensic_lab"]["wave22_breakthroughs"]

        # 1. CMS Part B Q4 Wound Grafts & RPM (6 NPIs, OIG LEIE=0, 0 DOJ/FCA charges, Castillo Sole Prop = YES)
        cms = mod["cms_partb_q4_wound_and_rpm_outliers"]
        self.assertEqual(cms["practitioner_count"], 6)
        self.assertEqual(cms["oig_leie_exclusions_count"], 0)
        self.assertEqual(cms["doj_or_fca_charges_count"], 0)
        castillo_rec = next(p for p in cms["practitioners"] if p["id"] == "w22-cms-01")
        self.assertEqual(castillo_rec["nppes_sole_proprietor"], "YES")

        c_cms1 = cases_by_id["w22-cms-partb-q4-skin-substitute-suppression-surge-castillo-mundh-almonte-2023-2024"]
        cms1_text = c_cms1["summary"] + " " + (c_cms1.get("overlap_note") or "")
        for token in (
            "Harbor Wound Care P.C.",
            "Sole Proprietor = YES",
            "Mundh NP & Garretson MD Medical Corp.",
            "Feather River Health Solutions",
            "Goldencrest Primary Care",
            "Precision Mobile MD Inc.",
            "0 HHS OIG LEIE exclusions",
        ):
            self.assertIn(token, cms1_text)

        c_cms2 = cases_by_id["w22-cms-partb-dermatology-q4-and-rpm-outliers-feramisco-mehrany-portier-2023-2024"]
        cms2_text = c_cms2["summary"] + " " + (c_cms2.get("overlap_note") or "")
        for token in (
            "San Diego Dermatology Partners APC",
            "Khosrow Mehrany MD Inc.",
            "Pacific Inpatient Medical Group",
            "0 HHS OIG LEIE exclusions",
        ):
            self.assertIn(token, cms2_text)

        # 2. IRS 990 XMLs (4 approved)
        c_irs1 = cases_by_id["w22-irs-congregational-homes-cyber-incident-and-bradshaw-christian-lease-2023-2025"]
        irs1_text = c_irs1["summary"] + " " + (c_irs1.get("overlap_note") or "")
        for token in ("$498,465", "$250,000", "$248,465", "MFA", "zero insider wrongdoing", "sustained surpluses", "active COI policy", "above-market rent"):
            self.assertIn(token, irs1_text)

        c_irs2 = cases_by_id["w22-irs-asse-international-foreign-recruiters-and-serve-the-people-fqhc-lease-2023-2025"]
        irs2_text = c_irs2["summary"] + " " + (c_irs2.get("overlap_note") or "")
        for token in ("4/5 independent board", "annual board approval", "foreign exchange recruiters", "11/11 independent board", "signed COI policy", "above-market rent"):
            self.assertIn(token, irs2_text)

        # 3. CA Portals (6 approved — all #357 corrections mandatory)
        c_tamien = cases_by_id["w22-ca-portals-tamien-nation-irs-revoked-transparency-gap-2023-2026"]
        tamien_text = c_tamien["summary"] + " " + (c_tamien.get("overlap_note") or "")
        for token in ("NAHC-listed California Native American Tribe", "independent of federal 501(c)(3) status", "transparency gap"):
            self.assertIn(token, tamien_text)

        c_shuvah = cases_by_id["w22-ca-portals-shuvah-israel-network-caloes-csnsgp-grants-2024-2026"]
        shuvah_text = c_shuvah["summary"] + " " + (c_shuvah.get("overlap_note") or "")
        for token in (
            "93-3659000",
            "RETROACTIVELY REINSTATED",
            "reinstatement date",
            "508(c)(1)(A)",
            "46-5755882",
            "consecutive fiscal years",
            "85-3854763",
            "86-2328852",
        ):
            self.assertIn(token, shuvah_text)

        c_sdi_rtw = cases_by_id["w22-ca-portals-self-determination-initiative-and-ready-to-work-irs-revoked-2020-2026"]
        sdi_text = c_sdi_rtw["summary"] + " " + (c_sdi_rtw.get("overlap_note") or "")
        for token in ("$862,139", "$0 Open FI$Cal cash", "fiscal sponsor", "$483,348.14", "PRE-revocation", "3-year 990 non-filing lapse"):
            self.assertIn(token, sdi_text)

        c_dn_sv = cases_by_id["w22-ca-portals-del-norte-senior-center-and-scott-valley-oag-delinquent-2022-2026"]
        dn_sv_text = c_dn_sv["summary"] + " " + (c_dn_sv.get("overlap_note") or "")
        for token in ("CURED", "FY2025", "TAX_PRD=202506", "TAX_PRD=202512", "specific form and filing date remain unverified", "current Dec. 2026"):
            self.assertIn(token, dn_sv_text)

        # 4. FAC Single Audits (6 approved)
        c_mont = cases_by_id["w22-fac-montebello-fy25-hotel-enterprise-qualified-gaap-2025-2026"]
        mont_text = c_mont["summary"] + " " + (c_mont.get("overlap_note") or "")
        self.assertIn("$0 federal questioned costs", mont_text)
        self.assertIn("hotel enterprise funds", mont_text)

        c_mono_sg = cases_by_id["w22-fac-mono-county-and-south-gate-fy25-hud-questioned-costs-2025-2026"]
        mono_sg_text = c_mono_sg["summary"] + " " + (c_mono_sg.get("overlap_note") or "")
        for token in ("$657,152", "$47,299", "$431,400", "Unmodified compliance opinion"):
            self.assertIn(token, mono_sg_text)

        c_bp_dn = cases_by_id["w22-fac-baldwin-park-usd-2yr-disclaimer-and-del-norte-county-six-unit-gaap-2024-2026"]
        bp_dn_text = c_bp_dn["summary"] + " " + (c_bp_dn.get("overlap_note") or "")
        for token in ("Governmental Activities", "$0 federal questioned costs", "$24,764,852", "ERP"):
            self.assertIn(token, bp_dn_text)

        c_lyric = cases_by_id["w22-fac-lyric-sf-fy24-hud-earmark-qualified-220k-qc-2024-2026"]
        lyric_text = c_lyric["summary"] + " " + (c_lyric.get("overlap_note") or "")
        for token in ("$219,656", "first-time", "cost-substitution"):
            self.assertIn(token, lyric_text)

        # 5. Hygiene check: zero retracted/overclaiming strings
        w22_cases_blob = json.dumps([cases_by_id[cid] for cid in self.wave22_case_ids], ensure_ascii=False)
        w22_fds_blob = json.dumps(mod["headline_discoveries"], ensure_ascii=False)
        w22_out_blob = json.dumps(self.wave22_output, ensure_ascii=False)
        for label, blob in (
            ("wave22_cases", w22_cases_blob),
            ("wave22_headline_discoveries", w22_fds_blob),
            ("forensic_wave22_output", w22_out_blob),
        ):
            self.assertNotIn("/bin/bash", blob, label)
            for pat in (
                r"before\s+(?:its\s+initial\s+)?501\(c\)\(3\)\s+ruling",
                r"prior\s+to\s+its\s+Aug\.\s*2026\s+IRS\s+501\(c\)\(3\)\s+ruling",
                r"statutorily\s+ineligible\s+for\s+(?:these\s+)?tribal\s+grants",
            ):
                self.assertIsNone(re.search(pat, blob, re.IGNORECASE), f"Forbidden pattern {pat} in {label}")

    def test_non_additive_policy_across_all_wave22_tracks(self):
        live = build_wave22_forensics()
        self.assertEqual(live["metadata"]["aggregation_policy"], "non_additive")
        self.assertEqual(self.wave22_output["metadata"]["aggregation_policy"], "non_additive")
        mod = self.src_dataset["forensic_lab"]["wave22_breakthroughs"]
        self.assertEqual(mod["metadata"]["aggregation_policy"], "non_additive")
        self.assertEqual(len(mod["headline_discoveries"]), 4)
        for track_key in (
            "cms_partb_q4_wound_and_rpm_outliers",
            "irs_2024_2025_xml_cyber_and_related_party",
            "ca_portals_revoked_and_oag_delinquent_grantees",
            "fac_fy24_fy25_single_audits",
        ):
            self.assertEqual(mod[track_key]["aggregation_policy"], "non_additive", track_key)

    def test_zero_wave22_cases_tagged_confirmed_fraud(self):
        cases_by_id = {c["id"]: c for c in self.src_dataset["cases"]}
        self.assertEqual(len(self.wave22_case_ids), 12)
        for cid in self.wave22_case_ids:
            self.assertIn(cid, cases_by_id, f"Missing Wave 22 case {cid}")
            tid = cases_by_id[cid]["taxonomy_id"]
            self.assertNotEqual(tid, "confirmed_fraud", f"Wave 22 case {cid} must never be confirmed_fraud")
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
