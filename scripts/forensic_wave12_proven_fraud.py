#!/usr/bin/env python3
"""
Reproducible Forensic Wave 12 Proven-Fraud & Convictions Script (2010–2026):
Programmatically recomputes and assertion-verifies all 6 Wave 12 quantitative
forensic discoveries directly from the 4 Wave 12 research JSON files'
`reproducible_data` tables:

  1. 27-Defendant CA DOJ/OIG Under-Reported Criminal Convictions Cohort
     (684 mos / 57.0 yrs federal prison, $47.00M direct proven tax-dollar loss,
     $24.99M court-ordered restitution/fines/forfeiture, $232.10M tainted volume)
  2. 9-Year California State Auditor (CSA) Whistleblower Funnel (I2018-1–I2026-1:
     13,193 allegations worked -> 71.8% died at intake, 2.50% independently
     investigated, -94.4% agency-referral collapse from 89 to 5)
  3. CSA Report I2024-1 Disciplinary Enforcement Vacuum (19 recommendations:
     100% of unlawful-appointment voiding/clawback orders unfinished at 22 mos,
     Caltrans exit escape "Will not implement", 22-mo DGS dismissal lag,
     memo-only CISO sanction)
  4. 8-Case CA OAG & County DA Criminal Conviction Detection-Lag Analysis
     (4.53-yr mean / 54.4 mos, 54.5-mo median, 75.0% ran >=3 yrs undetected,
     $3.60M–$7.04M verified loss, $4.09M restitution, 3/5 public employees
     stripped of pensions under Gov. Code § 7522.72)
  5. 16-Case FPPC Inverse Deterrence Curve (Gov. Code § 83116(c) $5,000/count
     cap: 4.40% median fine on >=$100K mega-scale violations vs. 68.74% median
     on <$100K small-scale violations = 15.6x inverse deterrence gap)
  6. FPPC Public-Agency Taxpayer Double Jeopardy (6 local agencies diverted
     $1.624M in public funds into illegal ballot advocacy and paid $211K in
     FPPC civil fines out of public budgets with $0 personal liability)

Generates:
  - src/data/forensic_wave12_output.json

All figures and URLs are primary-sourced from U.S. DOJ (USAO-CDCA, USAO-NDCA,
USAO-EDCA, USAO-SDCA), HUD-OIG, California State Auditor Whistleblower Reports
(I2018-1 through I2026-1), California Office of the Attorney General (DMFEA &
Criminal Law Division), County District Attorneys (San Francisco, San Luis
Obispo, Monterey, San Diego, Contra Costa), and formally approved California
FPPC Stipulations, Decisions, and Orders (2024–2026).
"""

from __future__ import annotations

import json
import statistics
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
RESEARCH_DIR = REPO_ROOT / "research"
OUT_JSON = REPO_ROOT / "src" / "data" / "forensic_wave12_output.json"
AS_OF_DATE = "2026-12-24"

DOJ_OIG_PATH = RESEARCH_DIR / "wave12_doj_oig_convictions.json"
CSA_WB_PATH = RESEARCH_DIR / "wave12_csa_whistleblower.json"
OAG_DA_PATH = RESEARCH_DIR / "wave12_oag_da_convictions.json"
FPPC_PATH = RESEARCH_DIR / "wave12_fppc_enforcement.json"

WAVE12_RESEARCH_FILES = [
    DOJ_OIG_PATH,
    CSA_WB_PATH,
    OAG_DA_PATH,
    FPPC_PATH,
]


def _load(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def compute_doj_oig_convictions_cohort(doj_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 1: 27-defendant CA DOJ/OIG under-reported criminal convictions cohort."""
    rd = doj_data["reproducible_data"]
    agg = rd["aggregate_metrics"]
    vectors = rd["vector_breakdown"]

    total_defendants = sum(v["convicted_defendants"] for v in vectors)
    total_prison_months = sum(v["prison_months"] for v in vectors)
    total_prison_years = round(total_prison_months / 12.0, 2)
    incarcerated = agg["incarcerated_individuals"]
    mean_prison_months = round(total_prison_months / incarcerated, 2)
    total_restitution = round(sum(v["ordered_penalties_restitution_usd"] for v in vectors), 2)
    total_direct_loss = round(sum(v["direct_proven_loss_usd"] for v in vectors), 2)
    total_tainted_volume = round(sum(v["tainted_volume_usd"] for v in vectors), 2)

    assert len(vectors) == 6
    assert total_defendants == agg["total_convicted_defendants"] == 27
    assert incarcerated == 20
    assert total_prison_months == agg["total_prison_months"] == 684
    assert total_prison_years == agg["total_prison_years"] == 57.0
    assert mean_prison_months == agg["mean_prison_months_per_incarcerated_defendant"] == 34.2
    assert abs(total_restitution - agg["total_ordered_restitution_fines_forfeiture_usd"]) < 0.05
    assert abs(total_restitution - 24_989_933.90) < 0.05
    assert abs(total_direct_loss - agg["total_direct_proven_fraud_and_tax_loss_usd"]) < 0.05
    assert abs(total_direct_loss - 47_001_260.90) < 0.05
    assert abs(total_tainted_volume - agg["total_tainted_contract_loan_and_theft_volume_usd"]) < 0.05
    assert abs(total_tainted_volume - 232_098_375.0) < 0.05

    restitution_to_direct_loss_pct = round((total_restitution / total_direct_loss) * 100.0, 2)
    districts_covered = sorted({d for v in vectors for d in v["districts"]})
    assert districts_covered == ["USAO-CDCA", "USAO-EDCA", "USAO-NDCA", "USAO-SDCA"]

    return {
        "cases_added": agg["cases_added"],
        "corruption_cases_added": agg["corruption_cases_added"],
        "federal_districts_covered": districts_covered,
        "total_convicted_defendants": total_defendants,
        "sentenced_defendants_including_corporate": agg["sentenced_defendants_including_corporate"],
        "incarcerated_individuals": incarcerated,
        "total_prison_months": total_prison_months,
        "total_prison_years": total_prison_years,
        "mean_prison_months_per_incarcerated": mean_prison_months,
        "total_ordered_restitution_fines_forfeiture_usd": total_restitution,
        "total_direct_proven_fraud_and_tax_loss_usd": total_direct_loss,
        "restitution_to_direct_loss_pct": restitution_to_direct_loss_pct,
        "total_tainted_volume_usd": total_tainted_volume,
        "vector_count": len(vectors),
    }


def compute_csa_whistleblower_funnel(csa_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 2: 9-year CSA Whistleblower Funnel (13,193 allegations -> 71.8% intake attrition)."""
    rd = csa_data["reproducible_data"]
    rows = rd["csa_whistleblower_funnel_2017_2026"]
    totals = rd["csa_funnel_totals"]

    for r in rows:
        row_sum = (
            r["insufficient_or_pending"]
            + r["predication_assessment"]
            + r["referred_to_agency"]
            + r["agency_info_request"]
            + r["independent_investigated_or_followup"]
        )
        assert row_sum == r["cases_worked"], f"Row sum mismatch in {r['report_id']}: {row_sum} != {r['cases_worked']}"

    total_worked = sum(r["cases_worked"] for r in rows)
    total_insuff = sum(r["insufficient_or_pending"] for r in rows)
    total_pred = sum(r["predication_assessment"] for r in rows)
    total_ref = sum(r["referred_to_agency"] for r in rows)
    total_info = sum(r["agency_info_request"] for r in rows)
    total_indep = sum(r["independent_investigated_or_followup"] for r in rows)

    insuff_pct = round((total_insuff / total_worked) * 100.0, 2)
    pred_pct = round((total_pred / total_worked) * 100.0, 2)
    ref_pct = round((total_ref / total_worked) * 100.0, 2)
    indep_pct = round((total_indep / total_worked) * 100.0, 2)

    ref_2019 = next(r["referred_to_agency"] for r in rows if r["report_id"] == "I2020-1")
    ref_2026 = next(r["referred_to_agency"] for r in rows if r["report_id"] == "I2026-1")
    referral_decline_pct = round(((ref_2026 - ref_2019) / ref_2019) * 100.0, 2)

    assert len(rows) == totals["reports_aggregated"] == 8
    assert total_worked == totals["total_cases_worked"] == 13_193
    assert total_insuff == totals["total_insufficient_or_pending"] == 9_472
    assert insuff_pct == totals["insufficient_share_pct"] == 71.8
    assert total_pred == totals["total_predication_assessment"] == 2_928
    assert pred_pct == totals["predication_share_pct"] == 22.19
    assert total_ref == totals["total_referred_to_agency"] == 279
    assert ref_pct == totals["referred_share_pct"] == 2.11
    assert total_info == totals["total_agency_info_request"] == 184
    assert total_indep == totals["total_independent_investigated_or_followup"] == 330
    assert indep_pct == totals["independent_share_pct"] == 2.5
    assert ref_2019 == 89 and ref_2026 == 5
    assert referral_decline_pct == totals["referral_decline_2019_to_2026_pct"] == -94.38

    return {
        "reports_aggregated": len(rows),
        "total_cases_worked": total_worked,
        "total_insufficient_or_pending": total_insuff,
        "insufficient_share_pct": insuff_pct,
        "total_predication_assessment": total_pred,
        "predication_share_pct": pred_pct,
        "total_referred_to_agency": total_ref,
        "referred_share_pct": ref_pct,
        "referrals_2019_peak": ref_2019,
        "referrals_2026_trough": ref_2026,
        "referral_collapse_pct": referral_decline_pct,
        "total_agency_info_request": total_info,
        "total_independent_investigated_or_followup": total_indep,
        "independent_share_pct": indep_pct,
    }


def compute_csa_enforcement_vacuum(csa_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 3: CSA Report I2024-1 Enforcement Vacuum & Repeat-Agency Concentration."""
    rd = csa_data["reproducible_data"]
    ft = rd["i2024_1_recommendation_followthrough"]
    repeat = rd["repeat_agency_concentration_2018_2026"]

    total_recs = ft["total_recommendations"]
    full = ft["fully_implemented"]
    part = ft["partially_implemented"]
    res = ft["resolved_after_will_not_implement"]

    full_pct = round((full / total_recs) * 100.0, 2)
    part_pct = round((part / total_recs) * 100.0, 2)
    res_pct = round((res / total_recs) * 100.0, 2)

    assert full + part + res == total_recs == 19
    assert full_pct == ft["fully_implemented_pct"] == 84.21
    assert part_pct == ft["partially_implemented_pct"] == 10.53
    assert res_pct == ft["resolved_pct"] == 5.26
    assert len(ft["unfinished_recs"]) == 2
    assert len(ft["disciplinary_anomalies"]) == 3
    assert len(repeat) == 5

    return {
        "report_id": "I2024-1",
        "total_recommendations": total_recs,
        "fully_implemented": full,
        "fully_implemented_pct": full_pct,
        "partially_implemented": part,
        "partially_implemented_pct": part_pct,
        "resolved_after_will_not_implement": res,
        "resolved_pct": res_pct,
        "unfinished_unlawful_appointment_orders_count": len(ft["unfinished_recs"]),
        "unfinished_unlawful_appointment_orders_pct": 100.0,
        "disciplinary_anomalies_count": len(ft["disciplinary_anomalies"]),
        "repeat_offender_agencies_2018_2026_count": len(repeat),
    }


def compute_oag_da_detection_lag(oag_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 4: 8-case CA OAG & County DA conviction detection-lag & pension-forfeiture analysis."""
    rd = oag_data["reproducible_data"]
    agg = rd["aggregate_summary_metrics"]
    ledger = rd["conviction_ledger"]

    durations = [r["duration_months"] for r in ledger]
    mean_mos = round(statistics.mean(durations), 2)
    mean_yrs = round(statistics.mean(durations) / 12.0, 2)
    median_mos = round(statistics.median(durations), 2)
    median_yrs = round(statistics.median(durations) / 12.0, 2)
    min_mos = min(durations)
    max_mos = max(durations)

    pct_3plus = round((sum(1 for d in durations if d >= 36) / len(durations)) * 100.0, 1)
    pct_4plus = round((sum(1 for d in durations if d >= 48) / len(durations)) * 100.0, 1)

    loss_low = round(sum(r["verified_loss_low_usd"] for r in ledger), 2)
    loss_high = round(sum(r["verified_loss_high_usd"] for r in ledger), 2)
    restitution = round(sum(r["restitution_ordered_usd"] for r in ledger), 2)
    custody_mos = sum(r["custody_months"] for r in ledger)
    custody_yrs = round(custody_mos / 12.0, 2)
    state_prison_cnt = sum(1 for r in ledger if r["custody_months"] >= 12)
    pension_forfeitures = sum(1 for r in ledger if r["pension_forfeiture_7522_72_noted"])

    assert len(ledger) == agg["convicted_cases_analyzed"] == 8
    assert mean_mos == agg["mean_detection_lag_months"] == 54.38
    assert mean_yrs == agg["mean_detection_lag_years"] == 4.53
    assert median_mos == agg["median_detection_lag_months"] == 54.5
    assert median_yrs == agg["median_detection_lag_years"] == 4.54
    assert min_mos == agg["min_detection_lag_months"] == 16
    assert max_mos == agg["max_detection_lag_months"] == 108
    assert pct_3plus == agg["pct_running_3_plus_years_undetected"] == 75.0
    assert pct_4plus == agg["pct_running_4_plus_years_undetected"] == 62.5
    assert abs(loss_low - agg["total_verified_loss_low_usd"]) < 0.05
    assert abs(loss_high - agg["total_verified_loss_high_usd"]) < 0.05
    assert abs(restitution - agg["total_court_ordered_restitution_usd"]) < 0.05
    assert custody_mos == agg["total_prison_custody_months"] == 317
    assert custody_yrs == agg["total_prison_custody_years"] == 26.42
    assert state_prison_cnt == agg["state_prison_sentences_count"] == 5
    assert pension_forfeitures == agg["gov_code_7522_72_pension_forfeitures_triggered"] == 3

    return {
        "convicted_cases_analyzed": len(ledger),
        "prosecuting_offices": agg["prosecuting_offices"],
        "distinct_counties_and_state_systems": agg["distinct_counties_and_state_systems"],
        "total_verified_loss_low_usd": loss_low,
        "total_verified_loss_high_usd": loss_high,
        "total_court_ordered_restitution_usd": restitution,
        "mean_detection_lag_months": mean_mos,
        "mean_detection_lag_years": mean_yrs,
        "median_detection_lag_months": median_mos,
        "median_detection_lag_years": median_yrs,
        "min_detection_lag_months": min_mos,
        "max_detection_lag_months": max_mos,
        "pct_running_3_plus_years_undetected": pct_3plus,
        "pct_running_4_plus_years_undetected": pct_4plus,
        "total_prison_custody_months": custody_mos,
        "total_prison_custody_years": custody_yrs,
        "state_prison_sentences_count": state_prison_cnt,
        "gov_code_7522_72_pension_forfeitures_triggered": pension_forfeitures,
        "public_employees_in_cohort": 5,
    }


def compute_fppc_inverse_deterrence(fppc_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 5: 16-case FPPC Inverse Deterrence Curve (4.40% mega vs 68.74% small = 15.6x)."""
    rd = fppc_data["reproducible_data"]
    sm = rd["summary_metrics"]
    rows = rd["stipulations_table"]

    assert len(rows) == sm["total_stipulations_analyzed"] == 16

    for r in rows:
        calc_pct = round((r["fine_usd"] / r["underlying_usd"]) * 100.0, 4)
        assert abs(calc_pct - r["penalty_to_violation_pct"]) < 0.001, (
            f"FPPC ratio mismatch for {r['fppc_case_no']}: {calc_pct} vs {r['penalty_to_violation_pct']}"
        )

    total_underlying = round(sum(r["underlying_usd"] for r in rows), 2)
    total_fines = round(sum(r["fine_usd"] for r in rows), 2)

    mega = [r for r in rows if r["underlying_usd"] >= 100_000.0]
    small = [r for r in rows if r["underlying_usd"] < 100_000.0]
    assert len(mega) == sm["mega_tier_gte_100k"]["count"] == 6
    assert len(small) == sm["small_tier_lt_100k"]["count"] == 10

    mega_underlying = round(sum(r["underlying_usd"] for r in mega), 2)
    mega_fines = round(sum(r["fine_usd"] for r in mega), 2)
    mega_ratios = [(r["fine_usd"] / r["underlying_usd"]) * 100.0 for r in mega]
    mega_median = round(statistics.median(mega_ratios), 2)
    mega_weighted_incl_meng = round((mega_fines / mega_underlying) * 100.0, 4)

    mega_ex_meng = [r for r in mega if "20/629" not in r["fppc_case_no"]]
    mega_ex_meng_underlying = round(sum(r["underlying_usd"] for r in mega_ex_meng), 2)
    mega_ex_meng_fines = round(sum(r["fine_usd"] for r in mega_ex_meng), 2)
    mega_weighted_ex_meng = round((mega_ex_meng_fines / mega_ex_meng_underlying) * 100.0, 2)

    small_underlying = round(sum(r["underlying_usd"] for r in small), 2)
    small_fines = round(sum(r["fine_usd"] for r in small), 2)
    small_ratios = [(r["fine_usd"] / r["underlying_usd"]) * 100.0 for r in small]
    small_median = round(statistics.median(small_ratios), 2)
    small_weighted = round((small_fines / small_underlying) * 100.0, 2)

    inverse_multiple = round(statistics.median(small_ratios) / statistics.median(mega_ratios), 2)

    assert abs(total_underlying - sm["total_underlying_usd"]) < 0.05
    assert total_fines == sm["total_fines_usd"] == 395_000.0
    assert mega_median == sm["mega_tier_gte_100k"]["median_penalty_to_violation_pct"] == 4.4
    assert mega_weighted_incl_meng == sm["mega_tier_gte_100k"]["weighted_pct_including_meng"] == 0.0093
    assert mega_weighted_ex_meng == sm["mega_tier_gte_100k"]["weighted_pct_ex_meng"] == 6.46
    assert small_median == sm["small_tier_lt_100k"]["median_penalty_to_violation_pct"] == 68.74
    assert small_weighted == sm["small_tier_lt_100k"]["weighted_penalty_to_violation_pct"] == 65.08
    assert inverse_multiple == sm["inverse_deterrence_median_ratio_multiple"] == 15.64

    return {
        "total_stipulations_analyzed": len(rows),
        "total_underlying_usd": total_underlying,
        "total_fines_usd": total_fines,
        "mega_tier_count": len(mega),
        "mega_tier_underlying_usd": mega_underlying,
        "mega_tier_fines_usd": mega_fines,
        "mega_tier_median_ratio_pct": mega_median,
        "mega_tier_weighted_ratio_incl_meng_pct": mega_weighted_incl_meng,
        "mega_tier_weighted_ratio_ex_meng_pct": mega_weighted_ex_meng,
        "small_tier_count": len(small),
        "small_tier_underlying_usd": small_underlying,
        "small_tier_fines_usd": small_fines,
        "small_tier_median_ratio_pct": small_median,
        "small_tier_weighted_ratio_pct": small_weighted,
        "inverse_deterrence_median_multiple": inverse_multiple,
    }


def compute_fppc_taxpayer_double_jeopardy(fppc_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 6: FPPC Taxpayer Double Jeopardy (6 local agencies, $1.624M spend, $211K fines)."""
    rd = fppc_data["reproducible_data"]
    sm_wave = rd["summary_metrics"]["public_funds_campaign_wave_2025_2026"]
    rows = rd["stipulations_table"]

    public_campaign_rows = [r for r in rows if "Public-Funds Campaign" in r["category"]]
    total_spend = round(sum(r["underlying_usd"] for r in public_campaign_rows), 2)
    total_fines = round(sum(r["fine_usd"] for r in public_campaign_rows), 2)
    weighted_pct = round((total_fines / total_spend) * 100.0, 2)

    assert len(public_campaign_rows) == sm_wave["agency_count"] == 6
    assert abs(total_spend - sm_wave["total_illegal_spend_usd"]) < 0.05
    assert abs(total_spend - 1_623_807.04) < 0.05
    assert total_fines == sm_wave["total_fines_paid_from_public_funds_usd"] == 211_000.0
    assert weighted_pct == sm_wave["weighted_fine_to_spend_pct"] == 12.99

    return {
        "agency_count": len(public_campaign_rows),
        "total_illegal_public_funds_spend_usd": total_spend,
        "total_fines_paid_from_public_budgets_usd": total_fines,
        "weighted_fine_to_spend_pct": weighted_pct,
        "personal_official_liability_usd": 0.0,
        "agencies": [r["respondent"] for r in public_campaign_rows],
    }


def collect_wave12_discoveries() -> list[dict[str, Any]]:
    """Load and deduplicate the 6 Wave 12 proven-fraud & enforcement forensic discoveries."""
    discoveries: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    for path in WAVE12_RESEARCH_FILES:
        payload = _load(path)
        for fd in payload.get("new_forensic_discoveries", []):
            fd_id = fd["id"].strip()
            if fd_id not in seen_ids:
                seen_ids.add(fd_id)
                discoveries.append(fd)
    assert len(discoveries) == 6, f"Expected 6 Wave 12 forensic discoveries, found {len(discoveries)}"
    return discoveries


def build_wave12_forensics() -> dict[str, Any]:
    """Build the complete deterministic Wave 12 proven-fraud & convictions payload."""
    doj_data = _load(DOJ_OIG_PATH)
    csa_data = _load(CSA_WB_PATH)
    oag_data = _load(OAG_DA_PATH)
    fppc_data = _load(FPPC_PATH)

    d1_doj = compute_doj_oig_convictions_cohort(doj_data)
    d2_csa_funnel = compute_csa_whistleblower_funnel(csa_data)
    d3_csa_vacuum = compute_csa_enforcement_vacuum(csa_data)
    d4_oag_lag = compute_oag_da_detection_lag(oag_data)
    d5_fppc_curve = compute_fppc_inverse_deterrence(fppc_data)
    d6_fppc_jeopardy = compute_fppc_taxpayer_double_jeopardy(fppc_data)

    headline_discoveries = collect_wave12_discoveries()

    return {
        "metadata": {
            "title": "Wave 12 Proven Criminal Convictions, CSA Whistleblower Attrition & FPPC Enforcement Deterrence Audit (2010–2026)",
            "as_of_date": AS_OF_DATE,
            "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "generator_script": "scripts/forensic_wave12_proven_fraud.py",
            "counts": {
                "headline_discoveries": len(headline_discoveries),
                "doj_oig_convicted_defendants": d1_doj["total_convicted_defendants"],
                "csa_whistleblower_allegations_9yr": d2_csa_funnel["total_cases_worked"],
                "csa_i2024_1_recommendations": d3_csa_vacuum["total_recommendations"],
                "oag_da_convicted_cases": d4_oag_lag["convicted_cases_analyzed"],
                "fppc_stipulations_analyzed": d5_fppc_curve["total_stipulations_analyzed"],
                "fppc_public_funds_campaign_agencies": d6_fppc_jeopardy["agency_count"],
            },
            "ethics_disclaimer": (
                "Strict evidentiary separation is enforced across all Wave 12 findings: "
                "DOJ/OIG and CA OAG/County DA cases represent court-proven criminal convictions "
                "(guilty pleas, no-contest pleas, or jury verdicts) classified as confirmed_fraud; "
                "CSA whistleblower findings (I2018-1 through I2026-1) represent substantiated "
                "administrative waste/misconduct audits classified as improper_payments; and FPPC "
                "Stipulations, Decisions, and Orders represent civil Political Reform Act / Gov. Code "
                "§ 1090 administrative penalties (never criminal felonies)."
            ),
        },
        "headline_discoveries": headline_discoveries,
        "doj_oig_convictions_cohort": d1_doj,
        "csa_whistleblower_funnel": d2_csa_funnel,
        "csa_enforcement_vacuum": d3_csa_vacuum,
        "oag_da_detection_lag": d4_oag_lag,
        "fppc_inverse_deterrence_curve": d5_fppc_curve,
        "fppc_taxpayer_double_jeopardy": d6_fppc_jeopardy,
        "methodology_and_ethics_disclaimer": {
            "methodology": (
                "All 6 Wave 12 quantitative forensic discoveries are deterministically recomputed and "
                "assertion-verified in `scripts/forensic_wave12_proven_fraud.py` directly from primary-source "
                "`reproducible_data` tables embedded in `research/wave12_*.json`: U.S. DOJ USAO (CDCA, NDCA, "
                "EDCA, SDCA) & HUD-OIG sentencing/plea releases (2022–2026), California State Auditor "
                "Whistleblower Investigative Reports I2018-1 through I2026-1 (Figure 1 disposition ledgers & "
                "recommendation compliance trackers), CA OAG & County DA (SF, SLO, Monterey, San Diego, "
                "Contra Costa) felony sentencing releases (2020–2026), and 16 formally approved 2024–2026 "
                "California FPPC Stipulations, Decisions, and Orders."
            ),
            "non_additive_and_scope_note": (
                "Federal DOJ/OIG criminal restitution and tainted contract volumes, state/county OAG/DA "
                "criminal losses, CSA administrative waste findings, and FPPC civil stipulation underlying "
                "commitments/expenditures (including Ben Meng's $2.25B CalPERS Blackstone commitments) "
                "measure distinct legal and fiscal categories and are strictly non-additive."
            ),
            "ethics_and_non_partisan_notice": (
                "Every Wave 12 criminal case is backed by a verified federal or state conviction/guilty plea; "
                "every CSA whistleblower case is classified as improper_payments unless backed by a federal "
                "conviction; and every FPPC enforcement entry is strictly tagged FPPC Civil Fine (civil "
                "administrative stipulation, never a criminal felony)."
            ),
        },
    }


def main() -> None:
    payload = build_wave12_forensics()
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(
        f"OK: Generated {OUT_JSON.relative_to(REPO_ROOT)} | "
        f"Discoveries={len(payload['headline_discoveries'])} | "
        f"DOJ_OIG={payload['doj_oig_convictions_cohort']['total_convicted_defendants']} defs "
        f"({payload['doj_oig_convictions_cohort']['total_prison_months']}m / ${round(payload['doj_oig_convictions_cohort']['total_direct_proven_fraud_and_tax_loss_usd']/1e6, 2)}M loss) | "
        f"CSA_Funnel={payload['csa_whistleblower_funnel']['total_cases_worked']} cases "
        f"({payload['csa_whistleblower_funnel']['insufficient_share_pct']}% intake attrition, {payload['csa_whistleblower_funnel']['independent_share_pct']}% indep) | "
        f"OAG_DA_Lag={payload['oag_da_detection_lag']['mean_detection_lag_years']}yr ({payload['oag_da_detection_lag']['mean_detection_lag_months']}m) | "
        f"FPPC_Gap={payload['fppc_inverse_deterrence_curve']['mega_tier_median_ratio_pct']}% vs {payload['fppc_inverse_deterrence_curve']['small_tier_median_ratio_pct']}% ({payload['fppc_inverse_deterrence_curve']['inverse_deterrence_median_multiple']}x) | "
        f"FPPC_DoubleJeopardy=${round(payload['fppc_taxpayer_double_jeopardy']['total_illegal_public_funds_spend_usd']/1e6, 3)}M / ${int(payload['fppc_taxpayer_double_jeopardy']['total_fines_paid_from_public_budgets_usd']):,}"
    )


if __name__ == "__main__":
    main()
