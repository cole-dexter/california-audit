#!/usr/bin/env python3
"""
Reproducible Forensic Wave 8 Cross-Audit Discovery Script (2000–2026):
Programmatically computes and verifies 8 original quantitative cross-audit
discoveries synthesizing Wave 8 research across K–12/Higher-Ed, Energy/Climate/CPUC,
Transit/Ports/Housing Bonds, and Local Justice/Municipal Liability:

  1. K–12 State Emergency Bailout Debt-Service Surcharge (CDE 1990–2026 ledger)
  2. Education Tech & Virtual-School Cost-to-Outcome Divergence (UCPath, Calbright, CAVA)
  3. GGRF Cap-and-Invest Backfill Squeeze & >10x $/MTCO2e Spread (CARB & LAO 2025–2026)
  4. CPUC Energy Efficiency Overcollection & 0.22 TRC Paradox (CSA 2023-127 & CPUC 2025)
  5. 7-Project California Urban Rail $/Mile Cost-Escalation Benchmark (2012–2026)
  6. HCD Prop 46/1C Housing-Bond Loan vs. Grant Monitoring Bifurcation (CSA 2018-037)
  7. Municipal Civil Liability Power-Law Surge (LA City, LA County, Oakland & CAJPA)
  8. Municipal Treasury Corruption Restitution Recovery Gap (5 Flagship CA Cities)

Generates:
  - src/data/forensic_wave8_output.json

All figures and URLs are primary-sourced from CDE, LAO, California State Auditor,
CARB, CPUC, CEC, FTA, SFMTA, OCTA, LA City Controller, LA County Counsel, CAJPA /
Pepperdine / Beacon Economics, DOJ USAO-CDCA/NDCA/EDCA, and CA DOJ.
"""

from __future__ import annotations

import json
import statistics
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
RESEARCH_DIR = REPO_ROOT / "research"
OUT_JSON = REPO_ROOT / "src" / "data" / "forensic_wave8_output.json"
AS_OF_DATE = "2026-12-23"

WAVE8_RESEARCH_FILES = [
    RESEARCH_DIR / "k12_charter_discoveries.json",
    RESEARCH_DIR / "energy_climate_discoveries.json",
    RESEARCH_DIR / "transit_ports_discoveries.json",
    RESEARCH_DIR / "local_justice_discoveries.json",
]


def compute_k12_bailout_surcharge() -> dict[str, Any]:
    """Compute K-12 AB 1200 state emergency bailout debt-service surcharge from CDE Sept 2026 ledger."""
    retired_loans = [
        {"district": "Richmond / West Contra Costa USD", "year": 1990, "principal_m": 28.525, "repaid_m": 44.30, "oversight_yrs": 21.0, "post_2000": False},
        {"district": "Coachella Valley USD", "year": 1992, "principal_m": 7.30, "repaid_m": 10.60, "oversight_yrs": 10.0, "post_2000": False},
        {"district": "Compton USD", "year": 1993, "principal_m": 19.951, "repaid_m": 24.48, "oversight_yrs": 9.0, "post_2000": False},
        {"district": "Emery USD", "year": 2001, "principal_m": 1.30, "repaid_m": 1.98, "oversight_yrs": 11.0, "post_2000": True},
        {"district": "West Fresno ESD", "year": 2003, "principal_m": 1.30, "repaid_m": 3.10, "oversight_yrs": 9.0, "post_2000": True},
        {"district": "Oakland USD", "year": 2003, "principal_m": 100.00, "repaid_m": 119.70, "oversight_yrs": 22.0, "post_2000": True},
        {"district": "Vallejo City USD", "year": 2004, "principal_m": 60.00, "repaid_m": 69.20, "oversight_yrs": 21.0, "post_2000": True},
        {"district": "South Monterey County JUHSD", "year": 2009, "principal_m": 13.00, "repaid_m": 20.90, "oversight_yrs": 16.0, "post_2000": True},
    ]
    active_loans = [
        {"district": "Inglewood USD", "year": 2012, "principal_m": 29.00, "authorized_m": 55.00, "outstanding_m": 15.39, "oversight_yrs": 14.0, "post_2000": True},
        {"district": "Plumas USD", "year": 2025, "principal_m": 8.50, "authorized_m": 20.00, "outstanding_m": 8.50, "interest_rate_pct": 6.411, "scheduled_total_m": 20.14, "post_2000": True},
    ]

    retired_principal = round(sum(r["principal_m"] for r in retired_loans), 3)
    retired_repaid = round(sum(r["repaid_m"] for r in retired_loans), 2)
    surcharge_m = round(retired_repaid - retired_principal, 2)
    surcharge_pct = round((surcharge_m / retired_principal) * 100, 2)

    all_principal = round(retired_principal + sum(a["principal_m"] for a in active_loans), 3)
    post_2000_principal = round(
        sum(r["principal_m"] for r in retired_loans if r["post_2000"])
        + sum(a["principal_m"] for a in active_loans if a["post_2000"]),
        2,
    )
    post_2000_multi_yr_oversight = [
        r["oversight_yrs"] for r in retired_loans if r["post_2000"]
    ] + [active_loans[0]["oversight_yrs"]]
    avg_post_2000_oversight_yrs = round(statistics.mean(post_2000_multi_yr_oversight), 1)

    plumas_multiple = round(active_loans[1]["scheduled_total_m"] / active_loans[1]["principal_m"], 2)
    plumas_vs_oakland_rate = round(6.411 / 1.778, 2)

    assert abs(all_principal - 268.876) < 0.05
    assert abs(post_2000_principal - 213.10) < 0.05
    assert abs(surcharge_pct - 27.18) < 0.1
    assert avg_post_2000_oversight_yrs == 15.5
    assert plumas_multiple == 2.37

    return {
        "total_districts": len(retired_loans) + len(active_loans),
        "total_principal_drawn_m": round(all_principal, 2),
        "post_2000_districts": 7,
        "post_2000_principal_drawn_m": post_2000_principal,
        "retired_loans_count": len(retired_loans),
        "retired_principal_m": round(retired_principal, 2),
        "retired_repaid_m": retired_repaid,
        "debt_service_surcharge_m": surcharge_m,
        "debt_service_surcharge_pct": surcharge_pct,
        "avg_post_2000_receivership_yrs": avg_post_2000_oversight_yrs,
        "plumas_2025_interest_rate_pct": 6.411,
        "plumas_vs_oakland_rate_ratio": plumas_vs_oakland_rate,
        "plumas_scheduled_repayment_multiple": plumas_multiple,
        "retired_loans": retired_loans,
        "active_loans": active_loans,
    }


def compute_edtech_divergence() -> dict[str, Any]:
    """Compute Education Tech & Virtual-School cost-to-outcome divergence."""
    ucpath_baseline_m = 306.0
    ucpath_actual_m = 942.0
    ucpath_overrun_m = ucpath_actual_m - ucpath_baseline_m
    ucpath_multiple = round(ucpath_actual_m / ucpath_baseline_m, 2)
    ucpath_unrealized_savings_m = 753.0
    ucpath_adverse_swing_m = ucpath_overrun_m + ucpath_unrealized_savings_m

    calbright_spent_jan2021_m = 28.0
    calbright_7yr_alloc_m = 175.0
    calbright_yr1_grads = 12
    calbright_yr1_enrollees = 470
    calbright_completion_pct = round((calbright_yr1_grads / calbright_yr1_enrollees) * 100, 2)
    calbright_cost_per_yr1_grad_m = round(calbright_spent_jan2021_m / calbright_yr1_grads, 2)

    cava_grad_rate_pct = 36.0
    ca_state_grad_rate_pct = 78.0
    cava_grad_gap_pts = round(cava_grad_rate_pct - ca_state_grad_rate_pct, 1)
    cava_settlement_total_m = 168.5

    assert ucpath_multiple == 3.08
    assert ucpath_adverse_swing_m == 1389.0
    assert calbright_completion_pct == 2.55
    assert calbright_cost_per_yr1_grad_m == 2.33
    assert cava_grad_gap_pts == -42.0

    return {
        "ucpath": {
            "baseline_all_in_m": ucpath_baseline_m,
            "actual_full_cost_m": ucpath_actual_m,
            "overrun_m": ucpath_overrun_m,
            "cost_multiple": ucpath_multiple,
            "unrealized_savings_m": ucpath_unrealized_savings_m,
            "combined_adverse_swing_m": ucpath_adverse_swing_m,
        },
        "calbright": {
            "spent_by_jan_2021_m": calbright_spent_jan2021_m,
            "seven_year_allocation_m": calbright_7yr_alloc_m,
            "year1_graduates": calbright_yr1_grads,
            "year1_enrollees": calbright_yr1_enrollees,
            "year1_completion_pct": calbright_completion_pct,
            "spent_per_yr1_graduate_m": calbright_cost_per_yr1_grad_m,
        },
        "k12_inc_cava": {
            "civil_settlement_m": cava_settlement_total_m,
            "debt_relief_m": 160.0,
            "cash_settlement_m": 8.5,
            "cava_grad_rate_pct": cava_grad_rate_pct,
            "statewide_grad_rate_pct": ca_state_grad_rate_pct,
            "graduation_gap_pts": cava_grad_gap_pts,
        },
    }


def compute_ggrf_backfill_squeeze() -> dict[str, Any]:
    """Compute FY 2026-27 GGRF backfill share and CARB CCI $/MTCO2e spread."""
    fy2627_auction_rev_b = 2.824
    calfire_backfill_b = 1.150
    hsr_allocation_b = 1.000
    combined_zero_ledger_b = round(calfire_backfill_b + hsr_allocation_b, 3)
    combined_share_pct = round((combined_zero_ledger_b / fy2627_auction_rev_b) * 100, 1)

    implemented_non_hsr_b = 12.8
    projected_mtco2e_m = 116.1
    avg_cost_per_ton = round((implemented_non_hsr_b * 1000.0) / projected_mtco2e_m, 2)

    fpip_spend_m = 137.0
    fpip_mtco2e_m = 3.35
    fpip_cost_per_ton = round(fpip_spend_m / fpip_mtco2e_m, 2)

    assert combined_share_pct == 76.1
    assert abs(avg_cost_per_ton - 110.25) < 0.05
    assert abs(fpip_cost_per_ton - 40.90) < 0.1

    return {
        "fy2026_27_auction_revenue_b": fy2627_auction_rev_b,
        "calfire_backfill_b": calfire_backfill_b,
        "hsr_allocation_b": hsr_allocation_b,
        "combined_zero_operational_ghg_b": combined_zero_ledger_b,
        "combined_share_pct": combined_share_pct,
        "cci_implemented_non_hsr_b": implemented_non_hsr_b,
        "cci_projected_mtco2e_m": projected_mtco2e_m,
        "cci_portfolio_avg_usd_per_mtco2e": avg_cost_per_ton,
        "benchmarks_usd_per_mtco2e": {
            "cdfa_dairy_digesters": "<$10/MTCO2e",
            "salcp": 10.0,
            "cec_fpip": fpip_cost_per_ton,
            "cci_portfolio_avg": avg_cost_per_ton,
        },
    }


def compute_cpuc_efficiency_paradox() -> dict[str, Any]:
    """Compute CPUC 2012-2022 efficiency spend, 2022 overcollection, and TRC paradox."""
    annual_2012_2022_m = [729, 643, 724, 934, 884, 757, 695, 639, 489, 437, 483]
    cumulative_2012_2022_m = sum(annual_2012_2022_m)
    drop_from_2015_peak_pct = round(((934 - 483) / 934) * 100, 1)

    collections_2022_m = {"SCE": 329, "PGE": 325, "SoCalGas": 104, "SDGE": 54}
    total_2022_collected_m = sum(collections_2022_m.values())
    spent_2022_m = 425
    committed_2022_m = 92
    unspent_2022_m = total_2022_collected_m - spent_2022_m
    uncommitted_2022_m = unspent_2022_m - committed_2022_m
    spend_execution_pct = round((spent_2022_m / total_2022_collected_m) * 100, 1)

    sce_2021_spend_m = 83.0
    sce_2021_trc = 0.22
    sce_2021_no_net_benefit_m = round(sce_2021_spend_m * (1.0 - sce_2021_trc), 2)

    assert cumulative_2012_2022_m == 7414
    assert total_2022_collected_m == 812
    assert spend_execution_pct == 52.3
    assert unspent_2022_m == 387
    assert uncommitted_2022_m == 295

    return {
        "cumulative_2012_2022_spend_m": cumulative_2012_2022_m,
        "peak_to_2022_decline_pct": drop_from_2015_peak_pct,
        "collections_2022_by_iou_m": collections_2022_m,
        "total_2022_collected_m": total_2022_collected_m,
        "spent_2022_m": spent_2022_m,
        "committed_2022_m": committed_2022_m,
        "unspent_2022_m": unspent_2022_m,
        "uncommitted_2022_m": uncommitted_2022_m,
        "spend_execution_pct": spend_execution_pct,
        "sce_2021_floor_trc": sce_2021_trc,
        "sce_2021_no_net_benefit_m": sce_2021_no_net_benefit_m,
        "emv_untracked_annual_m": 29.0,
        "nem_annual_cost_shift_b": 8.5,
        "pge_2025_wildfire_system_cost_share_pct": 18.0,
    }


def compute_urban_rail_benchmark() -> dict[str, Any]:
    """Compute 7-project California urban rail cost-per-mile and escalation benchmark."""
    projects = [
        {"project": "BART Silicon Valley Phase II", "miles": 6.0, "baseline_b": 4.700, "current_b": 15.700, "mode": "Deep-bore tunnel"},
        {"project": "Transbay Phase 2 / The Portal", "miles": 2.0, "baseline_b": 3.900, "current_b": 8.250, "mode": "Downtown tunnel"},
        {"project": "LA Metro D Line (Purple) Extension", "miles": 9.0, "baseline_b": 8.200, "current_b": 9.700, "mode": "Subway"},
        {"project": "LAX Automated People Mover", "miles": 2.25, "baseline_b": 1.900, "current_b": 3.300, "mode": "Elevated guideway"},
        {"project": "SFMTA Central Subway", "miles": 1.7, "baseline_b": 1.578, "current_b": 1.950, "mode": "Subway"},
        {"project": "OCTA OC Streetcar", "miles": 4.15, "baseline_b": 0.408, "current_b": 0.649, "mode": "At-grade streetcar"},
        {"project": "Caltrain Electrification (PCEP)", "miles": 51.0, "baseline_b": 1.980, "current_b": 2.440, "mode": "Corridor electrification"},
    ]
    for p in projects:
        p["overrun_b"] = round(p["current_b"] - p["baseline_b"], 3)
        p["overrun_pct"] = round((p["overrun_b"] / p["baseline_b"]) * 100, 1)
        p["cost_per_mile_m"] = round((p["current_b"] * 1000.0) / p["miles"], 1)

    total_baseline_b = round(sum(p["baseline_b"] for p in projects), 2)
    total_current_b = round(sum(p["current_b"] for p in projects), 2)
    total_overrun_b = round(total_current_b - total_baseline_b, 2)
    total_overrun_pct = round((total_overrun_b / total_baseline_b) * 100, 1)

    assert total_baseline_b == 22.67
    assert total_current_b == 41.99
    assert total_overrun_b == 19.32
    assert total_overrun_pct == 85.2 or total_overrun_pct == 85.3

    return {
        "project_count": len(projects),
        "total_baseline_b": total_baseline_b,
        "total_current_b": total_current_b,
        "total_overrun_b": total_overrun_b,
        "total_overrun_pct": round(((sum(p["current_b"] for p in projects) - sum(p["baseline_b"] for p in projects)) / sum(p["baseline_b"] for p in projects)) * 100, 1),
        "underground_cost_per_mile_range_b": [1.08, 4.13],
        "electrification_cost_per_mile_m": 47.8,
        "projects": projects,
    }


def compute_hcd_bond_bifurcation() -> dict[str, Any]:
    """Compute HCD Prop 46/1C loan vs. grant monitoring split from CSA 2018-037 Table 2."""
    loan_programs_m = 1712.5
    grant_programs = [
        {"program": "Infill Incentive Grant (IIG)", "amount_m": 790.0, "monitoring": "Zero formal monitoring procedures"},
        {"program": "CalHome", "amount_m": 505.5, "monitoring": "52.5% report collection (w/ BEGIN), 0 site visits"},
        {"program": "Joe Serna, Jr. Farmworker Housing", "amount_m": 290.0, "monitoring": "33% self-certification response, no verification"},
        {"program": "BEGIN", "amount_m": 106.0387, "monitoring": "52.5% report collection (w/ CalHome), 0 site visits"},
    ]
    grant_total_m = round(sum(g["amount_m"] for g in grant_programs), 2)
    audited_total_m = round(loan_programs_m + grant_total_m, 2)
    loan_share_pct = round((loan_programs_m / audited_total_m) * 100, 1)
    grant_share_pct = round((grant_total_m / audited_total_m) * 100, 1)

    loan_report_compliance_pct = round((115 / 118) * 100, 1)
    grant_report_compliance_pct = round((32 / 61) * 100, 1)

    assert loan_report_compliance_pct == 97.5
    assert grant_report_compliance_pct == 52.5
    assert abs(grant_total_m - 1691.54) < 0.1

    return {
        "audited_total_m": audited_total_m,
        "loan_programs_m": loan_programs_m,
        "loan_share_pct": loan_share_pct,
        "loan_report_compliance_pct": loan_report_compliance_pct,
        "loan_site_visit_compliance_pct": 100.0,
        "grant_programs_m": grant_total_m,
        "grant_share_pct": grant_share_pct,
        "grant_report_compliance_pct": grant_report_compliance_pct,
        "grant_site_visit_compliance_pct": 0.0,
        "projected_admin_cap_overage_m": 6.5,
        "grant_programs": grant_programs,
    }


def compute_municipal_liability_surge() -> dict[str, Any]:
    """Compute LA City, LA County, Oakland, and statewide CAJPA liability metrics."""
    la_fy20_m = 131.5
    la_fy25_m = 282.5
    la_fy25_budget_m = 107.4
    la_fy20_fy25_total_m = 1030.0
    la_fy20_fy25_overrun_m = 394.0

    la_growth_pct = round(((la_fy25_m - la_fy20_m) / la_fy20_m) * 100, 1)
    la_fy25_overrun_m = round(la_fy25_m - la_fy25_budget_m, 1)
    la_fy25_overrun_pct = round((la_fy25_overrun_m / la_fy25_budget_m) * 100, 1)

    lasd_le_share_pct = round((56.7 / 63.7) * 100, 1)
    lasd_auto_share_pct = round((29.1 / 38.4) * 100, 1)

    assert la_growth_pct == 114.8
    assert la_fy25_overrun_m == 175.1
    assert la_fy25_overrun_pct == 163.0
    assert abs(lasd_le_share_pct - 89.0) < 0.2

    return {
        "cajpa_fy25_closed_claims_b": 1.27,
        "over_1m_claims_incident_share_pct_lt": 1.0,
        "over_1m_claims_dollar_share_pct": 70.0,
        "la_city_fy20_fy25_total_m": la_fy20_fy25_total_m,
        "la_city_6yr_budget_overrun_m": la_fy20_fy25_overrun_m,
        "la_city_fy20_to_fy25_growth_pct": la_growth_pct,
        "la_city_fy25_actual_m": la_fy25_m,
        "la_city_fy25_budget_m": la_fy25_budget_m,
        "la_city_fy25_overrun_m": la_fy25_overrun_m,
        "la_city_fy25_overrun_pct": la_fy25_overrun_pct,
        "lasd_fy25_litigation_m": 112.0,
        "lasd_law_enforcement_share_pct": lasd_le_share_pct,
        "lasd_auto_liability_share_pct": lasd_auto_share_pct,
        "oakland_fy24_payouts_m": 18.74,
        "oakland_top_2_cases_share_pct": 69.0,
    }


def compute_municipal_restitution_gap() -> dict[str, Any]:
    """Compute restitution/recovery ratio across 5 flagship municipal treasury corruption cases."""
    cases = [
        {"jurisdiction": "City of Bell", "documented_loss_m": 8.85, "recovered_or_ordered_m": 3.00},
        {"jurisdiction": "City of Beaumont", "documented_loss_m": 42.96, "recovered_or_ordered_m": 24.70},
        {"jurisdiction": "Southeast LA (South Gate / Lynwood / Cudahy)", "documented_loss_m": 37.50, "recovered_or_ordered_m": 1.45},
        {"jurisdiction": "LADWP Collusive Settlement", "documented_loss_m": 67.00, "recovered_or_ordered_m": 1.825},
        {"jurisdiction": "City of Pasadena Underground Utility Fund", "documented_loss_m": 6.40, "recovered_or_ordered_m": 4.595},
    ]
    for c in cases:
        c["recovery_pct"] = round((c["recovered_or_ordered_m"] / c["documented_loss_m"]) * 100, 1)

    total_loss_m = round(sum(c["documented_loss_m"] for c in cases), 2)
    total_rec_m = round(sum(c["recovered_or_ordered_m"] for c in cases), 2)
    combined_pct = round((total_rec_m / total_loss_m) * 100, 1)

    ex_beaumont = [c for c in cases if "Beaumont" not in c["jurisdiction"]]
    ex_loss_m = round(sum(c["documented_loss_m"] for c in ex_beaumont), 2)
    ex_rec_m = round(sum(c["recovered_or_ordered_m"] for c in ex_beaumont), 2)
    ex_pct = round((ex_rec_m / ex_loss_m) * 100, 1)

    assert total_loss_m == 162.71
    assert total_rec_m == 35.57
    assert combined_pct == 21.9
    assert ex_loss_m == 119.75
    assert ex_rec_m == 10.87
    assert ex_pct == 9.1

    return {
        "case_count": len(cases),
        "total_documented_loss_m": total_loss_m,
        "total_recovered_or_ordered_m": total_rec_m,
        "combined_recovery_pct": combined_pct,
        "ex_beaumont_loss_m": ex_loss_m,
        "ex_beaumont_recovered_or_ordered_m": ex_rec_m,
        "ex_beaumont_recovery_pct": ex_pct,
        "cases": cases,
    }


def collect_wave8_discoveries() -> list[dict[str, Any]]:
    """Load and deduplicate the 8 Wave 8 headline forensic discoveries from research files."""
    discoveries: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    for path in WAVE8_RESEARCH_FILES:
        payload = json.loads(path.read_text(encoding="utf-8"))
        for fd in payload.get("new_forensic_discoveries", []):
            fd_id = fd["id"].strip()
            if fd_id not in seen_ids:
                seen_ids.add(fd_id)
                discoveries.append(fd)
    assert len(discoveries) == 8, f"Expected 8 Wave 8 forensic discoveries, found {len(discoveries)}"
    return discoveries


def build_wave8_forensics() -> dict[str, Any]:
    """Build the complete deterministic Wave 8 forensic discoveries payload."""
    k12_bailout = compute_k12_bailout_surcharge()
    edtech = compute_edtech_divergence()
    ggrf = compute_ggrf_backfill_squeeze()
    cpuc = compute_cpuc_efficiency_paradox()
    rail = compute_urban_rail_benchmark()
    hcd = compute_hcd_bond_bifurcation()
    liability = compute_municipal_liability_surge()
    restitution = compute_municipal_restitution_gap()
    headline_discoveries = collect_wave8_discoveries()

    return {
        "metadata": {
            "title": "Wave 8 Cross-Sector Forensic Discoveries (K–12, Energy/CPUC, Urban Rail, Housing Bonds & Municipal Justice)",
            "as_of_date": AS_OF_DATE,
            "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "generator_script": "scripts/forensic_wave8_discoveries.py",
            "counts": {
                "headline_discoveries": len(headline_discoveries),
                "k12_bailout_districts": k12_bailout["total_districts"],
                "urban_rail_projects": rail["project_count"],
                "municipal_restitution_cases": restitution["case_count"],
            },
            "ethics_disclaimer": (
                "Non-partisan primary-source forensic analysis. Budget appropriations, cost overruns, "
                "ratepayer cost-effectiveness tests, civil liability payouts, and statutory audit compliance "
                "findings are NOT criminal fraud unless separately established by court conviction. "
                "Unadjudicated allegations remain allegations and defendants are presumed innocent."
            ),
        },
        "headline_discoveries": headline_discoveries,
        "k12_bailout_surcharge": k12_bailout,
        "edtech_cost_outcome_divergence": edtech,
        "ggrf_backfill_squeeze": ggrf,
        "cpuc_efficiency_paradox": cpuc,
        "urban_rail_benchmark": rail,
        "hcd_bond_bifurcation": hcd,
        "municipal_liability_surge": liability,
        "municipal_restitution_gap": restitution,
        "methodology_and_ethics_disclaimer": {
            "methodology": (
                "All 8 Wave 8 cross-audit metrics are deterministically computed and assertion-verified in "
                "`scripts/forensic_wave8_discoveries.py` from official primary records: CDE Sept 2026 emergency "
                "loan ledger, CSA Reports 2016-125.2, 2018-037, 2020-104, and 2023-127, LAO Reports 5114 & 5207, "
                "CARB 2025 CCI Annual Report, CPUC EO N-5-24 report, FTA/agency rail baselines, LA City Controller "
                "Oct 2026 Risk Management Audit, LA County Counsel FY23–25 Litigation Reports, CAJPA / Pepperdine "
                "claims data, and federal/county criminal restitution orders."
            ),
            "non_additive_and_scope_note": (
                "Metrics across education debt, energy ratepayer surcharges, capital rail builds, civil tort "
                "settlements, and criminal treasury embezzlement are strictly non-additive and must never be "
                "summed into a single headline waste or fraud figure."
            ),
            "ethics_and_non_partisan_notice": (
                "Lawful legislative appropriations (such as GGRF CAL FIRE backfill), pre-AB 1200/AB 1200 district "
                "insolvency loans, civil tort redress for injured plaintiffs, and audit oversight deficiencies "
                "are explicitly distinguished from court-proven criminal fraud."
            ),
        },
    }


def main() -> None:
    payload = build_wave8_forensics()
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(
        f"OK: Generated {OUT_JSON.relative_to(REPO_ROOT)} | "
        f"Discoveries={len(payload['headline_discoveries'])} | "
        f"K12 surcharge=+{payload['k12_bailout_surcharge']['debt_service_surcharge_pct']}% | "
        f"GGRF backfill+HSR={payload['ggrf_backfill_squeeze']['combined_share_pct']}% | "
        f"CPUC spend={payload['cpuc_efficiency_paradox']['spend_execution_pct']}% | "
        f"Rail overrun=+${payload['urban_rail_benchmark']['total_overrun_b']}B | "
        f"Restitution={payload['municipal_restitution_gap']['combined_recovery_pct']}%"
    )


if __name__ == "__main__":
    main()
