"""Regression tests for Wave 19 skeptic-verified original unreported breakthroughs:
exact totals, all mandatory skeptic fixes ($49.18M / $49,184,411 Gevorgyan sum — no
$51.40M; no Marin rp6f-b7dy '309 vs 1' truncation artifact; no Riverside '12 years' or
'100% post-delinquency' OAG Issuance Date error), all mandatory caveats (Wilshire House
Resolved June 9, 2025; Opening Doors $14,112 known vs $553,607 nonstatistical projection;
Caritas $0 salary & real-estate depreciation; Health Access clean FY22-FY25 Single Audits;
St. Anthony $325K CEO/spouse loans to clinic; Trustbridge North Hollywood vs Florida),
non-additive policy across all 4 tracks, 0 Wave 19 cases tagged confirmed_fraud,
0 duplicates, 0 dangling references, and src == public sync."""
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from forensic_wave19_breakthroughs import (
    build_wave19_cases,
    build_wave19_forensics,
)


class Wave19BreakthroughsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.src_dataset = json.loads((ROOT / "src/data/audit-dataset.json").read_text(encoding="utf-8"))
        cls.public_dataset = json.loads((ROOT / "public/data/audit-dataset.json").read_text(encoding="utf-8"))
        cls.wave19_output = json.loads((ROOT / "src/data/forensic_wave19_output.json").read_text(encoding="utf-8"))
        cls.wave19_case_ids = {c["id"] for c in build_wave19_cases()}

    def test_exact_wave19_totals_and_sync(self):
        self.assertEqual(self.src_dataset, self.public_dataset)
        st = self.src_dataset["meta"]["stats"]
        self.assertGreaterEqual(st["total_cases"], 330)
        self.assertEqual(len(self.src_dataset["cases"]), st["total_cases"])
        self.assertEqual(st["corruption_cases"], 135)
        self.assertEqual(len(self.src_dataset["politics"]["corruption_cases"]), 135)
        self.assertGreaterEqual(len(self.src_dataset["entity_directory"]), 361)
        self.assertGreaterEqual(st["timeline_events"], 293)
        self.assertEqual(len(self.src_dataset["timeline_events"]), st["timeline_events"])
        self.assertEqual(st["statement_checks"], 78)
        self.assertEqual(len(self.src_dataset["statement_checks"]), 78)
        self.assertGreaterEqual(st["forensic_discoveries"], 106)
        self.assertGreaterEqual(len(self.src_dataset["forensic_lab"]["featured_discoveries"]), 91)
        self.assertGreaterEqual(len(self.src_dataset["forensic_lab"]["summary"]["scripts"]), 17)
        self.assertIn(
            "scripts/forensic_wave19_breakthroughs.py",
            self.src_dataset["forensic_lab"]["summary"]["scripts"],
        )
        self.assertEqual(st["unique_sources"], len(self.src_dataset["all_sources"]))
        # FY 2026-27 DOF baseline untouched
        dof = self.src_dataset["budget_context"]["enacted_2026_27_dof"]
        self.assertAlmostEqual(dof["state_total_millions"], 351709.8, places=1)
        self.assertAlmostEqual(dof["all_funds_total_millions"], 538899.8, places=1)

    def test_all_mandatory_skeptic_fixes_enforced(self):
        mod = self.src_dataset["forensic_lab"]["wave19_breakthroughs"]
        cms = mod["cms_hospice_hha_clusters"]
        self.assertEqual(cms["ccn_count"], 17)
        self.assertEqual(cms["oig_leie_exclusions_count"], 0)
        self.assertEqual(cms["criminal_charges_count"], 0)
        pf = cms["precision_fixes_verified"]
        self.assertEqual(pf["gevorgyan_3ccn_cy2022_2024_sum_usd"], 49184411.0)
        self.assertEqual(pf["gevorgyan_3ccn_cy2022_2024_display"], "$49.18M")
        self.assertEqual(cms["clusters"]["gevorgyan_3ccn_hha_network"]["cy2022_2024_usd"], 49184411.0)

        # Marin County: 3 brand-new $50K LCW contracts in Mar-Apr 2024
        marin = mod["ca_pasadena_marin_riverside_checkbooks"]["marin_county_lcw_delegated_contracts"]
        self.assertEqual(len(marin["verified_lcw_new_contracts_mar_apr_2024"]), 3)
        self.assertIn("<= $50,000", marin["truncation_fix_applied"])

        # Ensure forbidden/retracted claims NEVER appear in Wave 19 output, cases, or featured discoveries
        cases_by_id = {c["id"]: c for c in self.src_dataset["cases"]}
        w19_cases_blob = json.dumps([cases_by_id[cid] for cid in self.wave19_case_ids], ensure_ascii=False)
        w19_fds_blob = json.dumps(mod["headline_discoveries"], ensure_ascii=False)
        w19_out_blob = json.dumps(self.wave19_output, ensure_ascii=False)

        forbidden_patterns = (
            r"51\.40M",
            r"51,401,564",
            r"309 vs\.? 1",
            r"309 in \$45K",
            r"12 years",
            r"100% post-delinquency",
            r"100% Disbursed AFTER",
        )
        for label, blob in (
            ("wave19_cases", w19_cases_blob),
            ("wave19_headline_discoveries", w19_fds_blob),
            ("forensic_wave19_output", w19_out_blob),
        ):
            self.assertIn("49.18M", blob, label)
            for pat in forbidden_patterns:
                self.assertIsNone(
                    re.search(pat, blob, re.IGNORECASE),
                    f"Forbidden/retracted pattern {pat} leaked into {label}",
                )

    def test_all_mandatory_skeptic_caveats_preserved(self):
        cases_by_id = {c["id"]: c for c in self.src_dataset["cases"]}

        # 1. North Hollywood Trustbridge entity distinction + 0 OIG exclusions
        noho = cases_by_id["w19-north-hollywood-10999-riverside-vanished-hospice-pair-2022-2026"]
        noho_text = noho["summary"] + " " + (noho.get("overlap_note") or "")
        self.assertIn("Empath Health", noho_text)
        self.assertIn("0 HHS OIG LEIE exclusions", noho_text)

        # 2. Gevorgyan 3-CCN: $49,184,411 / $49.18M & uncharged statistical anomaly
        gev = cases_by_id["w19-gevorgyan-3ccn-hha-outlier-cap-migration-chain-2022-2024"]
        gev_text = gev["summary"] + " " + (gev.get("overlap_note") or "") + " " + gev["amount_basis"]
        self.assertIn("49,184,411", gev_text)
        self.assertIn("49.18M", gev_text)
        self.assertIn("0 criminal charges", gev_text)

        # 3. Tarzana active cluster: Diamond Key HCI 10.0/10 noted
        act = cases_by_id["w19-active-hospice-94-97pct-ld-clusters-tarzana-glendale-oc-2022-2026"]
        act_text = act["summary"] + " " + (act.get("overlap_note") or "")
        self.assertIn("10.0/10", act_text)

        # 4. Lawful Schedule L caveats: Caritas, Health Access for All, St. Anthony
        schl = cases_by_id["w19-caritas-health-access-st-anthony-schedule-l-clusters-2021-2023"]
        schl_text = schl["summary"] + " " + (schl.get("overlap_note") or "")
        self.assertIn("$0 direct Form 990 salary", schl_text)
        self.assertIn("depreciation", schl_text.lower())
        self.assertIn("ZERO findings", schl_text)
        self.assertIn("$325,380", schl_text)

        # 5. Pasadena & Marin caveats
        pm = cases_by_id["w19-pasadena-dual-po-cliffs-and-marin-lcw-contracts-2023-2027"]
        pm_text = pm["summary"] + " " + (pm.get("overlap_note") or "")
        self.assertIn("23-to-0", pm_text)
        self.assertIn("5.5-to-1", pm_text)
        self.assertIn("32201064", pm_text)
        self.assertIn("<= $50,000", pm_text)

        # 6. Riverside CA OAG Data Legend fix, blank FEIN, § 312 != fraud
        riv = cases_by_id["w19-riverside-county-active-payments-oag-delinquent-nonprofits-2022-2026"]
        riv_text = riv["summary"] + " " + (riv.get("overlap_note") or "")
        self.assertIn("Current Issuance Date", riv_text)
        self.assertIn("blank FEIN", riv_text)
        self.assertIn("§ 312", riv_text)

        # 7. Opening Doors known ($14,112) vs nonstatistical projection ($553,607)
        adj = cases_by_id["w19-adjoin-va-ssvf-and-opening-doors-fac-post-audit-grants-2024-2026"]
        adj_text = adj["summary"] + " " + (adj.get("overlap_note") or "")
        self.assertIn("$14,112", adj_text)
        self.assertIn("$553,607", adj_text)
        self.assertIn("nonstatistical", adj_text.lower())

        # 8. Wilshire House cured June 9, 2025 (Resolved)
        ytd = cases_by_id["w19-yolotd-fta-overclaims-vermont-seniors-and-wilshire-house-2021-2026"]
        ytd_text = ytd["summary"] + " " + (ytd.get("overlap_note") or "")
        self.assertIn("June 9, 2025", ytd_text)
        self.assertIn("Resolved", ytd_text)

    def test_non_additive_policy_across_all_wave19_tracks(self):
        live = build_wave19_forensics()
        self.assertEqual(live["metadata"]["aggregation_policy"], "non_additive")
        self.assertEqual(self.wave19_output["metadata"]["aggregation_policy"], "non_additive")
        mod = self.src_dataset["forensic_lab"]["wave19_breakthroughs"]
        self.assertEqual(mod["metadata"]["aggregation_policy"], "non_additive")
        self.assertEqual(len(mod["headline_discoveries"]), 4)
        for track_key in (
            "cms_hospice_hha_clusters",
            "irs_2023_xml_diversions_and_insider_loans",
            "ca_pasadena_marin_riverside_checkbooks",
            "fac_housing_transit_post_audit_grants",
        ):
            self.assertEqual(mod[track_key]["aggregation_policy"], "non_additive", track_key)

    def test_zero_wave19_cases_tagged_confirmed_fraud(self):
        cases_by_id = {c["id"]: c for c in self.src_dataset["cases"]}
        self.assertEqual(len(self.wave19_case_ids), 12)
        for cid in self.wave19_case_ids:
            self.assertIn(cid, cases_by_id, f"Missing Wave 19 case {cid}")
            tid = cases_by_id[cid]["taxonomy_id"]
            self.assertNotEqual(tid, "confirmed_fraud", f"Wave 19 case {cid} must never be confirmed_fraud")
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
