#!/usr/bin/env python3
"""
California Homelessness Nonprofit Ecosystem — Reproducible IRS Form 990 & Federal Single Audit Forensics

Computes multi-year revenue growth multiples, government-grant dependence (Part VIII Line 1e),
functional expense ratios (Part IX Line 25), non-executive payroll signatures (Part IX Line 7),
net-asset accumulation, liquidity cushions, executive compensation trends (Part VII),
Schedule I/R cross-entity discrepancies, and Federal Audit Clearinghouse (FAC) Single Audit flags
across 16 California 501(c)(3) organizations (14 major homelessness/housing providers & intermediaries
+ 2 verified/charged criminal fraud comparators).

Every financial figure is sourced directly from IRS Form 990 e-file returns via ProPublica Nonprofit
Explorer and Philanthropy.org 990 Scout, matched against Federal Audit Clearinghouse (FAC) Single
Audit records, U.S. DOJ (USAO-CDCA) filings, San Francisco Controller reports, and LAist audit reviews.

Outputs:
  - research/07_forensic_990_nonprofits.json
  - research/07_forensic_990_nonprofits.md
"""

from __future__ import annotations

import json
import math
import statistics
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
OUT_JSON = REPO_ROOT / "research" / "07_forensic_990_nonprofits.json"
OUT_MD = REPO_ROOT / "research" / "07_forensic_990_nonprofits.md"
MAX_ALLOWED_DATE = "2026-12-23"


def safe_pct(numerator: float | None, denominator: float | None) -> float | None:
    if numerator is None or denominator is None or denominator == 0:
        return None
    val = (numerator / denominator) * 100.0
    assert math.isfinite(val), f"Non-finite percentage for {numerator}/{denominator}"
    return round(val, 2)


def safe_multiple(latest: float | None, earliest: float | None) -> float | None:
    if latest is None or earliest is None or earliest <= 0:
        return None
    val = latest / earliest
    assert math.isfinite(val), f"Non-finite multiple for {latest}/{earliest}"
    return round(val, 2)


def safe_growth_pct(latest: float | None, earliest: float | None) -> float | None:
    if latest is None or earliest is None or earliest <= 0:
        return None
    val = ((latest - earliest) / earliest) * 100.0
    assert math.isfinite(val), f"Non-finite growth pct for {latest}/{earliest}"
    return round(val, 1)


def fmt_usd(val: int | float | None) -> str:
    if val is None:
        return "N/A"
    sign = "-" if val < 0 else ""
    av = abs(val)
    if av >= 1_000_000_000:
        return f"{sign}${av / 1_000_000_000:.2f}B"
    if av >= 1_000_000:
        return f"{sign}${av / 1_000_000:.2f}M"
    if av >= 1_000:
        return f"{sign}${av / 1_000:.1f}K"
    return f"{sign}${av:,.0f}"


def fmt_exact_usd(val: int | float | None) -> str:
    if val is None:
        return "N/A"
    sign = "-" if val < 0 else ""
    return f"{sign}${abs(val):,.0f}"


# ---------------------------------------------------------------------------
# PRIMARY VERIFIED IRS FORM 990 + FAC SINGLE AUDIT DATASET (16 ORGANIZATIONS)
# ---------------------------------------------------------------------------
RAW_ORGANIZATIONS: list[dict[str, Any]] = [
    {
        "id": "ssg",
        "name": "Special Service for Groups, Inc. (SSG)",
        "ein": "95-1716914",
        "city": "Los Angeles",
        "region": "Los Angeles County",
        "cohort": "major_provider",
        "accountability_tier": "Clean FAC Single Audits; Pass-Through Conduit Exposure (Uncharged)",
        "operating_model": "Multi-service direct operator & major LAHSA fiscal pass-through intermediary (HOPICS)",
        "tax_status": "501(c)(3) Active (exempt May 1952)",
        "fiscal_year_end": "June",
        "latest_fy": "FY2025",
        "latest_filing_date": "2026-05-14",
        "employees_w2_latest": 1708,
        "board_voting_total": 8,
        "board_voting_independent": 7,
        "schedule_r_related_entities": 0,
        "schedule_r_group_revenue_usd": None,
        "multi_year_series": [
            {"tax_year": "FY2018", "total_revenue_usd": 86327441, "total_expenses_usd": None, "gov_grants_usd": None, "net_assets_usd": 7456614},
            {"tax_year": "FY2019", "total_revenue_usd": 100357890, "total_expenses_usd": None, "gov_grants_usd": None, "net_assets_usd": None},
            {"tax_year": "FY2020", "total_revenue_usd": 133163751, "total_expenses_usd": 130600000, "gov_grants_usd": None, "net_assets_usd": 8300000},
            {"tax_year": "FY2021", "total_revenue_usd": 152736646, "total_expenses_usd": 141300000, "gov_grants_usd": None, "net_assets_usd": 22900000},
            {"tax_year": "FY2022", "total_revenue_usd": 149115836, "total_expenses_usd": 147000000, "gov_grants_usd": None, "net_assets_usd": 23500000},
            {"tax_year": "FY2023", "total_revenue_usd": 169925930, "total_expenses_usd": 167800000, "gov_grants_usd": None, "net_assets_usd": 25800000},
            {"tax_year": "FY2024", "total_revenue_usd": 223200666, "total_expenses_usd": 211544066, "gov_grants_usd": None, "net_assets_usd": 39494383},
            {"tax_year": "FY2025", "total_revenue_usd": 264215489, "total_expenses_usd": 256367088, "gov_grants_usd": 259877933, "net_assets_usd": 49020050},
        ],
        "exact_series_note": "FY2018-FY2025 total_revenue_usd and FY2018/FY2024-FY2025 net_assets_usd are exact from IRS Form 990 via ProPublica/Philanthropy.org; FY2020-FY2023 expenses & net assets reflect $0.1M filing-history summary lines; FY2018-FY2019 unextracted fields left null.",
        "total_assets_latest_usd": 137641471,
        "total_liabilities_latest_usd": 88621421,
        "cash_and_savings_latest_usd": 14975849,
        "months_cash_on_hand": 0.7,
        "contributions_latest_usd": 264051230,
        "program_service_revenue_latest_usd": 164259,
        "program_expenses_latest_usd": 231790498,
        "mgmt_general_expenses_latest_usd": 24576590,
        "fundraising_expenses_latest_usd": 0,
        "exec_comp_part9_line5_usd": 3643417,
        "other_salaries_wages_line7_usd": 109075121,
        "grants_paid_part9_lines1_2_usd": 42874575,
        "prior_period_adjustment_part11_line8_usd": None,
        "top_exec_name": "Herbert Hatanaka",
        "top_exec_title": "Executive Director / Secretary",
        "top_exec_reportable_usd": 459793,
        "top_exec_related_usd": 0,
        "top_exec_other_usd": 69896,
        "top_exec_comp_usd": 529689,
        "top_exec_baseline_fy": "FY2018",
        "top_exec_baseline_reportable_usd": 253977,
        "has_fac_control_flags_2019_2025": False,
        "has_municipal_or_doj_flag": True,
        "fac_single_audit_status": "Clean Federal Single Audits (FY2022-FY2025; $27.0M federal spend in FY2025)",
        "audit_risk_flags": [
            "Pass-through intermediary exposure: DOJ documented $17M+ routed through SSG to South LA subcontractor Abundant Blessings (2018-2025), whose Executive Director Alexander Soofer agreed to plead guilty to wire fraud and money laundering (Sept 16, 2026).",
            "Cross-schedule IRS 990 mismatch: SSG's own 2022 Schedule I reported paying $4,366,619 to 'Abundant Blessings from Above Inc', whereas Abundant Blessings' FY2022 Form 990 reported only $452,602 total revenue ($3.91M single-year gap).",
            "DOJ Sept 16, 2026 indictment charged SSG employee Lakiya Malone on 21 federal counts for allegedly accepting $180,000+ in kickbacks to refer 'ghost' participants (Malone is presumed innocent pending trial; SSG itself has not been criminally charged).",
            "Thin cash cushion: 0.7 months cash ($14.98M) against $43.40M in pledges/grants receivable."
        ],
        "context_note": "SSG is a 74-year-old human-services agency with 1,708 W-2 staff, 90.41% program spending, and clean FY2022-FY2025 Federal Single Audits. Its growth reflects LA County's reliance on large fiscal intermediaries (like SSG/HOPICS) to subcontract funds to smaller neighborhood nonprofits — demonstrating how subcontractor fraud can bypass a prime intermediary's own clean Single Audit.",
        "propublica_url": "https://projects.propublica.org/nonprofits/organizations/951716914",
        "sources": [
            {"title": "ProPublica Nonprofit Explorer: Special Service for Groups Inc (EIN 95-1716914)", "url": "https://projects.propublica.org/nonprofits/organizations/951716914", "date": "2026-11-23"},
            {"title": "Philanthropy.org 990 Scout: SSG FY2025 Line-by-Line IRS Form 990, Schedule I & FAC Single Audits", "url": "https://philanthropy.org/990/report/951716914/special-service-for-groups-inc", "date": "2026-05-14"},
            {"title": "DOJ USAO-CDCA: Alexander Soofer Guilty Plea Agreement & SSG Employee Lakiya Malone Indictment", "url": "https://www.justice.gov/usao-cdca/pr/executive-director-south-la-based-charity-arrested-federal-complaint-alleging-23-million", "date": "2026-01-23"}
        ]
    },
    {
        "id": "path",
        "name": "People Assisting The Homeless (PATH)",
        "ein": "95-3950196",
        "city": "Los Angeles",
        "region": "Statewide (LA HQ; 150+ CA cities)",
        "cohort": "major_provider",
        "accountability_tier": "Clean FAC Single Audits (No Audit/Watchlist Flags)",
        "operating_model": "Statewide direct service operator (interim housing, rapid re-housing, PSH, veterans)",
        "tax_status": "501(c)(3) Active (exempt Feb 1985)",
        "fiscal_year_end": "June",
        "latest_fy": "FY2025",
        "latest_filing_date": "2026-05-08",
        "employees_w2_latest": 1552,
        "board_voting_total": 23,
        "board_voting_independent": 23,
        "schedule_r_related_entities": 4,
        "schedule_r_group_revenue_usd": 187200000,
        "multi_year_series": [
            {"tax_year": "FY2018", "total_revenue_usd": 47670914, "total_expenses_usd": None, "gov_grants_usd": None, "net_assets_usd": 12456585},
            {"tax_year": "FY2019", "total_revenue_usd": 61645520, "total_expenses_usd": None, "gov_grants_usd": None, "net_assets_usd": None},
            {"tax_year": "FY2020", "total_revenue_usd": 88488022, "total_expenses_usd": 86300000, "gov_grants_usd": 66000000, "net_assets_usd": 15200000},
            {"tax_year": "FY2021", "total_revenue_usd": 114301875, "total_expenses_usd": 113100000, "gov_grants_usd": None, "net_assets_usd": 16400000},
            {"tax_year": "FY2022", "total_revenue_usd": 131582680, "total_expenses_usd": 130500000, "gov_grants_usd": 102900000, "net_assets_usd": 17400000},
            {"tax_year": "FY2023", "total_revenue_usd": 159500353, "total_expenses_usd": 155300000, "gov_grants_usd": None, "net_assets_usd": 21600000},
            {"tax_year": "FY2024", "total_revenue_usd": 181139863, "total_expenses_usd": 185685991, "gov_grants_usd": None, "net_assets_usd": 17067261},
            {"tax_year": "FY2025", "total_revenue_usd": 175138803, "total_expenses_usd": 170072825, "gov_grants_usd": 157424509, "net_assets_usd": 22133239},
        ],
        "exact_series_note": "FY2018-FY2025 revenue and FY2018/FY2024-FY2025 net assets are exact; FY2020-FY2023 expenses/net assets & FY2020/FY2022 gov_grants reflect $0.1M summary lines from Philanthropy.org; FY2018-FY2019 unextracted fields left null.",
        "total_assets_latest_usd": 66376077,
        "total_liabilities_latest_usd": 44242838,
        "cash_and_savings_latest_usd": 10473639,
        "months_cash_on_hand": 0.7,
        "contributions_latest_usd": 171115186,
        "program_service_revenue_latest_usd": 3538732,
        "program_expenses_latest_usd": 153499926,
        "mgmt_general_expenses_latest_usd": 14699346,
        "fundraising_expenses_latest_usd": 1873553,
        "exec_comp_part9_line5_usd": 1736624,
        "other_salaries_wages_line7_usd": 69259960,
        "grants_paid_part9_lines1_2_usd": 5893006,
        "prior_period_adjustment_part11_line8_usd": None,
        "top_exec_name": "Jennifer Hark Dietz",
        "top_exec_title": "Chief Executive Officer",
        "top_exec_reportable_usd": 311188,
        "top_exec_related_usd": 98190,
        "top_exec_other_usd": 41677,
        "top_exec_comp_usd": 451055,
        "top_exec_baseline_fy": "FY2018",
        "top_exec_baseline_reportable_usd": 259496,
        "has_fac_control_flags_2019_2025": False,
        "has_municipal_or_doj_flag": False,
        "fac_single_audit_status": "Clean Federal Single Audits (FY2022-FY2025; $24.9M federal spend in FY2025)",
        "audit_risk_flags": [
            "No Federal Single Audit control findings or regulatory sanctions; flagged solely for structural public-reimbursement liquidity stress (0.7 months cash vs. $41.45M in grants receivable; liabilities 66.7% of assets).",
            "Schedule R multi-entity pay: CEO Jennifer Hark Dietz received $98,190 from related affiliate (PATH Ventures) on top of $311,188 standalone reportable pay + $41,677 benefits ($451,055 total)."
        ],
        "context_note": "PATH illustrates a large, cleanly audited statewide service provider operating on razor-thin margins (average ~1% surplus) and low cash reserves (0.7 months) while awaiting $41.45M in government reimbursements across 150+ California cities. 23/23 board members are independent and 90.26% of spending goes to programs.",
        "propublica_url": "https://projects.propublica.org/nonprofits/organizations/953950196",
        "sources": [
            {"title": "ProPublica Nonprofit Explorer: People Assisting The Homeless (EIN 95-3950196)", "url": "https://projects.propublica.org/nonprofits/organizations/953950196", "date": "2026-11-23"},
            {"title": "Philanthropy.org 990 Scout: PATH FY2025 Line-by-Line IRS Form 990 & Schedule R", "url": "https://philanthropy.org/990/report/953950196/people-assisting-the-homeless", "date": "2026-05-08"}
        ]
    },
    {
        "id": "abode-services",
        "name": "Abode Services",
        "ein": "94-3087060",
        "city": "Fremont",
        "region": "Bay Area (Alameda, Santa Clara, San Mateo, Santa Cruz, Napa, Solano)",
        "cohort": "major_provider",
        "accountability_tier": "Clean FAC Single Audits (No Audit/Watchlist Flags)",
        "operating_model": "Direct scattered-site rental subsidy & supportive housing operator (1,300+ Bay Area landlords)",
        "tax_status": "501(c)(3) Active (exempt Nov 1989)",
        "fiscal_year_end": "June",
        "latest_fy": "FY2025",
        "latest_filing_date": "2026-02-17",
        "employees_w2_latest": 845,
        "board_voting_total": 12,
        "board_voting_independent": 12,
        "schedule_r_related_entities": 1,
        "schedule_r_group_revenue_usd": None,
        "multi_year_series": [
            {"tax_year": "FY2018", "total_revenue_usd": 40599583, "total_expenses_usd": None, "gov_grants_usd": None, "net_assets_usd": 24365225},
            {"tax_year": "FY2019", "total_revenue_usd": 50666927, "total_expenses_usd": None, "gov_grants_usd": None, "net_assets_usd": None},
            {"tax_year": "FY2020", "total_revenue_usd": 68582373, "total_expenses_usd": 65400000, "gov_grants_usd": 62500000, "net_assets_usd": 29100000},
            {"tax_year": "FY2021", "total_revenue_usd": 93180756, "total_expenses_usd": 91600000, "gov_grants_usd": None, "net_assets_usd": 30900000},
            {"tax_year": "FY2022", "total_revenue_usd": 113605302, "total_expenses_usd": 115400000, "gov_grants_usd": None, "net_assets_usd": 22600000},
            {"tax_year": "FY2023", "total_revenue_usd": 126402195, "total_expenses_usd": 124500000, "gov_grants_usd": None, "net_assets_usd": 24500000},
            {"tax_year": "FY2024", "total_revenue_usd": 135717743, "total_expenses_usd": 133712717, "gov_grants_usd": None, "net_assets_usd": 26658382},
            {"tax_year": "FY2025", "total_revenue_usd": 158389185, "total_expenses_usd": 150365574, "gov_grants_usd": 143479650, "net_assets_usd": 34828590},
        ],
        "exact_series_note": "FY2018-FY2025 revenue and FY2018/FY2024-FY2025 net assets are exact; FY2020-FY2023 expenses/net assets & FY2020 gov_grants reflect $0.1M summary lines from Philanthropy.org; FY2018-FY2019 unextracted fields left null.",
        "total_assets_latest_usd": 74106426,
        "total_liabilities_latest_usd": 39277836,
        "cash_and_savings_latest_usd": 10745331,
        "months_cash_on_hand": 0.9,
        "contributions_latest_usd": 155860777,
        "program_service_revenue_latest_usd": 2010569,
        "program_expenses_latest_usd": 135009786,
        "mgmt_general_expenses_latest_usd": 14471800,
        "fundraising_expenses_latest_usd": 883988,
        "exec_comp_part9_line5_usd": 879251,
        "other_salaries_wages_line7_usd": 44651086,
        "grants_paid_part9_lines1_2_usd": 76051763,
        "prior_period_adjustment_part11_line8_usd": None,
        "top_exec_name": "Vivian Wan",
        "top_exec_title": "Chief Executive Officer",
        "top_exec_reportable_usd": 323238,
        "top_exec_related_usd": 0,
        "top_exec_other_usd": 24041,
        "top_exec_comp_usd": 347279,
        "top_exec_baseline_fy": "FY2018",
        "top_exec_baseline_reportable_usd": 225853,
        "has_fac_control_flags_2019_2025": False,
        "has_municipal_or_doj_flag": False,
        "fac_single_audit_status": "Clean Federal Single Audits (FY2022-FY2025; $46.7M federal spend in FY2025)",
        "audit_risk_flags": [
            "No Federal Single Audit findings or regulatory sanctions. High concentration of public revenue (90.59% Line 1e government grants) with 0.9 months liquid cash (plus $13.84M investments) against $33.57M in grants receivable."
        ],
        "context_note": "Abode Services serves as a clean-audit benchmark for high-growth California homelessness operators: 3.90x revenue growth since FY2018, 50.48% of expenses ($75.90M) going directly to individual rental subsidies (Part IX Line 2), 0.58% officer pay share, 12/12 independent board, and four straight clean Single Audits covering $40M-$50M/year in federal HUD/ARPA awards.",
        "propublica_url": "https://projects.propublica.org/nonprofits/organizations/943087060",
        "sources": [
            {"title": "ProPublica Nonprofit Explorer: Abode Services (EIN 94-3087060)", "url": "https://projects.propublica.org/nonprofits/organizations/943087060", "date": "2026-11-23"},
            {"title": "Philanthropy.org 990 Scout: Abode Services FY2025 Line-by-Line IRS Form 990", "url": "https://philanthropy.org/990/report/943087060/abode-services", "date": "2026-02-17"}
        ]
    },
    {
        "id": "the-people-concern",
        "name": "The People Concern",
        "ein": "95-6143865",
        "city": "Los Angeles",
        "region": "Los Angeles County (Skid Row / SPA 4 / Santa Monica)",
        "cohort": "major_provider",
        "accountability_tier": "Clean FAC Single Audits (Liquidity Stress Only)",
        "operating_model": "Direct service operator (700 interim beds, PSH, 23 outreach teams, mental health clinic)",
        "tax_status": "501(c)(3) Active (exempt Dec 1966)",
        "fiscal_year_end": "June",
        "latest_fy": "FY2025",
        "latest_filing_date": "2026-05-14",
        "employees_w2_latest": 1273,
        "board_voting_total": 18,
        "board_voting_independent": 18,
        "schedule_r_related_entities": 2,
        "schedule_r_group_revenue_usd": 117200000,
        "multi_year_series": [
            {"tax_year": "FY2018", "total_revenue_usd": 19896778, "total_expenses_usd": None, "gov_grants_usd": None, "net_assets_usd": 19675274},
            {"tax_year": "FY2019", "total_revenue_usd": 50656044, "total_expenses_usd": None, "gov_grants_usd": None, "net_assets_usd": None},
            {"tax_year": "FY2020", "total_revenue_usd": 68148283, "total_expenses_usd": 56800000, "gov_grants_usd": None, "net_assets_usd": 31100000},
            {"tax_year": "FY2021", "total_revenue_usd": 73219312, "total_expenses_usd": 69800000, "gov_grants_usd": None, "net_assets_usd": 35200000},
            {"tax_year": "FY2022", "total_revenue_usd": 85100646, "total_expenses_usd": 74600000, "gov_grants_usd": None, "net_assets_usd": 45000000},
            {"tax_year": "FY2023", "total_revenue_usd": 83315915, "total_expenses_usd": 87300000, "gov_grants_usd": None, "net_assets_usd": 41200000},
            {"tax_year": "FY2024", "total_revenue_usd": 102206455, "total_expenses_usd": 95019118, "gov_grants_usd": None, "net_assets_usd": 48853363},
            {"tax_year": "FY2025", "total_revenue_usd": 117216713, "total_expenses_usd": 110880600, "gov_grants_usd": 106191805, "net_assets_usd": 54560061},
        ],
        "exact_series_note": "FY2018-FY2025 revenue and FY2018/FY2024-FY2025 net assets are exact; FY2020-FY2023 expenses & net assets reflect $0.1M summary lines from Philanthropy.org; FY2018-FY2019 unextracted fields left null.",
        "total_assets_latest_usd": 124005400,
        "total_liabilities_latest_usd": 69445339,
        "cash_and_savings_latest_usd": 890349,
        "months_cash_on_hand": 0.1,
        "contributions_latest_usd": 113839109,
        "program_service_revenue_latest_usd": 10819,
        "program_expenses_latest_usd": 102872682,
        "mgmt_general_expenses_latest_usd": 5728190,
        "fundraising_expenses_latest_usd": 2279728,
        "exec_comp_part9_line5_usd": 837447,
        "other_salaries_wages_line7_usd": 59282053,
        "grants_paid_part9_lines1_2_usd": 12014583,
        "prior_period_adjustment_part11_line8_usd": None,
        "top_exec_name": "Sara Choe Hyoun (Medical Dir.) / John J. Maceri (CEO)",
        "top_exec_title": "Medical Director ($311,343 total) / CEO ($301,551 total)",
        "top_exec_reportable_usd": 301497,
        "top_exec_related_usd": 0,
        "top_exec_other_usd": 9846,
        "top_exec_comp_usd": 311343,
        "ceo_comp_total_usd": 301551,
        "top_exec_baseline_fy": "FY2018",
        "top_exec_baseline_reportable_usd": 156906,
        "has_fac_control_flags_2019_2025": False,
        "has_municipal_or_doj_flag": False,
        "fac_single_audit_status": "Clean Federal Single Audits (FY2022-FY2025; $3.5M federal spend in FY2025)",
        "audit_risk_flags": [
            "No Federal Single Audit findings or regulatory sanctions; flagged strictly for acute working-capital liquidity squeeze — ended FY2025 with only $890,349 cash/savings (0.1 months / ~3 days of expenses) against $16.71M in government grants receivable."
        ],
        "context_note": "The People Concern achieved the highest direct program efficiency in this cohort (92.78% program spending; just 5.17% management & general; 53.46% frontline staff payroll across 1,273 employees) and modest executive pay (29th percentile), with clean Single Audits. Its 0.1-month cash balance reflects heavy capital tied up in shelter/housing real estate ($73.71M net PP&E) and LA reimbursement delays.",
        "propublica_url": "https://projects.propublica.org/nonprofits/organizations/956143865",
        "sources": [
            {"title": "ProPublica Nonprofit Explorer: The People Concern (EIN 95-6143865)", "url": "https://projects.propublica.org/nonprofits/organizations/956143865", "date": "2026-11-23"},
            {"title": "Philanthropy.org 990 Scout: The People Concern FY2025 Line-by-Line IRS Form 990", "url": "https://philanthropy.org/990/report/956143865/the-people-concern", "date": "2026-05-14"}
        ]
    },
    {
        "id": "urban-alchemy",
        "name": "Urban Alchemy",
        "ein": "82-5408579",
        "city": "San Francisco",
        "region": "San Francisco, Los Angeles (+ Austin, Portland)",
        "cohort": "major_provider",
        "accountability_tier": "Municipal Fiscal Watchlist (SF Controller Sept 2025)",
        "operating_model": "Street safety ambassadors, public restroom/BART monitoring, safe sleeping & shelter operations",
        "tax_status": "501(c)(3) Active (exempt Aug 2019; founded 2018)",
        "fiscal_year_end": "June",
        "latest_fy": "FY2025",
        "latest_filing_date": "2026-05-14",
        "employees_w2_latest": 2010,
        "board_voting_total": 8,
        "board_voting_independent": 8,
        "schedule_r_related_entities": 0,
        "schedule_r_group_revenue_usd": None,
        "multi_year_series": [
            {"tax_year": "FY2019", "total_revenue_usd": 35929, "total_expenses_usd": 3000, "gov_grants_usd": None, "net_assets_usd": 33000},
            {"tax_year": "FY2020", "total_revenue_usd": 10127988, "total_expenses_usd": 9200000, "gov_grants_usd": None, "net_assets_usd": 1000000},
            {"tax_year": "FY2021", "total_revenue_usd": 27848369, "total_expenses_usd": 26200000, "gov_grants_usd": 14700000, "net_assets_usd": 2200000},
            {"tax_year": "FY2022", "total_revenue_usd": 51197051, "total_expenses_usd": 48600000, "gov_grants_usd": None, "net_assets_usd": 5200000},
            {"tax_year": "FY2023", "total_revenue_usd": 70277723, "total_expenses_usd": 69600000, "gov_grants_usd": None, "net_assets_usd": 5800000},
            {"tax_year": "FY2024", "total_revenue_usd": 84895787, "total_expenses_usd": 82262391, "gov_grants_usd": None, "net_assets_usd": 8440071},
            {"tax_year": "FY2025", "total_revenue_usd": 101395587, "total_expenses_usd": 101673920, "gov_grants_usd": 98691476, "net_assets_usd": 8161738},
        ],
        "exact_series_note": "FY2020 used as operational growth baseline (FY2019 was startup partial year at $35,929). FY2019-FY2023 expenses & net assets reflect Philanthropy.org filing-history summaries; FY2024-FY2025 are exact to the dollar.",
        "growth_baseline_override_fy": "FY2020",
        "total_assets_latest_usd": 28943184,
        "total_liabilities_latest_usd": 20781446,
        "cash_and_savings_latest_usd": 5127892,
        "months_cash_on_hand": 0.6,
        "contributions_latest_usd": 100188905,
        "program_service_revenue_latest_usd": 0,
        "program_expenses_latest_usd": 84667958,
        "mgmt_general_expenses_latest_usd": 16172615,
        "fundraising_expenses_latest_usd": 833347,
        "exec_comp_part9_line5_usd": 1689158,
        "other_salaries_wages_line7_usd": 58132273,
        "grants_paid_part9_lines1_2_usd": 0,
        "prior_period_adjustment_part11_line8_usd": None,
        "top_exec_name": "Lena Miller",
        "top_exec_title": "Chief Executive Officer",
        "top_exec_reportable_usd": 346632,
        "top_exec_related_usd": 0,
        "top_exec_other_usd": 36324,
        "top_exec_comp_usd": 382956,
        "top_exec_baseline_fy": "FY2020",
        "top_exec_baseline_reportable_usd": 30519,
        "has_fac_control_flags_2019_2025": False,
        "has_municipal_or_doj_flag": True,
        "fac_single_audit_status": "Clean FY2025 FAC Single Audit ($969K federal spend via Birmingham, AL); placed on SF Controller corrective-action watchlist Sept 2025",
        "audit_risk_flags": [
            "San Francisco Controller Watchlist (Aug 21 / Sept 4, 2025): placed on corrective-action watchlist for 'serious fiscal or programmatic' concerns — 2 consecutive years of inadequate employee time/output tracking across city programs, cash-flow problems, and contract overspending.",
            "Management & general overhead nearly tripled as a share of expenses — rising from 5.7% in FY2021 to 15.91% ($16.17M) in FY2025 — while program ratio fell from 94% to 83.27%.",
            "Balance-sheet strain: swung to -$278K operating deficit in FY2025, secured debt jumped 80% ($5.0M -> $9.0M), liabilities reached 71.8% of total assets, insurance hit $7.70M, and cash sits at 0.6 months ($5.13M) for 2,010 W-2 workers.",
            "Revolving-door tie in Part VII: former SF HSH founding director Jeff Kositsky earned $197,200 (FY2023) and $198,000 (FY2024) on Urban Alchemy's payroll."
        ],
        "context_note": "Urban Alchemy scaled faster than any other nonprofit in this audit (10.01x from FY2020; 97.33% Line 1e government grants) while hiring 2,010 predominantly formerly incarcerated workers (57.18% of expenses go to non-executive payroll). Its watchlist placement reflects administrative, timekeeping, and cash-flow controls lagging hyper-growth — not criminal fraud — and Urban Alchemy stated it is implementing corrective accounting fixes.",
        "propublica_url": "https://projects.propublica.org/nonprofits/organizations/825408579",
        "sources": [
            {"title": "ProPublica Nonprofit Explorer: Urban Alchemy (EIN 82-5408579)", "url": "https://projects.propublica.org/nonprofits/organizations/825408579", "date": "2026-11-23"},
            {"title": "Philanthropy.org 990 Scout: Urban Alchemy FY2025 Line-by-Line IRS Form 990", "url": "https://philanthropy.org/990/report/825408579/urban-alchemy", "date": "2026-05-14"},
            {"title": "The San Francisco Standard: Urban Alchemy on nonprofit watchlist after city finds 'serious' concerns", "url": "https://sfstandard.com/2025/09/04/san-francisco-nonprofit-audit-urban-alchemy-controller/", "date": "2025-09-04"}
        ]
    },
    {
        "id": "brilliant-corners",
        "name": "Brilliant Corners",
        "ein": "56-2379862",
        "city": "San Francisco",
        "region": "Statewide (SF HQ; major LA County DHS FHSP fiscal intermediary)",
        "cohort": "major_provider",
        "accountability_tier": "Clean FAC Single Audits; Schedule R Affiliate Restructuring & Schedule L Disclosures",
        "operating_model": "Flexible Housing Subsidy Pool intermediary & supportive housing real-estate owner/manager (285+ homes)",
        "tax_status": "501(c)(3) Active (exempt Mar 2004)",
        "fiscal_year_end": "June",
        "latest_fy": "FY2025",
        "latest_filing_date": "2026-05-15",
        "employees_w2_latest": 638,
        "board_voting_total": 8,
        "board_voting_independent": 8,
        "schedule_r_related_entities": 11,
        "schedule_r_group_revenue_usd": 360000000,
        "multi_year_series": [
            {"tax_year": "FY2018", "total_revenue_usd": 157996401, "total_expenses_usd": None, "gov_grants_usd": None, "net_assets_usd": 102825806},
            {"tax_year": "FY2019", "total_revenue_usd": 259217408, "total_expenses_usd": None, "gov_grants_usd": None, "net_assets_usd": None},
            {"tax_year": "FY2020", "total_revenue_usd": 312512894, "total_expenses_usd": 289800000, "gov_grants_usd": None, "net_assets_usd": 142100000},
            {"tax_year": "FY2021", "total_revenue_usd": 415356137, "total_expenses_usd": 387900000, "gov_grants_usd": None, "net_assets_usd": 168400000},
            {"tax_year": "FY2022", "total_revenue_usd": 319290186, "total_expenses_usd": 295100000, "gov_grants_usd": None, "net_assets_usd": 192600000},
            {"tax_year": "FY2023", "total_revenue_usd": 73862403, "total_expenses_usd": 59600000, "gov_grants_usd": None, "net_assets_usd": 208800000},
            {"tax_year": "FY2024", "total_revenue_usd": 116329428, "total_expenses_usd": 60939475, "gov_grants_usd": None, "net_assets_usd": 264161594},
            {"tax_year": "FY2025", "total_revenue_usd": 91116231, "total_expenses_usd": 64689155, "gov_grants_usd": 39295325, "net_assets_usd": 290588771},
        ],
        "exact_series_note": "FY2018-FY2025 revenue and FY2018/FY2024-FY2025 net assets are exact; FY2020-FY2023 expenses & net assets reflect $0.1M summary lines; FY2018-FY2019 unextracted fields left null. Standalone revenue shifted to Schedule R affiliate 'Shine BC-LA' ($268.9M FY2025 rev; $360.0M group).",
        "total_assets_latest_usd": 491387969,
        "total_liabilities_latest_usd": 200799198,
        "cash_and_savings_latest_usd": 65479051,
        "months_cash_on_hand": 12.1,
        "contributions_latest_usd": 39970831,
        "program_service_revenue_latest_usd": 50626683,
        "program_expenses_latest_usd": 58139158,
        "mgmt_general_expenses_latest_usd": 5256111,
        "fundraising_expenses_latest_usd": 1293886,
        "exec_comp_part9_line5_usd": 2021613,
        "other_salaries_wages_line7_usd": 13928719,
        "grants_paid_part9_lines1_2_usd": 0,
        "prior_period_adjustment_part11_line8_usd": 101,
        "top_exec_name": "William F. Pickel",
        "top_exec_title": "Chief Executive Officer",
        "top_exec_reportable_usd": 350552,
        "top_exec_related_usd": 0,
        "top_exec_other_usd": 22922,
        "top_exec_comp_usd": 373474,
        "top_exec_baseline_fy": "FY2018",
        "top_exec_baseline_reportable_usd": 250164,
        "has_fac_control_flags_2019_2025": False,
        "has_municipal_or_doj_flag": False,
        "fac_single_audit_status": "Clean Federal Single Audits (FY2022-FY2025; $11.4M federal spend in FY2025)",
        "audit_risk_flags": [
            "Schedule R affiliate opacity: standalone revenue dropped from $415.36M (FY2021) to $91.12M (FY2025), but Schedule R discloses 11 related entities including affiliate 'Shine BC-LA' reporting $268.9M in FY2025 revenue ($360.0M combined group).",
            "Recurring IRS Schedule L (Transactions with Interested Persons / conflict-of-interest) filings in five of the prior six years (FY2019, FY2021, FY2022, FY2023, FY2024; not FY2025).",
            "High capital surplus accumulation: +$26.43M surplus in FY2025 (+29% margin) and +$55.39M in FY2024, pushing net assets to $290.59M ($408.13M real estate + $65.48M cash = 12.1 months liquidity)."
        ],
        "context_note": "Brilliant Corners has clean Federal Single Audits, 89.87% program spending, and an 8/8 independent board. Its massive net assets ($290.59M) largely reflect deed-restricted residential care homes acquired and renovated for Californians with developmental disabilities and homelessness histories under California DDS and LA County DHS contracts, while affiliate Shine BC-LA handles the LA Flexible Housing Subsidy Pool.",
        "propublica_url": "https://projects.propublica.org/nonprofits/organizations/562379862",
        "sources": [
            {"title": "ProPublica Nonprofit Explorer: Brilliant Corners (EIN 56-2379862)", "url": "https://projects.propublica.org/nonprofits/organizations/562379862", "date": "2026-11-23"},
            {"title": "Philanthropy.org 990 Scout: Brilliant Corners FY2025 Line-by-Line IRS Form 990 & Schedule R", "url": "https://philanthropy.org/990/report/562379862/brilliant-corners", "date": "2026-05-15"}
        ]
    },
    {
        "id": "weingart-center",
        "name": "Weingart Center Association",
        "ein": "95-6054617",
        "city": "Los Angeles",
        "region": "Los Angeles County (Skid Row / Downtown LA)",
        "cohort": "major_provider",
        "accountability_tier": "Severe FAC Single Audit Failures (4 Straight Years) & Homekey Federal Probe",
        "operating_model": "Skid Row interim housing (700+ beds) & Project Homekey / PSH real-estate developer (25 Schedule R entities)",
        "tax_status": "501(c)(3) Active (exempt Feb 1992)",
        "fiscal_year_end": "April",
        "latest_fy": "FY2025",
        "latest_filing_date": "2026-03-16",
        "employees_w2_latest": 241,
        "board_voting_total": 13,
        "board_voting_independent": 13,
        "schedule_r_related_entities": 25,
        "schedule_r_group_revenue_usd": 89700000,
        "multi_year_series": [
            {"tax_year": "FY2018", "total_revenue_usd": 21789843, "total_expenses_usd": None, "gov_grants_usd": None, "net_assets_usd": 17096244},
            {"tax_year": "FY2019", "total_revenue_usd": 13815548, "total_expenses_usd": None, "gov_grants_usd": None, "net_assets_usd": None},
            {"tax_year": "FY2020", "total_revenue_usd": 14685426, "total_expenses_usd": 14900000, "gov_grants_usd": None, "net_assets_usd": 23400000},
            {"tax_year": "FY2021", "total_revenue_usd": 18828416, "total_expenses_usd": 18600000, "gov_grants_usd": None, "net_assets_usd": 24400000},
            {"tax_year": "FY2022", "total_revenue_usd": 29873923, "total_expenses_usd": 24600000, "gov_grants_usd": None, "net_assets_usd": 29600000},
            {"tax_year": "FY2023", "total_revenue_usd": 30222002, "total_expenses_usd": 28500000, "gov_grants_usd": None, "net_assets_usd": 31500000},
            {"tax_year": "FY2024", "total_revenue_usd": 101904234, "total_expenses_usd": 45339561, "gov_grants_usd": None, "net_assets_usd": 90185924},
            {"tax_year": "FY2025", "total_revenue_usd": 89670812, "total_expenses_usd": 54983569, "gov_grants_usd": 78329744, "net_assets_usd": 73457050},
        ],
        "exact_series_note": "FY2023 reflects Weingart's amended Form 990 filed Oct 2, 2025 (slashing original FY2023 revenue of $107.01M to $30.22M). FY2025 Part XI Line 8 recorded an additional -$51,808,717 prior-period adjustment. FY2018-FY2019 unextracted fields left null.",
        "total_assets_latest_usd": 235132171,
        "total_liabilities_latest_usd": 161675121,
        "cash_and_savings_latest_usd": 58258633,
        "months_cash_on_hand": 12.7,
        "contributions_latest_usd": 82815840,
        "program_service_revenue_latest_usd": 821278,
        "program_expenses_latest_usd": 47522044,
        "mgmt_general_expenses_latest_usd": 7133540,
        "fundraising_expenses_latest_usd": 327985,
        "exec_comp_part9_line5_usd": 489626,
        "other_salaries_wages_line7_usd": 8984299,
        "grants_paid_part9_lines1_2_usd": 7892678,
        "prior_period_adjustment_part11_line8_usd": -51808717,
        "top_exec_name": "Kevin Murray (former CA State Senator)",
        "top_exec_title": "President & CEO (placed on leave Nov 2025 per LA Times/LAist)",
        "top_exec_reportable_usd": 481271,
        "top_exec_related_usd": 0,
        "top_exec_other_usd": 23918,
        "top_exec_comp_usd": 505189,
        "top_exec_baseline_fy": "FY2018",
        "top_exec_baseline_reportable_usd": 311910,
        "has_fac_control_flags_2019_2025": True,
        "has_municipal_or_doj_flag": True,
        "fac_single_audit_status": "4 CONSECUTIVE YEARS FLAGGED (FY2021 material weakness; FY2022 6 findings; FY2023 8 findings/material noncompliance/material weakness; FY2024 8 findings/material noncompliance); FY2025 audit clean",
        "audit_risk_flags": [
            "Four consecutive years of Federal Single Audit deficiencies/noncompliance (FY2021-FY2024; 22 audit findings across FY2022-FY2024), continuously out of compliance with federal deadlines since early 2022 (FY2022 & FY2023 audits finished ~18 months late; FY2023 audit omitted >$50M in HCD Homekey federal grants).",
            "MASSIVE -$51,808,717 prior-period accounting restatement on FY2025 Form 990 (Part XI, Line 8) + amended FY2023 Form 990 slashing revenue from $107.01M to $30.22M, alongside $99.30M deferred revenue and 25 Schedule R LLC/LP affiliates.",
            "Federal investigation into Weingart's $27M taxpayer-funded Shelby Drive Cheviot Hills Homekey property flip (referenced in Oct 2025 criminal indictment of seller); canceled Torrance Homekey hotel deal ($30M Weingart contract vs. $10M city appraisal).",
            "CEO Kevin Murray ($505,189 total comp — 93rd percentile, highest CEO reportable salary in this cohort) and Real Estate VP Ben Rosen were placed on leave while Weingart's board commissioned an outside property-valuation review; Murray had simultaneously been appointed by Mayor Bass to LA County's ~$1B/yr Measure A LACAHSA spending board.",
            "Spent $14,518,753 on private security contractors (Part IX, Line 11g) in FY2025 — 26.4% of total expenses and 1.62x its entire non-executive staff payroll ($8.98M) — while holding $212.52M in cash ($58.26M) and investments ($154.26M)."
        ],
        "context_note": "Weingart Center's case exposes California's deepest state-level grant oversight gap: LAist (Nov 26, 2025) revealed that CA HCD awarded tens of millions in Homekey funds assuming the State Controller reviews nonprofit Single Audits, while the State Controller confirmed it receives ZERO Single Audits from nonprofits. Neither Murray nor Weingart Center has been criminally charged; the board hired an outside law firm to review project valuations and Weingart's FY2025 Single Audit reported no findings.",
        "propublica_url": "https://projects.propublica.org/nonprofits/organizations/956054617",
        "sources": [
            {"title": "ProPublica Nonprofit Explorer: Weingart Center Association (EIN 95-6054617)", "url": "https://projects.propublica.org/nonprofits/organizations/956054617", "date": "2026-11-23"},
            {"title": "Philanthropy.org 990 Scout: Weingart Center FY2025 Line-by-Line IRS 990 & FAC Single Audits", "url": "https://philanthropy.org/990/report/956054617/weingart-center-association", "date": "2026-03-16"},
            {"title": "LAist: LA nonprofit got over $100 million from taxpayers despite failing audit requirements", "url": "https://laist.com/news/housing-homelessness/la-homelessness-nonprofit-got-over-100-million-from-taxpayers-despite-failing-audit-requirements", "date": "2025-11-26"}
        ]
    },
    {
        "id": "ecs-sf",
        "name": "Episcopal Community Services of San Francisco (ECS)",
        "ein": "94-3096716",
        "city": "San Francisco",
        "region": "San Francisco / Marin / San Mateo",
        "cohort": "major_provider",
        "accountability_tier": "Recurring FAC Single Audit Control Weaknesses (3 of 4 Years) & Multi-Year Deficits",
        "operating_model": "Permanent supportive housing (23 sites, 2,000+ residents), shelters, SF Adult Coordinated Entry lead",
        "tax_status": "501(c)(3) Active (exempt Jan 1990)",
        "fiscal_year_end": "June",
        "latest_fy": "FY2025",
        "latest_filing_date": "2026-05-14",
        "employees_w2_latest": 500,
        "board_voting_total": 17,
        "board_voting_independent": 16,
        "schedule_r_related_entities": 16,
        "schedule_r_group_revenue_usd": 75900000,
        "multi_year_series": [
            {"tax_year": "FY2018", "total_revenue_usd": 32555740, "total_expenses_usd": None, "gov_grants_usd": None, "net_assets_usd": 3766670},
            {"tax_year": "FY2019", "total_revenue_usd": 39136038, "total_expenses_usd": None, "gov_grants_usd": None, "net_assets_usd": None},
            {"tax_year": "FY2020", "total_revenue_usd": 45239130, "total_expenses_usd": 43300000, "gov_grants_usd": None, "net_assets_usd": 6000000},
            {"tax_year": "FY2021", "total_revenue_usd": 63527215, "total_expenses_usd": 60900000, "gov_grants_usd": None, "net_assets_usd": 8600000},
            {"tax_year": "FY2022", "total_revenue_usd": 73591009, "total_expenses_usd": 59600000, "gov_grants_usd": None, "net_assets_usd": 22600000},
            {"tax_year": "FY2023", "total_revenue_usd": 61588691, "total_expenses_usd": 64300000, "gov_grants_usd": None, "net_assets_usd": 40500000},
            {"tax_year": "FY2024", "total_revenue_usd": 67718850, "total_expenses_usd": 71047475, "gov_grants_usd": None, "net_assets_usd": 37141730},
            {"tax_year": "FY2025", "total_revenue_usd": 68752135, "total_expenses_usd": 74768003, "gov_grants_usd": 60030291, "net_assets_usd": 31125862},
        ],
        "exact_series_note": "FY2018-FY2025 revenue and FY2018/FY2024-FY2025 net assets are exact; FY2020-FY2023 expenses & net assets reflect $0.1M summary lines; FY2018-FY2019 unextracted fields left null.",
        "total_assets_latest_usd": 101946506,
        "total_liabilities_latest_usd": 70820644,
        "cash_and_savings_latest_usd": 8515362,
        "months_cash_on_hand": 1.4,
        "contributions_latest_usd": 64205206,
        "program_service_revenue_latest_usd": 4108695,
        "program_expenses_latest_usd": 62649140,
        "mgmt_general_expenses_latest_usd": 10899121,
        "fundraising_expenses_latest_usd": 1219742,
        "exec_comp_part9_line5_usd": 1183738,
        "other_salaries_wages_line7_usd": 31334313,
        "grants_paid_part9_lines1_2_usd": 193994,
        "prior_period_adjustment_part11_line8_usd": None,
        "top_exec_name": "Mary E. Stokes",
        "top_exec_title": "Executive Director",
        "top_exec_reportable_usd": 367885,
        "top_exec_related_usd": 0,
        "top_exec_other_usd": 41556,
        "top_exec_comp_usd": 409441,
        "top_exec_baseline_fy": "FY2019",
        "top_exec_baseline_reportable_usd": 183231,
        "has_fac_control_flags_2019_2025": True,
        "has_municipal_or_doj_flag": False,
        "fac_single_audit_status": "3 OF 4 RECENT YEARS FLAGGED (FY2022 significant deficiency; FY2024 material weakness; FY2025 10 findings / control weakness)",
        "audit_risk_flags": [
            "Federal Single Audit internal control flags in 3 of 4 recent years: FY2022 (significant deficiency), FY2024 (material weakness), and FY2025 (10 audit findings / weakness in money controls on $6.2M HUD/HHS federal spend).",
            "Three straight operating deficits totaling -$12.03M (FY2023 -$2.71M, FY2024 -$3.33M, FY2025 -$6.02M) as total liabilities jumped from $48.97M to $70.82M (69.5% of assets).",
            "Executive Director Mary E. Stokes' reportable pay doubled (+100.8%) from $183,231 (FY2019) to $367,885 + $41,556 ($409,441 total, 86th percentile) during multi-year operating losses while management overhead reached 14.58%."
        ],
        "context_note": "ECS is San Francisco's primary Adult Coordinated Entry System lead (serving 8,387 people and placing 958 into supportive housing in FY2025) and runs 23 PSH sites across 16 Schedule R real-estate affiliates ($89.9M group net assets). Its deficits reflect rising San Francisco master-lease, staffing, and insurance costs alongside expiring COVID-era funding, while its recurring Single Audit findings signal urgent internal-control remediation needs.",
        "propublica_url": "https://projects.propublica.org/nonprofits/organizations/943096716",
        "sources": [
            {"title": "ProPublica Nonprofit Explorer: Episcopal Community Services of SF (EIN 94-3096716)", "url": "https://projects.propublica.org/nonprofits/organizations/943096716", "date": "2026-11-23"},
            {"title": "Philanthropy.org 990 Scout: ECS SF FY2025 Line-by-Line IRS Form 990 & FAC Single Audits", "url": "https://philanthropy.org/990/report/943096716/episcopal-community-services-of-san-francisco", "date": "2026-05-14"}
        ]
    },
    {
        "id": "lifemoves",
        "name": "LifeMoves",
        "ein": "77-0160469",
        "city": "Santa Clara / Menlo Park",
        "region": "Silicon Valley (Santa Clara & San Mateo Counties)",
        "cohort": "major_provider",
        "accountability_tier": "FY2025 FAC Single Audit Deficiency & High Overhead Outlier",
        "operating_model": "Silicon Valley interim housing & modular Homekey shelters (26 sites, 1,578+ nightly residents); hybrid public + philanthropy",
        "tax_status": "501(c)(3) Active (exempt May 1992)",
        "fiscal_year_end": "June",
        "latest_fy": "FY2025",
        "latest_filing_date": "2026-05-13",
        "employees_w2_latest": 577,
        "board_voting_total": 16,
        "board_voting_independent": 16,
        "schedule_r_related_entities": 4,
        "schedule_r_group_revenue_usd": None,
        "multi_year_series": [
            {"tax_year": "FY2018", "total_revenue_usd": 34395575, "total_expenses_usd": None, "gov_grants_usd": None, "net_assets_usd": 20442560},
            {"tax_year": "FY2019", "total_revenue_usd": 34886764, "total_expenses_usd": None, "gov_grants_usd": None, "net_assets_usd": None},
            {"tax_year": "FY2020", "total_revenue_usd": 38889401, "total_expenses_usd": 35000000, "gov_grants_usd": None, "net_assets_usd": 26200000},
            {"tax_year": "FY2021", "total_revenue_usd": 64319194, "total_expenses_usd": 45600000, "gov_grants_usd": None, "net_assets_usd": 45100000},
            {"tax_year": "FY2022", "total_revenue_usd": 63434517, "total_expenses_usd": 49700000, "gov_grants_usd": None, "net_assets_usd": 56500000},
            {"tax_year": "FY2023", "total_revenue_usd": 117033679, "total_expenses_usd": 60800000, "gov_grants_usd": None, "net_assets_usd": 115400000},
            {"tax_year": "FY2024", "total_revenue_usd": 108645840, "total_expenses_usd": 65978635, "gov_grants_usd": 42229254, "net_assets_usd": 159143081},
            {"tax_year": "FY2025", "total_revenue_usd": 68721768, "total_expenses_usd": 69803995, "gov_grants_usd": 37082099, "net_assets_usd": 159669838},
        ],
        "exact_series_note": "FY2018-FY2025 revenue and FY2018/FY2024-FY2025 net assets (plus FY2024-FY2025 Line 1e) are exact; FY2020-FY2023 expenses & net assets reflect $0.1M summary lines; FY2018-FY2019 unextracted fields left null.",
        "total_assets_latest_usd": 185946187,
        "total_liabilities_latest_usd": 26276349,
        "cash_and_savings_latest_usd": 32633674,
        "months_cash_on_hand": 5.6,
        "contributions_latest_usd": 66121117,
        "program_service_revenue_latest_usd": 214294,
        "program_expenses_latest_usd": 53584627,
        "mgmt_general_expenses_latest_usd": 10224878,
        "fundraising_expenses_latest_usd": 5994490,
        "exec_comp_part9_line5_usd": 2616206,
        "other_salaries_wages_line7_usd": 24661194,
        "grants_paid_part9_lines1_2_usd": 10660159,
        "prior_period_adjustment_part11_line8_usd": None,
        "top_exec_name": "Shannon Petrello (CPO) / Aubrey Merriman (CEO)",
        "top_exec_title": "Chief Philanthropy Officer thru 11/22/24 ($379,691 total) / CEO ($360,153 total)",
        "top_exec_reportable_usd": 371450,
        "top_exec_related_usd": 0,
        "top_exec_other_usd": 8241,
        "top_exec_comp_usd": 379691,
        "ceo_comp_total_usd": 360153,
        "top_exec_baseline_fy": "FY2018",
        "top_exec_baseline_reportable_usd": 249763,
        "has_fac_control_flags_2019_2025": True,
        "has_municipal_or_doj_flag": False,
        "fac_single_audit_status": "FY2025 Federal Single Audit flagged for Significant Deficiency in internal controls ($43.5M federal spend); FY2022-FY2024 were clean",
        "audit_risk_flags": [
            "FY2025 Federal Single Audit: Significant deficiency in internal controls as federal spend climbed 3.45x from $12.6M (FY2022) to $43.5M (FY2025, incl. $34.4M ARPA SLFRF via City of San Jose).",
            "Lowest program-expense share (76.76%) and highest combined overhead (14.65% management & general + 8.59% fundraising = 23.24%) among all direct-service homelessness operators in this audit.",
            "Executive/key staff compensation (Part IX Line 5) jumped 5.8x from $451K (FY2018) to $2.62M (FY2025), including SIX Philanthropy executives paid $150K-$371K each and $1.99M in management legal fees."
        ],
        "context_note": "LifeMoves operates a distinct Silicon Valley hybrid capital model — raising $79.4M from 179 philanthropic foundations (2019-2025) alongside state/federal Homekey & ARPA capital grants to build modular interim housing ($115.37M net PP&E, $159.67M net assets, 543,633 shelter nights and 1,900+ permanent placements in FY2025). That fundraising-heavy model explains its higher fundraising overhead (8.59%), though its FY2025 Single Audit control deficiency warrants monitoring.",
        "propublica_url": "https://projects.propublica.org/nonprofits/organizations/770160469",
        "sources": [
            {"title": "ProPublica Nonprofit Explorer: LifeMoves (EIN 77-0160469)", "url": "https://projects.propublica.org/nonprofits/organizations/770160469", "date": "2026-11-23"},
            {"title": "Philanthropy.org 990 Scout: LifeMoves FY2025 Line-by-Line IRS Form 990 & FAC Single Audits", "url": "https://philanthropy.org/990/report/770160469/lifemoves", "date": "2026-05-13"}
        ]
    },
    {
        "id": "father-joes-villages",
        "name": "St. Vincent de Paul Village, Inc. (d/b/a Father Joe's Villages)",
        "ein": "33-0492302",
        "city": "San Diego",
        "region": "San Diego County",
        "cohort": "major_provider",
        "accountability_tier": "Chronic FAC Single Audit Control Failures (6 Straight Years FY2019–FY2024)",
        "operating_model": "San Diego's largest homeless shelter, FQHC health/dental clinic & supportive housing campus",
        "tax_status": "501(c)(3) Active (exempt Feb 1994)",
        "fiscal_year_end": "December",
        "latest_fy": "FY2024",
        "latest_filing_date": "2025-11-17",
        "employees_w2_latest": 454,
        "board_voting_total": None,
        "board_voting_independent": None,
        "schedule_r_related_entities": None,
        "schedule_r_group_revenue_usd": None,
        "multi_year_series": [
            {"tax_year": "FY2018", "total_revenue_usd": 34161950, "total_expenses_usd": None, "gov_grants_usd": None, "net_assets_usd": -4790616},
            {"tax_year": "FY2019", "total_revenue_usd": 42155260, "total_expenses_usd": None, "gov_grants_usd": None, "net_assets_usd": None},
            {"tax_year": "FY2020", "total_revenue_usd": 51627679, "total_expenses_usd": None, "gov_grants_usd": None, "net_assets_usd": None},
            {"tax_year": "FY2021", "total_revenue_usd": 60152162, "total_expenses_usd": None, "gov_grants_usd": None, "net_assets_usd": None},
            {"tax_year": "FY2022", "total_revenue_usd": 65524711, "total_expenses_usd": None, "gov_grants_usd": None, "net_assets_usd": None},
            {"tax_year": "FY2023", "total_revenue_usd": 74345478, "total_expenses_usd": None, "gov_grants_usd": None, "net_assets_usd": None},
            {"tax_year": "FY2024", "total_revenue_usd": 68146405, "total_expenses_usd": 65304411, "gov_grants_usd": None, "net_assets_usd": 55041893},
        ],
        "fy2025_public_disclosure_note": "FY2025 Form 990 Public Disclosure Copy (published Dec 2026 on my.neighbor.org): Revenue $64,004,348; Contributions $52,476,476; Expenses $62,533,525; Net Income $1,470,823; Assets $95,236,568; Liabilities $38,702,998; Net Assets $56,533,570; 454 employees. FY2024 digitized ProPublica return used for cross-cohort comparability.",
        "total_assets_latest_usd": 70531051,
        "total_liabilities_latest_usd": 15489158,
        "cash_and_savings_latest_usd": None,
        "months_cash_on_hand": None,
        "contributions_latest_usd": 58269753,
        "program_service_revenue_latest_usd": 6978323,
        "program_expenses_latest_usd": None,
        "mgmt_general_expenses_latest_usd": None,
        "fundraising_expenses_latest_usd": None,
        "exec_comp_part9_line5_usd": 921049,
        "other_salaries_wages_line7_usd": 20171952,
        "grants_paid_part9_lines1_2_usd": None,
        "prior_period_adjustment_part11_line8_usd": None,
        "top_exec_name": "Deacon Jimmy Vargas",
        "top_exec_title": "President & CEO",
        "top_exec_reportable_usd": 340074,
        "top_exec_related_usd": 0,
        "top_exec_other_usd": 0,
        "top_exec_comp_usd": 340074,
        "top_exec_baseline_fy": "FY2022",
        "top_exec_baseline_reportable_usd": 285027,
        "has_fac_control_flags_2019_2025": True,
        "has_municipal_or_doj_flag": False,
        "fac_single_audit_status": "SIX CONSECUTIVE YEARS FLAGGED (FY2019 significant deficiency; FY2020-FY2024 FIVE STRAIGHT YEARS of Material Weakness + Significant Deficiency); FY2025 Single Audit PDF filed with no FAC weakness banner",
        "audit_risk_flags": [
            "Longest unresolved Federal Single Audit control-failure streak in this 16-organization audit: SIX consecutive years (FY2019-FY2024), including FIVE straight years of BOTH a Material Weakness and a Significant Deficiency in internal controls (FY2020-FY2024).",
            "Despite six straight years of federal internal-control weaknesses, revenue doubled from $34.16M (FY2018) to $74.35M peak (FY2023) / $68.15M (FY2024) while net assets swung by +$59.83M from -$4.79M insolvency (FY2018) to +$55.04M (FY2024) and +$56.53M (FY2025 public-disclosure 990).",
            "Exact Part VIII Line 1e government grants not digitized in ProPublica summary; 85.51% ($58.27M) of FY2024 revenue came from contributions & government grants combined (+ $6.98M FQHC clinic service revenue)."
        ],
        "context_note": "Father Joe's Villages operates San Diego's flagship homelessness campus and a Federally Qualified Health Center (36,208 patient visits in 2025), and no fraud or criminal misconduct is alleged. Its six-year streak of Federal Single Audit material weaknesses while doubling in revenue illustrates how local and federal grantmakers routinely renew major contracts without conditioning disbursements on clearing repeat audit findings (its FY2025 Single Audit PDF now shows no FAC weakness banner).",
        "propublica_url": "https://projects.propublica.org/nonprofits/organizations/330492302",
        "sources": [
            {"title": "ProPublica Nonprofit Explorer: St Vincent De Paul Village Inc / Father Joe's Villages (EIN 33-0492302)", "url": "https://projects.propublica.org/nonprofits/organizations/330492302", "date": "2026-11-23"},
            {"title": "Father Joe's Villages: FY2025 Form 990 Public Disclosure Copy", "url": "https://my.neighbor.org/wp-content/uploads/2026/12/2025-Form-990-Villages-Public-Disclosure.pdf?x97962", "date": "2026-12-01"}
        ]
    },
    {
        "id": "st-joseph-center",
        "name": "St. Joseph Center",
        "ein": "95-3874381",
        "city": "Venice / Los Angeles",
        "region": "Los Angeles County (Westside / Venice / South LA)",
        "cohort": "major_provider",
        "accountability_tier": "Clean FAC Single Audits (No Audit/Watchlist Flags)",
        "operating_model": "Direct service operator (housing navigation, PSH case management, outreach, mental health, food pantry)",
        "tax_status": "501(c)(3) Active (exempt Oct 1987)",
        "fiscal_year_end": "June",
        "latest_fy": "FY2025",
        "latest_filing_date": "2026-04-08",
        "employees_w2_latest": 464,
        "board_voting_total": 19,
        "board_voting_independent": 19,
        "schedule_r_related_entities": 0,
        "schedule_r_group_revenue_usd": None,
        "multi_year_series": [
            {"tax_year": "FY2018", "total_revenue_usd": 24869784, "total_expenses_usd": None, "gov_grants_usd": None, "net_assets_usd": 10075639},
            {"tax_year": "FY2019", "total_revenue_usd": 32724520, "total_expenses_usd": None, "gov_grants_usd": None, "net_assets_usd": None},
            {"tax_year": "FY2020", "total_revenue_usd": 39675274, "total_expenses_usd": 33800000, "gov_grants_usd": None, "net_assets_usd": 18900000},
            {"tax_year": "FY2021", "total_revenue_usd": 42897154, "total_expenses_usd": 41400000, "gov_grants_usd": None, "net_assets_usd": 20400000},
            {"tax_year": "FY2022", "total_revenue_usd": 51841226, "total_expenses_usd": 48300000, "gov_grants_usd": None, "net_assets_usd": 23900000},
            {"tax_year": "FY2023", "total_revenue_usd": 49108857, "total_expenses_usd": 49900000, "gov_grants_usd": None, "net_assets_usd": 23000000},
            {"tax_year": "FY2024", "total_revenue_usd": 50427256, "total_expenses_usd": 52088180, "gov_grants_usd": None, "net_assets_usd": 20850588},
            {"tax_year": "FY2025", "total_revenue_usd": 60600163, "total_expenses_usd": 60007028, "gov_grants_usd": 52375878, "net_assets_usd": 21366879},
        ],
        "exact_series_note": "FY2018-FY2025 revenue and FY2018/FY2024-FY2025 net assets are exact; FY2020-FY2023 expenses & net assets reflect $0.1M summary lines; FY2018-FY2019 unextracted fields left null.",
        "total_assets_latest_usd": 36164369,
        "total_liabilities_latest_usd": 14797490,
        "cash_and_savings_latest_usd": 5644730,
        "months_cash_on_hand": 1.1,
        "contributions_latest_usd": 60355360,
        "program_service_revenue_latest_usd": 102712,
        "program_expenses_latest_usd": 50423218,
        "mgmt_general_expenses_latest_usd": 8085295,
        "fundraising_expenses_latest_usd": 1498515,
        "exec_comp_part9_line5_usd": 1406447,
        "other_salaries_wages_line7_usd": 23135362,
        "grants_paid_part9_lines1_2_usd": 17398921,
        "prior_period_adjustment_part11_line8_usd": None,
        "top_exec_name": "Dr. Ryan J. Smith",
        "top_exec_title": "President & CEO",
        "top_exec_reportable_usd": 269172,
        "top_exec_related_usd": 0,
        "top_exec_other_usd": 20943,
        "top_exec_comp_usd": 290115,
        "top_exec_baseline_fy": "FY2018",
        "top_exec_baseline_reportable_usd": 241939,
        "has_fac_control_flags_2019_2025": False,
        "has_municipal_or_doj_flag": False,
        "fac_single_audit_status": "Clean Federal Single Audits (FY2022-FY2025; $4.9M federal spend in FY2025)",
        "audit_risk_flags": [
            "No Federal Single Audit findings or regulatory sanctions. Noted for LA public-nonprofit revolving-door context: former CEO Va Lecia Adams Kellum ($386,333 total comp in FY2023 at St. Joseph Center) moved directly to become CEO of LAHSA.",
            "Management & general overhead (13.47%, $8.09M) places its 84.03% program ratio at the lower edge of human-services peers."
        ],
        "context_note": "St. Joseph Center maintains clean Federal Single Audits, a 19/19 independent board, and directed $17.40M (29.0% of FY2025 expenses) directly as individual housing/client grants, placing 1,144 newly housed individuals into permanent housing with a 92.64% retention rate.",
        "propublica_url": "https://projects.propublica.org/nonprofits/organizations/953874381",
        "sources": [
            {"title": "ProPublica Nonprofit Explorer: St. Joseph Center (EIN 95-3874381)", "url": "https://projects.propublica.org/nonprofits/organizations/953874381", "date": "2026-11-23"},
            {"title": "Philanthropy.org 990 Scout: St. Joseph Center FY2025 Line-by-Line IRS Form 990", "url": "https://philanthropy.org/990/report/953874381/st-joseph-center", "date": "2026-04-08"}
        ]
    },
    {
        "id": "tndc",
        "name": "Tenderloin Neighborhood Development Corporation (TNDC)",
        "ein": "94-2761808",
        "city": "San Francisco",
        "region": "San Francisco (Tenderloin & citywide)",
        "cohort": "major_provider",
        "accountability_tier": "Clean FAC Single Audits (No Audit/Watchlist Flags)",
        "operating_model": "Supportive & affordable housing developer / property manager (44 buildings, 4,300+ units, 6,100+ residents)",
        "tax_status": "501(c)(3) Active (exempt Feb 1982)",
        "fiscal_year_end": "December",
        "latest_fy": "FY2024",
        "latest_filing_date": "2025-11-18",
        "employees_w2_latest": 609,
        "board_voting_total": 15,
        "board_voting_independent": 15,
        "schedule_r_related_entities": None,
        "schedule_r_group_revenue_usd": None,
        "multi_year_series": [
            {"tax_year": "FY2018", "total_revenue_usd": 27274903, "total_expenses_usd": None, "gov_grants_usd": None, "net_assets_usd": 41709655},
            {"tax_year": "FY2019", "total_revenue_usd": 25090239, "total_expenses_usd": None, "gov_grants_usd": None, "net_assets_usd": None},
            {"tax_year": "FY2020", "total_revenue_usd": 36824707, "total_expenses_usd": 26100000, "gov_grants_usd": None, "net_assets_usd": 56300000},
            {"tax_year": "FY2021", "total_revenue_usd": 42280090, "total_expenses_usd": 29300000, "gov_grants_usd": 7600000, "net_assets_usd": 69300000},
            {"tax_year": "FY2022", "total_revenue_usd": 27581250, "total_expenses_usd": 23500000, "gov_grants_usd": None, "net_assets_usd": 73400000},
            {"tax_year": "FY2023", "total_revenue_usd": 29590908, "total_expenses_usd": 28521920, "gov_grants_usd": None, "net_assets_usd": 74460867},
            {"tax_year": "FY2024", "total_revenue_usd": 36950134, "total_expenses_usd": 30817151, "gov_grants_usd": 2385525, "net_assets_usd": 80593850},
        ],
        "exact_series_note": "FY2018-FY2024 revenue and FY2018/FY2023-FY2024 net assets are exact; FY2020-FY2022 expenses/net assets & FY2021 gov_grants reflect $0.1M summary lines; FY2018-FY2019 unextracted fields left null.",
        "total_assets_latest_usd": 114333645,
        "total_liabilities_latest_usd": 33739795,
        "cash_and_savings_latest_usd": 11858259,
        "months_cash_on_hand": 4.6,
        "contributions_latest_usd": 23518047,
        "program_service_revenue_latest_usd": 13431861,
        "program_expenses_latest_usd": 23799614,
        "mgmt_general_expenses_latest_usd": 5881893,
        "fundraising_expenses_latest_usd": 1135644,
        "exec_comp_part9_line5_usd": 969541,
        "other_salaries_wages_line7_usd": 10563019,
        "grants_paid_part9_lines1_2_usd": 8293623,
        "prior_period_adjustment_part11_line8_usd": None,
        "top_exec_name": "Roxanne Huey (CFO & Interim Co-CEO)",
        "top_exec_title": "CFO & Interim Co-CEO ($313,488 total; departing CEO Maurilio Leon paid $170,360 partial FY2024)",
        "top_exec_reportable_usd": 285918,
        "top_exec_related_usd": 0,
        "top_exec_other_usd": 27570,
        "top_exec_comp_usd": 313488,
        "top_exec_baseline_fy": "FY2018",
        "top_exec_baseline_reportable_usd": 304794,
        "has_fac_control_flags_2019_2025": False,
        "has_municipal_or_doj_flag": False,
        "fac_single_audit_status": "Clean Federal Single Audits (FY2022-FY2025; $17.2M FY2024 / $21.4M FY2025 HUD CDBG/CoC/HOME spend)",
        "audit_risk_flags": [
            "No Federal Single Audit findings or regulatory sanctions. Management & general overhead (19.09%, $5.88M) is elevated relative to direct-service nonprofits due to centralized property-development overhead across 44+ affiliate real-estate partnerships."
        ],
        "context_note": "TNDC serves as a structural contrast with pure government-grant service contractors: only 6.46% ($2.39M) of parent-entity revenue is direct Line 1e government grants because it develops and manages affordable housing via LIHTC partnerships, developer/management fees ($13.43M), and affiliated supporting funds ($10.80M), while cleanly administering $17.2M-$21.4M/year in passed-through HUD funds with 4.6 months cash reserves.",
        "propublica_url": "https://projects.propublica.org/nonprofits/organizations/942761808",
        "sources": [
            {"title": "ProPublica Nonprofit Explorer: TNDC (EIN 94-2761808)", "url": "https://projects.propublica.org/nonprofits/organizations/942761808", "date": "2026-11-23"},
            {"title": "Philanthropy.org 990 Scout: TNDC FY2024 Line-by-Line IRS Form 990 & FAC Single Audits", "url": "https://philanthropy.org/990/report/942761808/tenderloin-neighborhood-development-corporation", "date": "2025-11-17"}
        ]
    },
    {
        "id": "sacramento-steps-forward",
        "name": "Sacramento Steps Forward",
        "ein": "27-4907397",
        "city": "Sacramento",
        "region": "Sacramento County",
        "cohort": "major_provider",
        "accountability_tier": "Clean FAC Single Audits (No Audit/Watchlist Flags)",
        "operating_model": "Regional Continuum of Care (CoC) lead agency & state HHAP/HUD pass-through fiscal intermediary",
        "tax_status": "501(c)(3) Active (exempt May 2011)",
        "fiscal_year_end": "December",
        "latest_fy": "FY2024",
        "latest_filing_date": "2025-11-18",
        "employees_w2_latest": None,
        "board_voting_total": None,
        "board_voting_independent": None,
        "schedule_r_related_entities": 0,
        "schedule_r_group_revenue_usd": None,
        "multi_year_series": [
            {"tax_year": "FY2018", "total_revenue_usd": 13735976, "total_expenses_usd": None, "gov_grants_usd": None, "net_assets_usd": 1020470},
            {"tax_year": "FY2019", "total_revenue_usd": 26322040, "total_expenses_usd": None, "gov_grants_usd": None, "net_assets_usd": None},
            {"tax_year": "FY2020", "total_revenue_usd": 22291647, "total_expenses_usd": None, "gov_grants_usd": None, "net_assets_usd": None},
            {"tax_year": "FY2021", "total_revenue_usd": 24231781, "total_expenses_usd": 18071589, "gov_grants_usd": None, "net_assets_usd": 13369607},
            {"tax_year": "FY2022", "total_revenue_usd": 20331274, "total_expenses_usd": 20000000, "gov_grants_usd": 19600000, "net_assets_usd": 13100000},
            {"tax_year": "FY2023", "total_revenue_usd": 38108824, "total_expenses_usd": 26169820, "gov_grants_usd": None, "net_assets_usd": 25369631},
            {"tax_year": "FY2024", "total_revenue_usd": 24261724, "total_expenses_usd": 30157356, "gov_grants_usd": None, "net_assets_usd": 19055729},
        ],
        "exact_series_note": "FY2018-FY2024 revenue and FY2021/FY2023-FY2024 expenses & net assets are exact from ProPublica; FY2022 full line-item filing verified 96.4% government grants ($19.6M of $20.33M) and 99.4% program / 0.6% management split; unextracted FY2018-FY2020 fields left null.",
        "total_assets_latest_usd": 24466304,
        "total_liabilities_latest_usd": 5410575,
        "cash_and_savings_latest_usd": None,
        "months_cash_on_hand": None,
        "contributions_latest_usd": 23593137,
        "program_service_revenue_latest_usd": 0,
        "program_expenses_latest_usd": None,
        "mgmt_general_expenses_latest_usd": None,
        "fundraising_expenses_latest_usd": None,
        "exec_comp_part9_line5_usd": 688393,
        "other_salaries_wages_line7_usd": 4123346,
        "grants_paid_part9_lines1_2_usd": None,
        "prior_period_adjustment_part11_line8_usd": None,
        "top_exec_name": "Lisa R. Bates",
        "top_exec_title": "Chief Executive Officer",
        "top_exec_reportable_usd": 211327,
        "top_exec_related_usd": 0,
        "top_exec_other_usd": 10900,
        "top_exec_comp_usd": 222227,
        "top_exec_baseline_fy": "FY2019",
        "top_exec_baseline_reportable_usd": 151947,
        "has_fac_control_flags_2019_2025": False,
        "has_municipal_or_doj_flag": False,
        "fac_single_audit_status": "Clean Federal Single Audits (FY2018-FY2024)",
        "audit_risk_flags": [
            "No Federal Single Audit findings or regulatory sanctions. Noted for pass-through grant timing volatility (+$11.94M FY2023 HHAP/HUD inflow surplus followed by -$5.90M FY2024 subgrant disbursement draw-down) and a 2x jump in Part IX Line 5 officer/key staff comp ($345,610 FY2023 -> $688,393 FY2024)."
        ],
        "context_note": "Sacramento Steps Forward acts as Sacramento's Continuum of Care lead agency, subgranting $14.47M+ in FY2024 to local providers (Shelter Inc $4.67M, Lutheran Social Services $4.41M, SAEHC $4.29M). Its low non-executive staff payroll share (13.67%) and 18.67x net-asset surge ($1.02M -> $19.06M) reflect pass-through grant timing rather than direct service staffing, and CEO Lisa Bates ($222,227 total) is the lowest-paid CEO among all 14 major providers.",
        "propublica_url": "https://projects.propublica.org/nonprofits/organizations/274907397",
        "sources": [
            {"title": "ProPublica Nonprofit Explorer: Sacramento Steps Forward (EIN 27-4907397)", "url": "https://projects.propublica.org/nonprofits/organizations/274907397", "date": "2026-11-23"},
            {"title": "Philanthropy.org 990 Scout: Sacramento Steps Forward FY2022 Line-Item & Schedule I Subgrants", "url": "https://philanthropy.org/990/report/274907397/sacramento-steps-forward/2022", "date": "2026-09-23"}
        ]
    },
    {
        "id": "homerise-chp",
        "name": "Community Housing Partnership (d/b/a HomeRise)",
        "ein": "94-3112338",
        "city": "San Francisco",
        "region": "San Francisco",
        "cohort": "major_provider",
        "accountability_tier": "FAC Single Audit Material Noncompliance + SF Controller Gross Mismanagement Audit",
        "operating_model": "Permanent supportive housing operator (19 SF buildings, 1,500+ formerly homeless residents)",
        "tax_status": "501(c)(3) Active (exempt Oct 1994)",
        "fiscal_year_end": "December",
        "latest_fy": "FY2024",
        "latest_filing_date": "2025-11-14",
        "employees_w2_latest": 300,
        "board_voting_total": 15,
        "board_voting_independent": 15,
        "schedule_r_related_entities": None,
        "schedule_r_group_revenue_usd": None,
        "multi_year_series": [
            {"tax_year": "FY2018", "total_revenue_usd": 22749576, "total_expenses_usd": None, "gov_grants_usd": None, "net_assets_usd": 8339278},
            {"tax_year": "FY2019", "total_revenue_usd": 25008777, "total_expenses_usd": None, "gov_grants_usd": None, "net_assets_usd": None},
            {"tax_year": "FY2020", "total_revenue_usd": 23859401, "total_expenses_usd": 23200000, "gov_grants_usd": None, "net_assets_usd": 9900000},
            {"tax_year": "FY2021", "total_revenue_usd": 28820522, "total_expenses_usd": 23300000, "gov_grants_usd": None, "net_assets_usd": 15400000},
            {"tax_year": "FY2022", "total_revenue_usd": 23134077, "total_expenses_usd": 22600000, "gov_grants_usd": None, "net_assets_usd": 15900000},
            {"tax_year": "FY2023", "total_revenue_usd": 31097787, "total_expenses_usd": 23343170, "gov_grants_usd": None, "net_assets_usd": 23693348},
            {"tax_year": "FY2024", "total_revenue_usd": 19020542, "total_expenses_usd": 19633885, "gov_grants_usd": 5530179, "net_assets_usd": 42789126},
        ],
        "exact_series_note": "FY2018-FY2024 revenue and FY2018/FY2023-FY2024 net assets are exact; FY2020-FY2022 expenses & net assets reflect $0.1M summary lines; FY2018-FY2019 unextracted fields left null. FY2024 Part XI Line 8 recorded a +$19,709,121 prior-period adjustment.",
        "total_assets_latest_usd": 68624169,
        "total_liabilities_latest_usd": 25835043,
        "cash_and_savings_latest_usd": 2548884,
        "months_cash_on_hand": 1.6,
        "contributions_latest_usd": 9563939,
        "program_service_revenue_latest_usd": 9265740,
        "program_expenses_latest_usd": 17434909,
        "mgmt_general_expenses_latest_usd": 2020550,
        "fundraising_expenses_latest_usd": 178426,
        "exec_comp_part9_line5_usd": 537727,
        "other_salaries_wages_line7_usd": 6465462,
        "grants_paid_part9_lines1_2_usd": 0,
        "prior_period_adjustment_part11_line8_usd": 19709121,
        "top_exec_name": "Janea Jackson",
        "top_exec_title": "Chief Executive Officer (appointed 2023 post-audit crisis)",
        "top_exec_reportable_usd": 252803,
        "top_exec_related_usd": 0,
        "top_exec_other_usd": 25941,
        "top_exec_comp_usd": 278744,
        "top_exec_baseline_fy": "FY2018",
        "top_exec_baseline_reportable_usd": 227462,
        "has_fac_control_flags_2019_2025": True,
        "has_municipal_or_doj_flag": True,
        "fac_single_audit_status": "TWO CONSECUTIVE YEARS FLAGGED (FY2023 Material Noncompliance + Material Weakness on $10.5M HUD spend; FY2024 3 findings / Significant Deficiency on $8.7M HUD spend)",
        "audit_risk_flags": [
            "SF Controller City Services Auditor Report (Apr 2, 2024): documented gross financial mismanagement — improperly moving $2.0M from restricted accounts, borrowing $2.5M from property operating accounts ($2.1M unpaid as of Aug 2023), and charging >$200K in unbudgeted staff bonuses.",
            "Federal Single Audits independently corroborate control breakdowns: FY2023 flagged Material Noncompliance + Material Weakness ($10.5M HUD spend) and FY2024 flagged 3 findings / Significant Deficiency ($8.7M HUD spend).",
            "Revenue plunged 38.8% in FY2024 ($31.10M -> $19.02M) and cash fell 43% ($4.48M -> $2.55M), while a +$19,709,121 prior-period adjustment (Part XI, Line 8) nearly doubled reported net assets despite a -$613K operating loss."
        ],
        "context_note": "HomeRise replaced its prior leadership in 2023 (appointing CEO Janea Jackson) and is working under SF HSH corrective-action oversight while maintaining 19 permanent supportive housing buildings serving 1,500+ formerly homeless San Franciscans. Because HomeRise owns properties through layered real-estate partnerships, SF faces high switching costs in replacing an operator even after severe audit findings.",
        "propublica_url": "https://projects.propublica.org/nonprofits/organizations/943112338",
        "sources": [
            {"title": "ProPublica Nonprofit Explorer: Community Housing Partnership / HomeRise (EIN 94-3112338)", "url": "https://projects.propublica.org/nonprofits/organizations/943112338", "date": "2026-11-23"},
            {"title": "Philanthropy.org 990 Scout: Community Housing Partnership FY2024 Line-by-Line IRS 990 & FAC Audits", "url": "https://philanthropy.org/990/report/943112338/community-housing-partnership", "date": "2025-11-14"},
            {"title": "The San Francisco Standard: HomeRise SF Controller Financial Mismanagement Audit", "url": "https://sfstandard.com/2024/04/02/san-francisco-homeless-nonprofit-homerise-report/", "date": "2024-04-02"}
        ]
    },
    # --- VERIFIED CRIMINAL FRAUD COMPARATORS (2 ORGANIZATIONS) ---
    {
        "id": "abundant-blessings",
        "name": "Abundant Blessings Inc.",
        "ein": "32-0595986",
        "city": "Los Angeles",
        "region": "Los Angeles County (South LA)",
        "cohort": "fraud_comparator",
        "accountability_tier": "Verified Criminal Fraud Comparator (DOJ Guilty Plea Agreement Sept 16, 2026)",
        "operating_model": "LAHSA & SSG homelessness housing subcontractor — DOJ $23M fraud case (Executive Director Alexander Soofer)",
        "tax_status": "501(c)(3) (exempt May 2019; Executive Director agreed to plead guilty to federal wire fraud & money laundering Sept 16, 2026)",
        "fiscal_year_end": "December",
        "latest_fy": "FY2024",
        "latest_filing_date": "2025-11-18",
        "employees_w2_latest": None,
        "board_voting_total": None,
        "board_voting_independent": None,
        "schedule_r_related_entities": 0,
        "schedule_r_group_revenue_usd": None,
        "multi_year_series": [
            {"tax_year": "FY2019", "total_revenue_usd": 0, "total_expenses_usd": 0, "gov_grants_usd": None, "net_assets_usd": 0},
            {"tax_year": "FY2020", "total_revenue_usd": 0, "total_expenses_usd": 0, "gov_grants_usd": None, "net_assets_usd": 0},
            {"tax_year": "FY2021", "total_revenue_usd": 0, "total_expenses_usd": 0, "gov_grants_usd": None, "net_assets_usd": 0},
            {"tax_year": "FY2022", "total_revenue_usd": 452602, "total_expenses_usd": 423726, "gov_grants_usd": None, "net_assets_usd": 28876},
            {"tax_year": "FY2023", "total_revenue_usd": 2961759, "total_expenses_usd": 2776385, "gov_grants_usd": None, "net_assets_usd": 214250},
            {"tax_year": "FY2024", "total_revenue_usd": 3178428, "total_expenses_usd": 3106148, "gov_grants_usd": None, "net_assets_usd": 286671},
        ],
        "exact_series_note": "FY2019 & FY2020 filed Form 990-N e-Postcards claiming gross receipts <$50,000; FY2021 filed Form 990-EZ reporting $0 revenue/$0 expenses/$0 assets (filed late Aug 11, 2023); FY2022-FY2024 are exact from ProPublica IRS Form 990 filings.",
        "growth_baseline_override_fy": "FY2022",
        "total_assets_latest_usd": 286671,
        "total_liabilities_latest_usd": 0,
        "cash_and_savings_latest_usd": None,
        "months_cash_on_hand": None,
        "contributions_latest_usd": 3178428,
        "program_service_revenue_latest_usd": 0,
        "program_expenses_latest_usd": None,
        "mgmt_general_expenses_latest_usd": None,
        "fundraising_expenses_latest_usd": None,
        "exec_comp_part9_line5_usd": 275000,
        "other_salaries_wages_line7_usd": 169486,
        "grants_paid_part9_lines1_2_usd": None,
        "prior_period_adjustment_part11_line8_usd": None,
        "top_exec_name": "Alexander Soofer (+ wife Ashley Aframian)",
        "top_exec_title": "Executive Director ($145,500) + Director Ashley Aframian ($129,500)",
        "top_exec_reportable_usd": 145500,
        "top_exec_related_usd": 0,
        "top_exec_other_usd": 0,
        "top_exec_comp_usd": 145500,
        "combined_insider_comp_usd": 275000,
        "top_exec_baseline_fy": "FY2022",
        "top_exec_baseline_reportable_usd": 5000,
        "has_fac_control_flags_2019_2025": False,
        "has_municipal_or_doj_flag": True,
        "fac_single_audit_status": "ZERO FEDERAL SINGLE AUDITS FILED despite >$23M in LAHSA/SSG public homelessness contracts (2018-2025)",
        "audit_risk_flags": [
            "$16.4M+ IRS REPORTING BLACK HOLE: Cumulative revenue reported across ALL Form 990s (FY2019-FY2024) totaled only $6,592,789 vs. >$23,000,000 in documented LAHSA ($5M+) and SSG ($17M+) public funds (2018-2025).",
            "CROSS-SCHEDULE SMOKING GUN: SSG's 2022 Schedule I reported paying $4,366,619 to 'Abundant Blessings from Above Inc', yet Abundant Blessings' FY2022 Form 990 reported only $452,602 total revenue ($3.91M single-year discrepancy).",
            "Inverted payroll forensic signature: non-executive wages were just $169,486 (5.46% of FY2024 expenses) vs. 29.7%-57.2% at legitimate service operators, while two insiders took $275,000 (8.85% — 1.62x all other staff wages).",
            "Shell & fabrication red flags: ZERO Federal Single Audits, $0 reported liabilities on $3.18M revenue, DOJ-proven fabricated board of directors, and Part III program expenses divided into three near-identical thirds ($989,550 / $989,549 / $989,549)."
        ],
        "context_note": "Included strictly as a DOJ-verified criminal fraud benchmark (Soofer agreed to plead guilty Sept 16, 2026 to wire fraud and money laundering after diverting $10M+ to a $7M Westwood home, Greek property, and luxury spending). Comparing Abundant Blessings' Form 990s against legitimate California providers reveals concrete quantitative red flags (5.5% staff payroll, $0 liabilities, missing Single Audits, cross-schedule revenue gaps) that automated state oversight could have flagged years earlier.",
        "propublica_url": "https://projects.propublica.org/nonprofits/organizations/320595986",
        "sources": [
            {"title": "ProPublica Nonprofit Explorer: Abundant Blessings Inc (EIN 32-0595986)", "url": "https://projects.propublica.org/nonprofits/organizations/320595986", "date": "2026-11-23"},
            {"title": "Philanthropy.org 990 Scout: SSG Schedule I ($4,366,619 grant to Abundant Blessings)", "url": "https://philanthropy.org/990/report/951716914/special-service-for-groups-inc", "date": "2026-05-14"},
            {"title": "DOJ USAO-CDCA: Executive Director Arrested on Federal Complaint Alleging $23 Million Swindle", "url": "https://www.justice.gov/usao-cdca/pr/executive-director-south-la-based-charity-arrested-federal-complaint-alleging-23-million", "date": "2026-01-23"}
        ]
    },
    {
        "id": "viet-america-society",
        "name": "Viet America Society (VAS)",
        "ein": "85-1492798",
        "city": "Huntington Beach",
        "region": "Orange County",
        "cohort": "fraud_comparator",
        "accountability_tier": "Verified Criminal Fraud Comparator (Andrew Do Federal Bribery Conviction; IRS Revoked May 15, 2026)",
        "operating_model": "Orange County COVID-19 meal-program nonprofit — >$10M steered by convicted OC Supervisor Andrew Do",
        "tax_status": "REVOKED by IRS on May 15, 2026 (IRS Auto-Revocation List; originally exempt May 2021)",
        "fiscal_year_end": "December",
        "latest_fy": "FY2022",
        "latest_filing_date": "2024-03-19",
        "employees_w2_latest": 50,
        "board_voting_total": 3,
        "board_voting_independent": 0,
        "schedule_r_related_entities": 0,
        "schedule_r_group_revenue_usd": None,
        "multi_year_series": [
            {"tax_year": "FY2020", "total_revenue_usd": 626667, "total_expenses_usd": 393415, "gov_grants_usd": None, "net_assets_usd": 233252},
            {"tax_year": "FY2021", "total_revenue_usd": 1447371, "total_expenses_usd": 1170726, "gov_grants_usd": None, "net_assets_usd": 509897},
            {"tax_year": "FY2022", "total_revenue_usd": 1823122, "total_expenses_usd": 1876774, "gov_grants_usd": 1823122, "net_assets_usd": 456245},
        ],
        "exact_series_note": "Exact to the dollar from ProPublica/Philanthropy.org IRS Form 990 filings. Stopped filing Form 990 after FY2022 (missing FY2023-FY2025), triggering IRS automatic revocation on May 15, 2026.",
        "growth_baseline_override_fy": "FY2020",
        "total_assets_latest_usd": 456245,
        "total_liabilities_latest_usd": 0,
        "cash_and_savings_latest_usd": 476000,
        "months_cash_on_hand": 3.0,
        "contributions_latest_usd": 1823122,
        "program_service_revenue_latest_usd": 0,
        "program_expenses_latest_usd": 1806774,
        "mgmt_general_expenses_latest_usd": 70000,
        "fundraising_expenses_latest_usd": 0,
        "exec_comp_part9_line5_usd": 0,
        "other_salaries_wages_line7_usd": 77481,
        "grants_paid_part9_lines1_2_usd": 0,
        "prior_period_adjustment_part11_line8_usd": None,
        "top_exec_name": "Peter Pham (President) & Rhiannon Do (VP)",
        "top_exec_title": "President ($40,000) & Vice President ($18,000, daughter of convicted OC Supervisor Andrew Do)",
        "top_exec_reportable_usd": 40000,
        "top_exec_related_usd": 0,
        "top_exec_other_usd": 0,
        "top_exec_comp_usd": 40000,
        "top_exec_baseline_fy": "FY2020",
        "top_exec_baseline_reportable_usd": 30000,
        "has_fac_control_flags_2019_2025": False,
        "has_municipal_or_doj_flag": True,
        "fac_single_audit_status": "ZERO FEDERAL SINGLE AUDITS FILED despite >$10M in federal ARPA/COVID-19 funds; IRS tax-exempt status REVOKED May 15, 2026",
        "audit_risk_flags": [
            "$6.1M+ IRS REPORTING GAP: Cumulative Form 990 revenue across all 3 returns ever filed (FY2020-FY2022) totaled only $3,897,160 — under 40% of the >$10M in federal COVID-19 funds Supervisor Andrew Do admitted steering to VAS (DOJ determined >$8.8M restitution owed).",
            "Governance red flags visible directly on the face of its FY2022 Form 990 BEFORE indictment: 0 of 3 voting board members independent (Part VI, Line 1b = 0), Part VII openly listed Supervisor Do's daughter Rhiannon Do as VP, $0 liabilities, and duplicated Part III program blocks.",
            "Implausible payroll-to-program signature: claimed 96.27% program spending and 50 employees in FY2022 while reporting only $77,481 (4.13% of expenses) in non-executive wages (~$1,550/employee/year) and $0 non-exec wages in FY2020-FY2021.",
            "Filed ZERO Federal Single Audits and ceased filing Form 990s after FY2022, triggering IRS automatic revocation on May 15, 2026."
        ],
        "context_note": "Included strictly as a DOJ-verified criminal bribery comparator (former OC Supervisor Andrew Do pleaded guilty Oct 2024 and was sentenced June 9, 2025 to 5 years federal prison). VAS proves that self-reported 'program %' (96.27%) is easily gamed by fraud shells — whereas board independence (0/3), payroll share (4.13%), $0 liabilities, and missing Single Audits immediately flag high-risk pass-through abuse.",
        "propublica_url": "https://projects.propublica.org/nonprofits/organizations/851492798",
        "sources": [
            {"title": "ProPublica Nonprofit Explorer: Viet America Society (EIN 85-1492798)", "url": "https://projects.propublica.org/nonprofits/organizations/851492798", "date": "2026-11-23"},
            {"title": "Philanthropy.org 990 Scout: Viet America Society (IRS Revocation May 15, 2026 & Part VI Governance)", "url": "https://philanthropy.org/990/report/851492798/viet-america-society", "date": "2026-09-25"},
            {"title": "DOJ USAO-CDCA: Former Orange County Supervisor Andrew Do Sentenced to 5 Years in Prison", "url": "https://www.justice.gov/usao-cdca/pr/former-orange-county-supervisor-sentenced-5-years-prison-bribery-scheme-involving-more", "date": "2025-06-09"}
        ]
    },
]


def compute_org_metrics(raw: dict[str, Any]) -> dict[str, Any]:
    org = dict(raw)
    series = org["multi_year_series"]
    latest_row = series[-1]
    assert latest_row["tax_year"] == org["latest_fy"], f"Mismatch latest_fy for {org['id']}"

    # Determine operational baseline row
    override_fy = org.get("growth_baseline_override_fy")
    if override_fy:
        baseline_row = next(r for r in series if r["tax_year"] == override_fy)
    else:
        baseline_row = next(r for r in series if r["total_revenue_usd"] > 0)

    earliest_rev = baseline_row["total_revenue_usd"]
    latest_rev = latest_row["total_revenue_usd"]
    latest_exp = latest_row["total_expenses_usd"]
    latest_na = latest_row["net_assets_usd"]
    earliest_na = series[0]["net_assets_usd"]
    baseline_na = baseline_row["net_assets_usd"]
    latest_gov = latest_row["gov_grants_usd"]

    org["earliest_fy"] = baseline_row["tax_year"]
    org["earliest_revenue_usd"] = earliest_rev
    org["latest_revenue_usd"] = latest_rev
    org["latest_expenses_usd"] = latest_exp
    org["net_income_latest_usd"] = latest_rev - latest_exp
    org["cumulative_reported_revenue_usd"] = sum(r["total_revenue_usd"] for r in series)
    org["rev_growth_pct"] = safe_growth_pct(latest_rev, earliest_rev)
    org["rev_multiple"] = safe_multiple(latest_rev, earliest_rev)
    org["gov_grant_share_pct"] = safe_pct(latest_gov, latest_rev)
    org["contributions_share_pct"] = safe_pct(org["contributions_latest_usd"], latest_rev)
    org["net_assets_earliest_usd"] = baseline_na
    org["net_assets_latest_usd"] = latest_na
    org["net_assets_change_usd"] = latest_na - baseline_na
    org["net_assets_growth_pct"] = safe_growth_pct(latest_na, baseline_na)
    org["net_assets_multiple"] = safe_multiple(latest_na, baseline_na)
    org["program_pct"] = safe_pct(org["program_expenses_latest_usd"], latest_exp)
    org["mgmt_pct"] = safe_pct(org["mgmt_general_expenses_latest_usd"], latest_exp)
    org["fundraising_pct"] = safe_pct(org["fundraising_expenses_latest_usd"], latest_exp)
    org["combined_overhead_pct"] = (
        round(org["mgmt_pct"] + org["fundraising_pct"], 2)
        if org["mgmt_pct"] is not None and org["fundraising_pct"] is not None
        else None
    )
    org["exec_comp_pct_expenses"] = safe_pct(org["exec_comp_part9_line5_usd"], latest_exp)
    org["non_exec_wages_pct_expenses"] = safe_pct(org["other_salaries_wages_line7_usd"], latest_exp)
    org["liabilities_pct_assets"] = safe_pct(org["total_liabilities_latest_usd"], org["total_assets_latest_usd"])
    org["board_independence_pct"] = (
        safe_pct(org["board_voting_independent"], org["board_voting_total"])
        if org["board_voting_total"] is not None and org["board_voting_independent"] is not None
        else None
    )

    # Strict per-org mathematical integrity assertions
    assert org["total_assets_latest_usd"] - org["total_liabilities_latest_usd"] == latest_na, (
        f"Balance sheet identity failed for {org['id']}"
    )
    if org["program_expenses_latest_usd"] is not None:
        func_sum = (
            org["program_expenses_latest_usd"]
            + org["mgmt_general_expenses_latest_usd"]
            + org["fundraising_expenses_latest_usd"]
        )
        assert func_sum == latest_exp, f"Functional expenses sum mismatch for {org['id']}: {func_sum} != {latest_exp}"
    assert org["top_exec_reportable_usd"] + org["top_exec_related_usd"] + org["top_exec_other_usd"] == org["top_exec_comp_usd"], (
        f"Top exec comp sum mismatch for {org['id']}"
    )
    assert org["propublica_url"].startswith("https://projects.propublica.org/nonprofits/organizations/")
    assert len(org["sources"]) >= 2
    for src in org["sources"]:
        assert src["url"].startswith("https://"), f"Bad URL in {org['id']}: {src['url']}"
        assert src["date"] <= MAX_ALLOWED_DATE, f"Future date in {org['id']}: {src['date']}"
    assert org["latest_filing_date"] <= MAX_ALLOWED_DATE

    return org


def build_report() -> dict[str, Any]:
    orgs = [compute_org_metrics(o) for o in RAW_ORGANIZATIONS]
    major = [o for o in orgs if o["cohort"] == "major_provider"]
    fraud = [o for o in orgs if o["cohort"] == "fraud_comparator"]

    assert len(orgs) == 16 and len(major) == 14 and len(fraud) == 2

    # Aggregate computations
    major_latest_rev = sum(o["latest_revenue_usd"] for o in major)
    major_latest_exp = sum(o["latest_expenses_usd"] for o in major)
    major_latest_assets = sum(o["total_assets_latest_usd"] for o in major)
    major_latest_na = sum(o["net_assets_latest_usd"] for o in major)
    major_cum_rev = sum(o["cumulative_reported_revenue_usd"] for o in major)

    shine_bcla_rev = 268_900_000
    major_latest_rev_with_shine = major_latest_rev + shine_bcla_rev

    # 13 established major providers with FY2018 baseline
    major_13 = [o for o in major if o["earliest_fy"] == "FY2018"]
    assert len(major_13) == 13
    major_13_fy18_rev = sum(o["earliest_revenue_usd"] for o in major_13)
    major_13_latest_rev = sum(o["latest_revenue_usd"] for o in major_13)
    major_13_fy18_na = sum(o["net_assets_earliest_usd"] for o in major_13)
    major_13_latest_na = sum(o["net_assets_latest_usd"] for o in major_13)

    # 12 established excluding Brilliant Corners standalone-to-affiliate restructuring
    major_12_ex_bc = [o for o in major_13 if o["id"] != "brilliant-corners"]
    major_12_ex_bc_fy18_rev = sum(o["earliest_revenue_usd"] for o in major_12_ex_bc)
    major_12_ex_bc_latest_rev = sum(o["latest_revenue_usd"] for o in major_12_ex_bc)

    # 12 major providers with exact Part VIII Line 1e government grants
    major_with_1e = [o for o in major if o["gov_grant_share_pct"] is not None]
    assert len(major_with_1e) == 12
    sum_1e_govt = sum(o["multi_year_series"][-1]["gov_grants_usd"] for o in major_with_1e)
    sum_1e_rev = sum(o["latest_revenue_usd"] for o in major_with_1e)
    bc_2g = next(o["program_service_revenue_latest_usd"] for o in major if o["id"] == "brilliant-corners")
    hr_2g = next(o["program_service_revenue_latest_usd"] for o in major if o["id"] == "homerise-chp")
    sum_1e_plus_public_fees = sum_1e_govt + bc_2g + hr_2g

    # Single audit & watchlist counts
    fac_flagged = [o["name"] for o in major if o["has_fac_control_flags_2019_2025"]]
    any_flagged = [o["name"] for o in major if o["has_fac_control_flags_2019_2025"] or o["has_municipal_or_doj_flag"]]

    # Fraud reporting gap
    fraud_cum_990_rev = sum(o["cumulative_reported_revenue_usd"] for o in fraud)
    fraud_doj_public_funds = 33_000_000  # >$23M Abundant Blessings + >$10M Viet America Society
    fraud_unreported_gap = fraud_doj_public_funds - fraud_cum_990_rev

    # Statistical summaries across major providers
    major_multiples = [o["rev_multiple"] for o in major if o["rev_multiple"] is not None]
    major_prog_pcts = [o["program_pct"] for o in major if o["program_pct"] is not None]
    major_exec_comps = [o["top_exec_comp_usd"] for o in major]
    direct_service_wages = [
        o["non_exec_wages_pct_expenses"]
        for o in major
        if o["id"] not in ("brilliant-corners", "weingart-center", "sacramento-steps-forward")
    ]

    headline_metrics = {
        "organizations_audited_total": len(orgs),
        "major_providers_count": len(major),
        "fraud_comparators_count": len(fraud),
        "major_14_latest_standalone_revenue_usd": major_latest_rev,
        "major_14_latest_revenue_incl_shine_bcla_usd": major_latest_rev_with_shine,
        "major_14_latest_standalone_expenses_usd": major_latest_exp,
        "major_14_latest_total_assets_usd": major_latest_assets,
        "major_14_latest_net_assets_usd": major_latest_na,
        "major_14_cumulative_revenue_fy2018_latest_usd": major_cum_rev,
        "major_13_fy2018_baseline_revenue_usd": major_13_fy18_rev,
        "major_13_latest_revenue_usd": major_13_latest_rev,
        "major_13_revenue_multiple": safe_multiple(major_13_latest_rev, major_13_fy18_rev),
        "major_13_revenue_growth_pct": safe_growth_pct(major_13_latest_rev, major_13_fy18_rev),
        "major_12_excl_brilliant_corners_fy2018_rev_usd": major_12_ex_bc_fy18_rev,
        "major_12_excl_brilliant_corners_latest_rev_usd": major_12_ex_bc_latest_rev,
        "major_12_excl_brilliant_corners_multiple": safe_multiple(major_12_ex_bc_latest_rev, major_12_ex_bc_fy18_rev),
        "major_12_excl_brilliant_corners_growth_pct": safe_growth_pct(major_12_ex_bc_latest_rev, major_12_ex_bc_fy18_rev),
        "major_13_fy2018_net_assets_usd": major_13_fy18_na,
        "major_13_latest_net_assets_usd": major_13_latest_na,
        "major_13_net_assets_multiple": safe_multiple(major_13_latest_na, major_13_fy18_na),
        "major_13_net_assets_growth_pct": safe_growth_pct(major_13_latest_na, major_13_fy18_na),
        "major_12_exact_line1e_govt_grants_usd": sum_1e_govt,
        "major_12_exact_line1e_total_rev_usd": sum_1e_rev,
        "major_12_exact_line1e_govt_share_pct": safe_pct(sum_1e_govt, sum_1e_rev),
        "major_12_govt_plus_public_housing_fees_usd": sum_1e_plus_public_fees,
        "major_12_govt_plus_public_housing_fees_pct": safe_pct(sum_1e_plus_public_fees, sum_1e_rev),
        "major_median_rev_multiple": round(statistics.median(major_multiples), 2),
        "major_median_program_pct": round(statistics.median(major_prog_pcts), 2),
        "major_median_top_exec_comp_usd": int(round(statistics.median(major_exec_comps))),
        "direct_service_11_non_exec_wage_min_pct": min(direct_service_wages),
        "direct_service_11_non_exec_wage_max_pct": max(direct_service_wages),
        "major_providers_with_fac_single_audit_flags_count": len(fac_flagged),
        "major_providers_with_fac_single_audit_flags": fac_flagged,
        "major_providers_with_any_audit_watchlist_or_conduit_flag_count": len(any_flagged),
        "major_providers_with_any_flag": any_flagged,
        "fraud_comparators_cumulative_990_revenue_usd": fraud_cum_990_rev,
        "fraud_comparators_doj_documented_public_funds_usd": fraud_doj_public_funds,
        "fraud_comparators_unreported_gap_usd": fraud_unreported_gap,
    }

    headline_discoveries = [
        {
            "id": "DISC-990-01",
            "title": (
                f"A {fmt_usd(major_latest_rev)}/Year ({fmt_usd(major_latest_rev_with_shine)} With Affiliates) "
                f"Taxpayer-Funded Nonprofit Sector Scaled {headline_metrics['major_12_excl_brilliant_corners_multiple']:.2f}x–10.01x Post-2018"
            ),
            "category": "Public-Funding Concentration & Scale",
            "summary": (
                f"Across 14 major California homelessness/housing nonprofits, latest standalone annual revenue reached "
                f"{fmt_usd(major_latest_rev)} ({fmt_usd(major_latest_rev_with_shine)} including Brilliant Corners' Schedule R affiliate "
                f"Shine BC-LA at $268.90M) and cumulative FY2018–FY2025 reported revenue totaled {fmt_usd(major_cum_rev)}. "
                f"Excluding Brilliant Corners' standalone-to-affiliate shift, the 12 established providers with FY2018 baselines expanded "
                f"{headline_metrics['major_12_excl_brilliant_corners_multiple']:.2f}x (+{headline_metrics['major_12_excl_brilliant_corners_growth_pct']:.1f}%, "
                f"from {fmt_usd(major_12_ex_bc_fy18_rev)} to {fmt_usd(major_12_ex_bc_latest_rev)}), while startup Urban Alchemy surged 10.01x "
                f"from FY2020 ($10.13M to $101.40M). Across the 12 major providers with exact IRS Part VIII Line 1e disclosures, "
                f"{headline_metrics['major_12_exact_line1e_govt_share_pct']:.2f}% of revenue ({fmt_usd(sum_1e_govt)} of {fmt_usd(sum_1e_rev)}) "
                f"came directly from government grants — rising to {headline_metrics['major_12_govt_plus_public_housing_fees_pct']:.2f}% "
                f"({fmt_usd(sum_1e_plus_public_fees)}) when adding Brilliant Corners' ($50.63M) and HomeRise's ($9.27M) government housing service contracts."
            ),
        },
        {
            "id": "DISC-990-02",
            "title": "5 of 14 Major Providers Had Recent Federal Single Audit Control Weaknesses — Yet Public Grants Kept Flowing",
            "category": "Federal Single Audit & State Oversight Gap",
            "summary": (
                "Federal Audit Clearinghouse (FAC) records expose persistent internal-control deficiencies at five major providers: "
                "Father Joe's Villages (6 consecutive years FY2019–FY2024, including 5 straight years of Material Weakness + Significant Deficiency), "
                "Weingart Center Association (4 straight years FY2021–FY2024, 22 findings FY2022–FY2024, ~18-month late audits, omitting >$50M in HCD Homekey federal grants), "
                "Episcopal Community Services of SF (3 of 4 years FY2022/FY2024/FY2025, 10 findings in FY2025), "
                "HomeRise (FY2023 Material Noncompliance/Material Weakness + FY2024 3 findings, corroborating SF Controller's $4.5M mismanagement audit), "
                "and LifeMoves (FY2025 Significant Deficiency on $43.5M federal spend). Crucially, LAist (Nov 2025) revealed CA HCD assumed the State Controller "
                "reviews nonprofit Single Audits while the State Controller confirmed it receives ZERO nonprofit Single Audits."
            ),
        },
        {
            "id": "DISC-990-03",
            "title": "Cross-Schedule IRS 990 Smoking Gun & $22.5M+ 'Shadow Reporting Gap' at Proven Fraud Nonprofits",
            "category": "Verified Criminal Fraud Detection",
            "summary": (
                f"Comparing DOJ-documented public funds (> $33.0M combined) against IRS Form 990 filings exposes a {fmt_usd(fraud_unreported_gap)} "
                f"cumulative reporting black hole across both fraud comparators ({fmt_usd(fraud_cum_990_rev)} reported vs. $33.0M+ awarded). "
                "Most strikingly, Special Service for Groups' own 2022 Form 990 Schedule I reported paying $4,366,619 to 'Abundant Blessings from Above Inc', "
                "yet Abundant Blessings' FY2022 Form 990 reported only $452,602 in total revenue ($3.91M single-year discrepancy) after reporting $0 on its FY2021 990-EZ. "
                "Viet America Society similarly reported only $3.90M across FY2020–FY2022 vs. >$10M steered by convicted OC Supervisor Andrew Do, stopped filing after FY2022, "
                "and had its IRS exemption auto-revoked May 15, 2026. Both fraud shells filed ZERO Federal Single Audits."
            ),
        },
        {
            "id": "DISC-990-04",
            "title": "Why Self-Reported 'Program %' Fails as a Fraud Screen — And the 4 Form 990 Metrics That Actually Catch Shells",
            "category": "Forensic Detection Fingerprint",
            "summary": (
                f"Viet America Society self-reported 96.27% program spending on its FY2022 Form 990 — higher than EVERY legitimate direct-service nonprofit in California. "
                f"Four objective Form 990 structural indicators cleanly separated fraud shells from real providers: "
                f"(1) Non-executive staff payroll share (Part IX Line 7 / Total Expenses): {headline_metrics['direct_service_11_non_exec_wage_min_pct']:.1f}%–"
                f"{headline_metrics['direct_service_11_non_exec_wage_max_pct']:.1f}% at legitimate direct-service nonprofits vs. 4.13% (VAS; 0.0% FY20–FY21) and 5.46% (Abundant Blessings); "
                "(2) Independent board governance (Part VI Line 1b): 87.5%–100% independent boards at all major providers vs. 0% (0/3) at VAS and a DOJ-proven fabricated board at Abundant Blessings; "
                "(3) Liabilities-to-assets ratio: 14.1%–71.8% at real operators vs. 0.0% ($0 liabilities) at both fraud shells; and "
                "(4) Presence of annual Federal Single Audits (14/14 major providers vs. 0/2 fraud comparators)."
            ),
        },
        {
            "id": "DISC-990-05",
            "title": "Massive Balance-Sheet Restatements (-$51.8M Weingart, +$19.7M HomeRise), Affiliate Opacity & Liquidity Bifurcation",
            "category": "Accounting & Liquidity Risk",
            "summary": (
                f"Across the 13 established major providers with FY2018 baselines, net assets grew {headline_metrics['major_13_net_assets_multiple']:.2f}x "
                f"({fmt_usd(major_13_fy18_na)} to {fmt_usd(major_13_latest_na)}, +{fmt_usd(major_13_latest_na - major_13_fy18_na)}; "
                f"{fmt_usd(major_latest_na)} across all 14 major providers). Two audit-troubled providers recorded huge Part XI Line 8 prior-period restatements: "
                "Weingart Center Association (-$51,808,717 in FY2025 plus $99.30M deferred revenue across 25 Schedule R entities) and HomeRise (+$19,709,121 in FY2024). "
                "Meanwhile, Brilliant Corners' standalone drop ($415.4M FY21 -> $91.1M FY25) masks $268.9M in FY2025 revenue at Schedule R affiliate Shine BC-LA ($360.0M group). "
                "Cash reserves are starkly bifurcated: real-estate/capital holders sit on 5.6–12.7 months cash (Weingart 12.7 mo, Brilliant Corners 12.1 mo, LifeMoves 5.6 mo), "
                "while high-volume direct-service operators operate on <1 month cash due to public reimbursement lags (The People Concern 0.1 mo, Urban Alchemy 0.6 mo, SSG 0.7 mo, PATH 0.7 mo)."
            ),
        },
        {
            "id": "DISC-990-06",
            "title": "Executive Pay Escalation, Overhead Drift & Public-to-Nonprofit Revolving Doors",
            "category": "Governance & Compensation Patterns",
            "summary": (
                f"Median top-executive total compensation across the 14 major providers reached {fmt_exact_usd(headline_metrics['major_median_top_exec_comp_usd'])}, "
                "led by SSG ED Herbert Hatanaka ($529,689), Weingart CEO & former State Sen. Kevin Murray ($505,189, 93rd percentile — while also serving on Mayor Bass's ~$1B/yr Measure A LACAHSA board), "
                "PATH CEO Jennifer Hark Dietz ($451,055 incl. $98,190 from related entities), ECS SF ED Mary Stokes ($409,441, reportable pay +100.8% since FY2019 during 3 straight deficits), "
                "and Urban Alchemy CEO Lena Miller ($382,956, reportable pay up 11.4x since FY2020 as management overhead nearly tripled from 5.7% to 15.91%). "
                "LifeMoves paid 6 Philanthropy executives $150K–$371K each, pushing combined overhead to 23.24%. Part VII filings also document direct public-nonprofit revolving doors: "
                "former SF HSH Director Jeff Kositsky ($198,000 at Urban Alchemy FY2024) and former St. Joseph Center CEO Va Lecia Adams Kellum ($386,333 FY2023), who departed to lead LAHSA."
            ),
        },
    ]

    fraud_matrix = {
        "description": "Objective Form 990 & FAC Single Audit structural comparison separating legitimate direct-service providers, pass-through/capital intermediaries, and DOJ-verified fraud comparators.",
        "rows": [
            {
                "indicator": "Non-Executive Staff Payroll Share (Part IX Line 7 / Total Expenses)",
                "legitimate_direct_service_11": "29.70% – 57.18% (median 38.55%)",
                "intermediary_or_capital_3": "13.67% – 21.53% (Sacramento Steps Forward 13.67%, Weingart 16.34%, Brilliant Corners 21.53%)",
                "fraud_comparators_2": "4.13% (Viet America Society FY2022; 0.0% FY2020–FY2021) & 5.46% (Abundant Blessings FY2024)",
            },
            {
                "indicator": "Cumulative Form 990 Revenue vs. Documented Public Awards",
                "legitimate_direct_service_11": "Reconciles with audited financials & Single Audits",
                "intermediary_or_capital_3": "Reconciles across Schedule I/R (except Weingart -$51.8M restatement & FY2023 Homekey omission)",
                "fraud_comparators_2": "$22.5M+ reporting black hole ($10.49M reported across all 990s vs. >$33.0M DOJ-documented awards; $3.91M SSG Schedule I vs. Abundant Blessings FY2022 mismatch)",
            },
            {
                "indicator": "Federal Single Audit Filing Compliance (>$750K/yr Federal Spend)",
                "legitimate_direct_service_11": "11 of 11 file FAC Single Audits (4 had recent control flags)",
                "intermediary_or_capital_3": "3 of 3 file FAC Single Audits (1 had 4 consecutive years of flags)",
                "fraud_comparators_2": "0 of 2 (ZERO Federal Single Audits filed by either fraud comparator)",
            },
            {
                "indicator": "Independent Voting Board (Part VI Line 1b / Line 1a)",
                "legitimate_direct_service_11": "87.5% – 100.0% independent (8 to 23 voting members)",
                "intermediary_or_capital_3": "100.0% independent (8 to 13 voting members)",
                "fraud_comparators_2": "0.0% independent (0 of 3 at VAS; DOJ-proven fabricated board at Abundant Blessings)",
            },
            {
                "indicator": "Balance-Sheet Liabilities / Total Assets (Part X)",
                "legitimate_direct_service_11": "14.13% – 71.80%",
                "intermediary_or_capital_3": "22.11% – 68.76%",
                "fraud_comparators_2": "0.00% ($0 liabilities at both Abundant Blessings FY2024 and VAS FY2022)",
            },
            {
                "indicator": "Self-Reported Program Expense Share (Part IX Line 25 Col B)",
                "legitimate_direct_service_11": "76.76% – 92.78%",
                "intermediary_or_capital_3": "86.43% – 99.40%",
                "fraud_comparators_2": "96.27% claimed by Viet America Society — proving program % alone CANNOT screen out fraud",
            },
        ],
    }

    rankings = {
        "top_by_latest_revenue": [
            {"id": o["id"], "name": o["name"], "latest_fy": o["latest_fy"], "latest_revenue_usd": o["latest_revenue_usd"]}
            for o in sorted(major, key=lambda x: x["latest_revenue_usd"], reverse=True)
        ],
        "top_by_revenue_multiple": [
            {"id": o["id"], "name": o["name"], "earliest_fy": o["earliest_fy"], "latest_fy": o["latest_fy"], "rev_multiple": o["rev_multiple"], "rev_growth_pct": o["rev_growth_pct"]}
            for o in sorted(major, key=lambda x: x["rev_multiple"] or 0, reverse=True)
        ],
        "top_by_net_assets": [
            {"id": o["id"], "name": o["name"], "latest_fy": o["latest_fy"], "net_assets_latest_usd": o["net_assets_latest_usd"], "months_cash_on_hand": o["months_cash_on_hand"]}
            for o in sorted(major, key=lambda x: x["net_assets_latest_usd"], reverse=True)
        ],
        "top_by_exec_comp": [
            {"id": o["id"], "name": o["name"], "top_exec_name": o["top_exec_name"], "top_exec_comp_usd": o["top_exec_comp_usd"]}
            for o in sorted(major, key=lambda x: x["top_exec_comp_usd"], reverse=True)
        ],
    }

    return {
        "metadata": {
            "title": "California Homelessness Nonprofit Ecosystem — Original IRS Form 990 & Federal Single Audit Forensic Discovery Audit",
            "generated_date": "2026-12-23",
            "script_path": "scripts/forensic_990_audit.py",
            "scope": "16 California 501(c)(3) organizations (14 major homelessness/housing service providers & intermediaries across Los Angeles, San Francisco Bay Area, Silicon Valley, San Diego, and Sacramento + 2 DOJ-verified criminal fraud comparators), audited across FY2018–FY2025 IRS Form 990 filings and Federal Audit Clearinghouse (FAC) Single Audit records.",
            "primary_sources": [
                "IRS Form 990 e-file returns via ProPublica Nonprofit Explorer (updated Nov 23, 2026)",
                "IRS Form 990 exact line-by-line XML parses & Federal Audit Clearinghouse (FAC) Single Audit records via Philanthropy.org 990 Scout",
                "U.S. Department of Justice (USAO-CDCA) criminal complaints, plea agreements & sentencing releases (2025–2026)",
                "San Francisco Controller's Office City Services Auditor reports & corrective-action watchlist notices (2024–2025)",
                "LAist investigative review of Weingart Center Single Audits & HCD/State Controller oversight gap (Nov 26, 2025)",
                "Father Joe's Villages FY2025 Form 990 Public Disclosure Copy (Dec 2026)"
            ],
        },
        "headline_metrics": headline_metrics,
        "headline_discoveries": headline_discoveries,
        "fraud_vs_legitimate_forensic_matrix": fraud_matrix,
        "rankings": rankings,
        "organizations": orgs,
        "methodology_and_ethics_disclaimer": {
            "non_partisan_standard": "This forensic audit applies uniform accounting, governance, and federal Single Audit standards across California's largest taxpayer-funded homelessness nonprofits regardless of region, political leadership, or service model. No subjective 'corruption score' or partisan ranking is assigned.",
            "fraud_vs_oversight_distinction": "Only Abundant Blessings Inc. (DOJ guilty plea agreement Sept 16, 2026) and Viet America Society (federal bribery conviction of former OC Supervisor Andrew Do, June 9, 2025) represent court-verified criminal fraud. Clean-audit high-growth nonprofits (PATH, Abode Services, The People Concern, St. Joseph Center, Brilliant Corners, TNDC, Sacramento Steps Forward) are NEVER accused of wrongdoing; rapid revenue expansion, government-grant concentration, executive pay growth, or even FAC Single Audit internal-control findings are documented strictly as public-funding concentration, governance, and fiscal-control patterns.",
            "structural_context": "High revenue growth across 2018–2025 reflects billions in voter-approved and legislative homelessness funding (State HHAP, Project Homekey, federal ARPA/ESG, LA Measure H/A, SF Prop C). Thin cash cushions (<1 month) at large direct-service nonprofits frequently stem from slow government contract reimbursement cycles rather than mismanagement, while large net assets at real-estate developers (Brilliant Corners, LifeMoves, TNDC) reflect deed-restricted supportive housing properties rather than liquid cash windfalls.",
            "accounting_notes": "Fiscal year-ends vary (June 30, April 30, December 31): 9 major providers have digitized FY2025 Form 990s while 5 December-year-end major providers have digitized FY2024 Form 990s. Top-executive compensation reflects Part VII Total Compensation (Reportable + Related Org + Other/Benefits) so Schedule R multi-entity pay is never hidden."
        },
    }


def render_markdown(report: dict[str, Any]) -> str:
    hm = report["headline_metrics"]
    orgs = report["organizations"]
    major = [o for o in orgs if o["cohort"] == "major_provider"]
    fraud = [o for o in orgs if o["cohort"] == "fraud_comparator"]

    lines: list[str] = []
    lines.append("# California Homelessness Nonprofit Ecosystem — Original IRS Form 990 & Federal Single Audit Forensic Brief")
    lines.append("")
    lines.append(f"**Generated:** `{report['metadata']['generated_date']}` | **Reproducible Script:** `scripts/forensic_990_audit.py` | **Data File:** `research/07_forensic_990_nonprofits.json`")
    lines.append("")
    lines.append("> **Journalistic Ethics & Scope Note:** Every dollar figure, EIN, and audit finding in this brief comes directly from filed IRS Form 990 returns (via ProPublica Nonprofit Explorer and Philanthropy.org 990 Scout), Federal Audit Clearinghouse (FAC) Single Audit records, U.S. DOJ filings, and municipal controller audits. This audit strictly separates **court-verified criminal fraud comparators** (Abundant Blessings, Viet America Society) from **Single Audit / municipal watchlist accountability flags** and **clean-audit high-growth service providers**. Rapid growth, high government-grant dependence, or executive compensation alone is NOT evidence of wrongdoing.")
    lines.append("")
    lines.append("## 1. Executive Summary & Headline Metrics")
    lines.append("")
    lines.append("| Metric | Verified Value |")
    lines.append("| :--- | :--- |")
    lines.append(f"| Organizations Audited | **16** (14 major California providers/intermediaries + 2 DOJ fraud comparators) |")
    lines.append(f"| 14 Major Providers — Latest Standalone Annual Revenue | **{fmt_exact_usd(hm['major_14_latest_standalone_revenue_usd'])}** ({fmt_usd(hm['major_14_latest_standalone_revenue_usd'])}) |")
    lines.append(f"| 14 Major Providers — Incl. Brilliant Corners Affiliate `Shine BC-LA` ($268.9M) | **{fmt_exact_usd(hm['major_14_latest_revenue_incl_shine_bcla_usd'])}** ({fmt_usd(hm['major_14_latest_revenue_incl_shine_bcla_usd'])}) |")
    lines.append(f"| 14 Major Providers — Cumulative Reported Revenue (FY2018–Latest) | **{fmt_exact_usd(hm['major_14_cumulative_revenue_fy2018_latest_usd'])}** ({fmt_usd(hm['major_14_cumulative_revenue_fy2018_latest_usd'])}) |")
    lines.append(f"| 12 Established Providers (excl. Brilliant Corners affiliate shift) Growth | **{hm['major_12_excl_brilliant_corners_multiple']:.2f}x** (+{hm['major_12_excl_brilliant_corners_growth_pct']:.1f}%; {fmt_usd(hm['major_12_excl_brilliant_corners_fy2018_rev_usd'])} -> {fmt_usd(hm['major_12_excl_brilliant_corners_latest_rev_usd'])}) |")
    lines.append(f"| 12 Major Providers w/ Exact Line 1e — Direct Government Grants Share | **{hm['major_12_exact_line1e_govt_share_pct']:.2f}%** ({fmt_usd(hm['major_12_exact_line1e_govt_grants_usd'])} / {fmt_usd(hm['major_12_exact_line1e_total_rev_usd'])}; **{hm['major_12_govt_plus_public_housing_fees_pct']:.2f}%** incl. BC & HomeRise housing service fees) |")
    lines.append(f"| 13 Established Providers — Net Asset Growth (FY2018–Latest) | **{hm['major_13_net_assets_multiple']:.2f}x** ({fmt_usd(hm['major_13_fy2018_net_assets_usd'])} -> {fmt_usd(hm['major_13_latest_net_assets_usd'])}; **{fmt_usd(hm['major_14_latest_net_assets_usd'])}** all 14) |")
    lines.append(f"| Major Providers w/ Recent FAC Federal Single Audit Control Flags | **{hm['major_providers_with_fac_single_audit_flags_count']} of 14** (Father Joe's, Weingart, ECS SF, HomeRise, LifeMoves) |")
    lines.append(f"| Major Providers w/ Any Audit, Municipal Watchlist, or Subcontractor Conduit Flag | **{hm['major_providers_with_any_audit_watchlist_or_conduit_flag_count']} of 14** (+ Urban Alchemy SF watchlist; SSG subcontractor conduit) |")
    lines.append(f"| Fraud Comparators — Cumulative 990 Revenue vs. DOJ Public Funds | **{fmt_exact_usd(hm['fraud_comparators_cumulative_990_revenue_usd'])}** reported vs. **$33,000,000+** awarded (**{fmt_usd(hm['fraud_comparators_unreported_gap_usd'])}+ reporting gap**) |")
    lines.append("")
    lines.append("## 2. Six Original Forensic Discoveries")
    lines.append("")
    for d in report["headline_discoveries"]:
        lines.append(f"### {d['id']}: {d['title']}")
        lines.append(f"*{d['category']}* — {d['summary']}")
        lines.append("")

    lines.append("## 3. Master IRS Form 990 Financial & Governance Table (All 16 Organizations)")
    lines.append("")
    lines.append("| Organization (EIN) | Region | Latest FY | Latest Rev | Growth Multiple | Govt Grants (1e) | Program % | Mgmt % | Non-Exec Wage % | Top Exec Total Comp | Net Assets (Cash Mo.) | Audit / Watchlist Status |")
    lines.append("| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |")
    for o in orgs:
        gov_s = f"{o['gov_grant_share_pct']:.1f}%" if o["gov_grant_share_pct"] is not None else "n/a*"
        prog_s = f"{o['program_pct']:.1f}%" if o["program_pct"] is not None else "n/a*"
        mgmt_s = f"{o['mgmt_pct']:.1f}%" if o["mgmt_pct"] is not None else "n/a*"
        cash_s = f"{o['months_cash_on_hand']:.1f} mo" if o["months_cash_on_hand"] is not None else "n/a"
        mult_s = f"{o['rev_multiple']:.2f}x ({o['earliest_fy']})" if o["rev_multiple"] is not None else "n/a"
        lines.append(
            f"| [{o['name']}]({o['propublica_url']}) (`{o['ein']}`) | {o['city']} | {o['latest_fy']} | "
            f"{fmt_usd(o['latest_revenue_usd'])} | {mult_s} | {gov_s} | {prog_s} | {mgmt_s} | "
            f"{o['non_exec_wages_pct_expenses']:.1f}% | {fmt_exact_usd(o['top_exec_comp_usd'])} | "
            f"{fmt_usd(o['net_assets_latest_usd'])} ({cash_s}) | {o['accountability_tier']} |"
        )
    lines.append("")
    lines.append("*`n/a*` indicates exact Part VIII Line 1e or Part IX functional breakdown was not digitized on ProPublica summary for that latest return (e.g., Father Joe's Villages FY2024 had 85.5% combined contributions/grants; Sacramento Steps Forward FY2022 verified 96.4% Line 1e govt grants and 99.4% program / 0.6% management; Abundant Blessings reported 100% contributions/grants). Brilliant Corners' standalone FY2025 revenue ($91.12M) excludes $268.9M at Schedule R affiliate `Shine BC-LA` ($360.0M combined group).*")
    lines.append("")

    lines.append("## 4. Federal Single Audit & Municipal Watchlist Compliance Matrix")
    lines.append("")
    lines.append("| Organization | FAC Control Flags (FY2019–FY2025) | Prior-Period Restatements / Municipal / DOJ Context |")
    lines.append("| :--- | :--- | :--- |")
    for o in orgs:
        if o["has_fac_control_flags_2019_2025"] or o["has_municipal_or_doj_flag"]:
            lines.append(f"| **{o['name']}** (`{o['ein']}`) | {o['fac_single_audit_status']} | {o['audit_risk_flags'][0]} |")
    lines.append("")
    lines.append("**Clean-Audit Major Providers (7 of 14 with zero FAC control flags, zero municipal watchlists, and zero criminal/conduit exposure):** PATH, Abode Services, The People Concern, Brilliant Corners (note: FY2019 & FY2021–FY2024 Schedule L disclosures), St. Joseph Center, TNDC, and Sacramento Steps Forward.")
    lines.append("")

    lines.append("## 5. Forensic Fingerprint: Verified Fraud Shells vs. Legitimate California Nonprofits")
    lines.append("")
    lines.append("| Forensic Indicator (IRS Form 990 / FAC) | Legitimate Direct Service (11 Orgs) | Intermediary / Capital (3 Orgs) | DOJ Fraud Comparators (2 Orgs) |")
    lines.append("| :--- | :--- | :--- | :--- |")
    for r in report["fraud_vs_legitimate_forensic_matrix"]["rows"]:
        lines.append(f"| **{r['indicator']}** | {r['legitimate_direct_service_11']} | {r['intermediary_or_capital_3']} | **{r['fraud_comparators_2']}** |")
    lines.append("")

    lines.append("## 6. Key Structural Context & Policy Implications")
    lines.append("")
    lines.append("1. **Close California's HCD / State Controller Single Audit Enforcement Blind Spot:** Weingart Center's case demonstrated that CA HCD awarded tens of millions in Homekey grants assuming the State Controller reviewed nonprofit Single Audits, while the State Controller receives zero nonprofit Single Audits. Mandatory automated cross-checks against the Federal Audit Clearinghouse (FAC) before releasing HHAP/Homekey tranches would have immediately flagged Weingart's 18-month overdue audits and Father Joe's six-year control-weakness streak.")
    lines.append("2. **Automate Cross-Schedule IRS 990 & Contract Reconciliation:** A simple cross-join between prime-intermediary Schedule I subgrants (e.g., SSG's $4.37M 2022 payment to Abundant Blessings) and subrecipient Form 990 Part VIII revenue ($452K) plus Part IX Line 7 staff payroll (5.5%) and FAC Single Audit presence (0 filed) would have flagged Abundant Blessings and Viet America Society years before federal indictments.")
    lines.append("3. **Fix Reimbursement Delays Squeezing Clean Providers:** While real-estate developers hold 5.6–12.7 months of cash, high-performing direct-service providers with clean Single Audits carry 0.1–0.9 months of cash alongside $16.7M–$43.4M in unpaid government receivables (The People Concern, PATH, SSG, Abode). Faster reimbursement paired with strict upfront audit gates rewards clean operators while cutting off shell risk.")
    lines.append("")

    lines.append("## 7. Primary Sources")
    lines.append("")
    seen_urls: set[str] = set()
    for o in orgs:
        for s in o["sources"]:
            if s["url"] not in seen_urls:
                seen_urls.add(s["url"])
                lines.append(f"- [{s['title']}]({s['url']}) (`{s['date']}`)")
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    report = build_report()
    OUT_JSON.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    md_text = render_markdown(report)
    OUT_MD.write_text(md_text, encoding="utf-8")

    # Reload and run post-write verification
    reloaded = json.loads(OUT_JSON.read_text(encoding="utf-8"))
    hm = reloaded["headline_metrics"]
    assert len(reloaded["organizations"]) == 16
    assert len(reloaded["headline_discoveries"]) == 6
    assert reloaded["metadata"]["generated_date"] <= MAX_ALLOWED_DATE

    print("SUCCESS: Forensic IRS Form 990 audit generated and verified cleanly (exit 0).")
    print(f"  JSON : {OUT_JSON} ({OUT_JSON.stat().st_size:,} bytes)")
    print(f"  MD   : {OUT_MD} ({OUT_MD.stat().st_size:,} bytes)")
    print(f"  14 major standalone revenue : {fmt_exact_usd(hm['major_14_latest_standalone_revenue_usd'])}")
    print(f"  14 major incl. Shine BC-LA  : {fmt_exact_usd(hm['major_14_latest_revenue_incl_shine_bcla_usd'])}")
    print(f"  14 major cumulative FY18-25 : {fmt_exact_usd(hm['major_14_cumulative_revenue_fy2018_latest_usd'])}")
    print(f"  12 orgs ex-BC growth        : {hm['major_12_excl_brilliant_corners_multiple']:.2f}x (+{hm['major_12_excl_brilliant_corners_growth_pct']:.1f}%)")
    print(f"  12 orgs Line 1e govt share  : {hm['major_12_exact_line1e_govt_share_pct']:.2f}% ({hm['major_12_govt_plus_public_housing_fees_pct']:.2f}% incl. public housing fees)")
    print(f"  FAC control-flagged major   : {hm['major_providers_with_fac_single_audit_flags_count']}/14")
    print(f"  Fraud 990 reporting gap     : {fmt_exact_usd(hm['fraud_comparators_unreported_gap_usd'])} ({fmt_exact_usd(hm['fraud_comparators_cumulative_990_revenue_usd'])} vs $33M+)")


if __name__ == "__main__":
    main()
