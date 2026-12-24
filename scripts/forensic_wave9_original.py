#!/usr/bin/env python3
"""
Reproducible Forensic Wave 9 Original Cross-Database Discovery Script (2011–2026):
Programmatically recomputes and assertion-verifies all 12 Wave 9 original cross-database
discoveries directly from the 4 Wave 9 research JSON files' `reproducible_data` and
`raw_api_evidence` tables:

  1. 7-Portfolio California Appropriation-to-Delivery Lag Index ($24.71B Authorized)
  2. Medi-Cal / CalAIM & HHS-OIG MFCU Dual Oversight Blind Spot (OAS-25-06-061 + LAO 5003/5210)
  3. 2026 California Mega-FCA Healthcare Wave ($1.081B in 2 Cases = 15.9% of FY25 US Record)
  4. 7-Year SCO Special-District Reporting Non-Compliance Ledger (FY 2018-19–FY 2024-25)
  5. 544-District Independent Water G&A Overhead Penalty (FY 2024-25 SCO `m9u3-wdam`)
  6. 6-County 2024–2026 Civil Grand Jury Special-District Governance Synthesis
  7. 114-Nonprofit Balance-Sheet Fragility & Behavioral Health Insolvency Index (ProPublica 990)
  8. Hyper-Growth Pass-Through Conduits & USASpending-to-990 Obligation Overhang
  9. Officer-Compensation Divergence Under Financial Distress (114-Nonprofit Cohort)
 10. DGS NCB Sole-Source 'Staircase' Ratcheting & $1.73B Open-Data Double-Count Trap
 11. Post-FCA Vendor Contracting Continuity (USASpending.gov × DGS NCB × DOJ/CA-AG FCA)
 12. DVBE Concentration & Levine Act § 84308 Dual Procurement Oversight Paradox

Generates:
  - src/data/forensic_wave9_output.json

All figures and URLs are primary-sourced from live public APIs and official filings
(SCO Socrata `bythenumbers.sco.ca.gov`, ProPublica Nonprofit Explorer API v2,
USASpending.gov API v2, DGS Open Data NCB XLSX Nov 30, 2026, HHS-OIG, DOJ, CA OAG,
CSA, LAO, CPUC, DHCS, HCD, CARB, FPPC, and 6 California County Civil Grand Juries).
"""

from __future__ import annotations

import json
import statistics
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
RESEARCH_DIR = REPO_ROOT / "research"
OUT_JSON = REPO_ROOT / "src" / "data" / "forensic_wave9_output.json"
AS_OF_DATE = "2026-12-23"

GRANTS_HEALTH_PATH = RESEARCH_DIR / "wave9_grants_healthcare.json"
SPECIAL_DISTRICTS_PATH = RESEARCH_DIR / "wave9_special_districts.json"
NONPROFIT_CROSSMATCH_PATH = RESEARCH_DIR / "wave9_nonprofit_crossmatch.json"
PROCUREMENT_FPPC_PATH = RESEARCH_DIR / "wave9_procurement_fppc.json"

WAVE9_RESEARCH_FILES = [
    GRANTS_HEALTH_PATH,
    SPECIAL_DISTRICTS_PATH,
    NONPROFIT_CROSSMATCH_PATH,
    PROCUREMENT_FPPC_PATH,
]


def _load(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def compute_appropriation_to_delivery_lag(grants_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 1: 7-Portfolio CA Appropriation-to-Delivery Lag Index ($24.71B Authorized)."""
    src = grants_data["reproducible_data"]["appropriation_to_delivery_lag_index"]
    portfolios = src["portfolios"]
    total_authorized_usd = sum(p["authorized_usd"] for p in portfolios)
    total_committed_usd = sum(p["committed_or_appropriated_usd"] for p in portfolios)
    committed_share_pct = round((total_committed_usd / total_authorized_usd) * 100.0, 1)

    zero_or_near_zero = [
        p for p in portfolios
        if p["operational_delivery_pct"] is not None and p["operational_delivery_pct"] < 1.0
    ]
    hvip_unredeemed_pct = round((3293 / (3293 + 350)) * 100.0, 1)

    assert len(portfolios) == 7
    assert total_authorized_usd == 24_705_000_000
    assert total_committed_usd == 12_101_000_000
    assert committed_share_pct == 49.0
    assert len(zero_or_near_zero) == 4
    assert hvip_unredeemed_pct == 90.4

    return {
        "as_of_date": src["as_of_date"],
        "portfolio_count": len(portfolios),
        "total_authorized_usd": total_authorized_usd,
        "total_authorized_b": round(total_authorized_usd / 1e9, 2),
        "total_committed_or_appropriated_usd": total_committed_usd,
        "total_committed_or_appropriated_b": round(total_committed_usd / 1e9, 2),
        "committed_share_pct": committed_share_pct,
        "zero_or_sub_1pct_operational_count": len(zero_or_near_zero),
        "hvip_aug2026_active_queue_unredeemed_pct": hvip_unredeemed_pct,
        "portfolios": portfolios,
    }


def compute_medical_calaim_blindspot(grants_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 2: Medi-Cal / CalAIM & HHS-OIG MFCU Dual Oversight Blind Spot."""
    mfcu = grants_data["reproducible_data"]["dhcs_mfcu_overpayment_audit_oas_25_06_061"]
    calaim = grants_data["reproducible_data"]["calaim_utilization_vs_incentives"]

    combined_incentives_usd = calaim["path_authorized_usd"] + calaim["ipp_authorized_usd"]
    unreported_pct = round(
        (mfcu["unreported_paid_claims_usd"] / mfcu["total_mfcu_overpayments_usd"]) * 100.0, 1
    )
    late_pct = round(
        (mfcu["late_past_1yr_usd"] / mfcu["total_mfcu_overpayments_usd"]) * 100.0, 1
    )
    ecm_q1_2026_pct = round(
        (calaim["ecm_members_q1_2026"] / calaim["medi_cal_monthly_caseload_fy24_25"]) * 100.0, 2
    )
    cs_q1_2026_pct = round(
        (calaim["community_supports_members_q1_2026"] / calaim["medi_cal_monthly_caseload_fy24_25"]) * 100.0, 2
    )

    assert combined_incentives_usd == 3_350_000_000
    assert unreported_pct == 49.0
    assert late_pct == 32.4
    assert ecm_q1_2026_pct == 1.78
    assert cs_q1_2026_pct == 1.11
    assert calaim["transitional_rent_members_q1_2026"] == 111

    return {
        "calaim_path_usd": calaim["path_authorized_usd"],
        "calaim_ipp_usd": calaim["ipp_authorized_usd"],
        "calaim_combined_incentives_usd": combined_incentives_usd,
        "ecm_utilization_2024_pct": calaim["ecm_utilization_2024_pct"],
        "community_supports_utilization_2024_pct": calaim["community_supports_utilization_2024_pct"],
        "ecm_q1_2026_pct": ecm_q1_2026_pct,
        "community_supports_q1_2026_pct": cs_q1_2026_pct,
        "transitional_rent_members_q1_2026": calaim["transitional_rent_members_q1_2026"],
        "oig_report_id": mfcu["report_id"],
        "oig_total_cases_reviewed": mfcu["total_cases_reviewed"],
        "oig_total_mfcu_overpayments_usd": mfcu["total_mfcu_overpayments_usd"],
        "oig_unreported_cases": mfcu["unreported_paid_claims_cases"],
        "oig_unreported_usd": mfcu["unreported_paid_claims_usd"],
        "oig_unreported_federal_share_usd": mfcu["unreported_paid_claims_federal_share_usd"],
        "oig_unreported_share_pct": unreported_pct,
        "oig_late_past_1yr_usd": mfcu["late_past_1yr_usd"],
        "oig_late_share_pct": late_pct,
        "oig_otp_improper_claims_usd": 23_100_000,
        "source_url": mfcu["source_url"],
    }


def compute_2026_ca_mega_fca_wave(grants_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 3: 2026 California Mega-FCA Wave ($1.081B in 2 Cases = 15.9% of FY25 US Record)."""
    fca = grants_data["reproducible_data"]["ca_2026_mega_healthcare_fca_wave"]
    combined_usd = fca["kaiser_permanente_settlement_usd"] + fca["global_wound_care_settlement_usd"]
    share_of_national_pct = round((combined_usd / fca["national_fy2025_fca_record_usd"]) * 100.0, 1)
    kaiser_relator_pct = round(
        (fca["kaiser_relator_share_usd"] / fca["kaiser_permanente_settlement_usd"]) * 100.0, 1
    )

    assert combined_usd == 1_081_000_000
    assert share_of_national_pct == 15.9
    assert kaiser_relator_pct == 17.1

    return {
        "national_fy2025_fca_record_usd": fca["national_fy2025_fca_record_usd"],
        "kaiser_permanente_settlement_usd": fca["kaiser_permanente_settlement_usd"],
        "kaiser_relator_share_usd": fca["kaiser_relator_share_usd"],
        "kaiser_relator_share_pct": kaiser_relator_pct,
        "global_wound_care_settlement_usd": fca["global_wound_care_settlement_usd"],
        "global_wound_care_cms_suspended_usd": fca["global_wound_care_cms_suspended_usd"],
        "combined_two_ca_cases_usd": combined_usd,
        "combined_two_ca_cases_b": round(combined_usd / 1e9, 3),
        "share_of_fy2025_national_record_pct": share_of_national_pct,
        "source_urls": fca["source_urls"],
    }


def compute_sco_7yr_delinquency_ledger(sd_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 4: 7-Year SCO Special-District Reporting Non-Compliance Ledger (FY19–FY25)."""
    scale = sd_data["reproducible_data"]["statewide_special_district_scale_fy22_to_fy25"]
    ledger = sd_data["reproducible_data"]["sco_7yr_delinquency_ledger"]
    yearly = ledger["yearly_summary"]

    total_delinquent = sum(y["total_delinquent"] for y in yearly)
    total_failed = sum(y["failed_to_file"] for y in yearly)
    total_late = sum(y["filed_late"] for y in yearly)
    fy19_failed = yearly[0]["failed_to_file"]
    fy25_failed = yearly[-1]["failed_to_file"]
    failed_growth_pct = round(((fy25_failed - fy19_failed) / fy19_failed) * 100.0, 2)

    revs = [int(r["total_rev"]) for r in scale["revenues_by_fy"]]
    exps = [int(e["total_exp"]) for e in scale["expenditures_by_fy"]]
    rev_growth_pct = round(((revs[-1] - revs[0]) / revs[0]) * 100.0, 2)
    exp_growth_pct = round(((exps[-1] - exps[0]) / exps[0]) * 100.0, 2)
    cum_surplus_usd = sum(r - e for r, e in zip(revs, exps))

    totals = ledger["totals_7yr"]
    assert total_delinquent == 6414
    assert total_failed == 304
    assert total_late == 6110
    assert failed_growth_pct == 118.52
    assert rev_growth_pct == 26.76
    assert exp_growth_pct == 29.49
    assert cum_surplus_usd == 21_024_210_028
    assert abs(cum_surplus_usd - scale["computed_metrics"]["cumulative_4yr_surplus_usd"]) < 500
    assert totals["unique_districts_failed_to_file"] == 173
    assert totals["unique_districts_filed_late"] == 2427
    assert totals["chronic_nonfilers_3plus_years"] == 36

    return {
        "years_covered": len(yearly),
        "total_delinquent_instances": total_delinquent,
        "total_failed_to_file_instances": total_failed,
        "total_filed_late_instances": total_late,
        "fy19_failed_to_file": fy19_failed,
        "fy25_failed_to_file": fy25_failed,
        "failed_to_file_growth_fy19_to_fy25_pct": failed_growth_pct,
        "unique_districts_failed_to_file": totals["unique_districts_failed_to_file"],
        "unique_districts_filed_late": totals["unique_districts_filed_late"],
        "chronic_nonfilers_3plus_years": totals["chronic_nonfilers_3plus_years"],
        "chronic_nonfilers_with_prior_sco_rev": totals["chronic_nonfilers_with_prior_sco_rev"],
        "chronic_nonfilers_last_reported_annual_rev_usd": totals["chronic_nonfilers_sum_last_reported_annual_rev_usd"],
        "fy22_statewide_rev_usd": revs[0],
        "fy25_statewide_rev_usd": revs[-1],
        "fy25_statewide_exp_usd": exps[-1],
        "rev_growth_fy22_to_fy25_pct": rev_growth_pct,
        "exp_growth_fy22_to_fy25_pct": exp_growth_pct,
        "cumulative_4yr_surplus_usd": cum_surplus_usd,
        "top_10_counties_by_7yr_nonfilings": ledger["top_10_counties_by_7yr_nonfilings"],
        "yearly_summary": yearly,
    }


def compute_water_ga_overhead_penalty(sd_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 5: 544-District Independent Water G&A Overhead Penalty (FY 2024-25 SCO)."""
    water = sd_data["reproducible_data"]["fy25_independent_water_ga_overhead_analysis"]
    tiers = water["size_tier_breakdown"]

    total_districts = sum(t["count"] for t in tiers)
    over_50pct_count = sum(t["districts_over_50pct_ga"] for t in tiers)
    tiny_weighted = tiers[0]["weighted_ga_pct"]
    large_weighted = tiers[-1]["weighted_ga_pct"]
    multiple = round(tiny_weighted / large_weighted, 2)
    over_50pct_share = round((over_50pct_count / total_districts) * 100.0, 1)
    over_50pct_ga_ratio = round(
        (water["districts_over_50pct_ga_total_ga_usd"] / water["districts_over_50pct_ga_total_opex_usd"]) * 100.0, 1
    )

    assert total_districts == 544
    assert over_50pct_count == 59
    assert over_50pct_share == 10.8
    assert multiple == 2.14
    assert tiny_weighted == 26.78
    assert large_weighted == 12.52

    return {
        "total_districts_analyzed": total_districts,
        "tiny_weighted_ga_pct": tiny_weighted,
        "large_weighted_ga_pct": large_weighted,
        "tiny_vs_large_weighted_ga_multiple": multiple,
        "districts_over_50pct_ga": over_50pct_count,
        "districts_over_50pct_ga_share_pct": over_50pct_share,
        "districts_over_50pct_ga_total_ga_usd": water["districts_over_50pct_ga_total_ga_usd"],
        "districts_over_50pct_ga_total_opex_usd": water["districts_over_50pct_ga_total_opex_usd"],
        "districts_over_50pct_ga_weighted_pct": over_50pct_ga_ratio,
        "size_tier_breakdown": tiers,
        "analytical_caveat": water["analytical_caveat"],
    }


def compute_grand_jury_synthesis(sd_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 6: 6-County 2024–2026 Civil Grand Jury Special-District Governance Synthesis."""
    matrix = sd_data["reproducible_data"]["grand_jury_2024_2026_synthesis_matrix"]
    counties = [row["county"] for row in matrix]
    assert len(matrix) == 6
    assert set(counties) == {"Marin", "Del Norte", "Fresno", "San Benito", "Orange", "San Luis Obispo"}

    return {
        "county_count": len(matrix),
        "counties": counties,
        "reports": matrix,
    }


def compute_nonprofit_114_solvency_index(np_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 7: 114-Nonprofit Balance-Sheet Fragility & Behavioral Health Insolvency Index."""
    raw = np_data["raw_api_evidence"]
    summary = raw["cohort_114_summary"]
    top16 = raw["high_leverage_and_insolvent_top16"]

    insolvent = [r for r in top16 if r["net_assets_usd"] < 0]
    ge_90 = [r for r in top16 if r["liab_to_asset_pct"] >= 90.0]
    ge_80 = [r for r in top16 if r["liab_to_asset_pct"] >= 80.0]
    cohort_agg_la_pct = round(
        (summary["combined_latest_fy_liabilities_usd"] / summary["combined_latest_fy_assets_usd"]) * 100.0, 1
    )

    assert summary["n_orgs"] == 114
    assert len(insolvent) == 3
    assert len(ge_90) == 11
    assert len(ge_80) == 16
    assert summary["median_liab_to_asset_pct"] == 48.7

    return {
        "cohort_n_orgs": summary["n_orgs"],
        "combined_latest_fy_revenue_usd": summary["combined_latest_fy_revenue_usd"],
        "combined_latest_fy_revenue_b": round(summary["combined_latest_fy_revenue_usd"] / 1e9, 2),
        "combined_latest_fy_assets_usd": summary["combined_latest_fy_assets_usd"],
        "combined_latest_fy_liabilities_usd": summary["combined_latest_fy_liabilities_usd"],
        "cohort_aggregate_liab_to_asset_pct": cohort_agg_la_pct,
        "median_liab_to_asset_pct": summary["median_liab_to_asset_pct"],
        "n_negative_net_assets": len(insolvent),
        "n_high_leverage_ge_80pct": len(ge_80),
        "n_high_leverage_ge_90pct": len(ge_90),
        "insolvent_orgs": [
            {
                "ein": r["ein"],
                "name": r["name"],
                "latest_fy": r["latest_fy"],
                "total_revenue_usd": r["total_revenue_usd"],
                "net_assets_usd": r["net_assets_usd"],
                "liab_to_asset_pct": r["liab_to_asset_pct"],
            }
            for r in insolvent
        ],
    }


def compute_usaspending_990_obligation_overhang(np_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 8: Hyper-Growth Pass-Through Conduits & USASpending-to-990 Obligation Overhang."""
    by_ein = {o["ein"]: o for o in np_data["raw_api_evidence"]["featured_10_full_api_series"]}
    conduit_eins = ["47-3486630", "26-0043353", "95-2703575", "75-3078419"]

    conduits = []
    total_obligated_usd = 0.0
    total_outlays_usd = 0.0
    for ein in conduit_eins:
        org = by_ein[ein]
        usa = org["usaspending_fy21_26"]
        f990 = {r["tax_year"]: r for r in org["multi_year_990"]}
        contribs_20_24 = sum((f990[y]["contributions_grants_usd"] or 0) for y in range(2020, 2025) if y in f990)
        oblig = float(usa["total_obligated_usd"])
        outlays = float(usa["total_outlays_usd"])
        ratio = round(oblig / contribs_20_24, 2) if contribs_20_24 else None
        outlay_pct = round((outlays / oblig) * 100.0, 2) if oblig else 0.0

        total_obligated_usd += oblig
        total_outlays_usd += outlays
        conduits.append({
            "ein": ein,
            "name": org["name"],
            "usaspending_obligated_usd": round(oblig, 2),
            "usaspending_outlays_usd": round(outlays, 2),
            "outlay_execution_pct": outlay_pct,
            "form990_fy20_24_contributions_usd": contribs_20_24,
            "obligation_to_990_contrib_ratio": ratio,
            "fy2024_revenue_usd": f990[2024]["total_revenue_usd"],
        })

    # Verify EPA Solar for All outlay rate at GRID Alternatives ($312.25M obligated, $4.80M outlaid)
    grid_awards = by_ein["26-0043353"]["usaspending_fy21_26"]["top_awards"]
    sfa_awards = [a for a in grid_awards if a["award_id"] in {"84085801", "84085701"}]
    sfa_oblig = sum(a["award_amount_usd"] for a in sfa_awards)
    sfa_outlays = sum(a["total_outlays_usd"] for a in sfa_awards)
    sfa_outlay_pct = round((sfa_outlays / sfa_oblig) * 100.0, 2)

    assert round(total_obligated_usd / 1e6, 1) == 575.7
    assert conduits[0]["obligation_to_990_contrib_ratio"] == 2.26
    assert conduits[1]["obligation_to_990_contrib_ratio"] == 2.30
    assert round(sfa_oblig / 1e6, 2) == 312.25
    assert sfa_outlay_pct == 1.54

    return {
        "conduit_count": len(conduits),
        "combined_usaspending_obligated_usd": round(total_obligated_usd, 2),
        "combined_usaspending_obligated_m": round(total_obligated_usd / 1e6, 1),
        "combined_usaspending_outlays_usd": round(total_outlays_usd, 2),
        "grid_epa_solar_for_all_obligated_usd": round(sfa_oblig, 2),
        "grid_epa_solar_for_all_outlays_usd": round(sfa_outlays, 2),
        "grid_epa_solar_for_all_outlay_pct": sfa_outlay_pct,
        "conduits": conduits,
    }


def compute_officer_comp_divergence(np_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 9: Officer-Compensation Divergence Under Financial Distress."""
    raw = np_data["raw_api_evidence"]
    summary = raw["cohort_114_summary"]
    by_ein = {o["ein"]: o for o in raw["featured_10_full_api_series"]}

    median_pct = summary["median_officer_comp_pct_rev"]
    mean_pct = summary["mean_officer_comp_pct_rev"]

    sdwp_24 = {r["tax_year"]: r for r in by_ein["33-0660504"]["multi_year_990"]}[2024]
    sdwp_multiple = round(sdwp_24["officer_comp_pct_rev"] / median_pct, 2)

    borrego = {r["tax_year"]: r for r in by_ein["33-0440021"]["multi_year_990"]}
    borrego_jump_pct = round(
        ((borrego[2020]["officer_comp_usd"] - borrego[2019]["officer_comp_usd"]) / borrego[2019]["officer_comp_usd"]) * 100.0, 1
    )

    bhs = {r["tax_year"]: r for r in by_ein["95-2838006"]["multi_year_990"]}
    bhs_comp_jump_pct = round(
        ((bhs[2024]["officer_comp_usd"] - bhs[2023]["officer_comp_usd"]) / bhs[2023]["officer_comp_usd"]) * 100.0, 1
    )
    bhs_net_assets_drop_pct = round(
        ((bhs[2024]["net_assets_usd"] - bhs[2021]["net_assets_usd"]) / bhs[2021]["net_assets_usd"]) * 100.0, 1
    )

    fresno = {r["tax_year"]: r for r in by_ein["94-1606519"]["multi_year_990"]}
    fresno_comp_growth_pct = round(
        ((fresno[2024]["officer_comp_usd"] - fresno[2019]["officer_comp_usd"]) / fresno[2019]["officer_comp_usd"]) * 100.0, 1
    )
    fresno_4yr_deficits = sum(fresno[y]["surplus_deficit_usd"] for y in range(2021, 2025))

    assert median_pct == 1.69
    assert mean_pct == 2.21
    assert sdwp_multiple == 2.91
    assert borrego_jump_pct == 209.2
    assert bhs_comp_jump_pct == 153.1
    assert bhs_net_assets_drop_pct == -98.6
    assert fresno_comp_growth_pct == 241.5

    return {
        "cohort_median_officer_comp_pct_rev": median_pct,
        "cohort_mean_officer_comp_pct_rev": mean_pct,
        "sdwp_fy24_comp_usd": sdwp_24["officer_comp_usd"],
        "sdwp_fy24_comp_pct_rev": sdwp_24["officer_comp_pct_rev"],
        "sdwp_vs_median_multiple": sdwp_multiple,
        "borrego_fy19_to_fy20_comp_jump_pct": borrego_jump_pct,
        "borrego_fy20_peak_comp_usd": borrego[2020]["officer_comp_usd"],
        "bhs_fy23_to_fy24_comp_jump_pct": bhs_comp_jump_pct,
        "bhs_fy21_to_fy24_net_assets_drop_pct": bhs_net_assets_drop_pct,
        "fresno_eoc_fy19_to_fy24_comp_growth_pct": fresno_comp_growth_pct,
        "fresno_eoc_4yr_cumulative_surplus_deficit_usd": fresno_4yr_deficits,
    }


def compute_dgs_ncb_staircase_doublecount(proc_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 10: DGS NCB Sole-Source Staircase Ratcheting & $1.73B Double-Count Trap."""
    ncb = proc_data["reproducible_data"]["dgs_ncb_live_audit_2018_2026"]

    inflation_usd = round(ncb["raw_effective_usd"] - ncb["dedup_effective_usd"], 2)
    amendment_growth_usd = round(ncb["dedup_effective_usd"] - ncb["dedup_original_usd"], 2)
    amendment_growth_pct = round((amendment_growth_usd / ncb["dedup_original_usd"]) * 100.0, 1)
    expanded_pct = round((ncb["expanded_contract_count"] / ncb["distinct_contract_count"]) * 100.0, 1)
    top10_vendors_usd = sum(v["effective_usd"] for v in ncb["top_12_vendors"][:10])
    top10_vendors_pct = round((top10_vendors_usd / ncb["dedup_effective_usd"]) * 100.0, 1)
    top4_agencies_usd = sum(a["effective_usd"] for a in ncb["top_10_agencies"][:4])
    top4_agencies_pct = round((top4_agencies_usd / ncb["dedup_effective_usd"]) * 100.0, 1)

    assert ncb["raw_row_count"] == 484
    assert ncb["distinct_contract_count"] == 413
    assert ncb["raw_row_count"] - ncb["continuation_rows_deduplicated"] == ncb["distinct_contract_count"]
    assert abs(inflation_usd - ncb["naive_double_count_inflation_usd"]) < 1.0
    assert abs(amendment_growth_usd - ncb["dedup_amendment_growth_usd"]) < 1.0
    assert amendment_growth_pct == 21.4
    assert expanded_pct == 37.5
    assert top10_vendors_pct == 45.9
    assert top4_agencies_pct == 50.4

    return {
        "date_range": ncb["date_range"],
        "raw_row_count": ncb["raw_row_count"],
        "distinct_contract_count": ncb["distinct_contract_count"],
        "serial_chains_detected": ncb["serial_chains_detected"],
        "continuation_rows_deduplicated": ncb["continuation_rows_deduplicated"],
        "raw_effective_usd": ncb["raw_effective_usd"],
        "dedup_effective_usd": ncb["dedup_effective_usd"],
        "naive_double_count_inflation_usd": inflation_usd,
        "dedup_original_usd": ncb["dedup_original_usd"],
        "dedup_amendment_growth_usd": amendment_growth_usd,
        "dedup_amendment_growth_pct": amendment_growth_pct,
        "expanded_contract_count": ncb["expanded_contract_count"],
        "expanded_contract_pct": expanded_pct,
        "top_10_vendors_usd": round(top10_vendors_usd, 2),
        "top_10_vendors_share_pct": top10_vendors_pct,
        "top_4_agencies_usd": round(top4_agencies_usd, 2),
        "top_4_agencies_share_pct": top4_agencies_pct,
        "source_file_url": ncb["source_file_url"],
    }


def compute_post_fca_vendor_continuity(proc_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 11: Post-FCA Vendor Contracting Continuity (USASpending × DGS NCB × DOJ/CA-AG)."""
    fca = proc_data["reproducible_data"]["fca_vendors_usaspending_dgs_crossmatch"]
    vendors = fca["vendors"]
    continuing = [v for v in vendors if "Contrast Case" not in v["vendor"]]
    contrasts = [v for v in vendors if "Contrast Case" in v["vendor"]]

    comb_settlements = sum(v["fca_settlement_usd"] for v in continuing)
    comb_post_awards = sum(v["combined_post_fca_ca_usd"] for v in continuing)
    agg_ratio = round(comb_post_awards / comb_settlements, 2)

    assert len(continuing) == 4
    assert len(contrasts) == 2
    assert comb_settlements == 408_490_000
    assert comb_post_awards == 1_199_070_000
    assert agg_ratio == 2.94

    return {
        "continuing_vendor_count": len(continuing),
        "contrast_vendor_count": len(contrasts),
        "combined_fca_settlements_usd": comb_settlements,
        "combined_post_fca_ca_contracts_usd": comb_post_awards,
        "aggregate_post_award_to_settlement_ratio": agg_ratio,
        "vendors": [
            {
                "vendor": v["vendor"],
                "fca_settlement_usd": v["fca_settlement_usd"],
                "usaspending_ca_2016_2026_usd": v["usaspending_ca_2016_2026_usd"],
                "dgs_ncb_2018_2026_usd": v["dgs_ncb_2018_2026_usd"],
                "combined_post_fca_ca_usd": v["combined_post_fca_ca_usd"],
                "post_award_to_settlement_ratio": v["post_award_to_settlement_ratio"],
            }
            for v in vendors
        ],
    }


def compute_dvbe_levine_act_paradox(proc_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 12: DVBE Concentration & Levine Act § 84308 Dual Procurement Oversight Paradox."""
    m = proc_data["reproducible_data"]["dvbe_and_levine_act_metrics"]
    csa = m["dvbe_csa_2018_114_fy2017_18"]
    lao = m["dvbe_lao_5095_dec_2025"]
    levine = m["levine_act_section_84308_shift_2025"]

    top30_dollar_pct = round((csa["top_30_firms_awards_usd"] / csa["total_prime_dvbe_awards_usd"]) * 100.0, 1)
    top30_firm_pct = round((30 / csa["certified_dvbe_firms"]) * 100.0, 1)
    small_sub_change_pct = round(
        ((lao["small_subcontracts_under_10k_fy23_24"] - lao["small_subcontracts_under_10k_fy20_21"])
         / lao["small_subcontracts_under_10k_fy20_21"]) * 100.0, 1
    )
    threshold_change_pct = round(
        ((levine["threshold_after_usd"] - levine["threshold_before_usd"]) / levine["threshold_before_usd"]) * 100.0, 1
    )
    cure_change_pct = round(
        ((levine["cure_return_window_after_days"] - levine["cure_return_window_before_days"])
         / levine["cure_return_window_before_days"]) * 100.0, 1
    )

    assert top30_dollar_pct == 89.0
    assert top30_firm_pct == 1.8
    assert small_sub_change_pct == -53.1
    assert threshold_change_pct == 100.0
    assert cure_change_pct == 114.3

    return {
        "dvbe_certified_firms": csa["certified_dvbe_firms"],
        "dvbe_top30_share_of_certified_pct": top30_firm_pct,
        "dvbe_top30_share_of_prime_dollars_pct": top30_dollar_pct,
        "dvbe_mandatory_entities_missing_goal_pct": lao["mandatory_entities_missing_goal_fy23_24_pct"],
        "dvbe_osds_investigations": lao["osds_investigations_2021_to_apr_2025"],
        "dvbe_closed_no_violation_pct": lao["closed_cases_no_violation_pct"],
        "dvbe_suspended_firms_dec_2024": lao["suspended_dvbe_firms_dec_2024"],
        "dvbe_small_subcontracts_change_pct": small_sub_change_pct,
        "levine_threshold_before_usd": levine["threshold_before_usd"],
        "levine_threshold_after_usd": levine["threshold_after_usd"],
        "levine_threshold_change_pct": threshold_change_pct,
        "levine_cure_before_days": levine["cure_return_window_before_days"],
        "levine_cure_after_days": levine["cure_return_window_after_days"],
        "levine_cure_change_pct": cure_change_pct,
        "levine_exempt_contract_ceiling_usd": levine["newly_exempt_contract_ceiling_usd"],
    }


def collect_wave9_discoveries() -> list[dict[str, Any]]:
    """Load and deduplicate the 12 Wave 9 headline forensic discoveries from research files."""
    discoveries: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    for path in WAVE9_RESEARCH_FILES:
        payload = _load(path)
        for fd in payload.get("new_forensic_discoveries", []):
            fd_id = fd["id"].strip()
            if fd_id not in seen_ids:
                seen_ids.add(fd_id)
                discoveries.append(fd)
    assert len(discoveries) == 12, f"Expected 12 Wave 9 forensic discoveries, found {len(discoveries)}"
    return discoveries


def build_wave9_forensics() -> dict[str, Any]:
    """Build the complete deterministic Wave 9 original cross-database discoveries payload."""
    grants_data = _load(GRANTS_HEALTH_PATH)
    sd_data = _load(SPECIAL_DISTRICTS_PATH)
    np_data = _load(NONPROFIT_CROSSMATCH_PATH)
    proc_data = _load(PROCUREMENT_FPPC_PATH)

    d1_lag = compute_appropriation_to_delivery_lag(grants_data)
    d2_calaim = compute_medical_calaim_blindspot(grants_data)
    d3_fca_wave = compute_2026_ca_mega_fca_wave(grants_data)
    d4_sco_ledger = compute_sco_7yr_delinquency_ledger(sd_data)
    d5_water_ga = compute_water_ga_overhead_penalty(sd_data)
    d6_grand_jury = compute_grand_jury_synthesis(sd_data)
    d7_np_solvency = compute_nonprofit_114_solvency_index(np_data)
    d8_usa_overhang = compute_usaspending_990_obligation_overhang(np_data)
    d9_comp_div = compute_officer_comp_divergence(np_data)
    d10_dgs_ncb = compute_dgs_ncb_staircase_doublecount(proc_data)
    d11_post_fca = compute_post_fca_vendor_continuity(proc_data)
    d12_dvbe_levine = compute_dvbe_levine_act_paradox(proc_data)

    headline_discoveries = collect_wave9_discoveries()

    return {
        "metadata": {
            "title": "Wave 9 Original Cross-Database Forensic Discoveries (Grants/Healthcare, Special Districts, 114-Nonprofit 990×USASpending & DGS NCB/FCA/DVBE)",
            "as_of_date": AS_OF_DATE,
            "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "generator_script": "scripts/forensic_wave9_original.py",
            "counts": {
                "headline_discoveries": len(headline_discoveries),
                "appropriation_portfolios": d1_lag["portfolio_count"],
                "sco_delinquency_instances_7yr": d4_sco_ledger["total_delinquent_instances"],
                "water_districts_analyzed": d5_water_ga["total_districts_analyzed"],
                "grand_jury_counties": d6_grand_jury["county_count"],
                "nonprofits_crossmatched": d7_np_solvency["cohort_n_orgs"],
                "dgs_ncb_distinct_contracts": d10_dgs_ncb["distinct_contract_count"],
                "fca_vendors_crossmatched": d11_post_fca["continuing_vendor_count"] + d11_post_fca["contrast_vendor_count"],
            },
            "ethics_disclaimer": (
                "Non-partisan primary-source forensic cross-database analysis. Appropriation lag, "
                "balance-sheet leverage, sole-source NCB amendments, civil False Claims Act settlements "
                "without admission of liability, and statutory reporting delinquencies are NOT criminal "
                "fraud unless separately established by court conviction or formal admission."
            ),
        },
        "headline_discoveries": headline_discoveries,
        "appropriation_to_delivery_lag_index": d1_lag,
        "medi_cal_calaim_dual_blindspot": d2_calaim,
        "ca_2026_mega_fca_wave": d3_fca_wave,
        "sco_7yr_special_district_delinquency": d4_sco_ledger,
        "water_district_ga_overhead_penalty": d5_water_ga,
        "grand_jury_6county_synthesis": d6_grand_jury,
        "nonprofit_114_solvency_index": d7_np_solvency,
        "usaspending_990_obligation_overhang": d8_usa_overhang,
        "officer_comp_divergence_under_distress": d9_comp_div,
        "dgs_ncb_staircase_doublecount": d10_dgs_ncb,
        "post_fca_vendor_contracting_continuity": d11_post_fca,
        "dvbe_levine_act_oversight_paradox": d12_dvbe_levine,
        "methodology_and_ethics_disclaimer": {
            "methodology": (
                "All 12 Wave 9 cross-database discoveries are deterministically recomputed and "
                "assertion-verified in `scripts/forensic_wave9_original.py` directly from primary "
                "machine-readable tables embedded in `research/wave9_*.json`: live SCO Socrata API "
                "(`bythenumbers.sco.ca.gov`, 7 delinquency datasets + `m9u3-wdam`), ProPublica Nonprofit "
                "Explorer API v2 × USASpending.gov API v2 (114 CA 501(c)(3)s), DGS Open Data Portal "
                "NCB/SCR/LTB registry (Nov 30, 2026, 484 rows), HHS-OIG OAS-25-06-061, DOJ/CA-AG FCA "
                "settlements, LAO Reports 4954/5003/5095/5115/5210, CSA 2018-114/2023-115, and 6 County "
                "Civil Grand Jury reports (2024–2026)."
            ),
            "non_additive_and_scope_note": (
                "Metrics across bond/grant authorizations, healthcare FCA recoveries, special-district "
                "operating budgets, nonprofit Form 990 balance sheets, and federal/state procurement "
                "contracts are strictly non-additive and must never be summed into a single waste figure."
            ),
            "ethics_and_non_partisan_notice": (
                "Civil False Claims Act settlements without admission of liability, lawful sole-source "
                "amendments, administrative G&A ratios in wholesale/planning water agencies, and "
                "multi-year federal grant obligations outpacing lagged IRS Form 990 filings are explicitly "
                "distinguished from court-proven criminal fraud."
            ),
        },
    }


def main() -> None:
    payload = build_wave9_forensics()
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(
        f"OK: Generated {OUT_JSON.relative_to(REPO_ROOT)} | "
        f"Discoveries={len(payload['headline_discoveries'])} | "
        f"LagPortfolios={payload['appropriation_to_delivery_lag_index']['portfolio_count']} (${payload['appropriation_to_delivery_lag_index']['total_authorized_b']}B) | "
        f"SCO7yr={payload['sco_7yr_special_district_delinquency']['total_delinquent_instances']} | "
        f"WaterGA={payload['water_district_ga_overhead_penalty']['tiny_vs_large_weighted_ga_multiple']}x | "
        f"Nonprofits={payload['nonprofit_114_solvency_index']['cohort_n_orgs']} | "
        f"DGS_NCB_Inflation=+${round(payload['dgs_ncb_staircase_doublecount']['naive_double_count_inflation_usd']/1e9, 2)}B | "
        f"PostFCA={payload['post_fca_vendor_contracting_continuity']['aggregate_post_award_to_settlement_ratio']}x"
    )


if __name__ == "__main__":
    main()
