#!/usr/bin/env python3
"""
Reproducible Forensic Wave 10 Breakthrough Discoveries Script (2012–2026):
Programmatically recomputes and assertion-verifies all 13 Wave 10 breakthrough
unreported discoveries directly from the 4 Wave 10 research JSON files'
`reproducible_data` tables:

  1. Nov–Dec 2026 HHS-OIG CA Hospice Exclusion Surge (132 = 91.7% of U.S.) & $1.481B Vanishing Wave
  2. Non-LA Border-County Mega-Clusters (Montclair $28.86M, Simi Valley $12.58M) & LA HHA Clusters
  3. Unreported $9.12M OIG-Excluded Temecula DMEPOS Biller (NPI 1063294221)
  4. 483-City FY 2024–25 Retirement Inversion & 97.1% CSA High-Risk Blind Spot ($66.20B)
  5. 9-for-9 Chronic Actuarial Underfunders (UCRP $5.543B, JRS I $1.459B, Golden Gate Transit $29.52M)
  6. Rural County & Transit Operator FY 2024–25 OPEB-Driven Inversion ($74.56B)
  7. Live 2025–26 Non-Fire/Non-Sheriff Municipal Overtime Multipliers (LADWP 3.55x, LAWA 2.04x, SF 2.06x)
  8. 39.00x SCPRS $250K Statutory-Cap Cliff & 16× $249,999 CCHCS Same-Day Split ($4.00M)
  9. K–12 School Bond Small-Tranche COI Fee Extraction (161 GO Bonds ≥5% COI, $29.26M)
 10. Post-AB 182 Capital Appreciation Bonds ($10.99B / 213 Issues) & ACTA $48.10M COI Outliers
 11. Marsell Wellness Center ($101.99M HHS ORR Cumulative / $33.56M FY25) on $1-Asset Sole 990-EZ
 12. Pacific Clinics Head Start ($14.49M Post-Revocation Grants After IRS Auto-Revocation)
 13. Rural Wildfire Micro-Conduits ($36.69M USFS; Siskiyou FSC 6-Yr $0 Payroll & -$225K Insolvency) & CMSF +385.4% Officer Pay Jump

Generates:
  - src/data/forensic_wave10_output.json

All figures and URLs are primary-sourced from live public APIs and official datasets
queried on December 24, 2026 (CMS Hospice/HHA/DMEPOS APIs, HHS-OIG LEIE Dec 10, 2026,
CMS NPPES API v2.1, CA SCO ByTheNumbers Socrata APIs Dec 2026, LA Controller & DataSF
Payroll APIs, DGS SCPRS Open Data CSV, CA State Treasurer CDIAC DebtWatch API,
USASpending.gov API v2, ProPublica Nonprofit Explorer API v2, and IRS Auto-Revocation DB).
"""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
RESEARCH_DIR = REPO_ROOT / "research"
OUT_JSON = REPO_ROOT / "src" / "data" / "forensic_wave10_output.json"
AS_OF_DATE = "2026-12-24"

HEALTHCARE_PATH = RESEARCH_DIR / "wave10_healthcare_billing.json"
PAYROLL_PATH = RESEARCH_DIR / "wave10_payroll_pensions.json"
PROCUREMENT_PATH = RESEARCH_DIR / "wave10_procurement_anomalies.json"
NONPROFIT_PATH = RESEARCH_DIR / "wave10_nonprofit_shells.json"

WAVE10_RESEARCH_FILES = [
    HEALTHCARE_PATH,
    PAYROLL_PATH,
    PROCUREMENT_PATH,
    NONPROFIT_PATH,
]


def _load(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def compute_hospice_oig_surge_and_vanishing_wave(hc_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 1: Nov–Dec 2026 HHS-OIG CA Hospice Exclusion Surge & $1.481B Vanishing Wave."""
    rd = hc_data["reproducible_data"]
    att = rd["attrition_summary_2024_vs_oct2026"]
    oig = rd["oig_leie_2026_hospice_surge"]
    cap = rd["fy2024_hospice_cap_proxy_analysis"]

    hospice_vanished_pct = round((att["ca_hospice_vanished_count"] / att["ca_hospice_fy2024_billing_count"]) * 100.0, 1)
    hospice_spend_share_pct = round(
        (att["ca_hospice_vanished_fy2024_medicare_usd"] / att["ca_hospice_fy2024_total_medicare_usd"]) * 100.0, 1
    )
    pay_per_bene_premium_pct = round(
        ((att["ca_hospice_vanished_avg_pay_per_bene_usd"] - att["ca_hospice_survivor_avg_pay_per_bene_usd"])
         / att["ca_hospice_survivor_avg_pay_per_bene_usd"]) * 100.0, 1
    )
    days_per_bene_premium_pct = round(
        ((att["ca_hospice_vanished_avg_days_per_bene"] - att["ca_hospice_survivor_avg_days_per_bene"])
         / att["ca_hospice_survivor_avg_days_per_bene"]) * 100.0, 1
    )
    combined_vanished_agencies = att["ca_hospice_vanished_count"] + att["ca_hha_vanished_count"]
    combined_vanished_usd = att["ca_hospice_vanished_fy2024_medicare_usd"] + att["ca_hha_vanished_cy2024_medicare_usd"]

    by_year = oig["ca_hospice_exclusions_by_year"]
    by_month = oig["ca_hospice_exclusions_2026_by_month"]
    excl_2026 = by_year["2026"]
    excl_2025 = by_year["2025"]
    nov_dec_2026 = by_month["2026-11"] + by_month["2026-12"]
    ca_share_us_pct = round((excl_2026 / oig["us_total_hospice_exclusions_2026"]) * 100.0, 1)
    surge_multiple = round(excl_2026 / excl_2025, 1)

    nppes = oig["nppes_active_gap_2024_2026_ca_orgs"]
    nppes_active_pct = round((nppes["still_active_in_nppes"] / nppes["total_tested"]) * 100.0, 1)

    assert hospice_vanished_pct == 50.1
    assert hospice_spend_share_pct == 28.9
    assert pay_per_bene_premium_pct == 28.4
    assert days_per_bene_premium_pct == 41.7
    assert combined_vanished_agencies == 1151
    assert combined_vanished_usd == 1_480_769_221.0
    assert excl_2026 == 132
    assert sum(by_month.values()) == 132
    assert nov_dec_2026 == 121
    assert ca_share_us_pct == 91.7
    assert surge_multiple == 26.4
    assert nppes_active_pct == 98.6
    assert nppes["still_in_oct2026_cms_ffs"] == 0
    assert cap["still_active_oct2026_over_cap_count"] == 43
    assert cap["vanished_over_cap_count"] + cap["still_active_oct2026_over_cap_count"] == cap["total_ca_hospices_over_cap"] == 170
    assert abs((cap["vanished_over_cap_excess_usd"] + cap["still_active_oct2026_over_cap_excess_usd"]) - cap["total_cap_proxy_excess_usd"]) < 1.0

    top_active = cap["top_12_still_active_cap_outliers"][0]
    assert top_active["ccn"] == "B31505"
    assert round(top_active["fy2024_medicare_payment_usd"] / top_active["fy2024_beneficiaries"], 2) == top_active["fy2024_pay_per_beneficiary_usd"]

    return {
        "ca_hospice_exclusions_2026": excl_2026,
        "ca_hospice_exclusions_2025": excl_2025,
        "ca_hospice_surge_multiple_vs_2025": surge_multiple,
        "nov_dec_2026_batch_exclusions": nov_dec_2026,
        "us_total_hospice_exclusions_2026": oig["us_total_hospice_exclusions_2026"],
        "ca_share_of_us_2026_pct": ca_share_us_pct,
        "matched_fy2024_excluded_hospices": oig["matched_fy2024_billing_hospices_count"],
        "matched_fy2024_excluded_payout_usd": oig["matched_fy2024_medicare_payout_usd"],
        "vanished_hospices_count": att["ca_hospice_vanished_count"],
        "vanished_hospices_pct": hospice_vanished_pct,
        "vanished_hospices_fy2024_usd": att["ca_hospice_vanished_fy2024_medicare_usd"],
        "vanished_hospices_spend_share_pct": hospice_spend_share_pct,
        "vanished_pay_per_bene_premium_pct": pay_per_bene_premium_pct,
        "vanished_days_per_bene_premium_pct": days_per_bene_premium_pct,
        "vanished_hhas_count": att["ca_hha_vanished_count"],
        "vanished_hhas_cy2024_usd": att["ca_hha_vanished_cy2024_medicare_usd"],
        "combined_vanished_agencies": combined_vanished_agencies,
        "combined_vanished_2024_usd": combined_vanished_usd,
        "nppes_tested_orgs": nppes["total_tested"],
        "nppes_still_active_orgs": nppes["still_active_in_nppes"],
        "nppes_still_active_pct": nppes_active_pct,
        "still_active_oct2026_over_cap_count": cap["still_active_oct2026_over_cap_count"],
        "still_active_oct2026_over_cap_pay_usd": cap["still_active_oct2026_over_cap_fy2024_pay_usd"],
        "still_active_oct2026_over_cap_excess_usd": cap["still_active_oct2026_over_cap_excess_usd"],
        "top_active_cap_outlier": top_active,
    }


def compute_border_county_and_hha_clusters(hc_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 2: Non-LA Montclair/Simi Valley Border-County Mega-Clusters & LA HHA Clusters."""
    bc = hc_data["reproducible_data"]["border_county_and_la_hha_clusters_oct2026"]

    m4959 = bc["montclair_4959_palo_verde_st"]
    m5050 = bc["montclair_5050_palo_verde_st"]
    s5924 = bc["simi_valley_5924_e_los_angeles_ave"]
    s2139 = bc["simi_valley_2139_tapo_st"]
    la_hha = bc["top_la_county_hha_mega_buildings_oct2026"]

    m4959_sum = sum(a["pay_2024_usd"] for a in m4959["agencies"])
    m5050_sum = sum(a["pay_2024_usd"] for a in m5050["agencies"])
    s5924_sum = sum(a["pay_2024_usd"] for a in s5924["agencies"])
    s2139_sum = sum(a["pay_2024_usd"] for a in s2139["agencies"])

    montclair_total_usd = m4959_sum + m5050_sum
    montclair_agencies = len(m4959["agencies"]) + len(m5050["agencies"])
    simi_total_usd = s5924_sum + s2139_sum
    simi_agencies = len(s5924["agencies"]) + len(s2139["agencies"])
    border_total_usd = montclair_total_usd + simi_total_usd
    border_agencies = montclair_agencies + simi_agencies

    la_hha_total_usd = sum(b["pay_2024_usd"] for b in la_hha)
    la_hha_total_npis = sum(b["total_npis"] for b in la_hha)
    combined_all_usd = border_total_usd + la_hha_total_usd

    assert m4959_sum == m4959["total_2024_medicare_usd"] == 21_419_295.0
    assert m5050_sum == m5050["total_2024_medicare_usd"] == 7_438_878.0
    assert s5924_sum == s5924["total_2024_medicare_usd"] == 6_939_230.0
    assert s2139_sum == s2139["total_2024_medicare_usd"] == 5_642_239.0
    assert montclair_agencies == 17 and montclair_total_usd == 28_858_173.0
    assert simi_agencies == 17 and simi_total_usd == 12_581_469.0
    assert border_agencies == 34 and border_total_usd == 41_439_642.0
    assert la_hha_total_usd == 37_017_201.0
    assert combined_all_usd == 78_456_843.0
    assert la_hha[0]["active_hhas"] == 42 and la_hha[0]["active_hospices"] == 4

    return {
        "montclair_4959_agencies": len(m4959["agencies"]),
        "montclair_4959_2024_usd": m4959_sum,
        "montclair_block_agencies": montclair_agencies,
        "montclair_block_2024_usd": montclair_total_usd,
        "simi_valley_agencies": simi_agencies,
        "simi_valley_2024_usd": simi_total_usd,
        "border_4_buildings_agencies": border_agencies,
        "border_4_buildings_2024_usd": border_total_usd,
        "la_top4_hha_buildings_npis": la_hha_total_npis,
        "la_top4_hha_buildings_2024_usd": la_hha_total_usd,
        "combined_border_and_la_hha_2024_usd": combined_all_usd,
        "top_la_hha_mega_buildings": la_hha,
    }


def compute_temecula_dme_oig_exclusion(hc_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 3: Unreported $9.12M OIG-Excluded Temecula DMEPOS Biller."""
    t = hc_data["reproducible_data"]["temecula_medical_supplies_dme_2024_oig_2026"]
    claims_per_bene = round(t["cy2024_claims"] / t["cy2024_beneficiaries"], 4)
    paid_per_bene = round(t["cy2024_medicare_paid_usd"] / t["cy2024_beneficiaries"], 2)

    assert t["npi"] == "1063294221"
    assert t["cy2024_medicare_paid_usd"] == 9_117_496.87
    assert t["cy2024_submitted_charges_usd"] == 24_037_705.0
    assert t["cy2024_beneficiaries"] == 10_338
    assert t["cy2024_claims"] == 10_341
    assert claims_per_bene == 1.0003
    assert t["oig_excl_type"] == "1128Aa"
    assert t["oig_excl_date"] == "2026-06-19"
    assert t["cms_ffs_oct2026_enrolled"] is False

    return {
        "npi": t["npi"],
        "supplier_name": t["leie_busname"],
        "address": t["address"],
        "cy2024_beneficiaries": t["cy2024_beneficiaries"],
        "cy2024_claims": t["cy2024_claims"],
        "cy2024_claims_per_beneficiary": claims_per_bene,
        "cy2024_submitted_charges_usd": t["cy2024_submitted_charges_usd"],
        "cy2024_medicare_paid_usd": t["cy2024_medicare_paid_usd"],
        "cy2024_paid_per_beneficiary_usd": paid_per_bene,
        "oig_excl_date": t["oig_excl_date"],
        "oig_excl_type": t["oig_excl_type"],
        "nppes_status": t["nppes_status_2026_12_24"],
    }


def compute_483_city_retirement_inversion(pp_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 4: 483-City FY 2024–25 Retirement Inversion & 97.1% CSA High-Risk Blind Spot."""
    rd = pp_data["reproducible_data"]
    fy25 = [r for r in rd["statewide_cities_fy21_to_fy25"] if r["fiscal_year"] == "2025"][0]
    comb_check = fy25["net_pension_liability_usd"] + fy25["net_opeb_liability_usd"]
    unmonitored_pct = round(
        (rd["cities_fy25_over_100pct_not_on_csa_active_count"] / rd["cities_fy25_over_100pct_comb_to_rev_count"]) * 100.0, 1
    )
    late_pct = round((rd["cities_fy25_late_ftr_count"] / fy25["cities_reporting"]) * 100.0, 1)

    double_inv = rd["cities_fy25_double_inversion_13"]
    removed_over_100 = rd["cities_removed_from_csa_high_risk_still_over_100pct"]

    for c in double_inv:
        assert c["combined_unfunded_usd"] == c["net_pension_usd"] + c["net_opeb_usd"]
        assert c["operating_surplus_deficit_usd"] == c["total_revenues_usd"] - c["total_expenditures_usd"]
        assert c["combined_to_revenue_pct"] > 100.0
        assert c["exp_to_revenue_pct"] > 100.0

    bell_gardens = double_inv[0]
    san_gabriel = removed_over_100[0]

    assert fy25["cities_reporting"] == 483
    assert comb_check == fy25["combined_unfunded_usd"] == 66_198_336_698
    assert rd["cities_fy25_over_100pct_comb_to_rev_count"] == 35
    assert rd["cities_fy25_over_100pct_not_on_csa_active_count"] == 34
    assert unmonitored_pct == 97.1
    assert len(double_inv) == 13
    assert len(removed_over_100) == 4
    assert late_pct == 41.2
    assert bell_gardens["city"] == "Bell Gardens" and bell_gardens["combined_to_revenue_pct"] == 159.7
    assert san_gabriel["city"] == "San Gabriel" and san_gabriel["combined_to_revenue_pct"] == 160.6

    return {
        "cities_reporting_fy25": fy25["cities_reporting"],
        "fy25_net_pension_usd": fy25["net_pension_liability_usd"],
        "fy25_net_opeb_usd": fy25["net_opeb_liability_usd"],
        "fy25_combined_unfunded_usd": fy25["combined_unfunded_usd"],
        "fy25_total_revenues_usd": fy25["total_revenues_usd"],
        "cities_over_100pct_rev_count": rd["cities_fy25_over_100pct_comb_to_rev_count"],
        "cities_over_100pct_combined_unfunded_usd": rd["cities_fy25_over_100pct_combined_unfunded_usd"],
        "cities_over_100pct_not_on_csa_active": rd["cities_fy25_over_100pct_not_on_csa_active_count"],
        "csa_high_risk_blindspot_pct": unmonitored_pct,
        "double_inversion_cities_count": len(double_inv),
        "removed_from_csa_still_over_100pct_count": len(removed_over_100),
        "late_ftr_cities_count": rd["cities_fy25_late_ftr_count"],
        "late_ftr_cities_pct": late_pct,
        "top_double_inversion_city": bell_gardens["city"],
        "top_statewide_ratio_city": san_gabriel["city"],
    }


def compute_9yr_chronic_adc_underfunders(pp_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 5: 9-for-9 Chronic Actuarial Underfunders (UCRP, JRS I, Golden Gate Transit)."""
    rd = pp_data["reproducible_data"]
    plans = rd["retirement_plans_9yr_chronic_adc_deficiency"]
    kaweah = rd["kaweah_delta_hospital_retirement_series"]

    plan_summaries = {}
    combined_9yr_deficiency = 0
    for pname, pdata in plans.items():
        series = pdata["annual_series"]
        assert len(series) == 9
        assert all(row["deficiency_usd"] > 0 for row in series)
        recomputed_sum = sum(row["deficiency_usd"] for row in series)
        assert recomputed_sum == pdata["cumulative_9yr_deficiency_usd"]
        combined_9yr_deficiency += recomputed_sum
        plan_summaries[pname] = {
            "years_deficient": len(series),
            "cumulative_9yr_deficiency_usd": recomputed_sum,
            "fy2025_adc_usd": pdata["fy2025_adc_usd"],
            "fy2025_contributions_usd": pdata["fy2025_contributions_usd"],
            "fy2025_deficiency_usd": pdata["fy2025_deficiency_usd"],
            "fy2025_contrib_pct_payroll": pdata["fy2025_contrib_pct_payroll"],
        }

    ucrp = plan_summaries["University of California Retirement Plan"]
    jrs1 = plan_summaries["Judges' Retirement System I"]
    ggt = plan_summaries["Golden Gate Transit District Amalgamated Retirement Plan"]
    kaweah_fy24 = [r for r in kaweah if r["fiscal_year"] == "2024"][0]

    assert len(plans) == 3
    assert ucrp["cumulative_9yr_deficiency_usd"] == 5_542_868_000
    assert jrs1["cumulative_9yr_deficiency_usd"] == 1_458_526_000
    assert jrs1["fy2025_contrib_pct_payroll"] == 1526.04
    assert ggt["cumulative_9yr_deficiency_usd"] == 29_525_000
    assert combined_9yr_deficiency == 7_030_919_000
    assert kaweah_fy24["contributions_usd"] == 0

    return {
        "chronic_9_for_9_plan_count": len(plans),
        "combined_9yr_deficiency_usd": combined_9yr_deficiency,
        "plans": plan_summaries,
        "kaweah_delta_fy24_adc_usd": kaweah_fy24["adc_usd"],
        "kaweah_delta_fy24_paid_usd": kaweah_fy24["contributions_usd"],
    }


def compute_rural_county_and_transit_opeb_inversion(pp_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 6: Rural County & Transit Operator FY 2024–25 OPEB-Driven Inversion."""
    rd = pp_data["reproducible_data"]
    ctot = rd["counties_fy25_totals"]
    rural4 = rd["counties_fy25_over_100pct"]
    transit6 = rd["transit_operators_fy25_over_100pct"]

    assert ctot["combined_unfunded_usd"] == ctot["net_pension_usd"] + ctot["net_opeb_usd"] == 68_820_043_295
    la_opeb_share = round((ctot["la_county_summary"]["net_opeb_usd"] / ctot["net_opeb_usd"]) * 100.0, 1)
    assert la_opeb_share == 83.3
    assert len(rural4) == 4
    assert len(transit6) == 6

    opeb_gt_pension_counties = [c["county"] for c in rural4 if c["net_opeb_usd"] > c["net_pension_usd"]]
    assert set(opeb_gt_pension_counties) == {"Mariposa", "Glenn"}
    assert rural4[0]["county"] == "Mariposa" and rural4[0]["combined_to_revenue_pct"] == 119.7
    assert transit6[0]["operator"] == "Santa Cruz Metropolitan Transit District" and transit6[0]["combined_to_revenue_pct"] == 192.8

    return {
        "counties_fy25_combined_unfunded_usd": ctot["combined_unfunded_usd"],
        "counties_fy25_net_opeb_usd": ctot["net_opeb_usd"],
        "la_county_opeb_share_pct": la_opeb_share,
        "rural_counties_over_100pct_count": len(rural4),
        "rural_counties_opeb_exceeds_pension": opeb_gt_pension_counties,
        "transit_operators_over_100pct_count": len(transit6),
        "rural_counties_over_100pct": rural4,
        "transit_operators_over_100pct": transit6,
    }


def compute_non_safety_overtime_multipliers(pp_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 7: Live 2025–26 Non-Fire/Non-Sheriff Municipal Overtime Multipliers."""
    rd = pp_data["reproducible_data"]
    la_out = rd["la_cy2025_non_safety_overtime_outliers"]
    la_depts = {d["fms_department_title"]: d for d in rd["la_cy2025_top_overtime_departments"]}
    sf_out = rd["sf_fy2026_non_safety_overtime_outliers"]
    sf_depts = {d["department"]: d for d in rd["sf_fy2026_top_overtime_departments"]}

    ladwp_max_mult = round(float(la_out[0]["overtime_pay"]) / float(la_out[0]["regular_pay"]), 2)
    lawa_rows = [r for r in la_out if "AIRPORT" in r["fms_department_title"]]
    lawa_max_mult = round(float(lawa_rows[0]["overtime_pay"]) / float(lawa_rows[0]["regular_pay"]), 2)

    sf_juv_max_mult = round(float(sf_out[0]["overtime"]) / float(sf_out[0]["salaries"]), 2)
    sf_dem_rows = [r for r in sf_out if "Emergency" in r["department"]]
    sf_dem_max_mult = round(float(sf_dem_rows[0]["overtime"]) / float(sf_dem_rows[0]["salaries"]), 2)

    ladwp_ot_m = round(float(la_depts["WATER AND POWER"]["ot"]) / 1e6, 1)
    lawa_ot_m = round(float(la_depts["AIRPORTS"]["ot"]) / 1e6, 1)

    assert ladwp_max_mult == 3.55
    assert lawa_max_mult == 2.04
    assert sf_juv_max_mult == 2.06
    assert sf_dem_max_mult == 1.68
    assert ladwp_ot_m == 242.2
    assert lawa_ot_m == 48.9

    return {
        "ladwp_cy2025_ot_m": ladwp_ot_m,
        "ladwp_max_ot_multiplier": ladwp_max_mult,
        "lawa_cy2025_ot_m": lawa_ot_m,
        "lawa_max_ot_multiplier": lawa_max_mult,
        "sf_juvenile_probation_max_ot_multiplier": sf_juv_max_mult,
        "sf_dem_911_max_ot_multiplier": sf_dem_max_mult,
        "sf_mta_fy2026_ot_m": round(float(sf_depts["Municipal Transportation Agcy"]["ot"]) / 1e6, 1),
    }


def compute_scprs_threshold_bunching_and_splits(proc_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 8: 39.00x SCPRS $250K Statutory-Cap Cliff & 16× $249,999 CCHCS Same-Day Split."""
    sc = proc_data["reproducible_data"]["scprs_threshold_bunching_audit"]
    cliffs = sc["statutory_threshold_cliffs"]
    splits = sc["split_po_7day_summary"]
    cchcs = sc["top_sbdvbe_split_clusters"][0]

    r_250k_1k = round(cliffs["sbdvbe_250k_1k_window"]["below_count"] / cliffs["sbdvbe_250k_1k_window"]["above_count"], 2)
    r_250k_5k = round(cliffs["sbdvbe_250k_5k_window"]["below_count"] / cliffs["sbdvbe_250k_5k_window"]["above_count"], 2)
    r_5k_100 = round(cliffs["fair_reasonable_5k_100_window"]["below_count"] / cliffs["fair_reasonable_5k_100_window"]["above_count"], 2)
    r_50k_1k = round(cliffs["informal_50k_1k_window"]["below_count"] / cliffs["informal_50k_1k_window"]["above_count"], 2)

    total_clusters_check = splits["sbdvbe_clusters"] + splits["informal_clusters"] + splits["fair_reasonable_clusters"]
    total_split_usd_check = round(
        splits["sbdvbe_combined_usd"] + splits["informal_combined_usd"] + splits["fair_reasonable_combined_usd"], 2
    )
    cchcs_sum = sum(cchcs["individual_amounts_usd"])

    assert sc["total_line_items"] == 344_504
    assert sc["unique_dept_po_awards"] == 200_456
    assert r_250k_1k == 39.0
    assert r_250k_5k == 32.2
    assert r_5k_100 == 5.23
    assert r_50k_1k == 2.65
    assert total_clusters_check == splits["total_clusters"] == 170
    assert total_split_usd_check == splits["total_combined_usd"] == 20_283_972.39
    assert len(cchcs["po_numbers"]) == cchcs["po_count"] == 16
    assert cchcs_sum == cchcs["combined_usd"] == 3_999_984.0

    return {
        "total_line_items": sc["total_line_items"],
        "unique_dept_po_awards": sc["unique_dept_po_awards"],
        "sbdvbe_250k_1k_cliff_ratio": r_250k_1k,
        "sbdvbe_250k_5k_cliff_ratio": r_250k_5k,
        "fair_reasonable_5k_cliff_ratio": r_5k_100,
        "informal_50k_cliff_ratio": r_50k_1k,
        "exact_boundary_spikes": sc["exact_boundary_spikes"],
        "split_po_7day_clusters": splits["total_clusters"],
        "split_po_7day_combined_usd": splits["total_combined_usd"],
        "cchcs_same_day_split_po_count": cchcs["po_count"],
        "cchcs_same_day_split_usd": cchcs_sum,
    }


def compute_k12_bond_fee_extraction(proc_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 9: K–12 School Bond Small-Tranche COI Fee Extraction (CDIAC 2020–2026)."""
    cd = proc_data["reproducible_data"]["cdiac_debtwatch_2020_2026_audit"]
    k12 = cd["k12_school_district_summary"]
    advisors = cd["k12_go_1m_15m_advisor_comparison"]
    top12 = cd["top_k12_go_coi_outliers"]

    k12_avg_coi_pct = round((k12["total_coi_usd"] / k12["total_principal_usd"]) * 100.0, 2)
    high_fee_wtd_coi_pct = round(
        (k12["go_bonds_ge_1m_coi_ge_5pct_coi_usd"] / k12["go_bonds_ge_1m_coi_ge_5pct_par_usd"]) * 100.0, 2
    )
    isom_in_top12 = sum(1 for row in top12 if "Isom Advisors" in (row.get("financial_advisor") or ""))
    isom = advisors[0]

    assert cd["total_sold_issues_2020_2026"] == 12_443
    assert cd["clean_coi_sold_issues"] == 9_229
    assert k12["go_bonds_ge_1m_coi_ge_5pct_count"] == 161
    assert k12_avg_coi_pct == 0.84
    assert high_fee_wtd_coi_pct == 6.81
    assert isom["deal_count"] == 319 and isom["negotiated_pct"] == 99.7 and isom["median_coi_pct"] == 3.32
    assert isom_in_top12 == 11

    return {
        "total_sold_issues_2020_2026": cd["total_sold_issues_2020_2026"],
        "clean_coi_sold_issues": cd["clean_coi_sold_issues"],
        "clean_coi_total_principal_usd": cd["clean_coi_total_principal_usd"],
        "clean_coi_total_issuance_costs_usd": cd["clean_coi_total_issuance_costs_usd"],
        "k12_go_high_fee_count": k12["go_bonds_ge_1m_coi_ge_5pct_count"],
        "k12_go_high_fee_par_usd": k12["go_bonds_ge_1m_coi_ge_5pct_par_usd"],
        "k12_go_high_fee_coi_usd": k12["go_bonds_ge_1m_coi_ge_5pct_coi_usd"],
        "k12_go_high_fee_wtd_coi_pct": high_fee_wtd_coi_pct,
        "k12_statewide_avg_coi_pct": k12_avg_coi_pct,
        "isom_advisors_1m_15m_deals": isom["deal_count"],
        "isom_advisors_negotiated_pct": isom["negotiated_pct"],
        "isom_advisors_median_coi_pct": isom["median_coi_pct"],
        "isom_advisors_share_of_top12_outliers": isom_in_top12,
    }


def compute_post_ab182_cabs_and_acta(proc_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 10: Post-AB 182 Capital Appreciation Bonds ($10.99B) & ACTA $48.10M COI Outliers."""
    cabs = proc_data["reproducible_data"]["cdiac_debtwatch_2020_2026_audit"]["post_ab182_cabs_2020_2026"]
    acta = cabs["acta_deals"]

    acta_par = round(sum(d["principal_usd"] for d in acta), 2)
    acta_coi = round(sum(d["total_coi_usd"] for d in acta), 2)
    acta_ce = round(sum(d["credit_enhancement_fee_usd"] for d in acta), 2)
    acta_uw = round(sum(d["underwriter_fees_usd"] for d in acta), 2)
    peak_coi_pct = max(d["coi_pct"] for d in acta)

    assert cabs["statewide_cab_count"] == 213
    assert cabs["k12_cab_count"] == 146
    assert len(acta) == 3
    assert round(acta_par / 1e9, 3) == 1.163
    assert round(acta_coi / 1e6, 2) == 48.10
    assert peak_coi_pct == 7.27

    return {
        "statewide_cab_count": cabs["statewide_cab_count"],
        "statewide_cab_principal_usd": cabs["statewide_cab_principal_usd"],
        "statewide_cab_coi_usd": cabs["statewide_cab_coi_usd"],
        "k12_cab_count": cabs["k12_cab_count"],
        "k12_cab_principal_usd": cabs["k12_cab_principal_usd"],
        "k12_cab_coi_usd": cabs["k12_cab_coi_usd"],
        "acta_deal_count": len(acta),
        "acta_total_principal_usd": acta_par,
        "acta_total_coi_usd": acta_coi,
        "acta_credit_enhancement_usd": acta_ce,
        "acta_underwriter_fees_usd": acta_uw,
        "acta_peak_coi_pct": peak_coi_pct,
        "acta_deals": acta,
    }


def compute_marsell_zero_990_blindspot(np_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 11: Marsell Wellness Center $101.99M HHS ORR Cumulative on $1-Asset Sole 990-EZ."""
    by_ein = {o["ein"]: o for o in np_data["reproducible_data"]["featured_nonprofits"]}
    m = by_ein["88-3892382"]
    itemized_sum = sum(a["amount_usd"] for a in m["key_awards"])
    f990 = m["latest_990"]

    assert itemized_sum == m["usaspending_fy25_itemized_usd"] == 33_555_285.0
    assert m["usaspending_all_time_recipient_usd"] == 101_989_477.0
    assert m["usaspending_all_time_tx_count"] == 40
    assert f990["total_revenue_usd"] == 0
    assert f990["other_salaries_wages_usd"] == 0
    assert f990["total_assets_usd"] == 1

    return {
        "ein": m["ein"],
        "uei": m["uei"],
        "ruling_date": m["ruling_date"],
        "usaspending_fy25_itemized_usd": itemized_sum,
        "usaspending_all_time_recipient_usd": m["usaspending_all_time_recipient_usd"],
        "usaspending_all_time_tx_count": m["usaspending_all_time_tx_count"],
        "sole_990_form_type": f990["form_type"],
        "sole_990_revenue_usd": f990["total_revenue_usd"],
        "sole_990_assets_usd": f990["total_assets_usd"],
    }


def compute_pacific_clinics_post_revocation(np_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 12: Pacific Clinics Head Start $14.49M Post-Revocation Grants."""
    by_ein = {o["ein"]: o for o in np_data["reproducible_data"]["featured_nonprofits"]}
    pc = by_ein["87-4397535"]
    post_rev_sum = sum(tx["amount_usd"] for tx in pc["key_awards"][0]["post_revocation_txs"])

    assert pc["irs_auto_revoked"] is True
    assert pc["irs_revocation_record"]["revocation_date"] == "15-NOV-2024"
    assert post_rev_sum == pc["usaspending_post_revocation_2025_usd"] == 14_492_622.0
    assert pc["usaspending_all_time_recipient_usd"] == 69_605_058.42
    assert pc["standalone_990_count_propublica"] == 0

    return {
        "ein": pc["ein"],
        "uei": pc["uei"],
        "revocation_date": pc["irs_revocation_record"]["revocation_date"],
        "posting_date": pc["irs_revocation_record"]["posting_date"],
        "post_revocation_2025_grants_usd": post_rev_sum,
        "cumulative_usaspending_usd": pc["usaspending_all_time_recipient_usd"],
        "standalone_990_count": pc["standalone_990_count_propublica"],
    }


def compute_wildfire_conduits_and_cmsf_pay_jump(np_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 13: Rural Wildfire Micro-Conduits ($36.69M USFS) & CMSF +385.4% Officer Pay Jump."""
    by_ein = {o["ein"]: o for o in np_data["reproducible_data"]["featured_nonprofits"]}
    sisk = by_ein["58-2679050"]
    clerc = by_ein["47-1489147"]
    cfmc = by_ein["47-5001679"]
    cmsf = by_ein["94-3225675"]

    wildfire_oblig = sum(o["usaspending_total_obligated_usd"] for o in (sisk, clerc, cfmc))
    wildfire_outlays = round(sum(o["usaspending_total_outlays_usd"] for o in (sisk, clerc, cfmc)), 2)

    # Siskiyou FSC: 6 straight years $0 wages/payroll_tax/officer_comp & FY24 insolvency
    assert len(sisk["form_990_series"]) == 6
    assert all(r["wages"] == 0 and r["payroll_tax"] == 0 and r["officer_comp"] == 0 for r in sisk["form_990_series"])
    sisk_24 = {r["tax_year"]: r for r in sisk["form_990_series"]}[2024]
    sisk_leverage_pct = round((sisk_24["liab"] / sisk_24["assets"]) * 100.0, 1)
    assert sisk_24["net_assets"] == -225_021
    assert sisk_leverage_pct == 238.3

    # Clear Lake ERC: +2,810.0% 4-yr revenue jump
    clerc_by_yr = {r["tax_year"]: r for r in clerc["form_990_series"]}
    clerc_rev_growth_pct = round(
        ((clerc_by_yr[2024]["rev"] - clerc_by_yr[2020]["rev"]) / clerc_by_yr[2020]["rev"]) * 100.0, 1
    )
    assert clerc_rev_growth_pct == 2810.0

    # Cultural Fire Management Council: 5 straight years $0 payroll_tax; FY24 officer comp 161.5% of rev
    assert all(r["payroll_tax"] == 0 for r in cfmc["form_990_series"])
    cfmc_24 = {r["tax_year"]: r for r in cfmc["form_990_series"]}[2024]
    cfmc_officer_pct_rev = round((cfmc_24["officer_comp"] / cfmc_24["rev"]) * 100.0, 1)
    assert cfmc_24["officer_comp"] == 938_639
    assert cfmc_officer_pct_rev == 161.5

    # California Marine Sanctuary Foundation: $71.10M NOAA, +385.4% 1-yr officer pay jump, 81.0% leverage
    cmsf_by_yr = {r["tax_year"]: r for r in cmsf["form_990_series"]}
    cmsf_23, cmsf_24 = cmsf_by_yr[2023], cmsf_by_yr[2024]
    cmsf_pay_jump_pct = round(((cmsf_24["officer_comp"] - cmsf_23["officer_comp"]) / cmsf_23["officer_comp"]) * 100.0, 1)
    cmsf_pay_pct_rev = round((cmsf_24["officer_comp"] / cmsf_24["rev"]) * 100.0, 1)
    cmsf_leverage_pct = round((cmsf_24["liab"] / cmsf_24["assets"]) * 100.0, 2)
    cmsf_grant_to_rev = round(cmsf["usaspending_total_obligated_usd"] / cmsf_24["rev"], 1)
    cmsf_grant_to_net = round(cmsf["usaspending_total_obligated_usd"] / cmsf_24["net_assets"], 1)

    assert wildfire_oblig == 36_688_811.0
    assert wildfire_outlays == 8_476_051.86
    assert cmsf["usaspending_total_obligated_usd"] == 71_100_000.0
    assert cmsf_pay_jump_pct == 385.4
    assert cmsf_pay_pct_rev == 16.5
    assert cmsf_leverage_pct == 80.96
    assert cmsf_grant_to_rev == 16.0
    assert cmsf_grant_to_net == 74.5

    return {
        "wildfire_3_conduits_usfs_obligated_usd": wildfire_oblig,
        "wildfire_3_conduits_usfs_outlays_usd": wildfire_outlays,
        "siskiyou_fsc_zero_payroll_years": 6,
        "siskiyou_fsc_fy24_net_assets_usd": sisk_24["net_assets"],
        "siskiyou_fsc_fy24_leverage_pct": sisk_leverage_pct,
        "clerc_4yr_revenue_growth_pct": clerc_rev_growth_pct,
        "cfmc_fy24_officer_comp_usd": cfmc_24["officer_comp"],
        "cfmc_fy24_officer_comp_pct_rev": cfmc_officer_pct_rev,
        "cmsf_noaa_grant_usd": cmsf["usaspending_total_obligated_usd"],
        "cmsf_grant_to_rev_multiple": cmsf_grant_to_rev,
        "cmsf_grant_to_net_assets_multiple": cmsf_grant_to_net,
        "cmsf_officer_pay_1yr_jump_pct": cmsf_pay_jump_pct,
        "cmsf_officer_pay_pct_rev": cmsf_pay_pct_rev,
        "cmsf_leverage_pct": cmsf_leverage_pct,
    }


def collect_wave10_discoveries() -> list[dict[str, Any]]:
    """Load and deduplicate the 13 Wave 10 breakthrough forensic discoveries."""
    discoveries: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    for path in WAVE10_RESEARCH_FILES:
        payload = _load(path)
        for fd in payload.get("new_forensic_discoveries", []):
            fd_id = fd["id"].strip()
            if fd_id not in seen_ids:
                seen_ids.add(fd_id)
                discoveries.append(fd)
    assert len(discoveries) == 13, f"Expected 13 Wave 10 forensic discoveries, found {len(discoveries)}"
    return discoveries


def build_wave10_forensics() -> dict[str, Any]:
    """Build the complete deterministic Wave 10 breakthrough discoveries payload."""
    hc_data = _load(HEALTHCARE_PATH)
    pp_data = _load(PAYROLL_PATH)
    proc_data = _load(PROCUREMENT_PATH)
    np_data = _load(NONPROFIT_PATH)

    d1_hospice = compute_hospice_oig_surge_and_vanishing_wave(hc_data)
    d2_clusters = compute_border_county_and_hha_clusters(hc_data)
    d3_temecula = compute_temecula_dme_oig_exclusion(hc_data)
    d4_cities = compute_483_city_retirement_inversion(pp_data)
    d5_adc = compute_9yr_chronic_adc_underfunders(pp_data)
    d6_opeb = compute_rural_county_and_transit_opeb_inversion(pp_data)
    d7_ot = compute_non_safety_overtime_multipliers(pp_data)
    d8_scprs = compute_scprs_threshold_bunching_and_splits(proc_data)
    d9_k12_coi = compute_k12_bond_fee_extraction(proc_data)
    d10_cabs = compute_post_ab182_cabs_and_acta(proc_data)
    d11_marsell = compute_marsell_zero_990_blindspot(np_data)
    d12_pacific = compute_pacific_clinics_post_revocation(np_data)
    d13_wildfire_cmsf = compute_wildfire_conduits_and_cmsf_pay_jump(np_data)

    headline_discoveries = collect_wave10_discoveries()

    return {
        "metadata": {
            "title": "Wave 10 Breakthrough Unreported Forensic Discoveries (CMS/HHS-OIG, SCO FY25 483-City Inversion, SCPRS/CDIAC & IRS/USASpending Conduits)",
            "as_of_date": AS_OF_DATE,
            "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "generator_script": "scripts/forensic_wave10_breakthroughs.py",
            "counts": {
                "headline_discoveries": len(headline_discoveries),
                "oig_2026_ca_hospice_exclusions": d1_hospice["ca_hospice_exclusions_2026"],
                "vanished_post_acute_agencies": d1_hospice["combined_vanished_agencies"],
                "cities_analyzed_fy25": d4_cities["cities_reporting_fy25"],
                "scprs_unique_pos_analyzed": d8_scprs["unique_dept_po_awards"],
                "cdiac_sold_bonds_analyzed": d9_k12_coi["total_sold_issues_2020_2026"],
                "nonprofit_conduits_verified": 6,
            },
            "ethics_disclaimer": (
                "Non-partisan primary-source forensic cross-database analysis. Administrative HHS-OIG "
                "1128(b)(5) exclusions, CMS enrollment attrition, office-suite co-location clusters, "
                "municipal pension/OPEB obligations, collectively bargained overtime, SCPRS statistical "
                "threshold bunching, lawful negotiated municipal bond fees, and Form 990 disclosure/IRS "
                "auto-revocation lags are NOT criminal fraud unless separately proven by court conviction."
            ),
        },
        "headline_discoveries": headline_discoveries,
        "hospice_oig_surge_and_vanishing_wave": d1_hospice,
        "border_county_and_hha_clusters": d2_clusters,
        "temecula_dme_oig_exclusion": d3_temecula,
        "city_483_retirement_inversion_blindspot": d4_cities,
        "chronic_9yr_adc_underfunders": d5_adc,
        "rural_county_and_transit_opeb_inversion": d6_opeb,
        "non_safety_overtime_multipliers": d7_ot,
        "scprs_threshold_bunching_and_splits": d8_scprs,
        "k12_bond_small_tranche_fee_extraction": d9_k12_coi,
        "post_ab182_cabs_and_acta_outliers": d10_cabs,
        "marsell_zero_990_blindspot": d11_marsell,
        "pacific_clinics_post_revocation_grants": d12_pacific,
        "wildfire_conduits_and_cmsf_pay_jump": d13_wildfire_cmsf,
        "methodology_and_ethics_disclaimer": {
            "methodology": (
                "All 13 Wave 10 breakthrough discoveries are deterministically recomputed and "
                "assertion-verified in `scripts/forensic_wave10_breakthroughs.py` directly from "
                "live federal and state open-data tables embedded in `research/wave10_*.json`: "
                "CMS Oct 2026 Hospice/HHA Enrollments & FY/CY 2024 Utilization APIs, HHS-OIG LEIE "
                "(Dec 10, 2026), CMS NPPES API v2.1, CA SCO ByTheNumbers FY 2024–25 Socrata APIs "
                "(released Dec 9–22, 2026), LA Controller & DataSF live payroll APIs, DGS SCPRS "
                "344,504-row PO dataset, CA State Treasurer CDIAC DebtWatch API (12,443 sold bonds), "
                "USASpending.gov API v2, ProPublica Nonprofit Explorer API v2, and IRS Auto-Revocation DB."
            ),
            "non_additive_and_scope_note": (
                "Metrics across federal Medicare payouts, municipal retirement balance-sheet liabilities, "
                "state purchase-order clustering, local bond issuance costs, and federal grant pass-throughs "
                "are strictly non-additive and must never be summed into a single headline waste figure."
            ),
            "ethics_and_non_partisan_notice": (
                "Every Wave 10 discovery is classified strictly as improper_payments, unverified_spending, "
                "or cost_overruns (zero confirmed_fraud designations without criminal conviction), with "
                "explicit non-criminal caveats on every administrative, statistical, and disclosure finding."
            ),
        },
    }


def main() -> None:
    payload = build_wave10_forensics()
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(
        f"OK: Generated {OUT_JSON.relative_to(REPO_ROOT)} | "
        f"Discoveries={len(payload['headline_discoveries'])} | "
        f"OIG_CA_Hospice_2026={payload['hospice_oig_surge_and_vanishing_wave']['ca_hospice_exclusions_2026']} | "
        f"Cities>100%={payload['city_483_retirement_inversion_blindspot']['cities_over_100pct_rev_count']} | "
        f"SCPRS_Cliff={payload['scprs_threshold_bunching_and_splits']['sbdvbe_250k_1k_cliff_ratio']}x | "
        f"K12_HighFee={payload['k12_bond_small_tranche_fee_extraction']['k12_go_high_fee_count']} | "
        f"ACTA_COI=${round(payload['post_ab182_cabs_and_acta_outliers']['acta_total_coi_usd']/1e6, 2)}M | "
        f"Marsell=${round(payload['marsell_zero_990_blindspot']['usaspending_all_time_recipient_usd']/1e6, 2)}M"
    )


if __name__ == "__main__":
    main()
