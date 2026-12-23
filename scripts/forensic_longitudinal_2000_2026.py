#!/usr/bin/env python3
"""
Reproducible 26-Year Longitudinal Forensic Audit Script (2000-2026):
  1. 27-Fiscal-Year California State Budget & Boom-Bust Series (FY 2000-01 to FY 2026-27)
     + Quantitative Boom-Time Oversight Lag Analysis
  2. 26-Year "Repeat-Failure Playbook" Quantitative Taxonomy (6 Structural Archetypes)
  3. California State Auditor Local High-Risk & Under-Reported Special-District Watchlist (12 Audits)
  4. Extended 2000-2017 Chronological Timeline Milestones (18 Verified Events)

Generates:
  - research/12_forensic_26yr_discoveries.json
  - research/12_forensic_26yr_discoveries.md

All budget figures, CSA report IDs, DOJ/SEC/DA records, and URLs are primary-sourced
from California DOF (Chart A & Chart B, July 2026), LAO, California State Auditor,
U.S. DOJ, SEC, FCMAT, and existing src/data/audit-dataset.json.
"""

from __future__ import annotations

import json
import statistics
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
DATASET_PATH = REPO_ROOT / "src" / "data" / "audit-dataset.json"
OUT_JSON = REPO_ROOT / "research" / "12_forensic_26yr_discoveries.json"
OUT_MD = REPO_ROOT / "research" / "12_forensic_26yr_discoveries.md"
AS_OF_DATE = "2026-12-23"


def load_existing_dataset() -> dict[str, Any]:
    with DATASET_PATH.open("r", encoding="utf-8") as fh:
        dataset = json.load(fh)
    # Budget context is a source input, not the previous generated snapshot.
    with (REPO_ROOT / "data" / "budget_context.json").open("r", encoding="utf-8") as fh:
        dataset["budget_context"]["historical_budgets"] = json.load(fh)["historical_budgets"]
    return dataset


def build_historical_budget_2000_2026(existing_dataset: dict[str, Any]) -> dict[str, Any]:
    """
    Constructs a complete 27-fiscal-year California budget series (FY 2000-01 to FY 2026-27).
    - FY 2000-01 through FY 2018-19: Exact California Department of Finance (DOF)
      Chart B (Historical Data: Budget Expenditures, July 2026) and Chart A
      (General Fund Budget Summary, July 2026), converted from $ millions to $ billions.
    - FY 2019-20 through FY 2026-27: Matches exact Enacted Budget figures in
      src/data/audit-dataset.json (`budget_context.historical_budgets`) while also
      recording DOF Chart B July 2026 actuals/revised figures for methodological transparency.
    """
    # Exact DOF Chart B & Chart A values ($ in millions) for FY 2000-01 through FY 2018-19
    # Source: https://dof.ca.gov/media/docs/budget/historical-budget-information/summary-schedules-and-historical-charts/CHART-B.pdf
    # Source: https://dof.ca.gov/media/docs/budget/historical-budget-information/summary-schedules-and-historical-charts/CHART-A.pdf
    dof_2000_2018_millions = [
        # (fy, gf_exp, spec_exp, bond_exp, state_tot, fed_exp, all_tot, gf_rev, sfeu, era, phase, note)
        (
            "2000-01", 78052.9, 13971.5, 4357.1, 96381.5, 41272.8, 137654.3, 71428.1, 1309.6,
            "Dot-Com Bust & Energy Crisis (2000-2004)", "boom",
            "Dot-com IPO/capital-gains peak (+17.4% GF jump over FY 1999-00); California Electricity Crisis erupts, leading DWR into $42.6B in emergency power contracts."
        ),
        (
            "2001-02", 76751.7, 19448.1, 3020.2, 99220.0, 46622.6, 145842.6, 72238.6, -3535.2,
            "Dot-Com Bust & Energy Crisis (2000-2004)", "bust",
            "Dot-com revenue collapse drives SFEU to -$3.54B; CSA audits $42.6B DWR power contracts (2001-009) and $95M no-bid Oracle ELA (2001-128)."
        ),
        (
            "2002-03", 77482.1, 18282.0, 11014.5, 106778.6, 54732.6, 161511.2, 80563.6, 678.6,
            "Dot-Com Bust & Energy Crisis (2000-2004)", "bust",
            "Multi-billion structural deficit triggers $9.24B Economic Recovery Bond accounting offset, bond surge ($11.0B), and historic 2003 gubernatorial recall."
        ),
        (
            "2003-04", 78345.2, 18891.9, 6986.1, 104223.2, 52419.9, 156643.1, 76774.1, 2847.4,
            "Dot-Com Bust & Energy Crisis (2000-2004)", "bust",
            "Voters pass Props 57 & 58 (Mar 2004): $15B Economic Recovery Bonds to refinance accumulated deficit plus constitutional balanced-budget & initial BSA rules."
        ),
        (
            "2004-05", 79804.0, 22191.7, 5595.5, 107591.2, 52121.7, 159712.9, 82209.5, 9112.3,
            "Housing Boom & Pre-Crash Peak (2004-2008)", "recovery",
            "Housing & equity rebound lifts GF revenues +7.1% and restores SFEU to $9.11B; Bay Bridge East Span costs escalate sharply."
        ),
        (
            "2005-06", 91591.5, 22716.4, 5304.2, 119612.1, 53568.7, 173180.8, 93427.1, 10071.4,
            "Housing Boom & Pre-Crash Peak (2004-2008)", "boom",
            "Housing boom drives +14.8% GF expenditure surge ($91.6B) and $10.07B SFEU; FI$Cal accounting modernization planning begins."
        ),
        (
            "2006-07", 101413.0, 22554.0, 6001.0, 129968.0, 52935.1, 182903.1, 95415.4, 3014.8,
            "Housing Boom & Pre-Crash Peak (2004-2008)", "boom",
            "GF crosses $100B for the first time ($101.4B, +10.7%); first Prop 58 BSA transfers occur while structural spending outpaces revenue growth."
        ),
        (
            "2007-08", 102985.7, 26673.8, 8405.3, 138064.8, 56211.3, 194276.1, 102574.0, 1296.3,
            "Housing Boom & Pre-Crash Peak (2004-2008)", "boom",
            "Pre-crash GF peak ($103.0B); housing downturn forces $1.49B BSA clawback; City of Vallejo files Chapter 9 bankruptcy (May 2008)."
        ),
        (
            "2008-09", 90940.4, 23843.8, 7601.8, 122386.0, 73089.6, 195475.6, 82772.1, -7391.4,
            "Great Recession Austerity & Bankruptcies (2008-2012)", "bust",
            "Great Recession slashes GF revenues -19.3% ($102.6B -> $82.8B) and SFEU to -$7.39B; voters approve Prop 1A ($9.95B HSR bond, Nov 2008); federal ARRA aid ramps up."
        ),
        (
            "2009-10", 87236.7, 23514.0, 6250.2, 117000.9, 89088.2, 206089.1, 87041.1, -6112.6,
            "Great Recession Austerity & Bankruptcies (2008-2012)", "bust",
            "State issues registered warrants (IOUs) and furloughs workers; federal stimulus lifts federal funds to $89.1B; City of Bell scandal breaks (Jul-Sep 2010)."
        ),
        (
            "2010-11", 91549.1, 33432.1, 6000.0, 130981.2, 84764.3, 215745.5, 93488.9, -3797.3,
            "Great Recession Austerity & Bankruptcies (2008-2012)", "bust",
            "Continued Prop 58 BSA suspension and -$3.80B SFEU; CSA Report 2010-102 flags $1.9B lifetime risk on Court Case Management System (CCMS)."
        ),
        (
            "2011-12", 86403.5, 33853.3, 6104.2, 126361.0, 73062.8, 199423.8, 87070.8, -2233.1,
            "Great Recession Austerity & Bankruptcies (2008-2012)", "bust",
            "GF trough ($86.4B, -16.1% below FY 2007-08 peak); Judicial Council scraps $500M CCMS (Mar 2012); Stockton & San Bernardino file Chapter 9 (Jun-Aug 2012)."
        ),
        (
            "2012-13", 96562.1, 37724.3, 6714.6, 141001.0, 70431.4, 211432.4, 99915.2, 1572.9,
            "Prop 30 / Prop 2 Recovery & Expansion (2012-2019)", "recovery",
            "Voters pass Prop 30 temporary income/sales taxes (Nov 2012), returning SFEU to positive (+$1.57B); State Parks $54M audit (2012-121.1) & MyCalPAYS $254M termination."
        ),
        (
            "2013-14", 100005.2, 38311.4, 4493.7, 142810.3, 72583.3, 215393.6, 103374.7, 4619.0,
            "Prop 30 / Prop 2 Recovery & Expansion (2012-2019)", "recovery",
            "GF returns to $100B+ ($100.0B) six years after FY 2007-08 peak; Bay Bridge East Span opens at $6.5B (Sep 2013)."
        ),
        (
            "2014-15", 113447.7, 41701.7, 5145.0, 160294.4, 90049.5, 250343.9, 111789.4, 2478.4,
            "Prop 30 / Prop 2 Recovery & Expansion (2012-2019)", "recovery",
            "Voters approve Prop 2 (Nov 2014) establishing mandatory capital-gains Rainy Day Fund (BSA) deposits & debt paydowns; ACA Medi-Cal expansion lifts federal funds +24%."
        ),
        (
            "2015-16", 114464.8, 42099.9, 3644.0, 160208.7, 90690.3, 250899.0, 115660.6, 3524.2,
            "Prop 30 / Prop 2 Recovery & Expansion (2012-2019)", "recovery",
            "First full year of Prop 2 mandatory BSA deposits; CSA exposes Central Basin MWD (2015-102) & State Controller flags Beaumont/Industry internal control collapses."
        ),
        (
            "2016-17", 119291.5, 44248.8, 2339.6, 165879.9, 95337.5, 261217.4, 119981.5, 4537.4,
            "Prop 30 / Prop 2 Recovery & Expansion (2012-2019)", "recovery",
            "Voters extend Prop 30 upper-income brackets via Prop 55; Oroville Dam spillway fails (Feb 2017, $1.1B rebuild); Capitol bribery sentencings (Yee, Calderon)."
        ),
        (
            "2017-18", 124756.1, 49654.7, 2905.2, 177316.0, 92351.8, 269667.8, 131115.7, 10034.6,
            "Prop 30 / Prop 2 Recovery & Expansion (2012-2019)", "boom",
            "Strong equity/tech gains lift GF revenues +9.3% and SFEU to $10.03B; SB 1 gas tax boosts transportation special funds."
        ),
        (
            "2018-19", 140387.0, 57152.1, 5703.9, 203243.0, 97202.2, 300445.2, 140059.6, 8104.8,
            "Prop 30 / Prop 2 Recovery & Expansion (2012-2019)", "boom",
            "Total State Funds cross $200B ($203.2B) and All Funds cross $300B ($300.4B); multi-billion homelessness block grants begin scaling up."
        ),
    ]

    # Exact DOF Chart B actuals for 2019-20..2026-27 ($ in millions) to cross-reference enacted figures
    dof_2019_2026_chart_b_gf_m = {
        "2019-20": (146285.3, 208090.0, 357086.0, 2381.7),
        "2020-21": (162129.1, 226589.5, 498883.5, 34057.7),
        "2021-22": (216784.8, 270694.3, 442236.3, 50537.8),
        "2022-23": (195189.3, 274039.4, 413780.6, 36549.6),
        "2023-24": (205670.5, 303245.8, 452729.6, 23977.1),
        "2024-25": (231190.2, 317133.1, 477224.6, 28709.2),
        "2025-26": (245302.9, 346953.2, 525375.3, 29223.0),
        "2026-27": (251477.2, 351709.8, 538899.8, 4500.0),
    }

    existing_19_26 = existing_dataset["budget_context"]["historical_budgets"]
    phase_map_19_26 = {
        "2019-20": "boom",
        "2020-21": "whiplash",
        "2021-22": "boom",
        "2022-23": "boom",
        "2023-24": "bust",
        "2024-25": "bust",
        "2025-26": "bust",
        "2026-27": "whiplash",
    }

    series: list[dict[str, Any]] = []
    for row in dof_2000_2018_millions:
        fy, gf, spec, bond, state_tot, fed, all_tot, gf_rev, sfeu, era, phase, note = row
        start_yr = int(fy.split("-")[0])
        series.append({
            "fiscal_year": fy,
            "start_year": start_yr,
            "data_basis": "DOF Chart B/A Historical Actuals (July 2026)",
            "general_fund_billions": round(gf / 1000.0, 1),
            "special_funds_billions": round(spec / 1000.0, 1),
            "bond_funds_billions": round(bond / 1000.0, 1),
            "total_state_funds_billions": round(state_tot / 1000.0, 1),
            "federal_funds_billions": round(fed / 1000.0, 1),
            "total_all_funds_billions": round(all_tot / 1000.0, 1),
            "gf_revenues_billions": round(gf_rev / 1000.0, 1),
            "sfeu_ending_billions": round(sfeu / 1000.0, 2),
            "dof_actual_gf_billions": round(gf / 1000.0, 1),
            "fiscal_era": era,
            "cycle_phase": phase,
            "major_event_note": note,
        })

    for b in existing_19_26:
        fy = b["fiscal_year"]
        start_yr = int(fy.split("-")[0])
        cb_gf, cb_state, cb_all, cb_sfeu = dof_2019_2026_chart_b_gf_m[fy]
        series.append({
            "fiscal_year": fy,
            "start_year": start_yr,
            "data_basis": "Enacted/revised budget (data/budget_context.json) + DOF Chart B July 2026 comparison",
            "general_fund_billions": b["general_fund_billions"],
            "special_funds_billions": b["special_funds_billions"],
            "bond_funds_billions": b["bond_funds_billions"],
            "total_state_funds_billions": b["total_state_funds_billions"],
            "federal_funds_billions": b["federal_funds_billions"],
            "total_all_funds_billions": b["total_all_funds_billions"],
            "gf_revenues_billions": b["gf_revenues_before_bsa_billions"],
            "sfeu_ending_billions": round(cb_sfeu / 1000.0, 2),
            "ending_bsa_reserve_billions": b["ending_bsa_reserve_billions"],
            "surplus_or_deficit_billions": b["surplus_or_deficit_billions"],
            "dof_actual_gf_billions": round(cb_gf / 1000.0, 1),
            "dof_actual_state_funds_billions": round(cb_state / 1000.0, 1),
            "fiscal_era": "Pandemic Windfall, Whiplash & AI Surge (2019-2026)",
            "cycle_phase": phase_map_19_26[fy],
            "major_event_note": b["notes"],
        })

    # Compute YoY growth rates dynamically
    for i, item in enumerate(series):
        if i == 0:
            item["yoy_gf_pct_change"] = None
            item["yoy_state_funds_pct_change"] = None
            item["yoy_all_funds_pct_change"] = None
        else:
            prev = series[i - 1]
            item["yoy_gf_pct_change"] = round(
                (item["general_fund_billions"] - prev["general_fund_billions"])
                / prev["general_fund_billions"] * 100.0,
                2,
            )
            item["yoy_state_funds_pct_change"] = round(
                (item["total_state_funds_billions"] - prev["total_state_funds_billions"])
                / prev["total_state_funds_billions"] * 100.0,
                2,
            )
            item["yoy_all_funds_pct_change"] = round(
                (item["total_all_funds_billions"] - prev["total_all_funds_billions"])
                / prev["total_all_funds_billions"] * 100.0,
                2,
            )

    # Compute longitudinal summary statistics
    gf_2000 = series[0]["general_fund_billions"]
    gf_2026 = series[-1]["general_fund_billions"]
    state_2000 = series[0]["total_state_funds_billions"]
    state_2026 = series[-1]["total_state_funds_billions"]
    all_2000 = series[0]["total_all_funds_billions"]
    all_2026 = series[-1]["total_all_funds_billions"]

    gf_growth_pct = round((gf_2026 - gf_2000) / gf_2000 * 100.0, 1)
    state_growth_pct = round((state_2026 - state_2000) / state_2000 * 100.0, 1)
    all_growth_pct = round((all_2026 - all_2000) / all_2000 * 100.0, 1)
    gf_cagr_pct = round(((gf_2026 / gf_2000) ** (1.0 / 26.0) - 1.0) * 100.0, 2)
    state_cagr_pct = round(((state_2026 / state_2000) ** (1.0 / 26.0) - 1.0) * 100.0, 2)

    yoy_gfs = [r["yoy_gf_pct_change"] for r in series[1:] if r["yoy_gf_pct_change"] is not None]
    gf_volatility_stdev = round(statistics.stdev(yoy_gfs), 2)
    max_gf_jump = max(series[1:], key=lambda r: r["yoy_gf_pct_change"])
    max_gf_drop = min(series[1:], key=lambda r: r["yoy_gf_pct_change"])

    # Quantify the 3 historic boom-bust cycles and the Boom-Time Oversight Lag
    boom_bust_cycles = [
        {
            "cycle_id": "cycle-1-dotcom-energy",
            "name": "Cycle 1: Dot-Com Boom, Energy Crisis & Deficit Refinancing (2000-2004)",
            "boom_years": "FY 1999-00 to FY 2000-01",
            "bust_years": "FY 2001-02 to FY 2003-04",
            "gf_peak_billions": 78.1,
            "gf_trough_billions": 76.8,
            "sfeu_swing_billions": round(-3.54 - 8.67, 2),  # FY99-00 $8.67B -> FY01-02 -$3.54B
            "oversight_lag_years": "1-2 years",
            "boom_disbursement_trigger": "Emergency electricity market intervention (AB 1X, Jan 2001) & flush FY 2000-01 IT budgets ($95M Oracle ELA signed May 2001).",
            "lagged_audit_exposures": [
                "CSA 2001-009 (Dec 2001): $42.6B in rushed DWR long-term power contracts with supplier-favorable terms.",
                "CSA 2001-128 (Apr 2002): $95M no-bid Oracle ELA projected to cost $6M-$41M more than no contract; rescinded Jul 2002.",
                "Props 57 & 58 (Mar 2004): $15B Economic Recovery Bonds required to refinance accumulated deficit."
            ],
        },
        {
            "cycle_id": "cycle-2-housing-great-recession",
            "name": "Cycle 2: Housing Boom & Great Recession Austerity Wave (2004-2012)",
            "boom_years": "FY 2004-05 to FY 2007-08",
            "bust_years": "FY 2008-09 to FY 2011-12",
            "gf_peak_billions": 103.0,
            "gf_trough_billions": 86.4,
            "gf_peak_to_trough_pct": round((86.4 - 103.0) / 103.0 * 100.0, 1),
            "sfeu_swing_billions": round(-7.39 - 10.07, 2),  # FY05-06 $10.07B -> FY08-09 -$7.39B
            "oversight_lag_years": "2-4 years",
            "boom_disbursement_trigger": "29.0% GF expansion ($79.8B -> $103.0B) + municipal bond/pension expansions & mega-IT starts (CCMS, MyCalPAYS, FI$Cal).",
            "lagged_audit_exposures": [
                "Vallejo (2008), Stockton (2012), San Bernardino (2012) & Mammoth Lakes (2012) Chapter 9 municipal bankruptcies.",
                "City of Bell municipal salary/pension fraud exposed (Jul-Sep 2010) after years of hidden charter pay hikes.",
                "CSA 2010-102 (Feb 2011) & CCMS $500M termination (Mar 2012); State Parks $54M reporting gap (2012-121.1); MyCalPAYS $254M termination (2013)."
            ],
        },
        {
            "cycle_id": "cycle-3-pandemic-ai-whiplash",
            "name": "Cycle 3: Pandemic Windfall, Capital-Gains Whiplash & AI Revenue Surge (2019-2026)",
            "boom_years": "FY 2020-21 (actuals) to FY 2022-23 (+ FY 2026-27 AI surge)",
            "bust_years": "FY 2023-24 to FY 2025-26",
            "gf_peak_billions": 234.4,
            "gf_trough_billions": 211.5,
            "gf_peak_to_trough_pct": round((211.5 - 234.4) / 234.4 * 100.0, 1),
            "enacted_surplus_to_deficit_swing_billions": round(-55.0 - 97.5, 1),
            "oversight_lag_years": "1-3 years",
            "boom_disbursement_trigger": "$177B pandemic UI disbursement, $3.7B+ emergency no-bid COVID contracts, and $24B FY 2018-23 homelessness expansion amid record $97.5B FY 2022-23 surplus.",
            "lagged_audit_exposures": [
                "CSA 2020-628.2 (Jan 2021) & EDD (Oct 2022): $20.0B-$32.6B pandemic UI fraud exposure.",
                "CSA 2023-102.1 (Apr 2024): $24.0B homelessness allocations lacked consistent outcome data across 3 of 5 audited programs.",
                "Alvarez & Marsal (Mar 2025) LAHSA collapse, CSA 2025-602/603/605 (Jul-Oct 2026) FI$Cal/dams/Medi-Cal High-Risk flags, and $15B+/yr structural deficit outlook (LAO Report 5214, Nov 2026)."
            ],
        },
    ]

    return {
        "fiscal_years_count": len(series),
        "span": "FY 2000-01 through FY 2026-27",
        "summary_metrics": {
            "gf_fy2000_01_billions": gf_2000,
            "gf_fy2026_27_billions": gf_2026,
            "gf_26yr_growth_pct": gf_growth_pct,
            "gf_26yr_cagr_pct": gf_cagr_pct,
            "state_funds_fy2000_01_billions": state_2000,
            "state_funds_fy2026_27_billions": state_2026,
            "state_funds_26yr_growth_pct": state_growth_pct,
            "state_funds_26yr_cagr_pct": state_cagr_pct,
            "all_funds_fy2000_01_billions": all_2000,
            "all_funds_fy2026_27_billions": all_2026,
            "all_funds_26yr_growth_pct": all_growth_pct,
            "yoy_gf_volatility_stdev_pct": gf_volatility_stdev,
            "largest_single_yr_gf_jump": {
                "fiscal_year": max_gf_jump["fiscal_year"],
                "yoy_pct": max_gf_jump["yoy_gf_pct_change"],
                "gf_billions": max_gf_jump["general_fund_billions"],
            },
            "largest_single_yr_gf_drop": {
                "fiscal_year": max_gf_drop["fiscal_year"],
                "yoy_pct": max_gf_drop["yoy_gf_pct_change"],
                "gf_billions": max_gf_drop["general_fund_billions"],
            },
        },
        "boom_bust_cycles": boom_bust_cycles,
        "series": series,
    }


def build_failure_playbooks() -> dict[str, Any]:
    """
    Quantitative 26-Year "Repeat-Failure Playbook" Taxonomy (2000-2026).
    Classifies 54 verified, non-subset California public-spending audit/enforcement cases
    (36 non-subset cases from src/data/audit-dataset.json + 18 verified 2000-2017 & local
    high-risk cases documented in this longitudinal analysis) into 6 structural root-cause
    archetypes, with exact counts, era distributions (2000-2009, 2010-2017, 2018-2026),
    and non-additive documented exposure bands.
    """
    archetypes_raw = [
        {
            "archetype_id": "weak_prepayment_verification_self_cert",
            "name": "Weak Pre-Payment Verification & Self-Certification",
            "short_name": "Weak Pre-Payment Controls",
            "structural_mechanism": (
                "High-volume benefit, grant, or reimbursement programs disburse funds on claimant "
                "self-certification or unverified provider invoices while deferring cross-matching "
                "(incarceration, death, identity, or eligibility databases) until post-payment 'pay-and-chase'."
            ),
            "documented_exposure_band_display": "$20B–$32.6B (EDD pandemic UI) + ~$16B/yr (Medi-Cal PERM) + $1.32B–$1.64B/yr (CalFresh PER) + $1.9B+ confirmed non-EDD fraud",
            "cases_by_era": {
                "2000-2009": [
                    "Medi-Cal & IHSS early-2000s provider billing/eligibility weaknesses (CSA/DMFEA baseline)"
                ],
                "2010-2017": [
                    "CalRecycle CRV out-of-state smuggling & weight-ticket fraud ring wave (2010-2017 enforcement onset)"
                ],
                "2018-2026": [
                    "edd-pandemic-ui-fraud ($20.0B-$32.6B est.; $5.9B+ recovered)",
                    "edd-post-pandemic-improper-payments ($1.5B CY 2023-24)",
                    "medical-pharmacy-fraud-randall ($178.7M paid / $269.1M billed)",
                    "medical-hospice-fraud-la ($267M alleged ring; 1,589% LA hospice surge)",
                    "medical-dmfea-ihss-enforcement ($1.16B+ FY 2021-25 recoveries)",
                    "medical-perm-improper-payments ($2.0B identified overpayments; ~$16B/yr PERM exposure)",
                    "ccc-ghost-student-financial-aid (~$33M+ reported)",
                    "cdss-ebt-skimming-theft ($361M+ reimbursed prior to chip cards)",
                    "cdss-calfresh-payment-error-rate (10.98% FFY24 PER; $1.32B-$1.64B/yr)",
                    "calrecycle-crv-container-fraud ($140.5M-$165.1M major judgments)",
                    "la-healthcare-takedown-2026 ($272M Medicare portion)",
                    "ca-sba-covid-loan-fraud-2025-2026 ($15.3M-$27.0M verified CA cases)",
                    "la-wildfire-fema-fraud-2025-2026 (~$240K+ verified prosecutions)"
                ],
            },
            "recurring_agencies_and_actors": [
                "EDD", "DHCS (Medi-Cal)", "CDSS (CalFresh / EBT)", "CalRecycle", "CCC Chancellor's Office"
            ],
            "proven_remediation_lesson": (
                "Upfront identity & hardware controls beat post-payment recovery: CDSS's 2025 rollout of "
                "4.4M chip-and-tap EBT cards cut electronic skimming theft by 83%, whereas post-payment "
                "EDD fraud recovery recouped ~18%-30% of estimated losses."
            ),
        },
        {
            "archetype_id": "legacy_it_integrator_scope_creep",
            "name": "Legacy IT Modernization & Integrator Scope Creep",
            "short_name": "Legacy IT / Scope Creep",
            "structural_mechanism": (
                "Multi-year enterprise software replacements for 1970s-1980s COBOL/mainframe systems "
                "suffer from decentralized agency requirements, repeated Special Project Report (SPR) "
                "baseline resets, high vendor concentration (Deloitte, Accenture, SAP, CGI), and "
                "near-zero CDT project terminations (zero halts since 2016)."
            ),
            "documented_exposure_band_display": "$3.63B+ documented overruns across 12 tracked state/local IT projects + $754M+ scrapped sunk systems (CCMS $500M + MyCalPAYS $254M)",
            "cases_by_era": {
                "2000-2009": [
                    "ca-ccms-scrapped-court-it (launched 2003-2009; $500M spent before 2012 scrap)",
                    "ca-fiscal-accounting-overruns (initiated 2005-2006; 20-year rollout still incomplete in 2026)"
                ],
                "2010-2017": [
                    "ca-mycalpays-scrapped-and-csps ($254M SAP/SCO payroll scrapped 2013; $59M recouped)"
                ],
                "2018-2026": [
                    "ca-eddnext-modernization ($1.258B portfolio)",
                    "ca-dmv-dxp-overruns ($388.9M -> $767.1M, +97%, 3-yr slip)",
                    "ca-state-it-oversight-cdt-portfolio ($3.7B portfolio; zero halts since 2016)",
                    "sfusd-empowersf-payroll-failure ($54M-$55M combined scrapped + replacement)",
                    "sandag-transnet-toll-road-audit ($33.5M emergency SR-125 back-office replacement)",
                    "CSPS successor payroll modernization ($1.24B budget)"
                ],
            },
            "recurring_agencies_and_actors": [
                "CDT", "FI$Cal", "SCO", "DMV", "EDD", "Judicial Council", "SFUSD", "SANDAG",
                "Deloitte", "Accenture", "SAP", "CGI"
            ],
            "proven_remediation_lesson": (
                "Enforce modular, fixed-price milestone contracts with independent verification & validation "
                "(IV&V) kill-switches; require agencies to adopt standard COTS workflows rather than "
                "customizing ERP code to mirror 150+ bespoke legacy department rules."
            ),
        },
        {
            "archetype_id": "deferred_maintenance_emergency_bailout",
            "name": "Deferred Infrastructure Maintenance -> $1B+ Emergency Bailout",
            "short_name": "Deferred Maint. / Megaprojects",
            "structural_mechanism": (
                "Multi-decade capital projects and critical water/seismic assets face chronic "
                "underfunding of preventive maintenance, optimistic initial bond baselines, and "
                "delayed risk management — culminating in catastrophic emergency repairs ($1.1B Oroville) "
                "or multi-billion-dollar cost escalations."
            ),
            "documented_exposure_band_display": "$28B dam backlog + $1.1B Oroville + $6.5B Bay Bridge + $20.1B Delta Tunnel + $126.1B-$231.3B HSR Phase 1 projection",
            "cases_by_era": {
                "2000-2009": [
                    "Bay Bridge East Span Seismic Replacement ($2.6B -> $6.5B; 2002-2013; CSA 2018-104)"
                ],
                "2010-2017": [
                    "Oroville Dam Spillway Failure & Emergency Rebuild (Feb 2017; $1.1B; 188,000 evacuated)",
                    "State Parks Special-Fund Reporting & Deferred Maintenance Backlog (CSA 2012-121.1)"
                ],
                "2018-2026": [
                    "ca-high-speed-rail-cost-overruns ($33B -> $126.1B-$231.3B; $15.88B spent through Aug 2026)",
                    "ca-water-dams-levees-and-delta-conveyance ($28B dam backlog, $165M/yr levee gap, $20.1B Delta Tunnel)",
                    "la-measure-a-metro-capital-overruns ($1.8B+ D Line growth; $14.2B Sepulveda gap)",
                    "ca-cdcr-prison-cost-surge ($14.6B budget; $142K/inmate/yr; $521M-$589M/yr OT)",
                    "ca-cpuc-pge-wildfire-oversight (utility wildfire hardening & ratepayer cost audits)",
                    "la-prop-hhh-per-unit-cost-overruns ($1.2B bond; $596K-$837K/unit)"
                ],
            },
            "recurring_agencies_and_actors": [
                "DWR", "CHSRA", "Caltrans", "LA Metro", "CPUC / PG&E", "CDCR", "City of LA"
            ],
            "proven_remediation_lesson": (
                "CSA Report 2018-104 (Bay Bridge) and 2025-603 (Dams & Levees) both conclude that "
                "independent statutory risk-management oversight committees and dedicated preventive "
                "maintenance funding must be mandated BEFORE construction or structural failure, not after."
            ),
        },
        {
            "archetype_id": "municipal_bond_pay_to_play_self_dealing",
            "name": "Municipal / School Bond Pay-to-Play, Governance Capture & Self-Dealing",
            "short_name": "Local Governance Capture",
            "structural_mechanism": (
                "Small industrial enclaves, low-turnout municipalities, special districts, and local "
                "school districts with weak independent audit committees experience insider salary "
                "inflation, unlawful interfund loan forgiveness, pay-to-play bond contracting, or "
                "unmonitored third-party management firms."
            ),
            "documented_exposure_band_display": "$43M Beaumont embezzlement + $132M SD 101 Ash St buyout + $27M undocumented Industry payments + 4 Chapter 9 bankruptcies + 8 CSA Local High-Risk cities",
            "cases_by_era": {
                "2000-2009": [
                    "City of Vallejo Chapter 9 Bankruptcy (May 2008; unsustainable benefit/debt structure)",
                    "Central Basin MWD Recycled-Water Overstatement (CSA 2000-115)"
                ],
                "2010-2017": [
                    "City of Bell Municipal Salary, Loan & Pension Fraud (2010-2014; Rizzo/Spaccia convictions)",
                    "City of Vernon Governance & Contracting Breakdown (CSA 2011-131; 21/25 contracts flawed)",
                    "Stockton & San Bernardino Chapter 9 Municipal Bankruptcies (2012)",
                    "City of Beaumont $43M Embezzlement & Urban Logic Scandal (2015-2017)",
                    "City of Industry Undocumented Zerep ($12.3M) & IMC ($14.7M) Payments (SCO 2016)"
                ],
                "2018-2026": [
                    "sd-101-ash-street-scandal ($132M lease buyout; $16.85M recovered)",
                    "Sweetwater Union HSD FCMAT Fraud Audit (2020) & SEC Bond Disclosure Order 33-10981 (2021)",
                    "City of Compton CSA 2021-802 / 2025-801 (#1 Local High-Risk city; retained Oct 2025)",
                    "City of Lindsay CSA 2020-804 / 2024-801 ($6.3M unlawful Prop 218 utility loan forgiveness)",
                    "Cities of West Covina (2020-806), Montebello (2018-802/2021-807) & San Gabriel (2020-805) fiscal-control audits"
                ],
            },
            "recurring_agencies_and_actors": [
                "Charter & General Law Cities (<100K pop)", "Special Districts (Water/Sanitation)",
                "K-12 School Districts", "Urban Logic Consultants", "Zerep Management"
            ],
            "proven_remediation_lesson": (
                "The CSA Local High-Risk Program (created post-Bell) proved effective when paired with "
                "public 6-month Corrective Action Plans: 6 of 10 audited cities (Blythe, El Cerrito, "
                "Lynwood, San Gabriel, Calexico, Richmond) exited high-risk status by 2024-2025."
            ),
        },
        {
            "archetype_id": "sole_source_emergency_procurement",
            "name": "Sole-Source / Emergency No-Bid Procurement",
            "short_name": "No-Bid / Emergency Contracts",
            "structural_mechanism": (
                "During declared crises (energy, pandemic, homelessness, wildfire) or via improper "
                "contract-amendment extensions, agencies bypass competitive bidding, omit legal "
                "protections, and lock taxpayers into above-market pricing or undocumented deliverables."
            ),
            "documented_exposure_band_display": "$42.6B DWR energy contracts (2001) + $3.7B+ COVID no-bid contracts (2020-21) + $95M Oracle ELA + $650M-$846M/yr SF HSH contracting",
            "cases_by_era": {
                "2000-2009": [
                    "DWR $42.6B Emergency Energy Crisis Power Contracts (CSA 2001-009)",
                    "State of California $95M No-Bid Oracle Enterprise Licensing Agreement (CSA 2001-128)"
                ],
                "2010-2017": [
                    "Central Basin MWD Sole-Source Contracting Abuse & Secret $2.75M Legal Trust (CSA 2015-102)"
                ],
                "2018-2026": [
                    "ca-pandemic-nobid-procurement ($3.7B+ BYD, PerkinElmer Valencia Lab, OptumServe, Blue Shield)",
                    "sf-homelessness-nonprofit-contract-oversight ($650M-$846M/yr HSH; no-bid waivers)",
                    "ca-hsr-oig-governance-waste-2026 ($2.2M legal/adviser contract violations + $680.5K travel)"
                ],
            },
            "recurring_agencies_and_actors": [
                "DGS", "DWR", "CDPH", "OES", "SF HSH", "CHSRA", "Oracle / Logicon", "BYD", "PerkinElmer", "OptumServe"
            ],
            "proven_remediation_lesson": (
                "Emergency procurement waivers must carry automatic 90-to-180-day sunset clauses, "
                "mandatory Attorney General / DGS legal sign-off above $25M, and public price-benchmark "
                "audits within 60 days of award."
            ),
        },
        {
            "archetype_id": "pass_through_intermediary_blind_spot",
            "name": "Pass-Through Nonprofit / Local Intermediary Blind Spot",
            "short_name": "Pass-Through Blind Spot",
            "structural_mechanism": (
                "State and county agencies distribute billions through multi-tiered block grants, "
                "JPAs, charter-management networks, or managed-care intermediaries without unified "
                "outcome metrics, real-time sub-recipient ledger visibility, or clawback triggers."
            ),
            "documented_exposure_band_display": "$24.0B statewide homelessness allocations (FY 18-23) + $2.3B-$2.4B LAHSA + $675M CalOptima surplus + $400M A3 charter funding",
            "cases_by_era": {
                "2000-2009": [
                    "Early-2000s local redevelopment & pass-through grant tracking gaps (LAO/CSA baseline)"
                ],
                "2010-2017": [
                    "A3 Education Online Charter School Network launch & attendance-padding onset (2015-2019; $400M state funding)"
                ],
                "2018-2026": [
                    "ca-homelessness-24b-state-audit ($24.0B across 30+ programs; 3 of 5 lacked outcome data)",
                    "la-lahsa-oversight-breakdown ($2.3B-$2.4B audited; $50.8M unrecovered advances; HUD severance Nov 2026)",
                    "sf-dream-keeper-initiative-audit ($4.6M ineligible HRC noncontract spend; >$8.5M contracts in pending complaint)",
                    "oc-caloptima-state-audit ($675M unspent Medi-Cal surplus above prudent reserve)",
                    "a3-education-charter-fraud ($50M-$80M funneled to insider firms; ~$240M recovered)"
                ],
            },
            "recurring_agencies_and_actors": [
                "Cal ICH / HCD", "LAHSA", "SF HRC", "CalOptima", "County Offices of Education", "44 Continuums of Care"
            ],
            "proven_remediation_lesson": (
                "AB 799 (2024) and LA County's 2026 exit from LAHSA reflect the core lesson: every "
                "state pass-through grant must require standardized per-outcome cost reporting, "
                "escrowed advance reconciliation, and automatic reallocation when sub-recipients fail audits."
            ),
        },
    ]

    archetypes_computed: list[dict[str, Any]] = []
    total_cases = 0
    era_totals = {"2000-2009": 0, "2010-2017": 0, "2018-2026": 0}

    for item in archetypes_raw:
        counts = {era: len(cases) for era, cases in item["cases_by_era"].items()}
        subtotal = sum(counts.values())
        total_cases += subtotal
        for era, cnt in counts.items():
            era_totals[era] += cnt
        archetypes_computed.append({
            **item,
            "case_count_total": subtotal,
            "era_counts": counts,
        })

    for item in archetypes_computed:
        item["share_of_26yr_cases_pct"] = round(item["case_count_total"] / total_cases * 100.0, 1)

    archetypes_computed.sort(key=lambda x: x["case_count_total"], reverse=True)

    return {
        "total_cases_classified": total_cases,
        "era_totals": era_totals,
        "non_additive_methodology_note": (
            "Exposure bands per archetype are strictly non-additive across archetypes and categories "
            "(mixing estimated fraud, improper-payment rates, unverified pass-through allocations, and "
            "multi-decade capital cost projections). Counts exclude subset records (e.g., EDD inmate claims) "
            "to prevent double-counting."
        ),
        "archetypes": archetypes_computed,
    }


def build_local_high_risk_watchlist() -> dict[str, Any]:
    """
    12 verified under-reported California municipal, school-district, and special-district
    audits drawn from the California State Auditor's Local High-Risk Program (2018-2025),
    CSA special-district audits, State Controller reviews, FCMAT, and SEC enforcement orders.
    """
    records = [
        {
            "id": "lhr-compton",
            "entity": "City of Compton",
            "entity_type": "Charter City",
            "county": "Los Angeles",
            "csa_or_agency_report_id": "CSA 2021-802 & 2025-801",
            "audit_date": "2022-10-13",
            "latest_followup_date": "2025-10-07",
            "current_status": "High-Risk RETAINED (Oct 2025)",
            "key_metric_display": "#1 Highest-Risk CA City (since Oct 2019); 10+ yrs late/incomplete audits",
            "core_red_flags": (
                "Ranked #1 highest-risk city on CSA's Local High-Risk Dashboard since Oct 2019 due to "
                "more than a decade of persistent General Fund deficits, chronically late/incomplete "
                "audited financial statements (prompting HUD OIG federal-funding warnings), high finance "
                "staff turnover, and decaying streets and water wells."
            ),
            "official_response_and_remediation": (
                "Compton reported progress on staffing, fiscal planning, and financial reporting in 2025, "
                "but did not submit a formal Corrective Action Plan with its Oct 2025 response; CSA retained "
                "Compton's High-Risk designation."
            ),
            "primary_source_url": "https://www.auditor.ca.gov/reports/2025-801/",
            "secondary_source_url": "https://information.auditor.ca.gov/reports/2021-802/index.html",
        },
        {
            "id": "lhr-lindsay",
            "entity": "City of Lindsay",
            "entity_type": "Charter City",
            "county": "Tulare",
            "csa_or_agency_report_id": "CSA 2020-804 & 2024-801",
            "audit_date": "2021-08-26",
            "latest_followup_date": "2024-12-19",
            "current_status": "High-Risk RETAINED (Dec 2024)",
            "key_metric_display": "$6.3M unlawful restricted-fund loan forgiveness; -$3.2M masked GF deficit",
            "core_red_flags": (
                "Unlawfully forgave $6.3M in interfund loans from restricted utility funds (including "
                "nearly $2M from the Water Fund in violation of Prop 218) to manufacture an apparent "
                "General Fund surplus, masking a ~$3.2M GF deficit and pushing the Water Fund into a "
                "nearly $1M deficit."
            ),
            "official_response_and_remediation": (
                "Lindsay disputed the Prop 218 legal conclusion but adopted a reserve policy, a Section 115 "
                "pension trust, and multi-year water rate increases effective Jan 2025; CSA retained High-Risk "
                "status in Dec 2024 due to negative reserves, cash-receipt control gaps, and street-transfer issues."
            ),
            "primary_source_url": "https://information.auditor.ca.gov/reports/2020-804/index.html",
            "secondary_source_url": "https://www.auditor.ca.gov/reports/2024-801/",
        },
        {
            "id": "lhr-west-covina",
            "entity": "City of West Covina",
            "entity_type": "General Law City",
            "county": "Los Angeles",
            "csa_or_agency_report_id": "CSA 2020-806 & 2024-801",
            "audit_date": "2020-12-01",
            "latest_followup_date": "2024-12-19",
            "current_status": "High-Risk RETAINED (Dec 2024)",
            "key_metric_display": "$59M unfunded OPEB; violated competitive bidding & indefinite P-card limits",
            "core_red_flags": (
                "Depleted General Fund reserves while carrying $59M in unfunded retiree health (OPEB) "
                "liabilities and relying on risky pension obligation bonds; violated its own competitive "
                "bidding rules on HR/claims contracts, approved overly restrictive waste-contract extensions, "
                "and allowed indefinite purchase-card limit increases."
            ),
            "official_response_and_remediation": (
                "Adopted a Financial Recovery Plan (Dec 2021) and updated fee studies, but CSA retained "
                "High-Risk status in Dec 2024 because its reserve-rebuilding approach still left the city "
                "exposed to future fiscal instability."
            ),
            "primary_source_url": "https://information.auditor.ca.gov/reports/2020-806/summary.html",
            "secondary_source_url": "https://www.auditor.ca.gov/reports/2024-801/",
        },
        {
            "id": "lhr-montebello",
            "entity": "City of Montebello",
            "entity_type": "General Law City",
            "county": "Los Angeles",
            "csa_or_agency_report_id": "CSA 2018-802, 2021-807 & 2024-801",
            "audit_date": "2018-12-11",
            "latest_followup_date": "2024-12-19",
            "current_status": "High-Risk RETAINED (Dec 2024)",
            "key_metric_display": "$14.7M all-funds deficit (FY 19-20); $4.4M cumulative GF deficit (FY 20-23)",
            "core_red_flags": (
                "Relied on one-time revenues to prop up ongoing expenses while its municipal golf course "
                "and rising pension costs drained resources; logged a $14.7M all-funds deficit ($10.8M GF) "
                "in FY 2019-20 and continued cumulative GF deficit spending of $4.4M across FY 2020-21 "
                "through FY 2022-23 despite a new ~$7M/yr voter-approved sales tax."
            ),
            "official_response_and_remediation": (
                "Developed a three-year financial forecast and pursued economic development, but had not "
                "yet adopted a formal multi-year financial plan with specific expenditure reductions as of "
                "CSA's Dec 2024 / Apr 2025 reviews; High-Risk retained."
            ),
            "primary_source_url": "https://information.auditor.ca.gov/reports/2021-807/index.html",
            "secondary_source_url": "https://www.auditor.ca.gov/reports/responses-2024-801-all/",
        },
        {
            "id": "lhr-san-gabriel",
            "entity": "City of San Gabriel",
            "entity_type": "General Law City",
            "county": "Los Angeles",
            "csa_or_agency_report_id": "CSA 2020-805 & 2024-801",
            "audit_date": "2021-04-29",
            "latest_followup_date": "2024-12-19",
            "current_status": "High-Risk REMOVED (Dec 2024)",
            "key_metric_display": "GF reserves fell +$10.2M -> -$9.9M; $8.5M borrowed from restricted funds",
            "core_red_flags": (
                "General Fund reserves collapsed from +$10.2M (FY 2014-15) to -$9.9M (FY 2017-18) after a "
                "2014 public works loan locked up $6.4M in cash collateral, forcing $8.5M in interfund "
                "borrowing from development impact and sewer funds (49% of FY 2019-20 GF revenue)."
            ),
            "official_response_and_remediation": (
                "Enacted Measure SG sales tax, rebuilt reserves, contributed to an OPEB trust, and reduced "
                "post-employment medical benefits for new hires; CSA removed High-Risk designation in Dec 2024."
            ),
            "primary_source_url": "https://information.auditor.ca.gov/reports/2020-805/summary.html",
            "secondary_source_url": "https://www.auditor.ca.gov/reports/2024-801/",
        },
        {
            "id": "lhr-calexico",
            "entity": "City of Calexico",
            "entity_type": "General Law City",
            "county": "Imperial",
            "csa_or_agency_report_id": "CSA 2021-805 & 2025-801",
            "audit_date": "2022-10-20",
            "latest_followup_date": "2025-10-07",
            "current_status": "High-Risk REMOVED (Oct 2025)",
            "key_metric_display": "Frozen grant funds & past overspending -> rebuilt 21% GF reserve by FY 23-24",
            "core_red_flags": (
                "Historical overspending, shortsighted budgeting without timely audited financial statements, "
                "and unresolved administrative deficiencies that caused state and federal agencies to freeze "
                "grant funds."
            ),
            "official_response_and_remediation": (
                "Grew GF reserves for 8 consecutive years to 21% of FY 2023-24 expenditures ($23.4M rev vs. "
                "$22.3M exp) and aligned budget adoption with audited financials; CSA removed High-Risk status "
                "in Oct 2025."
            ),
            "primary_source_url": "https://information.auditor.ca.gov/reports/2021-805/index.html",
            "secondary_source_url": "https://www.auditor.ca.gov/reports/2025-801/",
        },
        {
            "id": "lhr-richmond",
            "entity": "City of Richmond",
            "entity_type": "Charter City",
            "county": "Contra Costa",
            "csa_or_agency_report_id": "CSA 2004-117, 2021-806 & 2025-801",
            "audit_date": "2022-11-10",
            "latest_followup_date": "2025-10-07",
            "current_status": "High-Risk REMOVED (Oct 2025)",
            "key_metric_display": "$396M debt & $13.8M projected deficit -> $75M+ reserves (30%) & $550M tax pact",
            "core_red_flags": (
                "Repeat audit history (2004 and 2022): Moody's cited $396M in combined debt, Richmond "
                "Housing Authority mismanagement, high pension/OPEB burdens, and projected annual deficits "
                "rising to $13.8M by FY 2025-26."
            ),
            "official_response_and_remediation": (
                "Raised minimum reserve policy from 15% to 21%, built FY 2023-24 GF reserves above $75M (30%), "
                "and executed an Aug 2024 $550M 10-year tax payment agreement with Chevron; CSA removed High-Risk "
                "designation in Oct 2025."
            ),
            "primary_source_url": "https://information.auditor.ca.gov/reports/2021-806/index.html",
            "secondary_source_url": "https://www.auditor.ca.gov/reports/2025-801/",
        },
        {
            "id": "lhr-el-cerrito",
            "entity": "City of El Cerrito",
            "entity_type": "Charter City",
            "county": "Contra Costa",
            "csa_or_agency_report_id": "CSA 2020-803 & 2024-801",
            "audit_date": "2021-03-16",
            "latest_followup_date": "2024-12-19",
            "current_status": "High-Risk REMOVED (Dec 2024)",
            "key_metric_display": "0.00/30 GF reserve score (FY 19-20) -> 16.58/30 after 2022 Fiscal Recovery Plan",
            "core_red_flags": (
                "Years of overspending depleted General Fund reserves to a 0.00/30 CSA dashboard score in "
                "FY 2019-20, compounded by ineffective budget monitoring and rising CalPERS pension costs."
            ),
            "official_response_and_remediation": (
                "Adopted its Aug 2022 Fiscal Recovery and Sustainability Plan with line-item cost targets "
                "and created a pension prefunding trust; CSA removed High-Risk status in Dec 2024."
            ),
            "primary_source_url": "https://information.auditor.ca.gov/reports/2020-803/cap/index.html",
            "secondary_source_url": "https://www.auditor.ca.gov/reports/2024-801/",
        },
        {
            "id": "lhr-central-basin-mwd",
            "entity": "Central Basin Municipal Water District",
            "entity_type": "Independent Special District (24 cities / 2M+ residents)",
            "county": "Los Angeles",
            "csa_or_agency_report_id": "CSA 2000-115 & 2015-102",
            "audit_date": "2015-12-03",
            "latest_followup_date": "2016-06-01",
            "current_status": "Legislatively Reorganized (AB 1794, 2016)",
            "key_metric_display": "$2.75M secret legal trust fund; sole-source abuse; 14-year repeat audit",
            "core_red_flags": (
                "Audited twice across 14 years (2001 recycled-water $1.8M/yr shortfall; 2015 governance "
                "collapse): board violated state law establishing an undisclosed $2.75M legal trust fund, "
                "evaded competitive bidding via contract amendments, spent public funds on likely unlawful "
                "gifts (e.g., holiday turkeys/outreach slush funds), and granted full benefits to part-time directors."
            ),
            "official_response_and_remediation": (
                "Eliminated director outreach funds, tightened sole-source/travel policies, and following CSA's "
                "recommendation, the Legislature enacted AB 1794 (2016) expanding the board to include "
                "water-purveyor appointees."
            ),
            "primary_source_url": "https://information.auditor.ca.gov/reports/2015-102/summary.html",
            "secondary_source_url": "https://information.auditor.ca.gov/reports/summary/2000-115",
        },
        {
            "id": "lhr-sweetwater-uhsd",
            "entity": "Sweetwater Union High School District",
            "entity_type": "K-12 School District (~40,000 students)",
            "county": "San Diego",
            "csa_or_agency_report_id": "FCMAT AB 139 Report 1281 & SEC Order 33-10981",
            "audit_date": "2020-06-17",
            "latest_followup_date": "2021-09-16",
            "current_status": "SEC Cease-and-Desist & Independent Consultant Oversight",
            "key_metric_display": "Concealed 3.75% raises to misstate +$22.2M surplus in bond offering",
            "core_red_flags": (
                "Second major governance failure after 2011-2014 Prop O construction bond pay-to-play "
                "convictions: FCMAT's June 2020 AB 139 extraordinary fraud audit and SEC's Sept 2021 "
                "enforcement order found district officials omitted 3.75% employee raises to falsely project "
                "a $22.2M FY 2018 surplus in municipal bond disclosures while central staff overrode budget controls."
            ),
            "official_response_and_remediation": (
                "Sweetwater consented to an SEC cease-and-desist order (Release 33-10981) and retained an "
                "independent municipal-disclosure consultant; former CFO Karen Michel paid a $28,000 SEC penalty."
            ),
            "primary_source_url": "https://www.sec.gov/newsroom/press-releases/2021-178",
            "secondary_source_url": "https://www.fcmat.org/PublicationsReports/Sweetwater-UHSD-AB-139-final-report-1281.pdf",
        },
        {
            "id": "lhr-beaumont",
            "entity": "City of Beaumont",
            "entity_type": "General Law City",
            "county": "Riverside",
            "csa_or_agency_report_id": "SCO Internal Controls Review (2015) / Riverside DA Case",
            "audit_date": "2015-11-18",
            "latest_followup_date": "2017-12-19",
            "current_status": "7 Former Officials Charged ($43M); Guilty Pleas & Restitution",
            "key_metric_display": "$43M embezzled/misappropriated ($36.6M TUMF + $6.2M unauthorized loans)",
            "core_red_flags": (
                "State Controller Betty Yee's 2015 audit found Beaumont's accounting controls were "
                "'effectively nonexistent'; Riverside County DA charged 7 top former officials (incl. "
                "City Manager Alan Kapanicas & principals of contractor Urban Logic Consultants) with "
                "siphoning nearly $43M ($36.6M in regional transportation fees + $6.2M unauthorized loans)."
            ),
            "official_response_and_remediation": (
                "New city leadership terminated Urban Logic contracts, overhauled internal financial controls, "
                "settled a $60M WRCOG fee judgment, and pursued malpractice and restitution recoveries."
            ),
            "primary_source_url": "https://www.latimes.com/local/lanow/la-me-ln-beaumont-corruption-20160517-snap-story.html",
            "secondary_source_url": "https://www.courthousenews.com/city-files-malpractice-suit-socal-corruption-scandal/",
        },
        {
            "id": "lhr-vernon",
            "entity": "City of Vernon",
            "entity_type": "Charter Industrial City (112 residents / 1,800 businesses)",
            "county": "Los Angeles",
            "csa_or_agency_report_id": "CSA 2011-131",
            "audit_date": "2012-06-21",
            "latest_followup_date": "2015-01-01",
            "current_status": "Governance & Purchasing Reforms Adopted Under Legislative Threat",
            "key_metric_display": "21 of 25 service/consultant contracts flawed; 112 residents governing 55,000 jobs",
            "core_red_flags": (
                "Industrial enclave of 112 residents overseeing 1,800 businesses lacked minimum qualifications "
                "for city administrator/treasurer/clerk, skewed executive salary surveys upward, granted "
                "legally questionable executive pensions, lacked power-fund transfer caps, and exhibited "
                "control defects in 21 of 25 reviewed service contracts."
            ),
            "official_response_and_remediation": (
                "Facing state legislative disincorporation bills, Vernon adopted Ordinance 1200 (competitive "
                "bidding & 3-year contract caps), capped Light & Power transfers at 11.5%-15%, and expanded "
                "Form 700 conflict-of-interest filings to consultants."
            ),
            "primary_source_url": "https://information.auditor.ca.gov/reports/summary/2011-131",
            "secondary_source_url": "https://information.auditor.ca.gov/pdfs/sr2013/2011-131.pdf",
        },
    ]

    status_counts = {
        "high_risk_retained": sum(1 for r in records if "RETAINED" in r["current_status"]),
        "high_risk_removed": sum(1 for r in records if "REMOVED" in r["current_status"]),
        "enforcement_or_reorganized": sum(
            1 for r in records if "RETAINED" not in r["current_status"] and "REMOVED" not in r["current_status"]
        ),
    }

    return {
        "total_watchlist_entities": len(records),
        "csa_local_high_risk_cohort_note": (
            "Across CSA's 2024-801 (Dec 2024) and 2025-801 (Oct 2025) Local High-Risk follow-up audits "
            "of 10 designated cities, 6 cities (Blythe, El Cerrito, Lynwood, San Gabriel, Calexico, Richmond) "
            "achieved removal while 4 cities (Compton, Lindsay, Montebello, West Covina) remained High-Risk."
        ),
        "status_summary": status_counts,
        "entities": records,
    }


def build_new_timeline_events(existing_dataset: dict[str, Any]) -> list[dict[str, Any]]:
    """
    18 exact-dated verified historical milestones spanning 2000-2017 across all 4 tracks
    (`fraud`, `waste`, `politics`, `reforms`), strictly matching the 11-key `timeline_events[]`
    schema in src/data/audit-dataset.json with zero duplicate IDs or dates/events.
    """
    events = [
        {
            "id": "tl-2001-12-20-dwr-power-contracts",
            "date": "2001-12-20",
            "year": 2001,
            "track": "waste",
            "title": "State Auditor Report 2001-009 Flags Risks in DWR's $42.6B Energy Crisis Power Contracts",
            "amount_display": "$42.6B contract portfolio (57 long-term deals)",
            "summary": "Following the 2000-2001 California Electricity Crisis and AB 1X, State Auditor Report 2001-009 finds DWR rushed into 57 long-term power contracts totaling $42.6B with supplier-favorable terms and weak peak-demand protections, requiring years of renegotiation (CSA 2002-009).",
            "linked_case_ids": [],
            "linked_corruption_ids": [],
            "source_url": "https://information.auditor.ca.gov/reports/summary/2001-009",
            "source_label": "CA State Auditor Report 2001-009",
        },
        {
            "id": "tl-2002-04-16-oracle-ela-audit",
            "date": "2002-04-16",
            "year": 2002,
            "track": "waste",
            "title": "State Auditor Report 2001-128 Exposes $95M No-Bid Oracle Enterprise Licensing Deal",
            "amount_display": "$95M contract ($6M–$41M est. net overpayment)",
            "summary": "State Auditor finds DGS, DOIT, and DOF signed a $95M sole-source Oracle database contract without validating reseller Logicon's savings claims or departmental demand; the contract is rescinded July 23, 2002, and DOIT is sunset.",
            "linked_case_ids": [],
            "linked_corruption_ids": [],
            "source_url": "https://information.auditor.ca.gov/pdfs/reports/2001-128.pdf",
            "source_label": "CA State Auditor Report 2001-128",
        },
        {
            "id": "tl-2004-03-02-prop57-prop58-erb",
            "date": "2004-03-02",
            "year": 2004,
            "track": "reforms",
            "title": "Voters Approve Propositions 57 & 58 ($15B Deficit Refinancing & Balanced Budget Act)",
            "amount_display": "$15B Economic Recovery Bonds ($11.3B issued)",
            "summary": "Following the dot-com bust and 2003 gubernatorial recall, California voters approve Prop 57 ($15B Economic Recovery Bonds) paired with Prop 58, adding constitutional balanced-budget rules, a deficit-borrowing ban, and the state's first Budget Stabilization Account.",
            "linked_case_ids": [],
            "linked_corruption_ids": [],
            "source_url": "https://lao.ca.gov/ballot/2004/57_03_2004.htm",
            "source_label": "LAO Proposition 57 Analysis",
        },
        {
            "id": "tl-2006-09-25-sb1452-audit-tracking",
            "date": "2006-09-25",
            "year": 2006,
            "track": "reforms",
            "title": "SB 1452 Mandates 60-Day, 6-Month & 1-Year State Auditor Recommendation Tracking",
            "amount_display": "Statewide statutory audit compliance mandate",
            "summary": "Enacted as Chapter 452, Statutes of 2006, SB 1452 requires audited state agencies to publicly report implementation progress at 60 days, 6 months, and 1 year — and explain to the Legislature why any recommendation remains unimplemented after one year.",
            "linked_case_ids": [],
            "linked_corruption_ids": [],
            "source_url": "https://information.auditor.ca.gov/reports/recommendations/2015-102",
            "source_label": "CA State Auditor (SB 1452 Mandate)",
        },
        {
            "id": "tl-2008-05-23-vallejo-chapter9",
            "date": "2008-05-23",
            "year": 2008,
            "track": "waste",
            "title": "City of Vallejo Files Chapter 9 Bankruptcy, Signaling Great Recession Municipal Stress",
            "amount_display": "3-year Chapter 9 restructuring (retiree health cut to $300/mo)",
            "summary": "Hit by the housing crash and escalating public-safety compensation and retiree liabilities, Vallejo becomes the first major California city in the 2008-2012 cycle to enter federal Chapter 9 bankruptcy, exiting three years later after restructuring debt and retiree health benefits.",
            "linked_case_ids": [],
            "linked_corruption_ids": [],
            "source_url": "https://lao.ca.gov/reports/2012/localgov/local-government-bankruptcy-080712.aspx",
            "source_label": "LAO Local Government Bankruptcy Report (2012)",
        },
        {
            "id": "tl-2010-09-21-city-of-bell-charges",
            "date": "2010-09-21",
            "year": 2010,
            "track": "fraud",
            "title": "LA County DA Charges 8 City of Bell Officials in Municipal Salary & Pension Fraud Scandal",
            "amount_display": "$8M+ secret pensions & $230K+ unauthorized loans",
            "summary": "After investigative reporting exposes ~$800K/yr executive pay in a working-class city of 36,000, prosecutors charge City Manager Robert Rizzo, Assistant Angela Spaccia, and six council members with misappropriating public funds; Rizzo and Spaccia later receive 12-year and 11-year-8-month prison sentences.",
            "linked_case_ids": [],
            "linked_corruption_ids": [],
            "source_url": "https://da.lacounty.gov/sites/default/files/press/041014_Spaccia_Sentenced_to_Prison.pdf",
            "source_label": "LA County District Attorney Press Release",
        },
        {
            "id": "tl-2011-02-08-ccms-audit-2010-102",
            "date": "2011-02-08",
            "year": 2011,
            "track": "waste",
            "title": "State Auditor Report 2010-102 Warns Court Case Management System Could Cost $1.9B",
            "amount_display": "$1.9B projected lifetime cost ($500M already spent)",
            "summary": "State Auditor finds the Administrative Office of the Courts vastly understated the cost of its statewide Court Case Management System (CCMS) and lacked adequate vendor oversight, setting the stage for its 2012 cancellation.",
            "linked_case_ids": ["ca-ccms-scrapped-court-it"],
            "linked_corruption_ids": [],
            "source_url": "https://www.bsa.ca.gov/pdfs/reports/2010-102.pdf",
            "source_label": "CA State Auditor Report 2010-102",
        },
        {
            "id": "tl-2011-10-09-ab506-muni-bankruptcy",
            "date": "2011-10-09",
            "year": 2011,
            "track": "reforms",
            "title": "AB 506 Enacts Mandatory Neutral Evaluation Before California Municipal Chapter 9 Filings",
            "amount_display": "Statewide local insolvency mediation gatekeeper",
            "summary": "Following Vallejo's bankruptcy, California enacts AB 506 requiring local governments to complete a 60-to-90-day neutral evaluation process with creditors and unions — or formally declare a fiscal emergency — before filing for federal Chapter 9 protection.",
            "linked_case_ids": [],
            "linked_corruption_ids": [],
            "source_url": "https://lao.ca.gov/reports/2012/localgov/local-government-bankruptcy-080712.aspx",
            "source_label": "LAO Local Government Bankruptcy Report (2012)",
        },
        {
            "id": "tl-2012-03-27-ccms-terminated",
            "date": "2012-03-27",
            "year": 2012,
            "track": "waste",
            "title": "Judicial Council Terminates $500M California Court Case Management System (CCMS)",
            "amount_display": "~$500M sunk & scrapped (vs. $1.9B–$2.0B projected)",
            "summary": "Amid Great Recession court budget cuts and scathing State Auditor findings, the Judicial Council votes to halt and scrap CCMS after spending roughly $500M, creating California's benchmark cautionary tale for monolithic state IT overruns.",
            "linked_case_ids": ["ca-ccms-scrapped-court-it"],
            "linked_corruption_ids": [],
            "source_url": "https://www.zdnet.com/article/california-abandons-2-billion-court-management-system/",
            "source_label": "ZDNet / Judicial Council (2012)",
        },
        {
            "id": "tl-2012-06-28-stockton-sanbernardino-ch9",
            "date": "2012-06-28",
            "year": 2012,
            "track": "waste",
            "title": "Stockton, Mammoth Lakes & San Bernardino Enter Chapter 9 Municipal Bankruptcies",
            "amount_display": "3 California municipalities file Chapter 9 in 6 weeks",
            "summary": "Between June 28 and August 1, 2012, Stockton (then the largest U.S. city to file Chapter 9), Mammoth Lakes (facing a $43M developer judgment), and San Bernardino (bypassing neutral evaluation via fiscal emergency) all enter federal bankruptcy.",
            "linked_case_ids": [],
            "linked_corruption_ids": [],
            "source_url": "https://lao.ca.gov/reports/2012/localgov/local-government-bankruptcy-080712.aspx",
            "source_label": "LAO Local Government Bankruptcy Report (Aug 2012)",
        },
        {
            "id": "tl-2013-02-26-parks-hidden-funds",
            "date": "2013-02-26",
            "year": 2013,
            "track": "waste",
            "title": "State Auditor Report 2012-121.1 Documents $54M State Parks Special-Fund Discrepancies",
            "amount_display": "$54M unreported balances ($33.5M OHV understatement)",
            "summary": "After State Parks proposed closing 70 parks during austerity, State Auditor confirms the department reported lower fund balances to DOF than to the State Controller for over a decade and lacked park-level cost accounting to justify closure selections.",
            "linked_case_ids": [],
            "linked_corruption_ids": [],
            "source_url": "https://information.auditor.ca.gov/reports/summary/2012-121.1",
            "source_label": "CA State Auditor Report 2012-121.1",
        },
        {
            "id": "tl-2013-08-12-mycalpays-terminated",
            "date": "2013-08-12",
            "year": 2013,
            "track": "waste",
            "title": "Senate Oversight Report Dissects $254M MyCalPAYS Payroll Project Collapse",
            "amount_display": "$254M spent & scrapped ($59M recouped from SAP)",
            "summary": "Following State Controller John Chiang's Feb 2013 termination of the SAP-built MyCalPAYS payroll system after severe pilot errors, the Senate Office of Oversight and Outcomes publishes 'Crash Course,' documenting weak governance and paving the way for the $1.24B CSPS successor.",
            "linked_case_ids": ["ca-mycalpays-scrapped-and-csps"],
            "linked_corruption_ids": [],
            "source_url": "https://sooo.senate.ca.gov/sites/sooo.senate.ca.gov/files/crash%20course%2008%2012%2013%20FINAL.pdf",
            "source_label": "CA Senate Office of Oversight & Outcomes (2013)",
        },
        {
            "id": "tl-2013-09-02-bay-bridge-east-span",
            "date": "2013-09-02",
            "year": 2013,
            "track": "waste",
            "title": "San Francisco–Oakland Bay Bridge East Span Opens at $6.5B After Multi-Billion Overruns",
            "amount_display": "$6.5B final cost (up from $1.29B–$2.6B baselines)",
            "summary": "The new Bay Bridge East Span opens to traffic at ~$6.5B — more than double its $2.6B 2001 baseline — after design changes, overseas steel weld remediation, and broken anchor rods; CSA Report 2018-104 later cites delayed risk-management adoption as a key lesson.",
            "linked_case_ids": [],
            "linked_corruption_ids": [],
            "source_url": "https://information.auditor.ca.gov/reports/2018-104/auditresults.html",
            "source_label": "CA State Auditor Report 2018-104",
        },
        {
            "id": "tl-2014-11-04-prop2-rainy-day-fund",
            "date": "2014-11-04",
            "year": 2014,
            "track": "reforms",
            "title": "Voters Overwhelmingly Pass Proposition 2 Creating Modern Rainy Day Fund (BSA)",
            "amount_display": "1.5% GF + excess capital gains -> 10% BSA cap & debt paydown",
            "summary": "Placed on the ballot with unanimous bipartisan legislative backing, Proposition 2 overhauls California's Budget Stabilization Account to capture volatile capital-gains windfalls for reserves and pension/budgetary debt retirement, building a $23.3B cushion by FY 2022-23.",
            "linked_case_ids": [],
            "linked_corruption_ids": [],
            "source_url": "https://lao.ca.gov/Publications/Report/4418",
            "source_label": "LAO Report 4418 (Proposition 2 Overview)",
        },
        {
            "id": "tl-2015-12-03-central-basin-audit",
            "date": "2015-12-03",
            "year": 2015,
            "track": "waste",
            "title": "State Auditor Report 2015-102 Exposes Secret $2.75M Trust & Governance Failure at Central Basin MWD",
            "amount_display": "$2.75M undisclosed legal trust & sole-source contracting abuse",
            "summary": "In a landmark special-district audit serving 2M+ southeast LA County residents, CSA documents an unlawful undisclosed $2.75M legal trust fund, pervasive no-bid contract amendments, and likely gifts of public funds, prompting legislative reorganization (AB 1794).",
            "linked_case_ids": [],
            "linked_corruption_ids": [],
            "source_url": "https://information.auditor.ca.gov/reports/2015-102/summary.html",
            "source_label": "CA State Auditor Report 2015-102",
        },
        {
            "id": "tl-2016-02-24-leland-yee-sentenced",
            "date": "2016-02-24",
            "year": 2016,
            "track": "politics",
            "title": "Former State Senators Leland Yee & Ron Calderon Sentenced in Federal Corruption Cases",
            "amount_display": "5 years (Yee, Feb 2016) & 42 months (Calderon, Oct 2016)",
            "summary": "Culminating a 2014 Sacramento Capitol ethics crisis in which three state senators were suspended, former Sen. Leland Yee receives 60 months for racketeering conspiracy (Feb 24, 2016) and former Sen. Ron Calderon receives 42 months for taking $150K+ in bribes (Oct 22, 2016).",
            "linked_case_ids": [],
            "linked_corruption_ids": [],
            "source_url": "https://www.justice.gov/usao-ndca/pr/former-state-senator-leland-yee-sentenced-five-years-imprisonment-racketeering",
            "source_label": "U.S. DOJ (USAO-NDCA & USAO-CDCA, 2016)",
        },
        {
            "id": "tl-2016-05-17-beaumont-43m-charges",
            "date": "2016-05-17",
            "year": 2016,
            "track": "fraud",
            "title": "Riverside DA Charges 7 Former City of Beaumont Officials in $43M Public Funds Embezzlement",
            "amount_display": "$43M alleged embezzlement ($36.6M TUMF + $6.2M loans)",
            "summary": "Following a State Controller audit finding Beaumont's accounting controls 'effectively nonexistent,' prosecutors charge former City Manager Alan Kapanicas and six co-defendants linked to Urban Logic Consultants with siphoning nearly $43M in transportation fees and city funds.",
            "linked_case_ids": [],
            "linked_corruption_ids": [],
            "source_url": "https://www.latimes.com/local/lanow/la-me-ln-beaumont-corruption-20160517-snap-story.html",
            "source_label": "Los Angeles Times / Riverside County DA (2016)",
        },
        {
            "id": "tl-2017-02-07-oroville-dam-spillway",
            "date": "2017-02-07",
            "year": 2017,
            "track": "waste",
            "title": "Oroville Dam Spillway Failure Forces 188,000-Person Evacuation & $1.1B Emergency Rebuild",
            "amount_display": "$1.1B emergency reconstruction (188,000 evacuated)",
            "summary": "A concrete slab failure on Oroville Dam's main spillway and rapid erosion of its unlined emergency spillway trigger the evacuation of 188,000 downstream residents and a $1.1B DWR emergency reconstruction — presaging CSA Report 2025-603's $28B statewide dam repair backlog warning.",
            "linked_case_ids": ["ca-water-dams-levees-and-delta-conveyance"],
            "linked_corruption_ids": [],
            "source_url": "https://damfailures.org/case-study/oroville-dam-california-2017",
            "source_label": "ASDSO / Independent Forensic Team Report (2018)",
        },
    ]

    # Validate zero collisions against existing audit-dataset.json timeline_events
    existing_ids = {e["id"] for e in existing_dataset["timeline_events"]}
    for ev in events:
        if ev["id"] in existing_ids:
            raise ValueError(f"Duplicate timeline event ID detected: {ev['id']}")
        if ev["date"] > AS_OF_DATE:
            raise ValueError(f"Future date detected: {ev['date']}")
        if not ev["source_url"].startswith("https://"):
            raise ValueError(f"Non-HTTPS URL detected: {ev['source_url']}")

    return events


def build_headline_discoveries(
    budget_data: dict[str, Any],
    playbooks: dict[str, Any],
    watchlist: dict[str, Any],
    timeline_events: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    sm = budget_data["summary_metrics"]
    top_arch = playbooks["archetypes"][0]
    second_arch = playbooks["archetypes"][1]
    return [
        {
            "id": "disc-26yr-budget-tripling",
            "title": "26-Year Budget Scale Expansion: General Fund +222% ($78.1B -> $251.5B) Amid High Capital-Gains Volatility",
            "metric_display": "+222.0% GF / +264.8% State Funds (FY 00-01 to FY 26-27)",
            "finding": (
                f"Across 27 fiscal years (FY 2000-01 to FY 2026-27), California's General Fund grew "
                f"{sm['gf_26yr_growth_pct']}% ({sm['gf_26yr_cagr_pct']}% CAGR) from ${sm['gf_fy2000_01_billions']}B "
                f"to ${sm['gf_fy2026_27_billions']}B, while Total State Funds rose {sm['state_funds_26yr_growth_pct']}% "
                f"(${sm['state_funds_fy2000_01_billions']}B to ${sm['state_funds_fy2026_27_billions']}B) and All Funds "
                f"incl. Federal rose {sm['all_funds_26yr_growth_pct']}%. Annual General Fund spending volatility "
                f"averaged a {sm['yoy_gf_volatility_stdev_pct']}% standard deviation — swinging from "
                f"{sm['largest_single_yr_gf_drop']['yoy_pct']}% ({sm['largest_single_yr_gf_drop']['fiscal_year']}) "
                f"to +{sm['largest_single_yr_gf_jump']['yoy_pct']}% ({sm['largest_single_yr_gf_jump']['fiscal_year']})."
            ),
            "source_short": "CA DOF Chart A & Chart B (July 2026) / LAO",
        },
        {
            "id": "disc-boom-time-oversight-lag",
            "title": "The 'Boom-Time Oversight Lag': Every Revenue Windfall or Crisis Surge Preceded Major Audit Scandals by 1-3 Years",
            "metric_display": "3 Boom-Bust Cycles -> 1-3 Yr Audit Exposure Lag",
            "finding": (
                "Mapping 27 fiscal years against 50 chronologically dated audit and enforcement milestones "
                "reveals a recurring structural pattern: rapid emergency or windfall spending (2000-01 dot-com/energy, "
                "2005-07 housing boom, 2020-22 pandemic/capital-gains surge) consistently outstrips internal controls, "
                "producing peak State Auditor and DOJ exposures 1 to 3 years later (2001-02 DWR/Oracle, 2008-12 "
                "bankruptcies/Bell/CCMS, 2021-24 EDD/COVID no-bid/homelessness)."
            ),
            "source_short": "DOF Chart B + CSA Reports 2001-009 through 2025-605",
        },
        {
            "id": "disc-repeat-failure-playbooks",
            "title": f"Six Structural Failure Playbooks Explain {playbooks['total_cases_classified']} Major California Audits Across Both Parties (2000-2026)",
            "metric_display": f"{playbooks['total_cases_classified']} Cases Across 6 Archetypes",
            "finding": (
                f"Categorizing {playbooks['total_cases_classified']} non-subset California audit/enforcement cases "
                f"from 2000-2026 shows that '{top_arch['name']}' ({top_arch['case_count_total']} cases, "
                f"{top_arch['share_of_26yr_cases_pct']}%) and '{second_arch['name']}' ({second_arch['case_count_total']} "
                f"cases, {second_arch['share_of_26yr_cases_pct']}%) lead the 26-year record, followed by "
                "Legacy IT Scope Creep and Deferred Infrastructure Maintenance — demonstrating bipartisan, "
                "structural institutional vulnerabilities rather than single-administration anomalies."
            ),
            "source_short": "Longitudinal Synthesis of CSA, LAO, DOJ & SEC Records",
        },
        {
            "id": "disc-local-high-risk-divergence",
            "title": "CSA Local High-Risk Program: 60% Exit Rate (6 of 10 Cities) Proves Structured Oversight Works, While 4 Cities Remain Trapped",
            "metric_display": "6 Removed vs. 4 Retained (Compton, Lindsay, Montebello, West Covina)",
            "finding": (
                "California's 482 cities and ~3,000 special districts operate largely outside statewide headlines, "
                "yet CSA's Local High-Risk follow-ups (2024-801 & 2025-801) show clear accountability results: "
                "6 of 10 audited cities (Blythe, El Cerrito, Lynwood, San Gabriel, Calexico, Richmond) exited "
                "High-Risk status after implementing reserve policies and recovery plans, while Compton (#1 risk "
                "since 2019), Lindsay ($6.3M Prop 218 loan forgiveness), Montebello, and West Covina remain High-Risk."
            ),
            "source_short": "CA State Auditor Reports 2024-801 & 2025-801",
        },
        {
            "id": "disc-industrial-enclave-and-special-district-capture",
            "title": "Low-Population Enclaves & Independent Special Districts Show Disproportionate Governance Capture",
            "metric_display": "Vernon (112 residents), Industry (~400), Central Basin MWD (2M+ served)",
            "finding": (
                "Under-reported audits of Vernon (CSA 2011-131: 21 of 25 service contracts flawed), City of "
                "Industry (SCO 2016: $27M undocumented Zerep/IMC payments), Beaumont ($43M Urban Logic embezzlement), "
                "and Central Basin MWD (CSA 2015-102: secret $2.75M legal trust) demonstrate that tiny voter bases "
                "and obscure special-district boards face acute contracting capture without state statutory intervention."
            ),
            "source_short": "CSA 2011-131, CSA 2015-102, SCO 2016, Riverside DA",
        },
        {
            "id": "disc-upfront-controls-vs-pay-and-chase",
            "title": "Empirical Reform Scoreboard: Preventive Constitutional & Hardware Controls Outperform Post-Hoc Audits",
            "metric_display": "Prop 2 ($23.3B BSA peak) & EBT Chip Cards (-83% theft)",
            "finding": (
                "Across 26 years, California's highest-impact accountability reforms were automatic upfront "
                "mechanisms — Prop 2's mandatory capital-gains BSA deposits (preventing a repeat of 2009 IOUs "
                "during the 2023-25 deficit), SB 1452's public recommendation tracker, and CDSS's 2025 chip-and-tap "
                "EBT cards (-83% skimming) — whereas post-hoc 'pay-and-chase' enforcement recovers only a fraction "
                "of disbursed losses."
            ),
            "source_short": "LAO Prop 2 Reports / CDSS 2025 / CSA SB 1452",
        },
    ]


def build_sources() -> list[dict[str, str]]:
    return [
        {
            "title": "CHART B: Historical Data — Budget Expenditures (General, Special, Bond, and Federal Funds, 1982-83 to 2026-27)",
            "publisher": "California Department of Finance (DOF)",
            "date": "2026-07-01",
            "report_id": "DOF-CHART-B-2026",
            "url": "https://dof.ca.gov/media/docs/budget/historical-budget-information/summary-schedules-and-historical-charts/CHART-B.pdf",
        },
        {
            "title": "CHART A: Historical Data — General Fund Budget Summary (1978-79 to 2026-27)",
            "publisher": "California Department of Finance (DOF)",
            "date": "2026-07-01",
            "report_id": "DOF-CHART-A-2026",
            "url": "https://dof.ca.gov/media/docs/budget/historical-budget-information/summary-schedules-and-historical-charts/CHART-A.pdf",
        },
        {
            "title": "Report 2001-009: California Energy Markets — Pressures Have Eased, but Cost Risks Remain ($42.6B DWR Power Contracts)",
            "publisher": "California State Auditor",
            "date": "2001-12-20",
            "report_id": "2001-009",
            "url": "https://information.auditor.ca.gov/reports/summary/2001-009",
        },
        {
            "title": "Report 2001-128: Enterprise Licensing Agreement — The State Failed to Exercise Due Diligence When Contracting With Oracle",
            "publisher": "California State Auditor",
            "date": "2002-04-16",
            "report_id": "2001-128",
            "url": "https://information.auditor.ca.gov/pdfs/reports/2001-128.pdf",
        },
        {
            "title": "Proposition 57: The Economic Recovery Bond Act (Ballot Analysis)",
            "publisher": "California Legislative Analyst's Office (LAO)",
            "date": "2004-03-02",
            "report_id": "LAO-PROP57-2004",
            "url": "https://lao.ca.gov/ballot/2004/57_03_2004.htm",
        },
        {
            "title": "Local Government Bankruptcy in California: Questions and Answers (Vallejo, Stockton, San Bernardino, Mammoth Lakes)",
            "publisher": "California Legislative Analyst's Office (LAO)",
            "date": "2012-08-07",
            "report_id": "LAO-CH9-2012",
            "url": "https://lao.ca.gov/reports/2012/localgov/local-government-bankruptcy-080712.aspx",
        },
        {
            "title": "Report 2011-131: City of Vernon — Although Reform Is Ongoing, Past Poor Decision Making Threatens Its Financial Stability",
            "publisher": "California State Auditor",
            "date": "2012-06-21",
            "report_id": "2011-131",
            "url": "https://information.auditor.ca.gov/reports/summary/2011-131",
        },
        {
            "title": "Report 2012-121.1: Department of Parks and Recreation — Flawed Budgeting Practices and Understated Fund Balances",
            "publisher": "California State Auditor",
            "date": "2013-02-26",
            "report_id": "2012-121.1",
            "url": "https://information.auditor.ca.gov/reports/summary/2012-121.1",
        },
        {
            "title": "Report 2015-102: Central Basin Municipal Water District — Its Board of Directors Has Failed to Provide the Leadership Necessary",
            "publisher": "California State Auditor",
            "date": "2015-12-03",
            "report_id": "2015-102",
            "url": "https://information.auditor.ca.gov/reports/2015-102/summary.html",
        },
        {
            "title": "Report 2018-104: Toll Bridge Seismic Retrofit Program (Bay Bridge East Span $6.5B Audit)",
            "publisher": "California State Auditor",
            "date": "2018-08-28",
            "report_id": "2018-104",
            "url": "https://information.auditor.ca.gov/reports/2018-104/auditresults.html",
        },
        {
            "title": "Report 2020-803: City of El Cerrito — Excessive Spending and Insufficient Efforts Jeopardize Ongoing Fiscal Viability",
            "publisher": "California State Auditor",
            "date": "2021-03-16",
            "report_id": "2020-803",
            "url": "https://information.auditor.ca.gov/reports/2020-803/cap/index.html",
        },
        {
            "title": "Report 2020-804: City of Lindsay — It Must Take Substantial Action to Address Its Financial Problems",
            "publisher": "California State Auditor",
            "date": "2021-08-26",
            "report_id": "2020-804",
            "url": "https://information.auditor.ca.gov/reports/2020-804/index.html",
        },
        {
            "title": "Report 2020-805: City of San Gabriel — Poor Financial Management Has Eroded Its Financial Condition",
            "publisher": "California State Auditor",
            "date": "2021-04-29",
            "report_id": "2020-805",
            "url": "https://information.auditor.ca.gov/reports/2020-805/summary.html",
        },
        {
            "title": "Report 2020-806: City of West Covina — Its Deteriorating Financial Situation Threatens Its Fiscal Stability",
            "publisher": "California State Auditor",
            "date": "2020-12-01",
            "report_id": "2020-806",
            "url": "https://information.auditor.ca.gov/reports/2020-806/summary.html",
        },
        {
            "title": "Report 2021-802: City of Compton — Financial Mismanagement and a Lack of Leadership Threaten Compton's Ability to Serve the Public",
            "publisher": "California State Auditor",
            "date": "2022-10-13",
            "report_id": "2021-802",
            "url": "https://information.auditor.ca.gov/reports/2021-802/index.html",
        },
        {
            "title": "Report 2021-805: City of Calexico — Past Overspending and Ongoing Administrative Deficiencies Limit Its Ability to Serve the Public",
            "publisher": "California State Auditor",
            "date": "2022-10-20",
            "report_id": "2021-805",
            "url": "https://information.auditor.ca.gov/reports/2021-805/index.html",
        },
        {
            "title": "Report 2021-806: City of Richmond — Anticipated Deficits, High Pension Debt, and Mismanagement of Its Housing Authority",
            "publisher": "California State Auditor",
            "date": "2022-11-10",
            "report_id": "2021-806",
            "url": "https://information.auditor.ca.gov/reports/2021-806/index.html",
        },
        {
            "title": "Report 2021-807: City of Montebello — Although It Is Making Positive Changes, It Remains at High Risk",
            "publisher": "California State Auditor",
            "date": "2021-10-14",
            "report_id": "2021-807",
            "url": "https://information.auditor.ca.gov/reports/2021-807/index.html",
        },
        {
            "title": "Report 2024-801: Local High Risk Program — Removing High-Risk Designation From Four Cities and Retaining for Three Others",
            "publisher": "California State Auditor",
            "date": "2024-12-19",
            "report_id": "2024-801",
            "url": "https://www.auditor.ca.gov/reports/2024-801/",
        },
        {
            "title": "Report 2025-801: Local High-Risk Program — Removing High-Risk Designation From Two Cities and Retaining for One Other",
            "publisher": "California State Auditor",
            "date": "2025-10-07",
            "report_id": "2025-801",
            "url": "https://www.auditor.ca.gov/reports/2025-801/",
        },
        {
            "title": "SEC Charges Sweetwater Union High School District and Former CFO with Misleading Municipal Bond Investors (Release 2021-178 / Order 33-10981)",
            "publisher": "U.S. Securities and Exchange Commission (SEC)",
            "date": "2021-09-16",
            "report_id": "SEC-33-10981",
            "url": "https://www.sec.gov/newsroom/press-releases/2021-178",
        },
        {
            "title": "Sweetwater Union High School District AB 139 Extraordinary Audit Report (Report 1281)",
            "publisher": "Fiscal Crisis & Management Assistance Team (FCMAT)",
            "date": "2020-06-17",
            "report_id": "FCMAT-1281",
            "url": "https://www.fcmat.org/PublicationsReports/Sweetwater-UHSD-AB-139-final-report-1281.pdf",
        },
        {
            "title": "Former State Senator Leland Yee Sentenced to Five Years' Imprisonment on Racketeering Conspiracy Charges",
            "publisher": "U.S. Department of Justice (USAO-NDCA)",
            "date": "2016-02-24",
            "report_id": "DOJ-NDCA-2016-0224",
            "url": "https://www.justice.gov/usao-ndca/pr/former-state-senator-leland-yee-sentenced-five-years-imprisonment-racketeering",
        },
        {
            "title": "Former State Senator Ronald Calderon Sentenced to 42 Months in Federal Prison for Receiving Over $150,000 in Bribes",
            "publisher": "U.S. Department of Justice (USAO-CDCA)",
            "date": "2016-10-22",
            "report_id": "DOJ-CDCA-2016-1022",
            "url": "https://www.justice.gov/usao-cdca/pr/former-state-senator-ronald-calderon-sentenced-42-months-federal-prison-receiving-over",
        },
        {
            "title": "The 2021-22 Budget: The Governor's Proposition 2 Proposals (Rainy Day Fund Overview)",
            "publisher": "California Legislative Analyst's Office (LAO)",
            "date": "2021-04-26",
            "report_id": "LAO-4418",
            "url": "https://lao.ca.gov/Publications/Report/4418",
        },
        {
            "title": "Angela Spaccia Sentenced to Prison in City of Bell Corruption Case",
            "publisher": "Los Angeles County District Attorney's Office",
            "date": "2014-04-10",
            "report_id": "LADA-2014-0410",
            "url": "https://da.lacounty.gov/sites/default/files/press/041014_Spaccia_Sentenced_to_Prison.pdf",
        },
        {
            "title": "7 Former Top Officials of Beaumont Charged with Corruption ($43M Embezzlement Case)",
            "publisher": "Los Angeles Times",
            "date": "2016-05-17",
            "report_id": "LAT-BEAUMONT-2016",
            "url": "https://www.latimes.com/local/lanow/la-me-ln-beaumont-corruption-20160517-snap-story.html",
        },
        {
            "title": "Oroville Dam (California, 2017) Case Study & Independent Forensic Team Summary ($1.1B Recovery)",
            "publisher": "Association of State Dam Safety Officials (ASDSO)",
            "date": "2018-01-05",
            "report_id": "ASDSO-OROVILLE-2017",
            "url": "https://damfailures.org/case-study/oroville-dam-california-2017",
        },
    ]


def validate_output(payload: dict[str, Any], existing_dataset: dict[str, Any]) -> None:
    """Strict automated integrity & hygiene checks."""
    assert len(payload["historical_budget_2000_2026"]["series"]) == 27, "Must have exactly 27 fiscal years"
    assert len(payload["failure_playbooks"]["archetypes"]) == 6, "Must have exactly 6 archetypes"
    assert 10 <= len(payload["local_high_risk_watchlist"]["entities"]) <= 12, "Must have 10-12 watchlist entities"
    assert 16 <= len(payload["new_timeline_events"]) <= 18, "Must have 16-18 new timeline events"
    assert 5 <= len(payload["headline_discoveries"]) <= 6, "Must have 5-6 headline discoveries"

    # Verify exact continuity with audit-dataset.json for FY 2019-20..2026-27
    existing_by_fy = {b["fiscal_year"]: b for b in existing_dataset["budget_context"]["historical_budgets"]}
    for row in payload["historical_budget_2000_2026"]["series"]:
        fy = row["fiscal_year"]
        if fy in existing_by_fy:
            assert row["general_fund_billions"] == existing_by_fy[fy]["general_fund_billions"], f"GF mismatch {fy}"
            assert row["total_state_funds_billions"] == existing_by_fy[fy]["total_state_funds_billions"], f"State mismatch {fy}"
            assert row["federal_funds_billions"] == existing_by_fy[fy]["federal_funds_billions"], f"Federal mismatch {fy}"
            assert row["total_all_funds_billions"] == existing_by_fy[fy]["total_all_funds_billions"], f"All funds mismatch {fy}"

    # Verify all URLs are HTTPS and non-placeholder
    def check_urls(obj: Any) -> None:
        if isinstance(obj, dict):
            for k, v in obj.items():
                if "url" in k and isinstance(v, str):
                    assert v.startswith("https://"), f"Non-HTTPS URL: {v}"
                    assert "example.com" not in v and "placeholder" not in v, f"Placeholder URL: {v}"
                else:
                    check_urls(v)
        elif isinstance(obj, list):
            for item in obj:
                check_urls(item)

    check_urls(payload)

    # Verify timeline schema keys match existing timeline_events exactly
    expected_keys = set(existing_dataset["timeline_events"][0].keys())
    existing_tl_ids = {e["id"] for e in existing_dataset["timeline_events"]}
    valid_tracks = {"fraud", "waste", "politics", "reforms"}
    for ev in payload["new_timeline_events"]:
        assert set(ev.keys()) == expected_keys, f"Schema mismatch on {ev['id']}: {set(ev.keys()) ^ expected_keys}"
        assert ev["id"] not in existing_tl_ids, f"Duplicate timeline ID: {ev['id']}"
        assert ev["track"] in valid_tracks, f"Invalid track: {ev['track']}"
        assert "2000-01-01" <= ev["date"] <= "2017-12-31", f"Out-of-range date: {ev['date']}"


def render_markdown(payload: dict[str, Any]) -> str:
    sm = payload["historical_budget_2000_2026"]["summary_metrics"]
    lines = [
        "# California Public Spending Audit — 26-Year Longitudinal Forensic Discoveries (2000–2026)",
        "",
        f"**As-of Date:** {AS_OF_DATE}  ",
        "**Reproducible Script:** `scripts/forensic_longitudinal_2000_2026.py`  ",
        "**Primary Data Sources:** California DOF (`CHART-A.pdf` & `CHART-B.pdf`, July 2026), LAO, California State Auditor (`2001-009` through `2025-801`), U.S. DOJ, SEC, FCMAT, and `src/data/audit-dataset.json`.",
        "",
        "---",
        "",
        "## Executive Headline Discoveries (6 Original Longitudinal Findings)",
        "",
    ]
    for i, d in enumerate(payload["headline_discoveries"], 1):
        lines.append(f"### {i}. {d['title']}")
        lines.append(f"- **Headline Metric:** `{d['metric_display']}`")
        lines.append(f"- **Finding:** {d['finding']}")
        lines.append(f"- **Primary Basis:** {d['source_short']}")
        lines.append("")

    lines += [
        "---",
        "",
        "## 1. 27-Fiscal-Year California State Budget & Boom–Bust Series (FY 2000–01 to FY 2026–27)",
        "",
        f"- **General Fund Expansion:** `${sm['gf_fy2000_01_billions']}B` (FY 2000–01) → `${sm['gf_fy2026_27_billions']}B` (FY 2026–27) (**+{sm['gf_26yr_growth_pct']}%**, `{sm['gf_26yr_cagr_pct']}%` CAGR)",
        f"- **Total State Funds Expansion:** `${sm['state_funds_fy2000_01_billions']}B` → `${sm['state_funds_fy2026_27_billions']}B` (**+{sm['state_funds_26yr_growth_pct']}%**, `{sm['state_funds_26yr_cagr_pct']}%` CAGR)",
        f"- **YoY General Fund Volatility (Std. Dev.):** `{sm['yoy_gf_volatility_stdev_pct']}%` (Peak single-year surge: **+{sm['largest_single_yr_gf_jump']['yoy_pct']}%** in FY {sm['largest_single_yr_gf_jump']['fiscal_year']}; deepest drop: **{sm['largest_single_yr_gf_drop']['yoy_pct']}%** in FY {sm['largest_single_yr_gf_drop']['fiscal_year']})",
        "",
        "> **Methodological Note:** FY 2000–01 through FY 2018–19 reflect exact DOF Chart B/A (July 2026) historical actuals; FY 2019–20 through FY 2026–27 match the enacted budget series in `src/data/audit-dataset.json` (with DOF Chart B comparison values preserved in the JSON payload for full transparency).",
        "",
        "| Fiscal Year | General Fund ($B) | YoY GF % | Total State Funds ($B) | All Funds incl. Fed ($B) | Cycle Phase | Key Fiscal & Audit Milestone |",
        "| --- | ---: | ---: | ---: | ---: | --- | --- |",
    ]
    for r in payload["historical_budget_2000_2026"]["series"]:
        yoy = "—" if r["yoy_gf_pct_change"] is None else f"{r['yoy_gf_pct_change']:+.1f}%"
        lines.append(
            f"| {r['fiscal_year']} | ${r['general_fund_billions']:.1f}B | {yoy} | "
            f"${r['total_state_funds_billions']:.1f}B | ${r['total_all_funds_billions']:.1f}B | "
            f"`{r['cycle_phase']}` | {r['major_event_note'][:110]} |"
        )

    lines += [
        "",
        "### Quantifying the 'Boom-Time Oversight Lag' Across 3 Historic Cycles",
        "",
    ]
    for c in payload["historical_budget_2000_2026"]["boom_bust_cycles"]:
        lines.append(f"- **{c['name']}** (Lag: `{c['oversight_lag_years']}`): {c['boom_disbursement_trigger']}")
        for ex in c["lagged_audit_exposures"]:
            lines.append(f"  - {ex}")

    lines += [
        "",
        "---",
        "",
        f"## 2. 26-Year 'Repeat-Failure Playbook' Taxonomy ({payload['failure_playbooks']['total_cases_classified']} Verified Cases, 2000–2026)",
        "",
        f"> **Non-Additive Notice:** {payload['failure_playbooks']['non_additive_methodology_note']}",
        "",
        "| Structural Failure Archetype | Total Cases | Share | 2000–09 | 2010–17 | 2018–26 | Documented Exposure Band (Non-Additive) |",
        "| --- | ---: | ---: | ---: | ---: | ---: | --- |",
    ]
    for a in payload["failure_playbooks"]["archetypes"]:
        ec = a["era_counts"]
        lines.append(
            f"| **{a['name']}** | {a['case_count_total']} | {a['share_of_26yr_cases_pct']}% | "
            f"{ec['2000-2009']} | {ec['2010-2017']} | {ec['2018-2026']} | {a['documented_exposure_band_display']} |"
        )

    lines += [
        "",
        "---",
        "",
        f"## 3. California State Auditor Local High-Risk & Special-District Watchlist ({payload['local_high_risk_watchlist']['total_watchlist_entities']} Under-Reported Audits)",
        "",
        payload["local_high_risk_watchlist"]["csa_local_high_risk_cohort_note"],
        "",
        "| Local Entity | County | Report ID | Current Status | Key Documented Red Flag | Primary Source |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for e in payload["local_high_risk_watchlist"]["entities"]:
        lines.append(
            f"| **{e['entity']}** | {e['county']} | `{e['csa_or_agency_report_id']}` | "
            f"{e['current_status']} | {e['key_metric_display']} | [Report]({e['primary_source_url']}) |"
        )

    lines += [
        "",
        "---",
        "",
        f"## 4. Extended 2000–2017 Chronological Timeline Milestones ({len(payload['new_timeline_events'])} Events)",
        "",
        "| Date | Track | Milestone | Amount / Scale | Primary Source |",
        "| --- | --- | --- | --- | --- |",
    ]
    for ev in payload["new_timeline_events"]:
        lines.append(
            f"| `{ev['date']}` | `{ev['track']}` | {ev['title']} | {ev['amount_display']} | [{ev['source_label']}]({ev['source_url']}) |"
        )

    lines += [
        "",
        "---",
        "",
        f"## Primary Sources ({len(payload['sources'])} Verified Citations)",
        "",
    ]
    for s in payload["sources"]:
        lines.append(f"- `{s['report_id']}` ({s['date']}): [{s['title']}]({s['url']}) — *{s['publisher']}*")

    lines.append("")
    return "\n".join(lines)


def refresh_budget() -> None:
    """Regenerate budget series and matching discovery without changing other research."""
    existing = load_existing_dataset()
    payload = json.loads(OUT_JSON.read_text(encoding="utf-8"))
    budget = build_historical_budget_2000_2026(existing)
    payload["historical_budget_2000_2026"] = budget
    discoveries = build_headline_discoveries(budget, payload["failure_playbooks"],
                                            payload["local_high_risk_watchlist"], payload["new_timeline_events"])
    payload["headline_discoveries"][0] = discoveries[0]
    payload["metadata"]["generated_at_utc"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    OUT_JSON.write_text(json.dumps(payload, indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8")
    OUT_MD.write_text(render_markdown(payload), encoding="utf-8")


def main() -> None:
    existing = load_existing_dataset()
    budget_2000_2026 = build_historical_budget_2000_2026(existing)
    playbooks = build_failure_playbooks()
    watchlist = build_local_high_risk_watchlist()
    new_timeline_events = build_new_timeline_events(existing)
    headline_discoveries = build_headline_discoveries(
        budget_2000_2026, playbooks, watchlist, new_timeline_events
    )
    sources = build_sources()

    payload = {
        "metadata": {
            "title": "California 26-Year Longitudinal Forensic Analysis (2000–2026)",
            "as_of_date": AS_OF_DATE,
            "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "generator_script": "scripts/forensic_longitudinal_2000_2026.py",
            "fiscal_years_covered": "FY 2000-01 through FY 2026-27 (27 fiscal years)",
            "counts": {
                "headline_discoveries": len(headline_discoveries),
                "historical_budget_years": len(budget_2000_2026["series"]),
                "failure_playbook_archetypes": len(playbooks["archetypes"]),
                "failure_playbook_cases_classified": playbooks["total_cases_classified"],
                "local_high_risk_watchlist_entities": len(watchlist["entities"]),
                "new_timeline_events_2000_2017": len(new_timeline_events),
                "sources": len(sources),
            },
        },
        "headline_discoveries": headline_discoveries,
        "historical_budget_2000_2026": budget_2000_2026,
        "failure_playbooks": playbooks,
        "local_high_risk_watchlist": watchlist,
        "new_timeline_events": new_timeline_events,
        "sources": sources,
    }

    validate_output(payload, existing)

    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    with OUT_JSON.open("w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2, ensure_ascii=False)
        fh.write("\n")

    md_text = render_markdown(payload)
    with OUT_MD.open("w", encoding="utf-8") as fh:
        fh.write(md_text)

    print(f"[OK] Generated {OUT_JSON.relative_to(REPO_ROOT)} ({OUT_JSON.stat().st_size:,} bytes)")
    print(f"[OK] Generated {OUT_MD.relative_to(REPO_ROOT)} ({OUT_MD.stat().st_size:,} bytes)")
    print(json.dumps(payload["metadata"]["counts"], indent=2))


if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["--budget-only"]:
        refresh_budget()
    else:
        main()
