"""Regression tests for Wave 17 skeptic-verified deep breakthroughs:
exact totals, zero /bin/bash or stripped-dollar hygiene artifacts, Mbugua 99.66%
& Gautam $4.56M corrections, all mandatory skeptic caveats, non-additive policy,
0 Wave 17 cases tagged confirmed_fraud, 0 duplicates, 0 dangling references,
and src == public sync."""
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from forensic_wave17_deep_breakthroughs import (
    build_wave17_cases,
    build_wave17_forensics,
)


class Wave17DeepBreakthroughsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.src_dataset = json.loads((ROOT / "src/data/audit-dataset.json").read_text(encoding="utf-8"))
        cls.public_dataset = json.loads((ROOT / "public/data/audit-dataset.json").read_text(encoding="utf-8"))
        cls.wave17_output = json.loads((ROOT / "src/data/forensic_wave17_output.json").read_text(encoding="utf-8"))
        cls.wave17_case_ids = {c["id"] for c in build_wave17_cases()}

    def test_exact_wave17_totals_and_sync(self):
        self.assertEqual(self.src_dataset, self.public_dataset)
        st = self.src_dataset["meta"]["stats"]
        self.assertGreaterEqual(st["total_cases"], 306)
        self.assertEqual(st["total_cases"], len(self.src_dataset["cases"]))
        self.assertEqual(st["corruption_cases"], 135)
        self.assertEqual(len(self.src_dataset["politics"]["corruption_cases"]), 135)
        self.assertGreaterEqual(len(self.src_dataset["entity_directory"]), 327)
        self.assertGreaterEqual(st["timeline_events"], 277)
        self.assertEqual(st["timeline_events"], len(self.src_dataset["timeline_events"]))
        self.assertEqual(st["statement_checks"], 78)
        self.assertEqual(len(self.src_dataset["statement_checks"]), 78)
        self.assertGreaterEqual(st["forensic_discoveries"], 98)
        self.assertGreaterEqual(len(self.src_dataset["forensic_lab"]["featured_discoveries"]), 83)
        self.assertGreaterEqual(len(self.src_dataset["forensic_lab"]["summary"]["scripts"]), 15)
        self.assertIn(
            "scripts/forensic_wave17_deep_breakthroughs.py",
            self.src_dataset["forensic_lab"]["summary"]["scripts"],
        )
        self.assertEqual(st["unique_sources"], len(self.src_dataset["all_sources"]))

    def test_zero_shell_or_stripped_dollar_hygiene_artifacts(self):
        for rel_path in (
            "src/data/audit-dataset.json",
            "public/data/audit-dataset.json",
            "src/data/forensic_wave17_output.json",
            "public/llms-full.txt",
            "README.md",
        ):
            raw = (ROOT / rel_path).read_text(encoding="utf-8")
            self.assertNotIn("/bin/bash", raw, f"Shell artifact '/bin/bash' leaked into {rel_path}")
            for pat in (r"\(\,[0-9]{3}", r"\s\,[0-9]{3}", r"BalanceDueAmt=/bin/bash"):
                self.assertIsNone(re.search(pat, raw), f"Stripped-dollar pattern {pat!r} leaked into {rel_path}")

    def test_cms_mbugua_and_gautam_hygiene_corrections(self):
        mod = self.src_dataset["forensic_lab"]["wave17_deep_breakthroughs"]
        cms = mod["cms_q4xxx_surge_and_suppression_blindspot"]
        by_npi = {p["npi"]: p for p in cms["providers"]}

        mbugua = by_npi["1437705662"]
        self.assertEqual(mbugua["cy2024_cms_suppressed_share_pct"], 99.66)
        self.assertEqual(mbugua["cy2024_cms_suppressed_under_11_bene_payment"], 8624709.09)
        self.assertEqual(mbugua["cy2024_visible_all_hcpcs_payment"], 29039.39)
        self.assertEqual(mbugua["cy2024_visible_hcpcs_code_count"], 5)

        gautam = by_npi["1891791703"]
        self.assertEqual(gautam["cy2024_cms_suppressed_under_11_bene_payment"], 4556307.41)
        self.assertEqual(gautam["cy2024_cms_suppressed_share_pct"], 20.04)

        cases_by_id = {c["id"]: c for c in self.src_dataset["cases"]}
        cms_case = cases_by_id["w17-ca-cms-q4xxx-surge-and-suppression-blindspot-2024"]
        fds_by_id = {f["id"]: f for f in self.src_dataset["forensic_lab"]["featured_discoveries"]}
        cms_fd = fds_by_id["fd-wave17-cms-q4xxx-surge-and-suppression-blindspot"]

        for blob in (cms_case["summary"], cms_fd["summary"], json.dumps(self.wave17_output)):
            self.assertIn("99.66%", blob)
            self.assertIn("8,624,709.09", blob)
            self.assertIn("$4.56M", blob)
            self.assertNotIn("99.70%", blob)
            self.assertNotIn("8,627,758.45", blob)
            self.assertNotIn("$4.84M", blob)

    def test_all_mandatory_skeptic_caveats_preserved(self):
        cases_by_id = {c["id"]: c for c in self.src_dataset["cases"]}

        # 1. CMS Medicare outliers: 0 criminal charges, 0 OIG LEIE exclusions, statistical anomaly framing
        cms_case = cases_by_id["w17-ca-cms-q4xxx-surge-and-suppression-blindspot-2024"]
        cms_text = cms_case["summary"] + " " + (cms_case.get("overlap_note") or "")
        self.assertIn("0 criminal charges", cms_text)
        self.assertIn("OIG LEIE", cms_text)
        self.assertIn("statistical", cms_text.lower())
        self.assertIn("NOT proof of unlawful billing", cms_text)
        self.assertIn("two independent Corona physicians", cms_text)

        # 2. SF Charter § 9.118(b): multi-year cap scope, Health Commission review, distinct-RFP scoping
        charter_case = cases_by_id["w17-sf-charter-9118b-sub10m-contract-cliff-2022-2026"]
        charter_text = charter_case["summary"] + " " + (charter_case.get("overlap_note") or "")
        self.assertIn("11.00-to-1", charter_text)
        self.assertIn("multi-year", charter_text)
        self.assertIn("Health Commission", charter_text)
        self.assertIn("distinct RFPs", charter_text)

        # 3. GlobalSF: SF OEWD payments ended July 2022 during CA OAG delinquency, >3 yrs BEFORE Nov 2025 IRS revocation
        sanc_case = cases_by_id["w17-la-sf-checkbook-sanctioned-payees-2020-2027"]
        sanc_text = sanc_case["summary"] + " " + (sanc_case.get("overlap_note") or "")
        self.assertIn("GlobalSF", sanc_text)
        self.assertIn("July 2022", sanc_text)
        self.assertIn("BEFORE", sanc_text)
        self.assertIn("Nov. 15, 2025", sanc_text)

        # 4. FAC caveats: Prime GA subsidiary, SDCCD FY25 remediation, Trinity Waterworks District No. 1
        prime_case = cases_by_id["w17-prime-healthcare-foundation-procurement-questioned-costs-2024-2025"]
        prime_text = prime_case["summary"] + " " + (prime_case.get("overlap_note") or "")
        self.assertIn("Georgia", prime_text)
        self.assertIn("Southern Regional", prime_text)

        sdccd_case = cases_by_id["w17-sdccd-time-and-effort-questioned-costs-2024"]
        sdccd_text = sdccd_case["summary"] + " " + (sdccd_case.get("overlap_note") or "")
        self.assertIn("FY2025", sdccd_text)
        self.assertIn("remediated", sdccd_text.lower())

        trinity_case = cases_by_id["w17-trinity-county-adverse-cdbg-home-questioned-costs-2023-2025"]
        trinity_text = trinity_case["summary"] + " " + (trinity_case.get("overlap_note") or "")
        self.assertIn("Waterworks District No. 1", trinity_text)
        self.assertIn("component unit", trinity_text)

        # 5. IRS 2025 caveats: WCLP 99.998% recovered / $11 net loss / external BEC; Salinas lawful Schedule L & COI recusal
        irs_case = cases_by_id["w17-scuhs-unicare-kaiser-irs-2025-xml-diversions-and-insider-deals-2024-2025"]
        irs_text = irs_case["summary"] + " " + (irs_case.get("overlap_note") or "")
        self.assertIn("99.998%", irs_text)
        self.assertIn("$11", irs_text)
        self.assertIn("external BEC", irs_text)
        self.assertIn("recusal", irs_text)
        self.assertIn("lawful Schedule L", irs_text)

    def test_non_additive_policy_across_all_wave17_tracks(self):
        live = build_wave17_forensics()
        self.assertEqual(live["metadata"]["aggregation_policy"], "non_additive")
        self.assertEqual(self.wave17_output["metadata"]["aggregation_policy"], "non_additive")
        mod = self.src_dataset["forensic_lab"]["wave17_deep_breakthroughs"]
        self.assertEqual(mod["metadata"]["aggregation_policy"], "non_additive")
        self.assertEqual(len(mod["headline_discoveries"]), 4)
        for track_key in (
            "irs_2025_xml_diversions_and_loans",
            "fac_collusion_coi_and_questioned_costs",
            "sf_la_checkbook_splitting_and_sanctions",
            "cms_q4xxx_surge_and_suppression_blindspot",
        ):
            self.assertEqual(mod[track_key]["aggregation_policy"], "non_additive", track_key)

    def test_zero_wave17_cases_tagged_confirmed_fraud(self):
        cases_by_id = {c["id"]: c for c in self.src_dataset["cases"]}
        self.assertEqual(len(self.wave17_case_ids), 12)
        for cid in self.wave17_case_ids:
            self.assertIn(cid, cases_by_id, f"Missing Wave 17 case {cid}")
            tid = cases_by_id[cid]["taxonomy_id"]
            self.assertNotEqual(tid, "confirmed_fraud", f"Wave 17 case {cid} must never be confirmed_fraud")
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
            self.assertLessEqual(ev["date"], "2026-12-24", f"Timeline date after cutoff: {ev['id']}")
            for cid in ev["linked_case_ids"]:
                self.assertIn(cid, case_ids, f"Dangling timeline case_id on {ev['id']}: {cid}")
            for corid in ev["linked_corruption_ids"]:
                self.assertIn(corid, corr_ids, f"Dangling timeline corruption_id on {ev['id']}: {corid}")


if __name__ == "__main__":
    unittest.main()
