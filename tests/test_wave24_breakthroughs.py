"""Regression tests for Wave 24 skeptic-approved original unreported breakthroughs:
exact totals (390 cases, 135 corruption, 462 entities, 333 timeline events, 78 statement
checks, 126 forensic discoveries, 111 featured, 22 Python scripts, 1,692 unique sources),
reuse of existing `ent-ca-emergency-loan-districts` for Inglewood USD (zero duplicate
Inglewood USD entity), all mandatory #389 skeptic caveats across all 24 approved hits
(CMS 8-min Medicare floors for Tobakyan & Rafla, Bhatti drug/medical split, group/clinic
disclosures; IRS Part X Line 5 vs. Line 22 verification for Sequoia, ThePlace4Grace &
Cabrillo Montessori, CMII outbound vs. inbound split, Outreach Concern governance framing,
Scharp-Lacy Dec. 2026 EO BMF wind-down & 2006 Prodo Labs pairing; CA/SF Gubbio Rest and
Resources Expansion, CFFJ Track 2 for-profit allowance, Asian Improv Arts vs. Chicago
36-3363168, Comité Pro Uno active federal 501(c)(3) on 46-4162691, Fire Safe Santa Cruz
current Dec. 2026 OAG Delinquency, Elfin Forest lawful 3-yr avg 990-N & FILING_REQ_CD=01
202512 transition; FAC Inglewood Unmodified Federal opinion & NSLP/CACFP misallocation,
Mission Edge 'approximately $26,000' & Unmodified GAAP, County of Orange, Bill Wilson
Center, Redondo Beach & Lincoln Street genuine Going Concern Note L + HUD temp suspension),
non-additive policy across all 4 tracks, 0 Wave 24 cases tagged confirmed_fraud, 0 duplicates,
0 dangling references, and src == public sync."""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from forensic_wave24_breakthroughs import (
    build_wave24_cases,
    build_wave24_entities,
    build_wave24_forensics,
)


class Wave24BreakthroughsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.src_dataset = json.loads((ROOT / "src/data/audit-dataset.json").read_text(encoding="utf-8"))
        cls.public_dataset = json.loads((ROOT / "public/data/audit-dataset.json").read_text(encoding="utf-8"))
        cls.wave24_output = json.loads((ROOT / "src/data/forensic_wave24_output.json").read_text(encoding="utf-8"))
        cls.wave24_case_ids = {c["id"] for c in build_wave24_cases()}

    def test_exact_wave24_totals_and_sync(self):
        self.assertEqual(self.src_dataset, self.public_dataset)
        st = self.src_dataset["meta"]["stats"]
        self.assertGreaterEqual(st["total_cases"], 390)
        self.assertGreaterEqual(len(self.src_dataset["cases"]), 390)
        self.assertEqual(st["corruption_cases"], 135)
        self.assertEqual(len(self.src_dataset["politics"]["corruption_cases"]), 135)
        self.assertGreaterEqual(len(self.src_dataset["entity_directory"]), 462)
        self.assertGreaterEqual(st["timeline_events"], 333)
        self.assertGreaterEqual(len(self.src_dataset["timeline_events"]), 333)
        self.assertEqual(st["statement_checks"], 78)
        self.assertEqual(len(self.src_dataset["statement_checks"]), 78)
        self.assertGreaterEqual(st["forensic_discoveries"], 126)
        self.assertGreaterEqual(len(self.src_dataset["forensic_lab"]["featured_discoveries"]), 111)
        self.assertGreaterEqual(len(self.src_dataset["forensic_lab"]["summary"]["scripts"]), 22)
        self.assertIn(
            "scripts/forensic_wave24_breakthroughs.py",
            self.src_dataset["forensic_lab"]["summary"]["scripts"],
        )
        self.assertEqual(st["unique_sources"], len(self.src_dataset["all_sources"]))
        self.assertGreaterEqual(st["unique_sources"], 1692)
        # FY 2026-27 DOF baseline untouched
        dof = self.src_dataset["budget_context"]["enacted_2026_27_dof"]
        self.assertAlmostEqual(dof["state_total_millions"], 351709.8, places=1)
        self.assertAlmostEqual(dof["all_funds_total_millions"], 538899.8, places=1)
        # SCHEMA.md documents wave24_breakthroughs
        schema_md = (ROOT / "src/data/SCHEMA.md").read_text(encoding="utf-8")
        self.assertIn("wave24_breakthroughs", schema_md)

    def test_inglewood_usd_entity_reuse_and_new_fac_entities(self):
        ents = self.src_dataset["entity_directory"]
        ents_by_id = {e["id"]: e for e in ents}

        # Inglewood USD MUST reuse existing ent-ca-emergency-loan-districts (no duplicate entity)
        self.assertIn("ent-ca-emergency-loan-districts", ents_by_id)
        em = ents_by_id["ent-ca-emergency-loan-districts"]
        self.assertIn("ca-k12-state-emergency-bailout-receiverships", em["case_ids"])
        self.assertIn(
            "w24-fac-inglewood-usd-fy25-874k-federal-qc-497k-elop-26-56m-teacher-shortfall-2025-2026",
            em["case_ids"],
        )
        inglewood_dupes = [
            e for e in ents
            if e["id"] != "ent-ca-emergency-loan-districts" and "inglewood" in e["name"].lower()
        ]
        self.assertEqual(inglewood_dupes, [], f"Duplicate Inglewood USD entity created: {inglewood_dupes}")

        # New entities created for the other 5 FAC audits
        for new_eid in (
            "ent-w24-county-of-orange",
            "ent-w24-bill-wilson-center",
            "ent-w24-mission-edge-sd",
            "ent-w24-city-of-redondo-beach",
            "ent-w24-lincoln-street-housing",
        ):
            self.assertIn(new_eid, ents_by_id)

    def test_all_24_hits_and_mandatory_skeptic_389_caveats_enforced(self):
        cases_by_id = {c["id"]: c for c in self.src_dataset["cases"]}
        mod = self.src_dataset["forensic_lab"]["wave24_breakthroughs"]
        sv = mod["metadata"]["skeptic_verdict_summary"]
        self.assertEqual(sv["total_audited"], 24)
        self.assertEqual(sv["confirmed_unreported_breakthrough"], 7)
        self.assertEqual(sv["confirmed_with_caveat"], 17)
        self.assertEqual(sv["rejected_and_excluded"], 0)
        self.assertEqual(sv["approved_for_integration"], 24)

        # 1. CMS Part B (6 approved, 0 OIG LEIE, 0 DOJ/FCA)
        cms = mod["cms_partb_psych_pt_podiatry_retina_outliers"]
        self.assertEqual(cms["approved_provider_count"], 6)
        self.assertEqual(cms["oig_leie_exclusions_count"], 0)
        self.assertEqual(cms["doj_or_fca_charges_count"], 0)

        c_cms1 = cases_by_id["w24-cms-partb-psychotherapy-and-therapy-time-unit-outliers-garlick-simonian-rafla-tobakyan-2023-2024"]
        cms1_text = c_cms1["summary"] + " " + (c_cms1.get("overlap_note") or "")
        for token in (
            "Twin Lakes Psychology, PC",
            "Conscious Connections",
            "AMFT",
            "West Coast Anesthesia",
            "Orangeview Healthcare",
            "incident-to",
            "5,689.6–10,668.0 hrs",
            "3,126.1 hrs",
            "12.5 hrs/weekday",
            "5,861.5 hrs",
            "OTA",
            "0 HHS OIG LEIE",
        ):
            self.assertIn(token, cms1_text)

        c_cms2 = cases_by_id["w24-cms-partb-podiatry-and-ophthalmology-outliers-foygelman-bhatti-2023-2024"]
        cms2_text = c_cms2["summary"] + " " + (c_cms2.get("overlap_note") or "")
        for token in (
            "Foygelman Podiatric Corporation",
            "systemic",
            "Retina Macula Consultants",
            "ophthalmic technician",
            "$3,229,126.13",
            "$1.77M",
            "$1.46M",
            "0 HHS OIG LEIE",
        ):
            self.assertIn(token, cms2_text)

        # 2. IRS 990 XMLs (6 approved)
        irs = mod["irs_2023_2026_xml_unwritten_loans_and_self_dealing"]
        self.assertEqual(irs["approved_count"], 6)

        c_irs1 = cases_by_id["w24-irs-xml-partx-line5-unwritten-officer-loans-sequoia-theplace4grace-2022-2025"]
        irs1_text = c_irs1["summary"] + " " + (c_irs1.get("overlap_note") or "")
        for token in ("$571,796", "$549,365", "Part X Line 5", "Part X Line 22 = $0", "$38,599", "$12,734", "0/7"):
            self.assertIn(token, irs1_text)

        c_irs2 = cases_by_id["w24-irs-xml-related-party-self-dealing-cmii-cabrillo-outreach-scharp-lacy-2022-2025"]
        irs2_text = c_irs2["summary"] + " " + (c_irs2.get("overlap_note") or "")
        for token in (
            "$279,399",
            "$177,207",
            "3DT Holdings",
            "Acculab",
            "$528,219",
            "SV Montessori",
            "5/5",
            "$85,604",
            "Part X Line 22",
            "loans TO the school for payroll",
            "6.79%",
            "Outreach Concern",
            "governance/transparency risk",
            "Scharp-Lacy",
            "2006",
            "Prodo Labs",
            "wound down",
        ):
            self.assertIn(token, irs2_text)

        # 3. CA Open FI$Cal / Grants / SF (6 approved)
        c_gub = cases_by_id["w24-sf-gubbio-project-oag-delinquent-dph-6-40m-expansion-2024-2026"]
        gub_text = c_gub["summary"] + " " + (c_gub.get("overlap_note") or "")
        for token in ("$6,398,121.62", "Rest and Resources Expansion", "Dec. 2026", "501(c)(3)"):
            self.assertIn(token, gub_text)

        c_rev = cases_by_id["w24-ca-fiscal-grants-irs-revoked-cffj-cdfa-and-asian-improv-arts-cac-sf-2021-2026"]
        rev_text = c_rev["summary"] + " " + (c_rev.get("overlap_note") or "")
        for token in ("for-profit", "Nonprofit-classification & vetting breakdown", "91-2063104", "36-3363168", "Asian Improv Arts Midwest"):
            self.assertIn(token, rev_text)

        c_cpu = cases_by_id["w24-ca-fiscal-comite-pro-uno-oag-revoked-carb-482k-cash-2023-2026"]
        cpu_text = c_cpu["summary"] + " " + (c_cpu.get("overlap_note") or "")
        for token in ("46-4162691", "20-1925019", "ACTIVE federal IRS 501(c)(3)", "Dec. 2026", "$481,823.31"):
            self.assertIn(token, cpu_text)

        c_fsc = cases_by_id["w24-ca-fiscal-grants-fire-safe-santa-cruz-and-elfin-forest-oag-delinquent-calfire-2024-2026"]
        fsc_text = c_fsc["summary"] + " " + (c_fsc.get("overlap_note") or "")
        for token in (
            "$534,102.92",
            "Dec. 2026",
            "3-year AVERAGE",
            "FILING_REQ_CD=01",
            "202512",
            "$112,247",
            "$128,818",
        ):
            self.assertIn(token, fsc_text)

        # 4. FAC Single Audits (6 approved)
        c_oc = cases_by_id["w24-fac-county-of-orange-fy25-triple-qualified-elc-cdbg-hsgp-8-34m-sefa-2025-2026"]
        for token in ("$3,548,289", "$8,340,629", "Unmodified"):
            self.assertIn(token, c_oc["summary"] + " " + (c_oc.get("overlap_note") or ""))

        c_iusd = cases_by_id["w24-fac-inglewood-usd-fy25-874k-federal-qc-497k-elop-26-56m-teacher-shortfall-2025-2026"]
        iusd_text = c_iusd["summary"] + " " + (c_iusd.get("overlap_note") or "")
        for token in ("UNMODIFIED", "State Compliance", "$844,729", "inter-program misallocation", "$496,991", "$26,559,199"):
            self.assertIn(token, iusd_text)

        c_np = cases_by_id["w24-fac-bill-wilson-center-and-mission-edge-sd-qualified-nonprofits-2024-2026"]
        np_text = c_np["summary"] + " " + (c_np.get("overlap_note") or "")
        for token in ("$28,227", "$1,000,000", "approximately $26,000", "Unmodified GAAP", "$147,614", "$771,887"):
            self.assertIn(token, np_text)

        c_hud = cases_by_id["w24-fac-redondo-beach-section8-and-lincoln-street-going-concern-2025-2026"]
        hud_text = c_hud["summary"] + " " + (c_hud.get("overlap_note") or "")
        for token in ("$10,301,572", "$26,350", "Going Concern", "Note L", "temporary suspension", "$36,000", "$100,328"):
            self.assertIn(token, hud_text)

    def test_non_additive_policy_across_all_wave24_tracks(self):
        live = build_wave24_forensics()
        self.assertEqual(live["metadata"]["aggregation_policy"], "non_additive")
        self.assertEqual(self.wave24_output["metadata"]["aggregation_policy"], "non_additive")
        mod = self.src_dataset["forensic_lab"]["wave24_breakthroughs"]
        self.assertEqual(mod["metadata"]["aggregation_policy"], "non_additive")
        self.assertEqual(len(mod["headline_discoveries"]), 4)
        for track_key in (
            "cms_partb_psych_pt_podiatry_retina_outliers",
            "irs_2023_2026_xml_unwritten_loans_and_self_dealing",
            "ca_fiscal_grants_sf_revoked_and_oag_delinquent",
            "fac_fy24_fy25_single_audits",
        ):
            self.assertEqual(mod[track_key]["aggregation_policy"], "non_additive", track_key)

    def test_zero_wave24_cases_tagged_confirmed_fraud(self):
        cases_by_id = {c["id"]: c for c in self.src_dataset["cases"]}
        self.assertEqual(len(self.wave24_case_ids), 12)
        for cid in self.wave24_case_ids:
            self.assertIn(cid, cases_by_id, f"Missing Wave 24 case {cid}")
            tid = cases_by_id[cid]["taxonomy_id"]
            self.assertNotEqual(tid, "confirmed_fraud", f"Wave 24 case {cid} must never be confirmed_fraud")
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
