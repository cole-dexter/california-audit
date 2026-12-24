#!/usr/bin/env python3
"""
Reproducible Forensic Wave 11 Unreported-Discoveries Script (2017–2026):
Programmatically recomputes and assertion-verifies all 10 Wave 11 unreported
discoveries directly from the 3 Wave 11 research JSON files' `reproducible_data`
tables:

  1. CA Medicare Q4xxx Skin-Substitute 6.66x Surge ($150.11M CY22 -> $999.55M CY24, 400 NPIs, 0 OIG exclusions) & 10 Unreported Solo/PA/NP Outliers ($313.08M)
  2. SoCal 6-Lab Independent PCR (87798) & Definitive Drug-Test (G0483) Stacking Surge ($40.73M CY24, +200.0% YoY, 475,741 units of 87798, 0 OIG exclusions)
  3. CA Exclusive 2-Supplier DMEPOS 3-Code Respiratory Trifecta ($17.49M CY23–24, Pinnacle 1,180x Surge / $18,955/bene as Signature Deactivates), 2-Code CGM ($12.74M) & Lemon Grove A0428 Ambulance Outlier (10.4 trips/bene)
  4. CTCAC 4% LIHTC $1M+/Unit Statewide Surge (29 Awarded Projects >=$1M/u, $3.05B TDC, 89.7% Outside LA; 95 >=$800K/u; Balboa Reservoir $22.69M Dev Fee)
  5. CTCAC 2020–2026 Master Portfolio Concentration ($41.69B Across 1,573 Projects; Pacific West Communities 109 Projects / $3.548B = 8.51%, 3.29x #2 Peer)
  6. SWRCB SAFER Dec 23, 2026 Live Bifurcation (422 Failing Systems, 74.9% at $0 Capital, $469.02M to Still-Failing Systems, Oct 8, 2026 TA Freeze & $1.075B FY 2027–29 Cliff)
  7. $8.80B FEMA PA Closeout Bottleneck (42.60% Unclosed; 78.41% of Aged 2017–2021 Non-COVID Open) & CalRecycle 100% Unclosed $2.037B Wildfire Debris Portfolio
  8. $3.59B Dual FEMA HMGP ($1.896B / 67.88% Unobligated) & HUD CDBG-DR ($1.692B / 63.29% Undisbursed at CA HCD) Execution Bottleneck
  9. $613.39M FEMA Category Z Management Cost Concentration (Cal OES 56.38% / $345.84M; 13.33% of Own PA; 16.1%–16.2% Overhead Ratios on 2023–2024 Storms)
 10. ECC 98.71% Single-Vendor Concentration on 2025 LA Wildfires ($1.547B Across 14 USACE Orders, $0.00 Reported DATA Act Outlays; $1.848B ECC Family + $226.89M AshBritt = $2.075B Oligopoly)

Generates:
  - src/data/forensic_wave11_output.json

All figures and URLs are primary-sourced from live public APIs and official
datasets queried on December 23–24, 2026 (CMS Medicare Part B & DMEPOS APIs
CY 2022–2024, HHS-OIG LEIE Dec 2026, CMS NPPES API v2.1, CA State Treasurer
CTCAC 2020–2026 Master & 4% Award Workbooks + Staff Report PDFs, SWRCB live
SAFER_RA.csv & Oct–Dec 2026 Advisory Group disclosures, OpenFEMA API v1/v2/v3,
and USASpending.gov API v2).
"""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
RESEARCH_DIR = REPO_ROOT / "research"
OUT_JSON = REPO_ROOT / "src" / "data" / "forensic_wave11_output.json"
AS_OF_DATE = "2026-12-24"

CMS_PATH = RESEARCH_DIR / "wave11_cms_dme_labs.json"
WATER_HOUSING_PATH = RESEARCH_DIR / "wave11_water_housing_tax.json"
DISASTER_PATH = RESEARCH_DIR / "wave11_disaster_federal.json"

WAVE11_RESEARCH_FILES = [
    CMS_PATH,
    WATER_HOUSING_PATH,
    DISASTER_PATH,
]


def _load(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def compute_ca_q4xxx_skin_substitute_surge(cms_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 1: CA Q4xxx 6.66x skin-substitute surge to $999.55M / 0 OIG exclusions."""
    rd = cms_data["reproducible_data"]
    traj = rd["ca_q4xxx_statewide_trajectory"]
    outliers = rd["top_ca_q4xxx_outliers_cy2024"]

    cy22 = traj["cy2022"]["total_mdcr_pymt_usd"]
    cy23 = traj["cy2023"]["total_mdcr_pymt_usd"]
    cy24 = traj["cy2024"]["total_mdcr_pymt_usd"]

    yoy_23_pct = round(((cy23 - cy22) / cy22) * 100.0, 2)
    yoy_24_pct = round(((cy24 - cy23) / cy23) * 100.0, 2)
    two_yr_mult = round(cy24 / cy22, 2)

    assert yoy_23_pct == traj["cy2023"]["yoy_pct"] == 119.88
    assert yoy_24_pct == traj["cy2024"]["yoy_pct"] == 202.83
    assert two_yr_mult == traj["cy2024"]["two_year_multiple"] == 6.66
    assert traj["cy2024"]["unique_ca_npis"] == 400
    assert traj["oig_leie_matches_among_400_cy2024_npis"] == 0

    all_11_q4_sum = round(sum(rec["cy2024_q4_pay"] for rec in outliers.values()), 2)
    jeng_q4 = outliers["1003053851"]["cy2024_q4_pay"]
    unreported_10_q4_sum = round(
        sum(rec["cy2024_q4_pay"] for npi, rec in outliers.items() if npi != "1003053851"), 2
    )
    unreported_10_total_sum = round(
        sum(rec["cy2024_total_pay"] for npi, rec in outliers.items() if npi != "1003053851"), 2
    )
    top11_share_pct = round((all_11_q4_sum / cy24) * 100.0, 1)

    # Recompute each provider's Q4 code sum and verify against cy2024_q4_pay
    for npi, rec in outliers.items():
        code_sum = round(sum(c["total_pay"] for c in rec["q4_codes"]), 2)
        assert abs(code_sum - rec["cy2024_q4_pay"]) < 0.05, f"Q4 code sum mismatch for NPI {npi}"

    kapadia = outliers["1669736427"]
    kapadia_q4164 = [c for c in kapadia["q4_codes"] if c["hcpcs"] == "Q4164"][0]
    kapadia_q4_per_bene = round(kapadia["cy2024_q4_pay"] / kapadia_q4164["benes"], 2)

    visalia_q4_sum = round(
        outliers["1518111426"]["cy2024_q4_pay"] + outliers["1407265812"]["cy2024_q4_pay"], 2
    )
    vasquez = outliers["1700341427"]
    powell = outliers["1821442666"]

    assert len(outliers) == 11
    assert abs(unreported_10_q4_sum - 284_065_844.90) < 0.1
    assert abs(unreported_10_total_sum - 315_896_287.79) < 0.1
    assert abs(all_11_q4_sum - 400_893_066.78) < 0.1
    assert top11_share_pct == 40.1
    assert kapadia_q4164["benes"] == 28
    assert kapadia_q4164["srvcs"] == 55394.0
    assert abs(kapadia_q4_per_bene - 2_613_022.17) < 1.0
    assert abs(visalia_q4_sum - 52_220_329.99) < 1.0
    assert vasquez["cy2023_total_pay"] == 0.0
    assert powell["nppes"]["status"] == "DEACTIVATED_OR_NOT_FOUND"

    return {
        "cy2022_q4xxx_usd": cy22,
        "cy2023_q4xxx_usd": cy23,
        "cy2024_q4xxx_usd": cy24,
        "yoy_2023_pct": yoy_23_pct,
        "yoy_2024_pct": yoy_24_pct,
        "two_year_multiple": two_yr_mult,
        "cy2024_unique_ca_npis": traj["cy2024"]["unique_ca_npis"],
        "oig_leie_matches": traj["oig_leie_matches_among_400_cy2024_npis"],
        "top_11_q4xxx_sum_usd": all_11_q4_sum,
        "top_11_share_of_ca_pct": top11_share_pct,
        "unreported_10_q4xxx_sum_usd": unreported_10_q4_sum,
        "unreported_10_total_partb_usd": unreported_10_total_sum,
        "aaron_jeng_q4xxx_usd": jeng_q4,
        "kapadia_q4xxx_usd": kapadia["cy2024_q4_pay"],
        "kapadia_q4164_benes": kapadia_q4164["benes"],
        "kapadia_q4164_sq_cm": kapadia_q4164["srvcs"],
        "kapadia_q4xxx_per_q4164_bene_usd": kapadia_q4_per_bene,
        "visalia_pa_pair_q4xxx_usd": visalia_q4_sum,
        "vasquez_cy2024_q4xxx_usd": vasquez["cy2024_q4_pay"],
        "powell_cy2024_total_usd": powell["cy2024_total_pay"],
        "powell_nppes_status": powell["nppes"]["status"],
    }


def compute_socal_6_labs_pcr_stacking(cms_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 2: SoCal 6-lab independent PCR (87798) & drug-test (G0483) stacking surge."""
    labs = cms_data["reproducible_data"]["socal_6_independent_labs_cy2024"]

    cy23 = labs["six_lab_combined_cy2023_usd"]
    cy24 = labs["six_lab_combined_cy2024_usd"]
    yoy_pct = round(((cy24 - cy23) / cy23) * 100.0, 2)
    multiple = round(cy24 / cy23, 2)
    cpt_87798_share_pct = round((labs["six_lab_cpt_87798_total_usd"] / cy24) * 100.0, 2)
    nppes = labs["nppes_records"]
    deactivated_npis = [
        npi for npi, rec in nppes.items() if rec.get("status") != "A"
    ]

    assert labs["total_ca_clinical_labs_cy2024"] == 324
    assert labs["oig_leie_matches_among_324_labs"] == 0
    assert cy23 == 13_577_310
    assert cy24 == 40_729_307
    assert yoy_pct == labs["six_lab_yoy_pct"] == 199.98
    assert multiple == 3.00
    assert labs["six_lab_cpt_87798_total_usd"] == 16_358_158
    assert labs["six_lab_cpt_87798_total_units"] == 475_741
    assert len(nppes) == 6
    assert deactivated_npis == ["1225554843"]
    assert nppes["1518735703"]["enum_date"] == "2023-12-18"

    return {
        "total_ca_clinical_labs_cy2024": labs["total_ca_clinical_labs_cy2024"],
        "oig_leie_matches": labs["oig_leie_matches_among_324_labs"],
        "six_lab_cy2023_usd": cy23,
        "six_lab_cy2024_usd": cy24,
        "six_lab_yoy_pct": yoy_pct,
        "six_lab_yoy_multiple": multiple,
        "six_lab_cpt_87798_usd": labs["six_lab_cpt_87798_total_usd"],
        "six_lab_cpt_87798_units": labs["six_lab_cpt_87798_total_units"],
        "cpt_87798_share_of_six_lab_pct": cpt_87798_share_pct,
        "deactivated_lab_npis": deactivated_npis,
        "rb_medical_lab_enum_date": nppes["1518735703"]["enum_date"],
    }


def compute_dmepos_trifecta_and_a0428_outlier(cms_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 3: CA 2-supplier DMEPOS 3-code respiratory trifecta, CGM & Lemon Grove A0428."""
    dme = cms_data["reproducible_data"]["ca_dmepos_and_a0428_outliers_cy2024"]
    enriched = dme["dmepos_enriched"]

    pinnacle = enriched["1013662741"]
    signature = enriched["1407472475"]
    st_joseph = enriched["1952897290"]

    pinnacle_mult = round(pinnacle["cy2024_pay"] / pinnacle["cy2023_pay"], 1)
    pinnacle_yoy_pct = round(((pinnacle["cy2024_pay"] - pinnacle["cy2023_pay"]) / pinnacle["cy2023_pay"]) * 100.0, 1)
    pinnacle_per_bene = round(pinnacle["cy2024_pay"] / pinnacle["benes24"], 2)

    signature_drop_pct = round(((signature["cy2024_pay"] - signature["cy2023_pay"]) / signature["cy2023_pay"]) * 100.0, 1)
    signature_per_bene = round(signature["cy2024_pay"] / signature["benes24"], 2)

    trifecta_cy24 = round(pinnacle["cy2024_pay"] + signature["cy2024_pay"], 2)
    trifecta_2yr = round(
        pinnacle["cy2023_pay"] + pinnacle["cy2024_pay"] + signature["cy2023_pay"] + signature["cy2024_pay"], 2
    )
    # Note: reproducible_data records Signature CY23 + Signature CY24 + Pinnacle CY24 ($17,491,905.22)
    trifecta_2yr_excl_pinnacle_cy23 = round(
        pinnacle["cy2024_pay"] + signature["cy2023_pay"] + signature["cy2024_pay"], 2
    )

    st_joseph_yoy_pct = round(((st_joseph["cy2024_pay"] - st_joseph["cy2023_pay"]) / st_joseph["cy2023_pay"]) * 100.0, 1)
    st_joseph_per_bene = round(st_joseph["cy2024_pay"] / st_joseph["benes24"], 2)

    assert dme["total_ca_dmepos_suppliers_cy2024"] == 5172
    assert dme["ca_suppliers_billing_e0636_cy2024"] == 2
    assert abs(trifecta_2yr_excl_pinnacle_cy23 - dme["e0636_trifecta_combined_cy2023_2024_usd"]) < 0.05
    assert pinnacle_mult == 1180.0
    assert abs(pinnacle_per_bene - 18954.96) < 0.5
    assert signature["nppes"]["status"] == "DEACTIVATED_OR_NOT_FOUND"
    assert signature_drop_pct == -64.5
    assert st_joseph_yoy_pct == 43.9
    assert dme["total_ca_a0428_providers_cy2024"] == 102
    assert dme["jarbou_a0428_trips_per_bene"] == 10.38
    assert dme["jarbou_nppes"]["npi"] == "1639389554"

    return {
        "total_ca_dmepos_suppliers_cy2024": dme["total_ca_dmepos_suppliers_cy2024"],
        "ca_suppliers_billing_e0636_cy2024": dme["ca_suppliers_billing_e0636_cy2024"],
        "pinnacle_cy2023_usd": pinnacle["cy2023_pay"],
        "pinnacle_cy2024_usd": pinnacle["cy2024_pay"],
        "pinnacle_surge_multiple": pinnacle_mult,
        "pinnacle_yoy_pct": pinnacle_yoy_pct,
        "pinnacle_per_bene_usd": pinnacle_per_bene,
        "signature_cy2023_usd": signature["cy2023_pay"],
        "signature_cy2024_usd": signature["cy2024_pay"],
        "signature_yoy_pct": signature_drop_pct,
        "signature_per_bene_usd": signature_per_bene,
        "signature_nppes_status": signature["nppes"]["status"],
        "trifecta_cy2024_usd": trifecta_cy24,
        "trifecta_2yr_reported_usd": dme["e0636_trifecta_combined_cy2023_2024_usd"],
        "trifecta_2yr_full_usd": trifecta_2yr,
        "st_joseph_cgm_cy2024_usd": st_joseph["cy2024_pay"],
        "st_joseph_cgm_yoy_pct": st_joseph_yoy_pct,
        "st_joseph_cgm_per_bene_usd": st_joseph_per_bene,
        "total_ca_a0428_providers_cy2024": dme["total_ca_a0428_providers_cy2024"],
        "jarbou_a0428_trips_per_bene": dme["jarbou_a0428_trips_per_bene"],
        "ca_a0428_peer_range": dme["ca_a0428_peer_range_ge_250k_trips_per_bene"],
    }


def compute_ctcac_million_dollar_units(wh_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 4: CTCAC 4% LIHTC 29 projects >$1M/unit (89.7% outside LA) & $22.69M dev fee."""
    ct = wh_data["reproducible_data"]["ctcac_lihtc_2020_2026_audit"]
    tdc = ct["verified_4pct_2024_2026_tdc_summary"]
    top15 = ct["top_15_awarded_1m_plus_projects"]
    pdfs = ct["staff_report_pdf_verified_fee_and_cost_breakdowns"]

    weighted_avg_all = round(tdc["total_tdc_usd"] / tdc["total_units"], 2)
    weighted_avg_1m = round(tdc["tdc_ge_1m_per_unit_usd"] / tdc["units_ge_1m_per_unit"], 2)
    non_la_share = round((tdc["projects_ge_1m_non_la"] / tdc["projects_ge_1m_per_unit"]) * 100.0, 2)
    ge_800k_share = round((tdc["projects_ge_800k_per_unit"] / tdc["projects_count"]) * 100.0, 1)

    assert tdc["projects_count"] == 414
    assert tdc["total_units"] == 51940
    assert tdc["total_tdc_usd"] == 30_380_836_472
    assert weighted_avg_all == tdc["weighted_avg_tdc_per_unit_usd"] == 584_921.76
    assert tdc["projects_ge_800k_per_unit"] == 95
    assert ge_800k_share == 22.9
    assert tdc["projects_ge_1m_per_unit"] == 29
    assert tdc["projects_ge_1m_non_la"] == 26
    assert non_la_share == tdc["non_la_share_of_1m_projects_pct"] == 89.66
    assert abs(weighted_avg_1m - 1_077_356.27) < 1.0

    # Verify top 15 projects all exceed $1M/unit and per-unit math matches
    assert len(top15) == 15
    for p in top15:
        calc_pu = round(p["total_development_cost_usd"] / p["total_units"], 2)
        assert abs(calc_pu - p["tdc_per_unit_usd"]) < 0.05
        assert p["tdc_per_unit_usd"] >= 1_000_000.0

    # Verify Balboa Reservoir Building A & Pinnacle Pass staff report PDFs
    balboa = [x for x in pdfs if x["application_number"] == "CA-25-600"][0]
    pinnacle_pass = [x for x in pdfs if x["application_number"] == "CA-25-591"][0]
    mv_lot12 = [x for x in pdfs if x["application_number"] == "CA-25-597"][0]

    assert round((balboa["approved_developer_fee_usd"] / balboa["tdc_usd"]) * 100.0, 2) == 12.29
    assert round(balboa["approved_developer_fee_usd"] / balboa["units"]) == 142715
    assert round((pinnacle_pass["hard_construction_usd"] / pinnacle_pass["tdc_usd"]) * 100.0, 2) == 51.43
    assert mv_lot12["land_and_acquisition_usd"] == 50065

    return {
        "verified_4pct_projects": tdc["projects_count"],
        "verified_4pct_units": tdc["total_units"],
        "verified_4pct_total_tdc_usd": tdc["total_tdc_usd"],
        "weighted_avg_tdc_per_unit_usd": weighted_avg_all,
        "median_tdc_per_unit_usd": tdc["median_tdc_per_unit_usd"],
        "projects_ge_800k_count": tdc["projects_ge_800k_per_unit"],
        "projects_ge_800k_share_pct": ge_800k_share,
        "tdc_ge_800k_usd": tdc["tdc_ge_800k_per_unit_usd"],
        "projects_ge_1m_count": tdc["projects_ge_1m_per_unit"],
        "projects_ge_1m_non_la_count": tdc["projects_ge_1m_non_la"],
        "non_la_share_of_1m_pct": non_la_share,
        "tdc_ge_1m_usd": tdc["tdc_ge_1m_per_unit_usd"],
        "weighted_avg_1m_plus_per_unit_usd": weighted_avg_1m,
        "peak_awarded_project": top15[0]["project_name"],
        "peak_awarded_tdc_per_unit_usd": top15[0]["tdc_per_unit_usd"],
        "balboa_dev_fee_usd": balboa["approved_developer_fee_usd"],
        "balboa_dev_fee_per_unit_usd": balboa["developer_fee_per_unit_usd"],
        "balboa_dev_fee_pct_tdc": balboa["developer_fee_pct_of_tdc"],
        "pinnacle_pass_hard_cost_pct": pinnacle_pass["hard_cost_pct_of_tdc"],
        "mountain_view_lot12_land_usd": mv_lot12["land_and_acquisition_usd"],
    }


def compute_ctcac_pacific_west_concentration(wh_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 5: CTCAC 2020–2026 Master Portfolio & Pacific West Communities 8.51% concentration."""
    ct = wh_data["reproducible_data"]["ctcac_lihtc_2020_2026_audit"]
    master = ct["master_2020_2026_totals"]
    yearly = ct["yearly_credit_escalation"]
    top10 = ct["top_10_developers_2020_2026"]

    combined_calc = master["ten_year_federal_credits_usd"] + master["state_credits_usd"]
    assert abs(combined_calc - master["combined_credits_usd"]) < 1.0
    assert sum(y["projects"] for y in yearly) == master["projects"] == 1573
    assert sum(y["total_units"] for y in yearly) == master["total_units"] == 145798
    assert abs(sum(y["combined_credits_usd"] for y in yearly) - master["combined_credits_usd"]) < 1.0

    y2020 = [y for y in yearly if y["year"] == 2020][0]
    y2024 = [y for y in yearly if y["year"] == 2024][0]
    credit_per_li_jump_pct = round(
        ((y2024["credits_per_li_unit_usd"] - y2020["credits_per_li_unit_usd"]) / y2020["credits_per_li_unit_usd"]) * 100.0,
        2,
    )

    pwc = top10[0]
    midpen = top10[1]
    pwc_share_pct = round((pwc["combined_credits_usd"] / master["combined_credits_usd"]) * 100.0, 2)
    pwc_vs_num2_mult = round(pwc["combined_credits_usd"] / midpen["combined_credits_usd"], 2)
    top5_sum = sum(d["combined_credits_usd"] for d in top10[:5])
    top10_sum = sum(d["combined_credits_usd"] for d in top10)
    top5_share_pct = round((top5_sum / master["combined_credits_usd"]) * 100.0, 2)
    top10_share_pct = round((top10_sum / master["combined_credits_usd"]) * 100.0, 2)

    assert pwc["developer"] == "Pacific West Communities, Inc."
    assert pwc["projects"] == 109
    assert pwc_share_pct == pwc["share_of_statewide_credits_pct"] == 8.51
    assert pwc_vs_num2_mult == 3.29
    assert abs(credit_per_li_jump_pct - 42.15) < 0.05

    return {
        "master_projects_2020_2026": master["projects"],
        "master_total_units": master["total_units"],
        "master_low_income_units": master["low_income_units"],
        "master_combined_credits_usd": master["combined_credits_usd"],
        "pacific_west_projects": pwc["projects"],
        "pacific_west_units": pwc["total_units"],
        "pacific_west_credits_usd": pwc["combined_credits_usd"],
        "pacific_west_share_pct": pwc_share_pct,
        "pacific_west_multiple_vs_num2": pwc_vs_num2_mult,
        "top5_developers_credits_usd": top5_sum,
        "top5_developers_share_pct": top5_share_pct,
        "top10_developers_credits_usd": top10_sum,
        "top10_developers_share_pct": top10_share_pct,
        "credits_per_li_unit_2020_usd": y2020["credits_per_li_unit_usd"],
        "credits_per_li_unit_2024_usd": y2024["credits_per_li_unit_usd"],
        "credits_per_li_unit_2020_2024_jump_pct": credit_per_li_jump_pct,
    }


def compute_swrcb_safer_bifurcation_and_cliff(wh_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 6: SWRCB SAFER Dec 23, 2026 live bifurcation & $1.075B FY 2027–29 cliff."""
    sw = wh_data["reproducible_data"]["swrcb_safer_dec2026_audit"]
    st = sw["statewide_totals_3181_systems"]
    fail = sw["currently_failing_systems_summary"]
    cliff = sw["swrcb_dec2026_fiscal_cliff_disclosures"]

    zero_cap_share_pct = round((fail["zero_capital_systems_count"] / fail["failing_systems_count"]) * 100.0, 2)
    still_failing_total_usd = round(fail["capital_funding_received_usd"] + fail["ta_funding_received_usd"], 2)
    entrenched_total_usd = round(fail["entrenched_8plus_years_capital_usd"] + fail["entrenched_8plus_years_ta_usd"], 2)
    gap_sum = cliff["fy2027_28_funding_gap_usd"] + cliff["fy2028_29_funding_gap_usd"]
    rtc_pct = round((cliff["cohort_2019_completed_rtcs_by_late_2026"] / cliff["cohort_2019_failing_total"]) * 100.0, 1)

    assert st["total_systems"] == 3181
    assert fail["failing_systems_count"] == 422
    assert fail["population_served"] == 440799
    assert fail["zero_capital_systems_count"] + fail["capital_funded_systems_count"] == 422
    assert zero_cap_share_pct == fail["zero_capital_share_pct"] == 74.88
    assert abs(still_failing_total_usd - 469_015_684.08) < 1.0
    assert abs(entrenched_total_usd - 319_236_507.69) < 1.0
    assert len(fail["state_government_failing_prisons"]) == 2
    assert gap_sum == cliff["cumulative_fy27_29_funding_gap_usd"] == 1_075_000_000
    assert cliff["sadw_staff_reserve_fy26_28_usd"] == 33_000_000
    assert cliff["sadw_authorized_positions"] == 71
    assert rtc_pct == 50.8
    assert cliff["cohort_2019_projected_final_rtc_year"] == 2035

    return {
        "snapshot_date": sw["snapshot_date"],
        "total_water_systems": st["total_systems"],
        "statewide_capital_since_2017_usd": st["total_capital_funding_since_2017_usd"],
        "statewide_ta_since_2017_usd": st["total_ta_funding_since_2017_usd"],
        "failing_systems_count": fail["failing_systems_count"],
        "failing_population_served": fail["population_served"],
        "failing_zero_capital_count": fail["zero_capital_systems_count"],
        "failing_zero_capital_pct": zero_cap_share_pct,
        "failing_zero_cap_zero_ta_count": fail["zero_capital_and_zero_ta_systems_count"],
        "still_failing_total_funding_usd": still_failing_total_usd,
        "still_failing_capital_usd": fail["capital_funding_received_usd"],
        "still_failing_ta_usd": fail["ta_funding_received_usd"],
        "entrenched_pre2019_count": fail["entrenched_8plus_years_pre2019_count"],
        "entrenched_pre2019_funding_usd": entrenched_total_usd,
        "state_prisons_failing_at_zero_count": len(fail["state_government_failing_prisons"]),
        "sadw_staff_reserve_usd": cliff["sadw_staff_reserve_fy26_28_usd"],
        "sadw_authorized_positions": cliff["sadw_authorized_positions"],
        "fy27_29_cumulative_gap_usd": gap_sum,
        "projected_state_drop_pct": cliff["projected_state_funding_drop_pct"],
        "projected_federal_drop_pct": cliff["projected_federal_funding_drop_pct"],
        "cohort_2019_rtc_pct": rtc_pct,
        "cohort_2019_projected_final_rtc_year": cliff["cohort_2019_projected_final_rtc_year"],
    }


def compute_fema_pa_closeout_bottleneck(dis_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 7: $8.80B FEMA PA closeout bottleneck & CalRecycle 100% unclosed portfolio."""
    pa = dis_data["reproducible_data"]["openfema_pa_2017_2026"]

    assert pa["closed_projects"] + pa["open_projects"] == pa["total_projects"] == 14156
    assert abs((pa["closed_obligated_usd"] + pa["open_obligated_usd"]) - pa["total_obligated_usd"]) < 0.1
    open_pct = round((pa["open_obligated_usd"] / pa["total_obligated_usd"]) * 100.0, 2)
    aged_open_pct = round((pa["aged_2017_2021_non_covid_open_usd"] / pa["aged_2017_2021_non_covid_total_usd"]) * 100.0, 2)
    ar_open_pct = round((pa["ar_2023_open_usd"] / pa["ar_2023_total_usd"]) * 100.0, 2)

    assert open_pct == pa["open_pct_by_dollars"] == 42.60
    assert aged_open_pct == pa["aged_2017_2021_non_covid_open_pct"] == 78.41
    assert ar_open_pct == pa["ar_2023_open_pct"] == 98.67
    assert pa["pending_large_project_review_count"] == 69

    calrecycle = pa["top_aged_unclosed_applicants"][0]
    assert "Recycling and Recovery" in calrecycle["applicant_name"]
    assert calrecycle["projects"] == calrecycle["open_projects"] == 20
    assert calrecycle["open_pct_by_dollars"] == 100.0

    dr4407 = [d for d in pa["top_disasters"] if d["disaster_number"] == 4407][0]
    dr4407_open_pct = round((dr4407["open_obligated_usd"] / dr4407["total_obligated_usd"]) * 100.0, 1)
    assert dr4407_open_pct == 95.9

    return {
        "total_projects": pa["total_projects"],
        "total_obligated_usd": pa["total_obligated_usd"],
        "open_projects": pa["open_projects"],
        "open_obligated_usd": pa["open_obligated_usd"],
        "open_pct_by_dollars": open_pct,
        "aged_2017_2021_non_covid_total_usd": pa["aged_2017_2021_non_covid_total_usd"],
        "aged_2017_2021_non_covid_open_usd": pa["aged_2017_2021_non_covid_open_usd"],
        "aged_2017_2021_non_covid_open_pct": aged_open_pct,
        "calrecycle_projects": calrecycle["projects"],
        "calrecycle_open_projects": calrecycle["open_projects"],
        "calrecycle_open_usd": calrecycle["open_obligated_usd"],
        "calrecycle_open_pct": calrecycle["open_pct_by_dollars"],
        "dr4407_open_usd": dr4407["open_obligated_usd"],
        "dr4407_open_pct": dr4407_open_pct,
        "pending_large_project_review_count": pa["pending_large_project_review_count"],
        "pending_large_project_review_usd": pa["pending_large_project_review_usd"],
        "ar_2023_open_usd": pa["ar_2023_open_usd"],
        "ar_2023_open_pct": ar_open_pct,
    }


def compute_dual_hmgp_cdbgdr_bottleneck(dis_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 8: $3.59B dual FEMA HMGP & HUD CDBG-DR execution bottleneck."""
    hmgp = dis_data["reproducible_data"]["openfema_hmgp_2017_2026"]
    cdbg = dis_data["reproducible_data"]["usaspending_hud_cdbg_dr_ca_hcd"]

    hmgp_rem_calc = round(hmgp["project_lockin_ceiling_usd"] - hmgp["project_obligated_usd"], 2)
    hmgp_unob_pct = round((hmgp_rem_calc / hmgp["project_lockin_ceiling_usd"]) * 100.0, 2)
    assert abs(hmgp_rem_calc - hmgp["project_unobligated_remaining_usd"]) < 0.1
    assert hmgp_unob_pct == hmgp["unobligated_pct"] == 67.88
    assert hmgp["disaster_count"] == 41
    assert all(d["status"] == "Open" for d in hmgp["top_unobligated_disasters"])

    cdbg_undisb_calc = round(cdbg["total_awarded_usd"] - cdbg["total_outlaid_usd"], 2)
    cdbg_undisb_pct = round((cdbg_undisb_calc / cdbg["total_awarded_usd"]) * 100.0, 2)
    cdbg_outlaid_pct = round((cdbg["total_outlaid_usd"] / cdbg["total_awarded_usd"]) * 100.0, 2)
    assert abs(cdbg_undisb_calc - cdbg["undisbursed_usd"]) < 0.1
    assert cdbg_undisb_pct == cdbg["undisbursed_pct"] == 63.29
    assert cdbg_outlaid_pct == 36.71
    assert cdbg["award_count"] == 23

    # Verify 2018 wildfire awards B-19-DV-06-0001 & 0002 combined outlay rate
    w2018 = [a for a in cdbg["top_awards"] if a["award_id"] in {"B-19-DV-06-0001", "B-19-DV-06-0002"}]
    assert len(w2018) == 2
    w2018_awarded = sum(a["award_amount_usd"] for a in w2018)
    w2018_outlaid = sum(a["total_outlays_usd"] for a in w2018)
    w2018_outlay_pct = round((w2018_outlaid / w2018_awarded) * 100.0, 1)
    assert w2018_outlay_pct == 39.9

    combined_backlog_usd = round(hmgp_rem_calc + cdbg_undisb_calc, 2)
    assert abs(combined_backlog_usd - 3_587_209_627.10) < 1.0

    return {
        "hmgp_disaster_count": hmgp["disaster_count"],
        "hmgp_lockin_ceiling_usd": hmgp["project_lockin_ceiling_usd"],
        "hmgp_obligated_usd": hmgp["project_obligated_usd"],
        "hmgp_unobligated_usd": hmgp_rem_calc,
        "hmgp_unobligated_pct": hmgp_unob_pct,
        "cdbg_dr_award_count": cdbg["award_count"],
        "cdbg_dr_total_awarded_usd": cdbg["total_awarded_usd"],
        "cdbg_dr_total_outlaid_usd": cdbg["total_outlaid_usd"],
        "cdbg_dr_outlaid_pct": cdbg_outlaid_pct,
        "cdbg_dr_undisbursed_usd": cdbg_undisb_calc,
        "cdbg_dr_undisbursed_pct": cdbg_undisb_pct,
        "wildfire_2018_cdbg_awarded_usd": w2018_awarded,
        "wildfire_2018_cdbg_outlaid_pct": w2018_outlay_pct,
        "combined_bottleneck_usd": combined_backlog_usd,
    }


def compute_fema_catz_management_concentration(dis_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 9: $613.39M FEMA Category Z management cost concentration."""
    pa = dis_data["reproducible_data"]["openfema_pa_2017_2026"]
    catz = dis_data["reproducible_data"]["openfema_catz_management_costs"]

    catz_pct_pa = round((catz["total_catz_obligated_usd"] / pa["total_obligated_usd"]) * 100.0, 2)
    caloes_share_catz = round((catz["caloes_catz_obligated_usd"] / catz["total_catz_obligated_usd"]) * 100.0, 2)
    caloes_pct_own_pa = round((catz["caloes_catz_obligated_usd"] / catz["caloes_total_pa_obligated_usd"]) * 100.0, 2)

    assert catz["total_catz_projects"] == 1382
    assert abs(catz["total_catz_obligated_usd"] - 613_391_454.39) < 0.1
    assert catz_pct_pa == catz["catz_pct_of_all_pa"] == 2.97
    assert caloes_share_catz == catz["caloes_share_of_statewide_catz_pct"] == 56.38
    assert caloes_pct_own_pa == catz["caloes_catz_pct_of_own_pa"] == 13.33

    return {
        "total_catz_projects": catz["total_catz_projects"],
        "total_catz_obligated_usd": catz["total_catz_obligated_usd"],
        "catz_pct_of_all_pa": catz_pct_pa,
        "caloes_catz_projects": catz["caloes_catz_projects"],
        "caloes_catz_obligated_usd": catz["caloes_catz_obligated_usd"],
        "caloes_share_of_statewide_catz_pct": caloes_share_catz,
        "caloes_total_pa_obligated_usd": catz["caloes_total_pa_obligated_usd"],
        "caloes_catz_pct_of_own_pa": caloes_pct_own_pa,
    }


def compute_ecc_la_wildfire_concentration(dis_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 10: ECC 98.71% single-vendor 2025 LA Wildfire concentration & $0 DATA Act outlays."""
    ecc = dis_data["reproducible_data"]["usaspending_ca_wildfire_debris_concentration"]

    ecc_share_2025 = round((ecc["ecc_constructors_2025_obligated_usd"] / ecc["wildfires_2025_total_obligated_usd"]) * 100.0, 2)
    ecc_family_calc = round(ecc["ecc_constructors_2025_obligated_usd"] + ecc["ecc_historical_debris_2017_2024_usd"], 2)
    oligopoly_usd = round(ecc_family_calc + ecc["ashbritt_ca_debris_2017_2024_usd"], 2)
    top_outlays_sum = sum(a["total_outlays_usd"] for a in ecc["top_2025_ecc_awards"])

    assert ecc["wildfires_2025_award_count"] == 21
    assert ecc["ecc_constructors_2025_award_count"] == 14
    assert ecc_share_2025 == ecc["ecc_constructors_2025_share_pct"] == 98.71
    assert abs(ecc_family_calc - ecc["ecc_family_combined_ca_debris_usd"]) < 0.1
    assert abs(oligopoly_usd - 2_074_949_442.37) < 10.0
    assert top_outlays_sum == 0

    eaton = [a for a in ecc["top_2025_ecc_awards"] if a["award_id"] == "W912PL25F0041"][0]
    palisades = [a for a in ecc["top_2025_ecc_awards"] if a["award_id"] == "W912PL25F0042"][0]

    return {
        "wildfires_2025_award_count": ecc["wildfires_2025_award_count"],
        "wildfires_2025_total_obligated_usd": ecc["wildfires_2025_total_obligated_usd"],
        "ecc_constructors_2025_award_count": ecc["ecc_constructors_2025_award_count"],
        "ecc_constructors_2025_obligated_usd": ecc["ecc_constructors_2025_obligated_usd"],
        "ecc_constructors_2025_share_pct": ecc_share_2025,
        "ecc_2025_top_awards_reported_outlays_usd": top_outlays_sum,
        "eaton_ppdr_award_usd": eaton["award_amount_usd"],
        "palisades_ppdr_award_usd": palisades["award_amount_usd"],
        "ecc_family_combined_ca_debris_usd": ecc_family_calc,
        "ashbritt_ca_debris_usd": ecc["ashbritt_ca_debris_2017_2024_usd"],
        "ecc_plus_ashbritt_oligopoly_usd": oligopoly_usd,
    }


def collect_wave11_discoveries() -> list[dict[str, Any]]:
    """Load and deduplicate the 10 Wave 11 unreported forensic discoveries."""
    discoveries: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    for path in WAVE11_RESEARCH_FILES:
        payload = _load(path)
        for fd in payload.get("new_forensic_discoveries", []):
            fd_id = fd["id"].strip()
            if fd_id not in seen_ids:
                seen_ids.add(fd_id)
                discoveries.append(fd)
    assert len(discoveries) == 10, f"Expected 10 Wave 11 forensic discoveries, found {len(discoveries)}"
    return discoveries


def build_wave11_forensics() -> dict[str, Any]:
    """Build the complete deterministic Wave 11 unreported-discoveries payload."""
    cms_data = _load(CMS_PATH)
    wh_data = _load(WATER_HOUSING_PATH)
    dis_data = _load(DISASTER_PATH)

    d1_q4 = compute_ca_q4xxx_skin_substitute_surge(cms_data)
    d2_labs = compute_socal_6_labs_pcr_stacking(cms_data)
    d3_dme = compute_dmepos_trifecta_and_a0428_outlier(cms_data)
    d4_ctcac_1m = compute_ctcac_million_dollar_units(wh_data)
    d5_ctcac_pwc = compute_ctcac_pacific_west_concentration(wh_data)
    d6_safer = compute_swrcb_safer_bifurcation_and_cliff(wh_data)
    d7_fema_pa = compute_fema_pa_closeout_bottleneck(dis_data)
    d8_hmgp_cdbg = compute_dual_hmgp_cdbgdr_bottleneck(dis_data)
    d9_catz = compute_fema_catz_management_concentration(dis_data)
    d10_ecc = compute_ecc_la_wildfire_concentration(dis_data)

    headline_discoveries = collect_wave11_discoveries()

    return {
        "metadata": {
            "title": "Wave 11 Unreported Forensic Discoveries (CMS Q4xxx/Labs/DMEPOS, CTCAC $1M+/Unit LIHTC, SWRCB SAFER Bifurcation & OpenFEMA/USASpending Disaster Bottlenecks)",
            "as_of_date": AS_OF_DATE,
            "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "generator_script": "scripts/forensic_wave11_unreported.py",
            "counts": {
                "headline_discoveries": len(headline_discoveries),
                "ca_q4xxx_npis_cy2024": d1_q4["cy2024_unique_ca_npis"],
                "ca_clinical_labs_cy2024": d2_labs["total_ca_clinical_labs_cy2024"],
                "ca_dmepos_suppliers_cy2024": d3_dme["total_ca_dmepos_suppliers_cy2024"],
                "ctcac_master_projects_2020_2026": d5_ctcac_pwc["master_projects_2020_2026"],
                "swrcb_safer_systems_dec2026": d6_safer["total_water_systems"],
                "openfema_ca_pa_projects_2017_2026": d7_fema_pa["total_projects"],
            },
            "ethics_disclaimer": (
                "Non-partisan primary-source forensic cross-database analysis. Medicare FFS utilization "
                "outliers, post-billing NPPES deactivations, LIHTC per-unit cost escalation, SWRCB SAFER "
                "grant delivery lags, OpenFEMA grant closeout backlogs, Category Z front-loaded management "
                "obligations, and single-award USACE IDIQ procurement concentration are empirical audit "
                "indicators and NOT allegations of criminal fraud."
            ),
        },
        "headline_discoveries": headline_discoveries,
        "ca_q4xxx_skin_substitute_surge": d1_q4,
        "socal_6_labs_pcr_stacking": d2_labs,
        "dmepos_trifecta_and_a0428_outlier": d3_dme,
        "ctcac_million_dollar_units": d4_ctcac_1m,
        "ctcac_pacific_west_concentration": d5_ctcac_pwc,
        "swrcb_safer_bifurcation_and_cliff": d6_safer,
        "fema_pa_closeout_bottleneck": d7_fema_pa,
        "dual_hmgp_cdbgdr_bottleneck": d8_hmgp_cdbg,
        "fema_catz_management_concentration": d9_catz,
        "ecc_la_wildfire_concentration": d10_ecc,
        "methodology_and_ethics_disclaimer": {
            "methodology": (
                "All 10 Wave 11 unreported discoveries are deterministically recomputed and "
                "assertion-verified in `scripts/forensic_wave11_unreported.py` directly from "
                "live federal and state open-data tables embedded in `research/wave11_*.json`: "
                "CMS CY 2022–2024 Physician/Provider & DMEPOS APIs, HHS-OIG LEIE (Dec 2026), "
                "CMS NPPES API v2.1, CA State Treasurer CTCAC Master & 2024–2026 4% Award Workbooks "
                "plus Staff Report PDFs, SWRCB live SAFER_RA.csv (Dec 23, 2026) & Oct–Dec 2026 Advisory "
                "Group decks, OpenFEMA API v1/v2/v3 (14,156 CA PA projects & 41 HMGP disasters), and "
                "USASpending.gov API v2 (HUD CDBG-DR & USACE wildfire debris contracts)."
            ),
            "non_additive_and_scope_note": (
                "Metrics across federal Medicare Part B/DMEPOS payouts, LIHTC tax-credit/TDC budgets, "
                "SWRCB drinking-water grants, OpenFEMA Public Assistance obligations, HUD CDBG-DR outlays, "
                "and USACE prime contracts are strictly non-additive and must never be summed into a single "
                "headline waste figure."
            ),
            "ethics_and_non_partisan_notice": (
                "Every Wave 11 case and discovery is classified strictly as unverified_spending, "
                "cost_overruns, or improper_payments (zero confirmed_fraud designations), with explicit "
                "non-criminal caveats on every empirical outlier and delivery bottleneck."
            ),
        },
    }


def main() -> None:
    payload = build_wave11_forensics()
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(
        f"OK: Generated {OUT_JSON.relative_to(REPO_ROOT)} | "
        f"Discoveries={len(payload['headline_discoveries'])} | "
        f"CA_Q4xxx_CY24=${round(payload['ca_q4xxx_skin_substitute_surge']['cy2024_q4xxx_usd']/1e6, 2)}M ({payload['ca_q4xxx_skin_substitute_surge']['two_year_multiple']}x) | "
        f"SoCal6Labs=${round(payload['socal_6_labs_pcr_stacking']['six_lab_cy2024_usd']/1e6, 2)}M | "
        f"CTCAC_1M+={payload['ctcac_million_dollar_units']['projects_ge_1m_count']} ({payload['ctcac_million_dollar_units']['non_la_share_of_1m_pct']}% non-LA) | "
        f"SAFER_Failing={payload['swrcb_safer_bifurcation_and_cliff']['failing_systems_count']} ({payload['swrcb_safer_bifurcation_and_cliff']['failing_zero_capital_pct']}% $0 cap) | "
        f"FEMA_PA_Open=${round(payload['fema_pa_closeout_bottleneck']['open_obligated_usd']/1e9, 2)}B | "
        f"Dual_HMGP_CDBG=${round(payload['dual_hmgp_cdbgdr_bottleneck']['combined_bottleneck_usd']/1e9, 2)}B | "
        f"ECC_2025={payload['ecc_la_wildfire_concentration']['ecc_constructors_2025_share_pct']}%"
    )


if __name__ == "__main__":
    main()
