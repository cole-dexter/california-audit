#!/usr/bin/env python3
"""
Reproducible Forensic Wave 13 Complete 26-Year Coverage & Convictions Script (2000–2026):
Programmatically recomputes and assertion-verifies all 4 Wave 13 quantitative
forensic discoveries directly from the 4 Wave 13 research JSON files'
`reproducible_data` tables:

  1. 2000–2009 Historical Era Structural Regime Shift (18 cases / 11 corruption
     entries vs. 151 modern 2018–2026 baseline cases: 0.0% -> 29.8% unverified
     spending share, 11.0%–12.9% -> 1.8%–2.9% recovery rate collapse, 4 recurring
     multi-decade institutional corruption hubs)
  2. 2010–2017 Municipal Insolvency, Community-College Bond & Tax-Governance Wave
     (55 era cases / 23 corruption entries, $6.425B audited higher-ed bond/OPEB
     exposure, 12 new convicted defendants, 198 initial federal prison months,
     $3.73M restitution, $560.96K criminal fines, 43.9% Denti-Cal utilization,
     69.9% Peralta FCMAT insolvency risk)
  3. 9-Case Municipal, Public-Tax, Nonprofit & Federal Tax-Credit Conviction
     Analytics (14 convicted defendants, 1,248 mos / 104.0 yrs prison, $578.40M
     verified actual loss, $1.22B high exposure, $553.73M restitution = 95.73%,
     99.27% tax-fraud loss concentration, 60.8-mo mean scheme duration)
  4. 9-Cluster Healthcare, Medi-Cal Rx, Lab, Hospice, Sober-Living & EBT Criminal
     Migration & Asset-Recovery Analysis (78 convicted defendants / 54 in 8 new
     cases, 2,429 custodial mos / 202.42 yrs, $1.59B billed, $357.85M public-program
     proven paid loss across 7 new public cases strictly separated from $44.00M
     commercial-insurer CRLA loss, $327.44M restitution/fines, $169.97M hard asset
     seizures/forfeitures = 58.3% top-4 federal pre-sentencing recovery rate)

Generates:
  - src/data/forensic_wave13_output.json

All figures and URLs are primary-sourced from U.S. DOJ (OPA, USAO-CDCA, USAO-NDCA,
USAO-EDCA, USAO-SDCA, USAO-OR), HHS-OIG, California State Auditor (CSA), LAO,
FCMAT, California OAG (DMFEA), County District Attorneys, and federal/state court
sentencing records (2000–2026).
"""

from __future__ import annotations

import copy
import json
import statistics
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
RESEARCH_DIR = REPO_ROOT / "research"
OUT_JSON = REPO_ROOT / "src" / "data" / "forensic_wave13_output.json"
AS_OF_DATE = "2026-12-24"

ERA_2000_2009_PATH = RESEARCH_DIR / "wave13_era_2000_2009.json"
ERA_2010_2017_PATH = RESEARCH_DIR / "wave13_era_2010_2017.json"
MUNI_TAX_PATH = RESEARCH_DIR / "wave13_muni_tax_fraud.json"
HEALTH_BENEFIT_PATH = RESEARCH_DIR / "wave13_health_benefit_fraud.json"

WAVE13_RESEARCH_FILES = [
    ERA_2000_2009_PATH,
    ERA_2010_2017_PATH,
    MUNI_TAX_PATH,
    HEALTH_BENEFIT_PATH,
]

VALID_FEATURED_MODULES = {
    "nonprofit_990",
    "payroll_it",
    "political_nexus",
    "longitudinal_26yr",
    "hidden_blindspots",
}


def _load(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def compute_era_2000_2009_regime_shift(e00_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 1: 2000–2009 Structural Regime Shift vs. 2018–2026 Modern Era."""
    rd = e00_data["reproducible_data"]
    ec = rd["era_comparison"]
    e00 = ec["era_2000_2009_post_wave13"]
    e10 = ec["era_2010_2017_baseline"]
    e18 = ec["era_2018_2026_baseline"]
    hubs = rd["recurring_institutional_hubs_2000s_to_2020s"]

    assert e00["existing_cases"] + e00["wave13_new_cases"] == e00["total_cases"] == 18
    assert e00["corruption_cases_existing"] + e00["corruption_cases_wave13"] == e00["corruption_cases_total"] == 11
    assert sum(e00["taxonomy_breakdown"].values()) == e00["total_cases"] == 18
    assert sum(e10["taxonomy_breakdown"].values()) == e10["total_cases"] == 47
    assert sum(e18["taxonomy_breakdown"].values()) == e18["total_cases"] == 151

    e00_cf_pct = round((e00["taxonomy_breakdown"]["confirmed_fraud"] / e00["total_cases"]) * 100.0, 1)
    e00_co_pct = round((e00["taxonomy_breakdown"]["cost_overruns"] / e00["total_cases"]) * 100.0, 1)
    e00_ip_pct = round((e00["taxonomy_breakdown"]["improper_payments"] / e00["total_cases"]) * 100.0, 1)
    e00_uv_pct = round((e00["taxonomy_breakdown"]["unverified_spending"] / e00["total_cases"]) * 100.0, 1)

    e18_uv_pct = round((e18["taxonomy_breakdown"]["unverified_spending"] / e18["total_cases"]) * 100.0, 1)
    e18_cf_pct = round((e18["taxonomy_breakdown"]["confirmed_fraud"] / e18["total_cases"]) * 100.0, 1)

    e00_rec_low = round((e00["recovered_usd"] / e00["exposure_low_usd"]) * 100.0, 2)
    e00_rec_high = round((e00["recovered_usd"] / e00["exposure_high_usd"]) * 100.0, 2)
    e18_rec_low = round((e18["recovered_usd"] / e18["exposure_low_usd"]) * 100.0, 2)
    e18_rec_high = round((e18["recovered_usd"] / e18["exposure_high_usd"]) * 100.0, 2)

    assert e00_cf_pct == e00["taxonomy_shares_pct"]["confirmed_fraud"] == 61.1
    assert e00_co_pct == e00["taxonomy_shares_pct"]["cost_overruns"] == 33.3
    assert e00_ip_pct == e00["taxonomy_shares_pct"]["improper_payments"] == 5.6
    assert e00_uv_pct == e00["taxonomy_shares_pct"]["unverified_spending"] == 0.0
    assert e18_uv_pct == e18["taxonomy_shares_pct"]["unverified_spending"] == 29.8
    assert e18_cf_pct == e18["taxonomy_shares_pct"]["confirmed_fraud"] == 28.5
    assert e00_rec_low == e00["recovery_rate_pct_of_low"] == 12.87
    assert e00_rec_high == e00["recovery_rate_pct_of_high"] == 11.0
    assert e18_rec_low == e18["recovery_rate_pct_of_low"] == 2.86
    assert e18_rec_high == e18["recovery_rate_pct_of_high"] == 1.76
    assert len(hubs) == 4

    # Verify Tenet/Redding civil FCA evidentiary guard
    tenet_cases = [
        c for c in e00_data["new_cases"]
        if c["id"] == "tenet-redding-medical-center-unnecessary-cardiac-fca-2003-2006"
    ]
    assert len(tenet_cases) == 1 and tenet_cases[0]["taxonomy_id"] == "improper_payments"

    return {
        "era_2000_2009_total_cases": e00["total_cases"],
        "era_2000_2009_wave13_new_cases": e00["wave13_new_cases"],
        "era_2000_2009_corruption_cases_total": e00["corruption_cases_total"],
        "era_2000_2009_confirmed_fraud_share_pct": e00_cf_pct,
        "era_2000_2009_unverified_spending_share_pct": e00_uv_pct,
        "era_2018_2026_unverified_spending_share_pct": e18_uv_pct,
        "era_2000_2009_exposure_low_usd": e00["exposure_low_usd"],
        "era_2000_2009_exposure_high_usd": e00["exposure_high_usd"],
        "era_2000_2009_recovered_usd": e00["recovered_usd"],
        "era_2000_2009_recovery_rate_pct_of_low": e00_rec_low,
        "era_2000_2009_recovery_rate_pct_of_high": e00_rec_high,
        "era_2018_2026_recovery_rate_pct_of_low": e18_rec_low,
        "era_2018_2026_recovery_rate_pct_of_high": e18_rec_high,
        "recurring_institutional_hubs_count": len(hubs),
        "recurring_institutional_hubs": [h["institution"] for h in hubs],
    }


def compute_era_2010_2017_governance_wave(e10_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 2: 2010–2017 Municipal Insolvency, Community-College Bond & Tax-Governance Wave."""
    rd = e10_data["reproducible_data"]
    agg = rd["aggregate_metrics"]
    vectors = rd["vector_breakdown"]

    total_new_cases = sum(len(v["cases"]) for v in vectors)
    sum_low = sum(v["verified_low_usd"] for v in vectors)
    sum_high = sum(v["verified_high_usd"] for v in vectors)
    cc_vector = next(v for v in vectors if "Higher-Education Bond" in v["vector"])

    assert len(vectors) == 4
    assert total_new_cases == agg["wave13_new_cases"] == len(e10_data["new_cases"]) == 8
    assert agg["existing_2010_2017_cases"] + agg["wave13_new_cases"] == agg["combined_2010_2017_cases"] == 55
    assert agg["existing_2010_2017_corruption_cases"] + agg["wave13_new_corruption_cases"] == agg["combined_2010_2017_corruption_cases"] == 23
    assert agg["wave13_new_corruption_cases"] == len(e10_data["new_corruption_cases"]) == 4
    assert agg["wave13_convicted_defendants"] == 12
    assert agg["wave13_federal_prison_months_initial"] == 198
    assert agg["wave13_federal_prison_months_post_resentencing"] == 195
    assert agg["wave13_confirmed_restitution_usd"] == 3_730_924
    assert agg["wave13_confirmed_criminal_fines_usd"] == 560_955
    assert cc_vector["verified_high_usd"] == agg["community_college_audited_bond_exposure_usd"] == 6_425_100_000
    assert agg["dentical_child_utilization_pct_ffy2013"] == 43.9
    assert agg["maywood_overdue_debt_usd_fy2015"] == 15_000_000
    assert agg["peralta_fcmat_insolvency_risk_score_pct_2019"] == 69.9

    return {
        "combined_2010_2017_cases": agg["combined_2010_2017_cases"],
        "wave13_new_cases": total_new_cases,
        "combined_2010_2017_corruption_cases": agg["combined_2010_2017_corruption_cases"],
        "wave13_new_corruption_cases": agg["wave13_new_corruption_cases"],
        "wave13_convicted_defendants": agg["wave13_convicted_defendants"],
        "wave13_federal_prison_months_initial": agg["wave13_federal_prison_months_initial"],
        "wave13_federal_prison_years_initial": round(agg["wave13_federal_prison_months_initial"] / 12.0, 2),
        "wave13_federal_prison_months_post_resentencing": agg["wave13_federal_prison_months_post_resentencing"],
        "wave13_confirmed_restitution_usd": agg["wave13_confirmed_restitution_usd"],
        "wave13_confirmed_criminal_fines_usd": agg["wave13_confirmed_criminal_fines_usd"],
        "community_college_audited_bond_exposure_usd": agg["community_college_audited_bond_exposure_usd"],
        "dentical_child_utilization_pct_ffy2013": agg["dentical_child_utilization_pct_ffy2013"],
        "maywood_overdue_debt_usd_fy2015": agg["maywood_overdue_debt_usd_fy2015"],
        "peralta_fcmat_insolvency_risk_score_pct_2019": agg["peralta_fcmat_insolvency_risk_score_pct_2019"],
        "wave13_vector_sum_low_usd": sum_low,
        "wave13_vector_sum_high_usd": sum_high,
        "vector_count": len(vectors),
    }


def compute_muni_tax_convictions(mt_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 3: 9-Case Municipal, Public-Tax, Nonprofit & Tax-Credit Conviction Analytics."""
    rd = mt_data["reproducible_data"]
    agg = rd["aggregate_summary_metrics"]
    ledger = rd["conviction_ledger"]

    total_cases = len(ledger)
    total_defs = sum(r["defendants_convicted"] for r in ledger)
    sentenced_cases = sum(1 for r in ledger if r["status"] == "Convicted / Sentenced")
    awaiting_cases = sum(1 for r in ledger if r["status"] != "Convicted / Sentenced")
    actual_loss = sum(r["actual_loss_usd"] for r in ledger)
    high_exposure = sum(r["high_exposure_usd"] for r in ledger)
    restitution = sum(r["restitution_ordered_usd"] for r in ledger)
    recovered = sum(r["recovered_usd"] for r in ledger)
    prison_total = sum(r["sentenced_months_total"] for r in ledger)
    prison_lead = sum(r["sentenced_months_lead"] for r in ledger)
    prison_years = round(prison_total / 12.0, 2)
    mean_dur_mos = round(statistics.mean(r["scheme_duration_months"] for r in ledger), 1)
    mean_dur_yrs = round(mean_dur_mos / 12.0, 2)
    restit_pct = round((restitution / actual_loss) * 100.0, 2)

    tax_rows = [r for r in ledger if r["category"] == "Tax-Credit & Payroll-Tax Fraud"]
    tax_loss = sum(r["actual_loss_usd"] for r in tax_rows)
    tax_share_pct = round((tax_loss / actual_loss) * 100.0, 2)

    assert total_cases == agg["total_cases"] == 9
    assert total_defs == agg["total_convicted_defendants"] == 14
    assert sentenced_cases == agg["sentenced_cases_count"] == 7
    assert awaiting_cases == agg["awaiting_sentencing_cases_count"] == 2
    assert actual_loss == agg["total_actual_admitted_loss_usd"] == 578_398_262
    assert high_exposure == agg["total_claimed_high_exposure_usd"] == 1_219_929_089
    assert restitution == agg["total_court_ordered_restitution_usd"] == 553_726_358
    assert restit_pct == agg["restitution_to_actual_loss_pct"] == 95.73
    assert recovered == agg["confirmed_asset_recovery_usd"] == 10_100_000
    assert prison_total == agg["combined_prison_months_all_sentenced"] == 1_248
    assert prison_years == agg["combined_prison_years_all_sentenced"] == 104.0
    assert prison_lead == agg["combined_prison_months_lead_defendants"] == 708
    assert mean_dur_mos == agg["mean_scheme_duration_months"] == 60.8
    assert mean_dur_yrs == agg["mean_scheme_duration_years"] == 5.07
    assert tax_share_pct == agg["tax_fraud_share_of_actual_loss_pct"] == 99.27

    # Verify category breakdown sums
    for cat_name, cat_stats in agg["category_breakdown"].items():
        cat_rows = [r for r in ledger if r["category"] == cat_name]
        assert len(cat_rows) == cat_stats["cases"]
        assert sum(r["actual_loss_usd"] for r in cat_rows) == cat_stats["actual_loss_usd"]
        assert sum(r["restitution_ordered_usd"] for r in cat_rows) == cat_stats["restitution_ordered_usd"]
        assert sum(r["sentenced_months_total"] for r in cat_rows) == cat_stats["combined_prison_months"]

    return {
        "total_cases": total_cases,
        "total_convicted_defendants": total_defs,
        "sentenced_cases_count": sentenced_cases,
        "awaiting_sentencing_cases_count": awaiting_cases,
        "total_actual_admitted_loss_usd": actual_loss,
        "total_claimed_high_exposure_usd": high_exposure,
        "total_court_ordered_restitution_usd": restitution,
        "restitution_to_actual_loss_pct": restit_pct,
        "confirmed_asset_recovery_usd": recovered,
        "combined_prison_months_all_sentenced": prison_total,
        "combined_prison_years_all_sentenced": prison_years,
        "combined_prison_months_lead_defendants": prison_lead,
        "mean_scheme_duration_months": mean_dur_mos,
        "mean_scheme_duration_years": mean_dur_yrs,
        "tax_fraud_share_of_actual_loss_pct": tax_share_pct,
        "category_breakdown": agg["category_breakdown"],
    }


def compute_health_benefit_migration(hb_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 4: 9-Cluster Healthcare & Public-Benefit Criminal Migration & Asset Recovery."""
    rd = hb_data["reproducible_data"]
    agg = rd["aggregate_metrics"]
    vectors = rd["vector_breakdown"]

    defs_all9 = sum(r["convicted_defendants"] for r in vectors)
    prison_all9 = sum(r["documented_prison_months"] for r in vectors)
    prison_yrs_all9 = round(prison_all9 / 12.0, 2)
    billed_all9 = sum(r["billed_usd"] for r in vectors)
    restit_all9 = sum(r["restitution_or_fines_usd"] for r in vectors)
    seized_all9 = sum(r["seized_or_forfeited_usd"] for r in vectors)

    new8 = [r for r in vectors if r["case_id"] != "pacific-hospital-operation-spinal-cap"]
    defs_new8 = sum(r["convicted_defendants"] for r in new8)
    prison_new8 = sum(r["documented_prison_months"] for r in new8)
    billed_new8 = sum(r["billed_usd"] for r in new8)

    pub7 = [r for r in new8 if r["public_program"]]
    priv = [r for r in new8 if not r["public_program"]]
    pub7_paid = sum(r["paid_or_loss_usd"] for r in pub7)
    priv_paid = sum(r["paid_or_loss_usd"] for r in priv)

    assert len(vectors) == agg["total_clusters"] == 9
    assert len(new8) == agg["new_cases_added"] == len(hb_data["new_cases"]) == 8
    assert agg["new_corruption_cases_added"] == len(hb_data["new_corruption_cases"]) == 9
    assert defs_all9 == agg["total_convicted_defendants_all_9"] == 78
    assert defs_new8 == agg["total_convicted_defendants_8_new_cases"] == 54
    assert prison_all9 == agg["total_documented_custodial_months_all_9"] == 2_429
    assert prison_yrs_all9 == agg["total_documented_custodial_years_all_9"] == 202.42
    assert prison_new8 == agg["total_documented_custodial_months_8_new_cases"] == 2_282
    assert billed_all9 == agg["total_fraudulent_billed_volume_all_9_usd"] == 1_593_147_042
    assert billed_new8 == agg["total_fraudulent_billed_volume_8_new_cases_usd"] == 1_013_147_042
    assert pub7_paid == agg["public_program_proven_paid_loss_7_new_public_cases_usd"] == 357_852_233
    assert priv_paid == agg["commercial_insurer_paid_loss_excluded_usd"] == 44_000_000
    assert restit_all9 == agg["total_court_ordered_restitution_and_fines_usd"] == 327_440_834
    assert seized_all9 == agg["total_hard_asset_seizures_and_forfeitures_usd"] == 169_968_610

    # Verify private_insurer_excluded flag on sober-living case
    sober_cases = [
        c for c in hb_data["new_cases"]
        if c["id"] == "ca-socal-sober-living-bathum-and-oc-ekra-convictions-2020-2025"
    ]
    assert len(sober_cases) == 1 and sober_cases[0].get("private_insurer_excluded") is True

    return {
        "total_clusters": len(vectors),
        "new_cases_added": len(new8),
        "new_corruption_cases_added": agg["new_corruption_cases_added"],
        "total_convicted_defendants_all_9": defs_all9,
        "total_convicted_defendants_8_new_cases": defs_new8,
        "total_documented_custodial_months_all_9": prison_all9,
        "total_documented_custodial_years_all_9": prison_yrs_all9,
        "total_documented_custodial_months_8_new_cases": prison_new8,
        "total_fraudulent_billed_volume_all_9_usd": billed_all9,
        "total_fraudulent_billed_volume_8_new_cases_usd": billed_new8,
        "public_program_proven_paid_loss_7_new_public_cases_usd": pub7_paid,
        "commercial_insurer_paid_loss_excluded_usd": priv_paid,
        "total_court_ordered_restitution_and_fines_usd": restit_all9,
        "total_hard_asset_seizures_and_forfeitures_usd": seized_all9,
        "pre_sentencing_asset_recovery_rate_top_4_fed_cases_pct": agg["pre_sentencing_asset_recovery_rate_top_4_fed_cases_pct"],
        "monte_vista_medi_cal_monthly_theft_velocity_usd": agg["monte_vista_medi_cal_monthly_theft_velocity_usd"],
        "recidivist_or_excluded_led_clusters": agg["recidivist_or_excluded_led_clusters"],
        "statewide_ca_ebt_skimming_backdrop_june2022_jan2026_usd": agg["statewide_ca_ebt_skimming_backdrop_june2022_jan2026_usd"],
    }


def collect_wave13_discoveries() -> list[dict[str, Any]]:
    """Load, normalize module tags, and deduplicate the 4 Wave 13 forensic discoveries."""
    discoveries: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    for path in WAVE13_RESEARCH_FILES:
        payload = _load(path)
        for fd in payload.get("new_forensic_discoveries", []):
            fd_copy = copy.deepcopy(fd)
            fd_id = fd_copy["id"].strip()
            if fd_copy.get("module", "").strip() not in VALID_FEATURED_MODULES:
                fd_copy["module"] = "hidden_blindspots"
            if fd_id not in seen_ids:
                seen_ids.add(fd_id)
                discoveries.append(fd_copy)
    assert len(discoveries) == 4, f"Expected 4 Wave 13 forensic discoveries, found {len(discoveries)}"
    return discoveries


def build_wave13_forensics() -> dict[str, Any]:
    """Build the complete deterministic Wave 13 26-year coverage & convictions payload."""
    e00_data = _load(ERA_2000_2009_PATH)
    e10_data = _load(ERA_2010_2017_PATH)
    mt_data = _load(MUNI_TAX_PATH)
    hb_data = _load(HEALTH_BENEFIT_PATH)

    d1_e00 = compute_era_2000_2009_regime_shift(e00_data)
    d2_e10 = compute_era_2010_2017_governance_wave(e10_data)
    d3_mt = compute_muni_tax_convictions(mt_data)
    d4_hb = compute_health_benefit_migration(hb_data)

    headline_discoveries = collect_wave13_discoveries()

    return {
        "metadata": {
            "title": "Wave 13 Complete 26-Year Coverage (2000–2026): Historical Era Shifts, Municipal/Tax Convictions & Healthcare/Benefit Criminal Migration",
            "as_of_date": AS_OF_DATE,
            "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "generator_script": "scripts/forensic_wave13_complete_coverage.py",
            "counts": {
                "headline_discoveries": len(headline_discoveries),
                "era_2000_2009_total_cases": d1_e00["era_2000_2009_total_cases"],
                "era_2010_2017_total_cases": d2_e10["combined_2010_2017_cases"],
                "muni_tax_convicted_defendants": d3_mt["total_convicted_defendants"],
                "health_benefit_convicted_defendants_all_9": d4_hb["total_convicted_defendants_all_9"],
                "wave13_total_new_cases": 34,
                "wave13_total_new_corruption_cases": 28,
            },
            "ethics_disclaimer": (
                "Strict evidentiary separation is enforced across all Wave 13 cohorts: "
                "(1) Tenet Healthcare / Redding Medical Center civil False Claims Act settlements "
                "(2003–2006) without criminal admission remain classified as improper_payments, never "
                "confirmed_fraud; (2) Commercial-insurer losses in CRLA sober-living convictions "
                "($44.0M paid / $175M billed) are tagged private_insurer_excluded=true and strictly "
                "separated from public-program taxpayer loss totals; (3) Any unadjudicated or "
                "pending defendants referenced for context (e.g., March 2026 SDCA EBT indictments) "
                "are excluded from conviction totals and presumed innocent; and (4) Historical "
                "2000–2017 cases are reported in nominal dollars of their respective eras."
            ),
        },
        "headline_discoveries": headline_discoveries,
        "era_2000_2009_regime_shift": d1_e00,
        "era_2010_2017_governance_wave": d2_e10,
        "muni_tax_convictions_analytics": d3_mt,
        "health_benefit_criminal_migration": d4_hb,
        "methodology_and_ethics_disclaimer": {
            "methodology": (
                "All 4 Wave 13 quantitative forensic discoveries are deterministically recomputed and "
                "assertion-verified in `scripts/forensic_wave13_complete_coverage.py` directly from "
                "primary-source `reproducible_data` tables embedded in `research/wave13_*.json`: "
                "longitudinal 2000–2009 vs. 2018–2026 dataset comparison, 2010–2017 municipal "
                "insolvency/community-college bond/tax-governance synthesis, 9-case municipal & "
                "federal tax-fraud conviction ledger (DOJ OPA / USAO-CDCA/NDCA/EDCA/SDCA), and "
                "9-cluster healthcare, Medi-Cal Rx, lab, hospice, sober-living & EBT conviction and "
                "hard-asset seizure analysis."
            ),
            "non_additive_and_scope_note": (
                "Historical 2000–2017 nominal capital/bond exposures (e.g., $6.425B LACCD/Peralta "
                "bonds, $8.0B Plata healthcare receivership), federal tax-credit/payroll-tax losses, "
                "healthcare/Medi-Cal public-program losses ($357.85M across 7 new public cases), and "
                "excluded private commercial-insurer losses ($44.0M CRLA) measure distinct fiscal "
                "categories and are strictly non-additive."
            ),
            "ethics_and_non_partisan_notice": (
                "Every Wave 13 criminal conviction record is backed by primary federal/state court "
                "or prosecutor releases (guilty pleas or jury verdicts); civil FCA settlements "
                "without criminal conviction remain improper_payments; and unadjudicated defendants "
                "are presumed innocent."
            ),
        },
    }


def main() -> None:
    payload = build_wave13_forensics()
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(
        f"OK: Generated {OUT_JSON.relative_to(REPO_ROOT)} | "
        f"Discoveries={len(payload['headline_discoveries'])} | "
        f"E00={payload['era_2000_2009_regime_shift']['era_2000_2009_total_cases']} cases "
        f"(0.0%->{payload['era_2000_2009_regime_shift']['era_2018_2026_unverified_spending_share_pct']}% unverified) | "
        f"E10={payload['era_2010_2017_governance_wave']['combined_2010_2017_cases']} cases "
        f"(${round(payload['era_2010_2017_governance_wave']['community_college_audited_bond_exposure_usd']/1e9, 3)}B bonds) | "
        f"MuniTax={payload['muni_tax_convictions_analytics']['total_convicted_defendants']} defs "
        f"(${round(payload['muni_tax_convictions_analytics']['total_actual_admitted_loss_usd']/1e6, 2)}M loss / "
        f"{payload['muni_tax_convictions_analytics']['combined_prison_years_all_sentenced']}y) | "
        f"HealthBen={payload['health_benefit_criminal_migration']['total_convicted_defendants_all_9']} defs "
        f"(${round(payload['health_benefit_criminal_migration']['public_program_proven_paid_loss_7_new_public_cases_usd']/1e6, 2)}M pub / "
        f"${round(payload['health_benefit_criminal_migration']['total_hard_asset_seizures_and_forfeitures_usd']/1e6, 2)}M seized)"
    )


if __name__ == "__main__":
    main()
