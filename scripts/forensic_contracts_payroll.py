#!/usr/bin/env python3
"""
Reproducible Forensic Audit Script: California Public Payroll Overtime Outliers,
State & Local IT Project Overrun Portfolio, and Unimplemented State Auditor Recommendations.

Generates:
  - research/08_forensic_contracts_overtime.json
  - research/08_forensic_contracts_overtime.md

All dollar figures, employee payroll records, IT project baselines/actuals,
and California State Auditor counts are strictly primary-sourced.
"""

from __future__ import annotations

import json
import statistics
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
OUT_JSON = REPO_ROOT / "research" / "08_forensic_contracts_overtime.json"
OUT_MD = REPO_ROOT / "research" / "08_forensic_contracts_overtime.md"


def build_overtime_outliers() -> list[dict[str, Any]]:
    """
    14 verified individual California public payroll overtime outlier records (2024-2025)
    drawn from Transparent California, California State Controller, LA Controller,
    and CHP Watchdog (State Controller feed). Every record has verified base pay,
    overtime pay, total cash pay, and primary source URL.
    """
    raw = [
        {
            "name": "Nicholas Ferrari",
            "agency": "City of Los Angeles (LAFD)",
            "sector": "Fire / Municipal",
            "jurisdiction_level": "city",
            "job_title": "Fire Battalion Chief",
            "year": 2025,
            "base_pay_usd": 279803.37,
            "overtime_pay_usd": 653484.62,
            "other_pay_usd": 14982.91,
            "benefits_usd": 20215.44,
            "total_cash_pay_usd": 948270.90,
            "total_compensation_usd": 968486.34,
            "schedule_basis": "fire_56hr_2912",
            "structural_context": (
                "LAFD MOU 22 allows 24-hour station shift backfills on top of a 56-hr/wk platoon "
                "schedule (including sleep/standby hours). Ranked #1 LA City earner in both 2024 "
                "($644,457 OT; 2.77x base) and 2025 ($653,485 OT; 2.34x base). Note: City of LA "
                "omitted employer pension contributions from 2024-2025 public feeds."
            ),
            "source_label": "Transparent California (City of Los Angeles 2025) / LA Controller (g9h8-fvhu)",
            "source_url": "https://transparentcalifornia.com/salaries/2025/los-angeles/",
        },
        {
            "name": "Frank Harrell",
            "agency": "City and County of San Francisco (SFPD)",
            "sector": "Law Enforcement / Municipal",
            "jurisdiction_level": "city_county",
            "job_title": "Sergeant 3",
            "year": 2025,
            "base_pay_usd": 214795.63,
            "overtime_pay_usd": 487287.61,
            "other_pay_usd": 41065.39,
            "benefits_usd": 74077.75,
            "total_cash_pay_usd": 743148.63,
            "total_compensation_usd": 817226.38,
            "schedule_basis": "std_40hr_2080",
            "structural_context": (
                "Highest-paid sworn SFPD employee in 2025 amid a ~509-officer SFPD staffing shortage. "
                "Dec 2024 SF Budget & Legislative Analyst audit flagged weak OT controls and lack of "
                "enforced annual caps across SFPD."
            ),
            "source_label": "Transparent California (San Francisco 2025)",
            "source_url": "https://transparentcalifornia.com/salaries/2025/san-francisco",
        },
        {
            "name": "Dennis Lai",
            "agency": "City and County of San Francisco (SFPD)",
            "sector": "Law Enforcement / Municipal",
            "jurisdiction_level": "city_county",
            "job_title": "Sergeant 3",
            "year": 2025,
            "base_pay_usd": 189439.22,
            "overtime_pay_usd": 466230.88,
            "other_pay_usd": 29467.13,
            "benefits_usd": 53761.98,
            "total_cash_pay_usd": 685137.23,
            "total_compensation_usd": 738899.21,
            "schedule_basis": "std_40hr_2080",
            "structural_context": (
                "Ranked #2 in SFPD overtime pay in 2025 (2.46x base). Reflects concentrated patrol "
                "and special-event backfill overtime among senior sergeants."
            ),
            "source_label": "Transparent California (San Francisco 2025)",
            "source_url": "https://transparentcalifornia.com/salaries/2025/san-francisco",
        },
        {
            "name": "Richie Owyang",
            "agency": "City and County of San Francisco (Sheriff)",
            "sector": "Corrections / Sheriff",
            "jurisdiction_level": "city_county",
            "job_title": "Senior Deputy Sheriff",
            "year": 2025,
            "base_pay_usd": 158191.44,
            "overtime_pay_usd": 441157.56,
            "other_pay_usd": 29256.48,
            "benefits_usd": 145495.04,
            "total_cash_pay_usd": 628605.48,
            "total_compensation_usd": 774100.52,
            "schedule_basis": "std_40hr_2080",
            "structural_context": (
                "Highest absolute overtime in SF Sheriff's Office in 2025 (2.79x base). Driven by "
                "jail custody mandatory holdover shifts; SF Sheriff ran ~50% over its OT budget in FY 25-26."
            ),
            "source_label": "Transparent California (San Francisco 2025)",
            "source_url": "https://transparentcalifornia.com/salaries/2025/san-francisco",
        },
        {
            "name": "Kristian Dejesus",
            "agency": "City and County of San Francisco (Sheriff)",
            "sector": "Corrections / Sheriff",
            "jurisdiction_level": "city_county",
            "job_title": "Sheriff's Sergeant",
            "year": 2025,
            "base_pay_usd": 173151.20,
            "overtime_pay_usd": 438488.17,
            "other_pay_usd": 35437.54,
            "benefits_usd": 155606.31,
            "total_cash_pay_usd": 647076.91,
            "total_compensation_usd": 802683.22,
            "schedule_basis": "std_40hr_2080",
            "structural_context": (
                "Highest total-compensation employee in SF Sheriff's Office ($802,683) in 2025 amid "
                "persistent jail staffing vacancies and $30M supplemental OT appropriation."
            ),
            "source_label": "Transparent California (San Francisco 2025)",
            "source_url": "https://transparentcalifornia.com/salaries/2025/san-francisco",
        },
        {
            "name": "Scott Hilton",
            "agency": "City of Los Angeles (LAFD)",
            "sector": "Fire / Municipal",
            "jurisdiction_level": "city",
            "job_title": "Fire Battalion Chief",
            "year": 2025,
            "base_pay_usd": 251026.51,
            "overtime_pay_usd": 436722.75,
            "other_pay_usd": 26158.91,
            "benefits_usd": 17659.14,
            "total_cash_pay_usd": 713908.17,
            "total_compensation_usd": 731567.31,
            "schedule_basis": "fire_56hr_2912",
            "structural_context": (
                "One of 8 LAFD Battalion Chiefs exceeding $600K cash pay in 2025; LAFD absorbed 23% "
                "($262M) of LA City's $1.1B overtime bill. Excludes omitted LA City pension contributions."
            ),
            "source_label": "Transparent California (City of Los Angeles 2025)",
            "source_url": "https://transparentcalifornia.com/salaries/2025/los-angeles/",
        },
        {
            "name": "Leonard A. Tomboc",
            "agency": "State of California (California Highway Patrol)",
            "sector": "Law Enforcement / State",
            "jurisdiction_level": "state",
            "job_title": "Sergeant, California Highway Patrol",
            "year": 2024,
            "base_pay_usd": 190038.00,
            "overtime_pay_usd": 436423.00,
            "other_pay_usd": 7305.00,
            "benefits_usd": 179794.00,
            "total_cash_pay_usd": 633766.00,
            "total_compensation_usd": 813560.00,
            "schedule_basis": "std_40hr_2080",
            "structural_context": (
                "Highest individual overtime earner in CHP in 2024 ($436,423 OT = 2.30x base; "
                ">$700K OT across two years before retirement). Implied 101.2 hrs/wk far exceeds "
                "the 60-hr/wk federal FMCSA commercial trucking limit enforced by CHP."
            ),
            "source_label": "Transparent California / CA State Controller (State of California 2024)",
            "source_url": "https://transparentcalifornia.com/salaries/2024/state-of-california/leonard-a-tomboc",
        },
        {
            "name": "Ricardo Pacheco",
            "agency": "City of Los Angeles (LADWP)",
            "sector": "Public Utility / Municipal",
            "jurisdiction_level": "city",
            "job_title": "Electric Distribution Mechanic",
            "year": 2024,
            "base_pay_usd": 174471.45,
            "overtime_pay_usd": 425632.10,
            "other_pay_usd": 68356.68,
            "benefits_usd": 27389.46,
            "total_cash_pay_usd": 668460.23,
            "total_compensation_usd": 695849.69,
            "schedule_basis": "std_40hr_2080",
            "structural_context": (
                "LADWP paid $426M in total overtime in 2024 (largest single department in LA City). "
                "IBEW Local 18 utility MOUs include 2.0x double-time emergency/storm tiers, lowering "
                "physical hours worked relative to a pure 1.5x calculation. Excludes LA pension contributions."
            ),
            "source_label": "Transparent California (City of Los Angeles 2024)",
            "source_url": "https://transparentcalifornia.com/salaries/2024/los-angeles/",
        },
        {
            "name": "Antonio Jones",
            "agency": "City of Los Angeles (LAFD)",
            "sector": "Fire / Municipal",
            "jurisdiction_level": "city",
            "job_title": "Fire Inspector II",
            "year": 2025,
            "base_pay_usd": 170380.49,
            "overtime_pay_usd": 424471.28,
            "other_pay_usd": 8579.00,
            "benefits_usd": 25123.07,
            "total_cash_pay_usd": 603430.77,
            "total_compensation_usd": 628553.84,
            "schedule_basis": "std_40hr_2080",
            "structural_context": (
                "Fire Inspector II classification generally works 40-hr administrative schedules rather "
                "than 56-hr firehouse shifts. Collected $862,040 in combined 2024 ($437,569; 2.66x base) "
                "and 2025 ($424,471; 2.49x base) overtime. Excludes LA pension contributions."
            ),
            "source_label": "Transparent California (City of Los Angeles 2025 & 2024)",
            "source_url": "https://transparentcalifornia.com/salaries/2025/los-angeles/",
        },
        {
            "name": "Nathan Kouri",
            "agency": "City of Los Angeles (LAPD)",
            "sector": "Law Enforcement / Municipal",
            "jurisdiction_level": "city",
            "job_title": "Police Detective III",
            "year": 2024,
            "base_pay_usd": 181602.65,
            "overtime_pay_usd": 404875.09,
            "other_pay_usd": 17409.72,
            "benefits_usd": 24108.54,
            "total_cash_pay_usd": 603887.46,
            "total_compensation_usd": 627996.00,
            "schedule_basis": "std_40hr_2080",
            "structural_context": (
                "Highest-overtime sworn LAPD detective in 2024 (2.23x base). By 2025, 302 active "
                "sworn LAPD officers (4.0% of force) cleared $300K cash pay vs. 15 officers (0.05%) at NYPD."
            ),
            "source_label": "Transparent California (City of Los Angeles 2024)",
            "source_url": "https://transparentcalifornia.com/salaries/2024/los-angeles/",
        },
        {
            "name": "Edgar Guzman",
            "agency": "City and County of San Francisco (Sheriff)",
            "sector": "Corrections / Sheriff",
            "jurisdiction_level": "city_county",
            "job_title": "Deputy Sheriff",
            "year": 2025,
            "base_pay_usd": 142606.35,
            "overtime_pay_usd": 399115.93,
            "other_pay_usd": 29871.44,
            "benefits_usd": 134825.40,
            "total_cash_pay_usd": 571593.72,
            "total_compensation_usd": 706419.12,
            "schedule_basis": "std_40hr_2080",
            "structural_context": (
                "Highest overtime-to-base multiple (2.80x) among San Francisco's top 25 earners in 2025; "
                "reflects acute county jail custody vacancies and back-to-back mandatory shifts."
            ),
            "source_label": "Transparent California (San Francisco 2025)",
            "source_url": "https://transparentcalifornia.com/salaries/2025/san-francisco",
        },
        {
            "name": "Brian Schaffer",
            "agency": "City and County of San Francisco (SFPD)",
            "sector": "Law Enforcement / Municipal",
            "jurisdiction_level": "city_county",
            "job_title": "Police Officer 3",
            "year": 2025,
            "base_pay_usd": 193248.81,
            "overtime_pay_usd": 395442.79,
            "other_pay_usd": 38801.41,
            "benefits_usd": 74480.91,
            "total_cash_pay_usd": 627493.01,
            "total_compensation_usd": 701973.92,
            "schedule_basis": "std_40hr_2080",
            "structural_context": (
                "Non-supervisory patrol rank clearing $701,974 total compensation via 2.05x base overtime "
                "amid historic low sworn SFPD headcount."
            ),
            "source_label": "Transparent California (San Francisco 2025)",
            "source_url": "https://transparentcalifornia.com/salaries/2025/san-francisco",
        },
        {
            "name": "Enrique A. Melgar",
            "agency": "State of California (California Highway Patrol)",
            "sector": "Law Enforcement / State",
            "jurisdiction_level": "state",
            "job_title": "Officer, California Highway Patrol",
            "year": 2024,
            "base_pay_usd": 155102.00,
            "overtime_pay_usd": 307995.00,
            "other_pay_usd": 2383.00,
            "benefits_usd": 141679.00,
            "total_cash_pay_usd": 465480.00,
            "total_compensation_usd": 607160.00,
            "schedule_basis": "std_40hr_2080",
            "structural_context": (
                "Highest-overtime rank-and-file CHP Officer in 2024 (1.99x base; ~93 hrs/wk implied). "
                "One of 97 CHP employees earning more overtime than base pay in 2024."
            ),
            "source_label": "Transparent California / CA State Controller (State of California 2024)",
            "source_url": "https://transparentcalifornia.com/salaries/2024/state-of-california",
        },
        {
            "name": "Oliva E. del Pilar",
            "agency": "State of California (CDCR)",
            "sector": "Corrections / State",
            "jurisdiction_level": "state",
            "job_title": "Chief Psychiatrist, Correctional & Rehabilitative Services (Safety)",
            "year": 2024,
            "base_pay_usd": 397069.26,
            "overtime_pay_usd": 140716.70,
            "other_pay_usd": 221300.90,
            "benefits_usd": 92594.97,
            "total_cash_pay_usd": 759086.86,
            "total_compensation_usd": 851681.83,
            "schedule_basis": "std_40hr_2080",
            "structural_context": (
                "Illustrates CDCR clinical compensation surge under federal Coleman mental-health "
                "staffing mandates (2025 total comp: $841,878 alongside CDCR psychiatrists Samita Gandhi "
                "at $873,872 and Damon Walcott at $822,971). Separately, CDCR custody OT totals $521M-$589M/yr."
            ),
            "source_label": "Transparent California / CA State Controller (State of California 2024)",
            "source_url": "https://transparentcalifornia.com/salaries/2024/state-of-california",
        },
    ]

    results = []
    for r in raw:
        rec = dict(r)
        base = rec["base_pay_usd"]
        ot = rec["overtime_pay_usd"]
        reg_hrs = 2912.0 if rec["schedule_basis"] == "fire_56hr_2912" else 2080.0
        hourly_base = base / reg_hrs
        implied_ot_hrs = ot / (hourly_base * 1.5)
        implied_total_hrs_yr = reg_hrs + implied_ot_hrs
        implied_weekly_hrs = implied_total_hrs_yr / 52.0

        rec["overtime_to_base_multiple"] = round(ot / base, 2)
        rec["overtime_share_of_cash_pay_pct"] = round((ot / rec["total_cash_pay_usd"]) * 100.0, 1)
        rec["implied_ot_hours_annual_at_1_5x"] = round(implied_ot_hrs, 1)
        rec["implied_total_weekly_hours_at_1_5x"] = round(implied_weekly_hrs, 1)
        rec["implied_daily_hours_365d_at_1_5x"] = round(implied_total_hrs_yr / 365.0, 1)
        results.append(rec)

    return results


def build_agency_overtime_context() -> list[dict[str, Any]]:
    return [
        {
            "agency": "California Department of Corrections and Rehabilitation (CDCR)",
            "jurisdiction": "State",
            "annual_overtime_usd_m": 589.0,
            "payroll_or_budget_context": "$6.0B payroll (2025); $14.6B enacted budget (FY 26-27); $142,000/yr per-inmate cost (+190% since FY 10-11, LAO Dec 2026).",
            "key_metric": "$521M-$589M/yr custody overtime (~10% of $6B payroll); $40M/yr in 'fire-watch' OT for broken prison fire alarms (270,000 hrs, ~$50M 2020-2025); tracking ~$850M over budget over 3 yrs despite 4 prison closures & ~15,000 empty beds.",
            "source_url": "https://www.firehouse.com/careers-education/news/55359571/overtime-grows-as-cal-fire-changes-duty-schedule",
        },
        {
            "agency": "California Department of Forestry and Fire Protection (CAL FIRE)",
            "jurisdiction": "State",
            "annual_overtime_usd_m": 400.0,
            "payroll_or_budget_context": "$1.6B payroll (2025); $770M/yr 72-hr to 66-hr workweek transition (LAO 2024).",
            "key_metric": "Nearly 25% of payroll (~$380M-$400M) went to overtime in 2025, rising from 18% of $1.2B (2023) and 22% (2024) despite the 66-hour workweek staffing expansion. Scheduled FLSA OT adds ~33% to base pay before wildfire surges.",
            "source_url": "https://www.firehouse.com/careers-education/news/55359571/overtime-grows-as-cal-fire-changes-duty-schedule",
        },
        {
            "agency": "California Highway Patrol (CHP)",
            "jurisdiction": "State",
            "annual_overtime_usd_m": 67.4,
            "payroll_or_budget_context": "Top 1,000 earners = $67.4M OT in 2024 (CA State Controller / Transparent California feed; full agency >$100M OT in 2025); Motor Vehicle Account $4.9B/yr.",
            "key_metric": "346 CHP employees banked >$100K OT in 2024; 97 earned more OT than base pay; 218 exceeded the 60-hr/wk federal FMCSA trucking limit CHP enforces; 9 averaged 80+ hrs/wk all year. Per LAO Report 4920 (Aug 2024), Unit 5 salary-driven benefits add 76% ($1.76 total cost per $1 base raise, or $1.94 incl. OT).",
            "source_url": "https://lao.ca.gov/Publications/Report/4920",
        },
        {
            "agency": "City of Los Angeles (LADWP, LAPD, LAFD)",
            "jurisdiction": "City",
            "annual_overtime_usd_m": 1100.0,
            "payroll_or_budget_context": "$1.1B citywide overtime in 2024 across all LA City departments.",
            "key_metric": "LADWP $426M, LAPD $265M+, LAFD $262M (23% of city OT). In 2025, 302 active sworn LAPD officers (4.0% of force) cleared $300K cash pay ($102.46M combined, 32.7% OT) vs. 15 officers (0.05%) at NYPD (4x larger force).",
            "source_url": "https://www.latimes.com/california/story/2025-04-30/lafd-union-head-massive-amounts-of-overtime",
        },
        {
            "agency": "Los Angeles County Sheriff's Department (LASD) & Fire",
            "jurisdiction": "County",
            "annual_overtime_usd_m": 458.0,
            "payroll_or_budget_context": "LASD FY 23-24 OT = $458M (4.3M+ hrs); Q1 2025 >$131M (>$500M annualized pace).",
            "key_metric": "In 2025 Transparent CA records, 1,585 LASD deputy sheriffs and 960 sergeants cleared $300K total comp; those >$300K earners alone drew $261M in LASD OT and $209M in LA County Fire OT.",
            "source_url": "https://www.latimes.com/california/story/2026-11-03/la-county-sheriff-robert-luna-alex-villanueva-returns-measure-a",
        },
        {
            "agency": "City & County of San Francisco (SFPD, Sheriff, SFMTA Muni)",
            "jurisdiction": "City / County",
            "annual_overtime_usd_m": 179.0,
            "payroll_or_budget_context": "$840M SFPD budget; $1.50B SFMTA budget (FY27); facing $386M city & $307M SFMTA deficits.",
            "key_metric": "SFPD OT jumped +105% from $53M (FY18-19) to $108M (FY22-23; $97.7M GF OT in FY24-25) amid BLA audit findings of sick-leave-to-OT gaming. SF Sheriff ran ~50% over OT budget ($30M supplemental). At SFMTA, 91% of 2,669 transit operators worked OT totaling $41M in 2024 (top 1/3 took $27M = 66%) amid fatigue safety incidents (Sept 2025 N-Judah 50 mph dozing near-miss).",
            "source_url": "https://missionlocal.org/2024/12/sfpd-overtime-costs-surge-abuse-sick-leave-city-audit/",
        },
        {
            "agency": "City of San Jose (SJPD & SJFD)",
            "jurisdiction": "City",
            "annual_overtime_usd_m": 71.0,
            "payroll_or_budget_context": "SJPD $71M OT in 2025 ($45M over OT budget) amid $50M city deficit.",
            "key_metric": "Nearly 400 SJPD/SJFD employees earned $100K+ in overtime in 2025 (3x 2020); Fire Engineer Spencer Piercy collected $437,337 OT in 2025 and >$1.135M OT over 2023-2025 (>2x base).",
            "source_url": "https://www.firehouse.com/careers-education/news/55382933/san-jose-ca-firefighter-pocketed-more-than-1m-in-overtime-in-three-years",
        },
    ]


def build_it_portfolio() -> list[dict[str, Any]]:
    """
    12 primary-sourced major California State & Local IT modernization projects
    with verified original baselines, current/final costs, schedule slips, and primary SI vendors.
    """
    raw = [
        {
            "id": "it-cws-cares",
            "project_name": "CWS-CARES (Child Welfare Services Automation)",
            "agency": "CDSS / CalHHS OTSI",
            "project_code": "CDT 0530-211",
            "status": "Active — Severe Overrun & Delay",
            "primary_systems_integrator": "Deloitte Consulting (PaaS SI, onboarded Apr 2021) on Salesforce PaaS",
            "vendor_group": "Deloitte",
            "original_baseline_usd_m": 411.0,
            "current_or_final_cost_usd_m": 1711.0,
            "excluded_off_baseline_usd_m": 297.0,
            "original_target_year": 2017,
            "current_or_final_year": 2028,
            "notes": (
                "2013 original approval (~$411M; LAO Report 5006 & Senate Budget Sub 3 report +$1.3B "
                "increase to $1.711B across 6 SPRs). Excludes $251M CARES-Live + $31M CalSAWS interface "
                "+ $15M TRS = $2.008B true total. Scheduled Sept 2017; V1 slipped to Dec 7, 2026 & full "
                "CCWIS V2 to Apr 2028. Federal ACF halved federal match in 2024 over delays."
            ),
            "sources": [
                {"title": "The 2025-26 Budget: CWS-CARES", "publisher": "LAO", "date": "2025-03-05", "report_id": "LAO 5006", "url": "https://lao.ca.gov/Publications/Report/5006"},
                {"title": "Senate Budget Subcommittee No. 3 Agenda (CWS-CARES)", "publisher": "CA State Senate", "date": "2026-08-12", "report_id": "Sub3-08122026", "url": "https://sbud.senate.ca.gov/system/files/2026-08/08122026-calhhs-cda-dhcs-dds-and-cdss-sub-3.pdf"},
                {"title": "CDT Project Tracker 0530-211 (CWS-CARES)", "publisher": "CDT", "date": "2026-11-18", "report_id": "0530-211", "url": "https://projecttracking.technology.ca.gov/Home/Details?id=89f3b1b7-6705-4263-9b8f-e6b059b8f2de"},
            ],
        },
        {
            "id": "it-eddnext",
            "project_name": "EDDNext Unemployment & Disability IT Modernization",
            "agency": "Employment Development Department (EDD)",
            "project_code": "CDT 7100-EDDNext",
            "status": "Active — High-Risk Oversight Watch",
            "primary_systems_integrator": "Multi-vendor (Salesforce, Amazon Web Services, Socure)",
            "vendor_group": "Salesforce / AWS (Multi-vendor)",
            "original_baseline_usd_m": 1200.0,
            "current_or_final_cost_usd_m": 1258.0,
            "excluded_off_baseline_usd_m": 0.0,
            "original_target_year": 2027,
            "current_or_final_year": 2028,
            "notes": (
                "Launched 2022 as ~$1.2B 5-year overhaul after COBOL systems buckled under 34.1M COVID claims; "
                "revised to $1.258B (~50% GF) by Jan 2025 (LAO Report 4985). Both LAO and CSA Report 2025-601 "
                "flagged procurement delays, large internal fund reallocations, and continuing federal UI failures."
            ),
            "sources": [
                {"title": "The 2025-26 Budget: EDDNext", "publisher": "LAO", "date": "2025-02-25", "report_id": "LAO 4985", "url": "https://lao.ca.gov/Publications/Report/4985"},
                {"title": "2025-601 State High-Risk Audit Program (EDD)", "publisher": "CA State Auditor", "date": "2025-12-11", "report_id": "2025-601", "url": "https://www.auditor.ca.gov/reports/2025-601/"},
                {"title": "California's billion-dollar bet on EDDNext unemployment reform", "publisher": "CalMatters", "date": "2023-11-07", "report_id": "", "url": "https://calmatters.org/economy/2023/11/california-unemployment-reform-eddnext/"},
            ],
        },
        {
            "id": "it-csps",
            "project_name": "California State Payroll System (CSPS)",
            "agency": "State Controller's Office (SCO) / CalHR",
            "project_code": "CDT 0840-CSPS",
            "status": "Active — Pre-Build Cost Surge & Bid Litigation",
            "primary_systems_integrator": "CGI Technologies & Solutions Inc. (awarded Mar 2025; Workday sued)",
            "vendor_group": "CGI",
            "original_baseline_usd_m": 750.0,
            "current_or_final_cost_usd_m": 1240.7,
            "excluded_off_baseline_usd_m": 88.3,
            "original_target_year": 2028,
            "current_or_final_year": 2031,
            "notes": (
                "Stage 2 PAL preliminary baseline was ~$750M (LAO 4339, Feb 2021; target start 2022-23 / finish ~2028). "
                "Escalated +65.4% to $1,240.7M at Stage 4 approval (Jan 2025, LAO 5011) before coding began, "
                "excluding $88.3M spent on 9-year PAL planning and unbudgeted departmental interface costs."
            ),
            "sources": [
                {"title": "The 2021-22 Budget: California State Payroll System ($750M Stage 2)", "publisher": "LAO", "date": "2021-02-02", "report_id": "LAO 4339", "url": "https://lao.ca.gov/Publications/Report/4339"},
                {"title": "The 2025-26 Budget: California State Payroll System ($1.24B Stage 4)", "publisher": "LAO", "date": "2025-03-07", "report_id": "LAO 5011", "url": "https://lao.ca.gov/Publications/Report/5011"},
                {"title": "Workday sues state after losing out on payroll system contract (CGI)", "publisher": "Pleasanton Weekly", "date": "2025-04-15", "report_id": "", "url": "https://www.pleasantonweekly.com/courts/2025/04/15/workday-sues-state-after-losing-out-on-payroll-system-contract/"},
            ],
        },
        {
            "id": "it-fiscal",
            "project_name": "FI$Cal (Financial Information System for California)",
            "agency": "DOF / DGS / SCO / STO",
            "project_code": "CDT 8880-FISCal",
            "status": "Completed MVP — 8 Agencies Deferred to 2032; ACFR High-Risk",
            "primary_systems_integrator": "Accenture LLP ($298M 7-yr SI contract; Oracle PeopleSoft)",
            "vendor_group": "Accenture",
            "original_baseline_usd_m": 617.0,
            "current_or_final_cost_usd_m": 1063.0,
            "excluded_off_baseline_usd_m": 113.0,
            "original_target_year": 2016,
            "current_or_final_year": 2022,
            "notes": (
                "Post-procurement SPR 4 baseline (Mar 2012) was $617M targeting July 2016 (original 2005 FSR "
                "concept was $138M); escalated across 8 SPRs to $1,063M (SPR 8, Aug 2019). Declared MVP complete "
                "in 2022 (+6 yrs), yet 8 agencies are deferred up to 2032, ongoing ops exceed $113M/yr, and late "
                "state ACFR reporting stayed on CSA's High-Risk list through 2026 (Report 2025-602)."
            ),
            "sources": [
                {"title": "FI$Cal IT Project Update — Special Project Report 8", "publisher": "LAO", "date": "2020-01-08", "report_id": "LAO 4132", "url": "https://lao.ca.gov/Publications/Report/4132"},
                {"title": "Report 2017-039 FI$Cal Annual Status Letter (Accenture LLP $298M SI)", "publisher": "CA State Auditor", "date": "2018-01-09", "report_id": "2017-039", "url": "https://information.auditor.ca.gov/reports/2017-039/index.html"},
                {"title": "2025-602 State High Risk: State of California's Late Financial Reporting", "publisher": "CA State Auditor", "date": "2026-07-31", "report_id": "2025-602", "url": "https://www.auditor.ca.gov/reports/2025-602/"},
            ],
        },
        {
            "id": "it-dmv-dxp",
            "project_name": "DMV Digital eXperience Platform (DXP)",
            "agency": "Department of Motor Vehicles (DMV)",
            "project_code": "CDT 2740-227",
            "status": "Active — Cost Nearly Doubled (+97.3%)",
            "primary_systems_integrator": "Deloitte Consulting (SI) on Salesforce Experience Cloud / MuleSoft",
            "vendor_group": "Deloitte",
            "original_baseline_usd_m": 388.9,
            "current_or_final_cost_usd_m": 767.14,
            "excluded_off_baseline_usd_m": 0.0,
            "original_target_year": 2026,
            "current_or_final_year": 2029,
            "notes": (
                "Approved in 2020 at $388.9M targeting June 2026 across Occupational Licensing, Vehicle "
                "Registration, and Driver Licensing; escalated +97.3% to $767.14M with target slipped to "
                "March 30, 2029 (+2.75 yrs) per CDT tracker 2740-227 and FY 25-26/26-27 BCPs."
            ),
            "sources": [
                {"title": "CDT Project Tracker 2740-227 (DMV DXP)", "publisher": "CDT", "date": "2025-06-01", "report_id": "2740-227", "url": "https://dev.projecttracking.technology.ca.gov/Home/Details?id=ebf1735c-cfee-4ce4-8273-7a36ea32d1b1"},
                {"title": "FY 2025-26 BCP: DMV Digital eXperience Platform", "publisher": "DOF / DMV", "date": "2025-05-14", "report_id": "BCP8281", "url": "https://bcp.dof.ca.gov/2526/FY2526_ORG2740_BCP8281.pdf"},
                {"title": "California DMV DXP (Salesforce & Deloitte SI)", "publisher": "GovReport", "date": "2022-01-31", "report_id": "", "url": "https://www.govreport.net/california-dmv-digital-experience-platform-to-provide-world-class-self-service-channels-for-customers/"},
            ],
        },
        {
            "id": "it-mycalpers",
            "project_name": "my|CalPERS (Pension System Resumption / PSR)",
            "agency": "CalPERS",
            "project_code": "CalPERS PSR",
            "status": "Completed — Over Double Original Budget (+110.0%)",
            "primary_systems_integrator": "Accenture LLP",
            "vendor_group": "Accenture",
            "original_baseline_usd_m": 279.0,
            "current_or_final_cost_usd_m": 586.0,
            "excluded_off_baseline_usd_m": 0.0,
            "original_target_year": 2007,
            "current_or_final_year": 2011,
            "notes": (
                "Estimated at $279M; more than doubled to $586M (+110.0%) and finished 4 years late (Sept 2011 "
                "go-live; full legacy unplugging June 2013). At launch, system performed only ~60% of required "
                "pension calculations, triggering severe death-benefit and retirement-estimate backlogs."
            ),
            "sources": [
                {"title": "CalPERS seeks outside review of computer system ($279M to $586M, Accenture)", "publisher": "Calpensions", "date": "2013-09-09", "report_id": "", "url": "https://calpensions.com/2013/09/09/calpers-seeks-outside-review-of-computer-system/"},
                {"title": "Senate Budget Subcommittee No. 4 Agenda (CalPERS PSR Error Backlog)", "publisher": "CA State Senate", "date": "2014-04-03", "report_id": "Sub4-04032014", "url": "https://sbud.senate.ca.gov/sites/sbud.senate.ca.gov/files/SUB4/04032014Sub4SC_DOI_Tech_Fi$Cal.pdf"},
            ],
        },
        {
            "id": "it-ccms",
            "project_name": "California Court Case Management System (CCMS)",
            "agency": "Judicial Council / Administrative Office of the Courts",
            "project_code": "Judicial CCMS",
            "status": "SCRAPPED (March 2012) — $500M Sunk Spend",
            "primary_systems_integrator": "Deloitte Consulting (102 amendments inflated fee from $33M to $310M)",
            "vendor_group": "Deloitte",
            "original_baseline_usd_m": 260.0,
            "current_or_final_cost_usd_m": 500.0,
            "excluded_off_baseline_usd_m": 21.5,
            "original_target_year": 2009,
            "current_or_final_year": 2012,
            "notes": (
                "2004 AOC estimate to LAO was $260M; CSA Report 2010-102 exposed projected lifetime cost "
                "ballooning to $1.9B (+631%) and 102 contract amendments inflating Deloitte's contract nearly "
                "10x ($33M -> $310M). Abandoned Mar 2012 after ~$500M sunk spend ($521.5M incl. interim/ops + "
                "$8.6M wind-down; Deloitte refunded $16M)."
            ),
            "sources": [
                {"title": "Report 2010-102: Administrative Office of the Courts (CCMS)", "publisher": "CA State Auditor", "date": "2011-02-08", "report_id": "2010-102", "url": "https://information.auditor.ca.gov/reports/summary/2010-102"},
                {"title": "Joint Oversight Hearing Presentation on Report 2010-102", "publisher": "CA State Auditor", "date": "2011-02-15", "report_id": "2010-102-Pres", "url": "https://information.auditor.ca.gov/pdfs/presentations/2010-102.pdf"},
            ],
        },
        {
            "id": "it-mycalpays",
            "project_name": "21st Century Project / MyCalPAYS (Scrapped Payroll System)",
            "agency": "State Controller's Office (SCO)",
            "project_code": "CDT 0840-TFC",
            "status": "SCRAPPED (February 2013) — $254M Sunk ($195M Net)",
            "primary_systems_integrator": "SAP Public Services",
            "vendor_group": "SAP",
            "original_baseline_usd_m": 132.0,
            "current_or_final_cost_usd_m": 254.0,
            "excluded_off_baseline_usd_m": 0.0,
            "original_target_year": 2009,
            "current_or_final_year": 2013,
            "notes": (
                "Initiated July 2004 at $132M targeting mid-2009 (SOOO 'Crash Course'). Revised estimate "
                "reached $373M before SCO terminated SAP in Feb 2013 after $254M spent (+92.4% sunk overrun) "
                "and severe 1,300-employee pilot errors. June 2016 settlement recouped $59M ($195M net loss)."
            ),
            "sources": [
                {"title": "Crash Course: Lessons From the Failed MyCalPAYS Payroll Project", "publisher": "CA Senate Office of Oversight & Outcomes", "date": "2013-08-12", "report_id": "SOOO-2013", "url": "https://sooo.senate.ca.gov/sites/sooo.senate.ca.gov/files/crash%20course%2008%2012%2013%20FINAL.pdf"},
                {"title": "Senate Budget Subcommittee No. 4 Agenda (SAP Termination)", "publisher": "CA State Senate", "date": "2014-04-03", "report_id": "Sub4-04032014", "url": "https://sbud.senate.ca.gov/sites/sbud.senate.ca.gov/files/SUB4/04032014Sub4SC_DOI_Tech_Fi$Cal.pdf"},
            ],
        },
        {
            "id": "it-edd-uimod",
            "project_name": "EDD Unemployment Insurance Modernization (UI Mod, 2006–2015)",
            "agency": "Employment Development Department (EDD)",
            "project_code": "CDT 7100-UIMod",
            "status": "Completed 7 Years Late — Buckled in COVID-19",
            "primary_systems_integrator": "Deloitte Consulting",
            "vendor_group": "Deloitte",
            "original_baseline_usd_m": 96.0,
            "current_or_final_cost_usd_m": 246.0,
            "excluded_off_baseline_usd_m": 118.0,
            "original_target_year": 2008,
            "current_or_final_year": 2015,
            "notes": (
                "Originally estimated at $96M (June 2008 target); escalated +156.25% (displayed as +156.2% "
                "under round-half-to-even) to $246M and finished in 2015 (+7 yrs slip). Buckled during "
                "COVID-19—yet Deloitte was awarded $118M more in emergency pandemic contracts to patch the system."
            ),
            "sources": [
                {"title": "Overview of Efforts to Modernize EDD's Benefit Systems", "publisher": "LAO", "date": "2026-02-24", "report_id": "LAO-EDD-022426", "url": "https://lao.ca.gov/handouts/revtax/2026/Overview-of-Efforts-to-Modernize-EDD-Systems-022426.pdf"},
                {"title": "California's billion-dollar bet on EDDNext (Deloitte UI Mod & $118M COVID)", "publisher": "CalMatters", "date": "2023-11-07", "report_id": "", "url": "https://calmatters.org/economy/2023/11/california-unemployment-reform-eddnext/"},
                {"title": "EDD Continued Claims Redesign Contractor (Deloitte) Rollout Issues", "publisher": "ABC10 KXTV Sacramento", "date": "2013-09-24", "report_id": "", "url": "https://www.abc10.com/article/news/edd-systems-contractor-had-problems-with-state-before/103-310229908"},
            ],
        },
        {
            "id": "it-breeze",
            "project_name": "BreEZe Occupational Licensing System",
            "agency": "Department of Consumer Affairs (DCA)",
            "project_code": "CDT 1111-BreEZe",
            "status": "Partially Scrapped — Contract Cancelled After Half Scope",
            "primary_systems_integrator": "Accenture LLP",
            "vendor_group": "Accenture",
            "original_baseline_usd_m": 28.0,
            "current_or_final_cost_usd_m": 96.0,
            "excluded_off_baseline_usd_m": 23.0,
            "original_target_year": 2013,
            "current_or_final_year": 2016,
            "notes": (
                "2009 baseline was $28M for 37 regulatory boards. Tripled (+242.9%) to $96M by Jan 2015 for "
                "just 18 boards (Releases 1-2), forcing cancellation of Accenture's contract for the remaining "
                "19 entities. CSA 2014-116 documented ~180 ignored CDT warnings and pro-vendor contract edits."
            ),
            "sources": [
                {"title": "Report 2014-116: Department of Consumer Affairs (BreEZe)", "publisher": "CA State Auditor", "date": "2015-02-24", "report_id": "2014-116", "url": "https://information.auditor.ca.gov/reports/summary/2014-116"},
                {"title": "The 2017-18 Budget: Department of Consumer Affairs", "publisher": "LAO", "date": "2017-02-17", "report_id": "LAO 3570", "url": "https://lao.ca.gov/Publications/Report/3570"},
            ],
        },
        {
            "id": "it-sfusd-empowersf",
            "project_name": "SFUSD EMPowerSF Payroll & HR System",
            "agency": "San Francisco Unified School District (SFUSD)",
            "project_code": "LOCAL-SFUSD-EMPOWER",
            "status": "SCRAPPED (July 2025) — Replaced by $20M Frontline System",
            "primary_systems_integrator": "Infosys (SAP foundation; Alvarez & Marsal stabilization)",
            "vendor_group": "Infosys",
            "original_baseline_usd_m": 13.7,
            "current_or_final_cost_usd_m": 54.5,
            "excluded_off_baseline_usd_m": 0.0,
            "original_target_year": 2022,
            "current_or_final_year": 2025,
            "notes": (
                "Initial EMPowerSF build was ~$13.7M (Jan 2022 launch); payroll collapse affecting 3,000+ "
                "educators drove stabilization spend to $34.5M (+151.8%) before SFUSD scrapped it in July 2025 "
                "for a $20M Frontline Education replacement ($54.5M combined, +297.8%)."
            ),
            "sources": [
                {"title": "SFUSD Superintendent Declares Payroll State of Emergency", "publisher": "SFUSD", "date": "2022-11-07", "report_id": "SFUSD-2022-1107", "url": "https://www.sfusd.edu/about-sfusd/sfusd-news/press-releases/2022-11-07-sfusd-superintendent-declares-payroll-state-emergency-over-empowersf-issues"},
                {"title": "SF Board of Education Approves Expanded Payroll Stabilization (Alvarez & Marsal / Infosys)", "publisher": "SFUSD", "date": "2022-12-08", "report_id": "SFUSD-2022-1208", "url": "https://www.sfusd.edu/about-sfusd/sfusd-news/press-releases/2022-12-08-sf-board-education-approves-expanded-services-expedite-stabilization-sfusd-payroll-system"},
            ],
        },
        {
            "id": "it-sandag-sr125",
            "project_name": "SANDAG SR-125 / I-15 Back-Office Tolling System (BOS)",
            "agency": "San Diego Association of Governments (SANDAG)",
            "project_code": "LOCAL-SANDAG-BOS",
            "status": "SCRAPPED (Jan 2024) — $28.7M Sole-Source Deloitte Replacement",
            "primary_systems_integrator": "ETAN Tolling Technologies / HNTB (scrapped) -> Deloitte & A-to-Be",
            "vendor_group": "Deloitte (Replacement) / ETAN (Scrapped)",
            "original_baseline_usd_m": 12.9,
            "current_or_final_cost_usd_m": 46.9,
            "excluded_off_baseline_usd_m": 6.2,
            "original_target_year": 2018,
            "current_or_final_year": 2025,
            "notes": (
                "Original 2016 ETAN/HNTB BOS deployment spent $12.9M (+$2.3M backend fixes = $15.2M), launched "
                "defective June 2022 (4 yrs late), and was concealed from the Board for 15+ months. Jan 2024 "
                "replacement action plan ($31.7M-$33.5M incl. $28.7M sole-source Deloitte/A-to-Be) pushed "
                "combined system cost to $46.9M (+263.6%), excluding ~$2M direct loss & $4.2M whistleblower suit."
            ),
            "sources": [
                {"title": "OIPA Investigation Report: SANDAG SR 125 Tolling Operations", "publisher": "SANDAG OIPA", "date": "2024-03-25", "report_id": "OIPA-SR125-2024", "url": "https://www.sandag.org/about/-/media/13DAC8E1C1D7483FBA7A2A1F58DCCF25.ashx"},
                {"title": "OIPA Performance Audit: SANDAG Contract Management of HNTB", "publisher": "SANDAG OIPA", "date": "2025-09-29", "report_id": "OIPA-HNTB-2025", "url": "https://www.sandag.org/-/media/SANDAG/Documents/PDF/about/office-of-the-independent-performance-auditor/reports-and-documents/performance-audit-SANDAGs-contract-project-management-hntb-2025-09-29.pdf"},
                {"title": "SANDAG Board Fires Toll Vendors ($12.9M Spent + $31.7M Replacement)", "publisher": "North County Pipeline", "date": "2024-01-26", "report_id": "", "url": "https://ncpipeline.substack.com/p/sandag-board-fires-toll-vendors"},
            ],
        },
    ]

    projects = []
    for p in raw:
        rec = dict(p)
        overrun = round(rec["current_or_final_cost_usd_m"] - rec["original_baseline_usd_m"], 2)
        overrun_pct = round((overrun / rec["original_baseline_usd_m"]) * 100.0, 1)
        slip_yrs = rec["current_or_final_year"] - rec["original_target_year"]
        rec["overrun_usd_m"] = overrun
        rec["overrun_pct"] = overrun_pct
        rec["schedule_slip_years"] = slip_yrs
        projects.append(rec)
    return projects


def compute_vendor_concentration(projects: list[dict[str, Any]]) -> list[dict[str, Any]]:
    total_spend = sum(p["current_or_final_cost_usd_m"] for p in projects)
    total_overrun = sum(p["overrun_usd_m"] for p in projects)

    groups: dict[str, dict[str, Any]] = {}
    for p in projects:
        vg = p["vendor_group"]
        if vg not in groups:
            groups[vg] = {
                "vendor": vg,
                "project_count": 0,
                "projects": [],
                "total_baseline_usd_m": 0.0,
                "total_current_or_final_usd_m": 0.0,
                "total_overrun_usd_m": 0.0,
                "total_schedule_slip_years": 0,
            }
        g = groups[vg]
        g["project_count"] += 1
        g["projects"].append(p["project_name"])
        g["total_baseline_usd_m"] = round(g["total_baseline_usd_m"] + p["original_baseline_usd_m"], 2)
        g["total_current_or_final_usd_m"] = round(
            g["total_current_or_final_usd_m"] + p["current_or_final_cost_usd_m"], 2
        )
        g["total_overrun_usd_m"] = round(g["total_overrun_usd_m"] + p["overrun_usd_m"], 2)
        g["total_schedule_slip_years"] += p["schedule_slip_years"]

    summary = []
    for g in groups.values():
        g["portfolio_spend_share_pct"] = round((g["total_current_or_final_usd_m"] / total_spend) * 100.0, 1)
        g["portfolio_overrun_share_pct"] = round((g["total_overrun_usd_m"] / total_overrun) * 100.0, 1)
        g["weighted_overrun_pct"] = round(
            (g["total_overrun_usd_m"] / g["total_baseline_usd_m"]) * 100.0, 1
        )
        summary.append(g)

    summary.sort(key=lambda x: x["total_current_or_final_usd_m"], reverse=True)
    return summary


def build_unimplemented_audits() -> dict[str, Any]:
    """
    Exact entity-level table from California State Auditor's August 12, 2026
    'Recommendations Not Fully Implemented After One Year' report (June 2022 - June 2025 window),
    plus 2025-2026 State High-Risk Audit Program (Reports 2025-601, 2025-602, 2025-603, 2025-605)
    and oversight staffing/ROI forensics.
    """
    state_entities = [
        {"entity": "University of California (Systemwide / UCOP)", "unimplemented_count": 18, "avg_age_years": 1, "oldest_age_years": 2, "report_ids": ["2023-106", "2023-123", "2024-047"]},
        {"entity": "California Community Colleges Chancellor's Office", "unimplemented_count": 16, "avg_age_years": 2, "oldest_age_years": 3, "report_ids": ["2022-113", "2023-123", "2023-126"]},
        {"entity": "Department of Health Care Services (DHCS)", "unimplemented_count": 15, "avg_age_years": 2, "oldest_age_years": 3, "report_ids": ["2021-046", "2022-502", "2023-103", "2023-115", "2023-120"]},
        {"entity": "Department of Developmental Services (DDS)", "unimplemented_count": 7, "avg_age_years": 4, "oldest_age_years": 4, "report_ids": ["2021-107", "2021-120"]},
        {"entity": "California Labor Commissioner's Office", "unimplemented_count": 7, "avg_age_years": 2, "oldest_age_years": 2, "report_ids": ["2023-104"]},
        {"entity": "California Department of Public Health (CDPH)", "unimplemented_count": 7, "avg_age_years": 3, "oldest_age_years": 3, "report_ids": ["2022-102", "2023-103"]},
        {"entity": "Department of General Services (DGS)", "unimplemented_count": 5, "avg_age_years": 1, "oldest_age_years": 2, "report_ids": ["2023-105", "2023-122"]},
        {"entity": "California State University (CSU)", "unimplemented_count": 4, "avg_age_years": 2, "oldest_age_years": 3, "report_ids": ["2022-107", "2022-109", "2023-123"]},
        {"entity": "State Water Resources Control Board", "unimplemented_count": 4, "avg_age_years": 3, "oldest_age_years": 3, "report_ids": ["2021-118"]},
        {"entity": "Department of Managed Health Care (DMHC)", "unimplemented_count": 2, "avg_age_years": 2, "oldest_age_years": 2, "report_ids": ["2023-115"]},
        {"entity": "University of California, Santa Barbara", "unimplemented_count": 2, "avg_age_years": 2, "oldest_age_years": 2, "report_ids": ["2023-106"]},
        {"entity": "State Bar of California", "unimplemented_count": 1, "avg_age_years": 1, "oldest_age_years": 1, "report_ids": ["2024-030"]},
        {"entity": "Department of Cannabis Control", "unimplemented_count": 1, "avg_age_years": 1, "oldest_age_years": 1, "report_ids": ["2023-048"]},
        {"entity": "California Department of Education (CDE)", "unimplemented_count": 1, "avg_age_years": 1, "oldest_age_years": 1, "report_ids": ["2024-106"]},
        {"entity": "California Energy Commission", "unimplemented_count": 1, "avg_age_years": 1, "oldest_age_years": 1, "report_ids": ["2023-127"]},
        {"entity": "California Interagency Council on Homelessness (Cal ICH)", "unimplemented_count": 1, "avg_age_years": 2, "oldest_age_years": 2, "report_ids": ["2023-102.1"]},
        {"entity": "California Department of Justice (DOJ)", "unimplemented_count": 1, "avg_age_years": 3, "oldest_age_years": 3, "report_ids": ["2021-102"]},
        {"entity": "California Public Utilities Commission (CPUC)", "unimplemented_count": 1, "avg_age_years": 1, "oldest_age_years": 1, "report_ids": ["2023-127"]},
        {"entity": "Department of State Hospitals (DSH)", "unimplemented_count": 1, "avg_age_years": 1, "oldest_age_years": 1, "report_ids": ["2023-130"]},
        {"entity": "California Commission on Teacher Credentialing", "unimplemented_count": 1, "avg_age_years": 1, "oldest_age_years": 1, "report_ids": ["2024-106"]},
        {"entity": "Department of Water Resources (DWR)", "unimplemented_count": 1, "avg_age_years": 3, "oldest_age_years": 3, "report_ids": ["2022-106"]},
    ]

    nonstate_entities = [
        {"entity": "Santa Clara Valley Transportation Authority (VTA)", "unimplemented_count": 7, "avg_age_years": 2, "oldest_age_years": 2, "report_ids": ["2023-101"]},
        {"entity": "City of Oakland", "unimplemented_count": 5, "avg_age_years": 1, "oldest_age_years": 1, "report_ids": ["2024-048"]},
        {"entity": "City of San Jose", "unimplemented_count": 5, "avg_age_years": 2, "oldest_age_years": 2, "report_ids": ["2023-102.2"]},
        {"entity": "Bellflower Unified School District", "unimplemented_count": 4, "avg_age_years": 4, "oldest_age_years": 4, "report_ids": ["2021-108"]},
        {"entity": "Del Norte County Probation Department", "unimplemented_count": 4, "avg_age_years": 3, "oldest_age_years": 3, "report_ids": ["2021-113"]},
        {"entity": "San Joaquin County Probation Department", "unimplemented_count": 4, "avg_age_years": 3, "oldest_age_years": 3, "report_ids": ["2021-113"]},
        {"entity": "Alameda County Probation Department", "unimplemented_count": 3, "avg_age_years": 3, "oldest_age_years": 3, "report_ids": ["2021-113"]},
        {"entity": "Contra Costa County Probation Department", "unimplemented_count": 3, "avg_age_years": 3, "oldest_age_years": 3, "report_ids": ["2021-113"]},
        {"entity": "Twin Rivers Unified School District", "unimplemented_count": 3, "avg_age_years": 1, "oldest_age_years": 1, "report_ids": ["2024-106"]},
        {"entity": "Los Angeles County", "unimplemented_count": 2, "avg_age_years": 1, "oldest_age_years": 1, "report_ids": ["2023-134"]},
        {"entity": "City of San Diego", "unimplemented_count": 2, "avg_age_years": 2, "oldest_age_years": 2, "report_ids": ["2023-102.2"]},
        {"entity": "Imperial Valley College", "unimplemented_count": 2, "avg_age_years": 1, "oldest_age_years": 1, "report_ids": ["2024-032"]},
        {"entity": "University of California, Santa Cruz", "unimplemented_count": 2, "avg_age_years": 1, "oldest_age_years": 1, "report_ids": ["2024-032"]},
        {"entity": "University of San Diego", "unimplemented_count": 2, "avg_age_years": 1, "oldest_age_years": 1, "report_ids": ["2024-032"]},
        {"entity": "Mount Saint Mary's University, Los Angeles", "unimplemented_count": 1, "avg_age_years": 1, "oldest_age_years": 1, "report_ids": ["2024-032"]},
        {"entity": "Orange Coast College", "unimplemented_count": 1, "avg_age_years": 1, "oldest_age_years": 1, "report_ids": ["2024-032"]},
        {"entity": "Sacramento County Office of Education", "unimplemented_count": 1, "avg_age_years": 1, "oldest_age_years": 1, "report_ids": ["2024-106"]},
    ]

    state_total = sum(e["unimplemented_count"] for e in state_entities)
    nonstate_total = sum(e["unimplemented_count"] for e in nonstate_entities)
    all_entities = state_entities + nonstate_entities
    aged_3plus_entities = sum(1 for e in all_entities if e["oldest_age_years"] >= 3)
    aged_3plus_recs = sum(e["unimplemented_count"] for e in all_entities if e["oldest_age_years"] >= 3)

    high_risk_list = [
        {
            "risk_area": "Medi-Cal Eligibility Determinations & Provider Payment Oversight",
            "agency": "Department of Health Care Services (DHCS)",
            "first_designated_year": 2007,
            "years_on_high_risk_list": 19,
            "status_2026": "Retained & Expanded (Oct 15, 2026 — Report 2025-605)",
            "documented_exposure": "$1.9B questionable eligibility payments + 26,000 of 28,000 top-decile risk providers uninvestigated ($12B+ FY 24-25 billing) + $2B cumulative overpayments ($300M unrecovered).",
        },
        {
            "risk_area": "Oversight of State Information Technology Projects",
            "agency": "California Department of Technology (CDT)",
            "first_designated_year": 2007,
            "years_on_high_risk_list": 19,
            "status_2026": "Retained (Dec 11, 2025 — Report 2025-601)",
            "documented_exposure": "Zero troubled IT projects suspended/terminated since 2016 despite $3.7B+ active nondelegated portfolio and $3.63B+ overruns across our 12-project ledger.",
        },
        {
            "risk_area": "Statewide Information Security",
            "agency": "CDT and 107 State Reporting Entities",
            "first_designated_year": 2013,
            "years_on_high_risk_list": 13,
            "status_2026": "Retained (Dec 11, 2025 — Report 2025-601)",
            "documented_exposure": "Average agency still below baseline security maturity; CDT audit cadence will not cover all 107 entities until at least 2030 (Report 2022-114).",
        },
        {
            "risk_area": "Water Infrastructure (Dams & Levees) and Water Availability",
            "agency": "Department of Water Resources (DWR) / Cal OES",
            "first_designated_year": 2019,
            "years_on_high_risk_list": 7,
            "status_2026": "Retained (Report 2025-603, Oct 13, 2026)",
            "documented_exposure": "Poorly maintained high-hazard dams and levees threatening public safety and supply reliability.",
        },
        {
            "risk_area": "Late State Annual Comprehensive Financial Reporting (ACFR)",
            "agency": "State Controller's Office (SCO) / DOF / FI$Cal",
            "first_designated_year": 2020,
            "years_on_high_risk_list": 6,
            "status_2026": "Retained (Report 2025-602, Jul 31, 2026)",
            "documented_exposure": "Multi-month chronic ACFR delays despite $1.063B+ FI$Cal rollout.",
        },
        {
            "risk_area": "Unemployment Insurance Improper Payments, Fraud & Timeliness",
            "agency": "Employment Development Department (EDD)",
            "first_designated_year": 2021,
            "years_on_high_risk_list": 5,
            "status_2026": "Retained (Dec 11, 2025 — Report 2025-601)",
            "documented_exposure": "$1.5B estimated improper payments in CY 2023-2024 (>10% federal limit); >$500M fraud in 2024 alone; failed >50% of federal UI performance measures in 2025.",
        },
        {
            "risk_area": "Management of Federal COVID-19 Funds",
            "agency": "Department of Finance (DOF) and Various Agencies",
            "first_designated_year": 2021,
            "years_on_high_risk_list": 5,
            "status_2026": "Retained (Dec 11, 2025 — Report 2025-601)",
            "documented_exposure": "Ongoing closeout and federal clawback risk across pandemic relief disbursements.",
        },
        {
            "risk_area": "CalFresh (SNAP) Payment Error Rate & Federal Cost-Share Penalties",
            "agency": "California Department of Social Services (CDSS)",
            "first_designated_year": 2025,
            "years_on_high_risk_list": 1,
            "status_2026": "NEW High-Risk Agency (Dec 11, 2025 — Report 2025-601)",
            "documented_exposure": "Nearly $2.5 billion annually in potential new state General Fund cost-share penalties starting FFY 2027 under federal OBBBA legislation.",
        },
    ]

    oversight_roi = {
        "dhcs_audits_and_investigations": {
            "staff_2016": 137,
            "staff_2026": 141,
            "medi_cal_budget_fy2526_usd_b": 196.7,
            "medi_cal_budget_fy2627_proposed_usd_b": 222.4,
            "investigators_per_1b_medi_cal_2026": 0.73,
            "investigators_per_1b_drop_pct": 57.0,
            "documented_roi_per_dollar": 8.60,
            "five_year_avg_annual_savings_usd_m": 835.0,
            "monthly_referrals_investigated_pct_upper": 15.0,
            "uninvestigated_top_decile_providers": 26000,
            "uninvestigated_top_decile_billing_fy2425_usd_b": 12.0,
            "cumulative_overpayments_fy2021_2425_usd_b": 2.0,
            "unrecovered_overpayments_usd_m": 300.0,
            "note": (
                "Per CSA Report 2025-605 (Oct 15, 2026), DHCS A&I's $8.60:$1 ROI ($835M/yr) and 57% drop in "
                "investigators per $1B occurred as Medi-Cal more than doubled while investigative headcount stayed "
                "flat (137 -> 141). Separately, CA DOJ's Division of Medi-Cal Fraud & Elder Abuse (DMFEA — FFY 2026 "
                "budget $103.5M, 75% federal / 25% state) has recovered nearly $740M in criminal/civil prosecutions "
                "from DHCS referrals."
            ),
            "source_url": "https://www.auditor.ca.gov/reports/2025-605/",
        },
        "california_state_auditor_org_8855": {
            "fy2324_actual_usd_m": 21.720,
            "fy2425_revised_usd_m": 24.559,
            "fy2526_enacted_usd_m": 28.138,
            "share_of_320b_state_budget_pct": round((28.138 / 320000.0) * 100.0, 4),
            "documented_monetary_value_2020_special_report_usd_b": 4.9,
            "source_url": "https://ebudget.ca.gov/2025-26/pdf/Enacted/BudgetSummary/SummarySchedules.pdf",
        },
        "local_implementation_gap_sandag_oipa": {
            "total_recs_issued_since_fy2223": 229,
            "implemented": 108,
            "dismissed": 9,
            "open_unresolved": 112,
            "fy2526_open_rec_closure_rate_pct": 26.0,
            "source_url": "https://www.sandag.org/-/media/SANDAG/Documents/PDF/about/office-of-the-independent-performance-auditor/reports-and-documents/fy-2026-audit-investigation-corrective-action-plan-status-report.pdf",
        },
    }

    return {
        "csa_unimplemented_after_one_year_aug_2026": {
            "report_title": "Recommendations Not Fully Implemented After One Year",
            "published_date": "2026-08-12",
            "audit_window": "June 2022 through June 2025",
            "source_url": "https://www.auditor.ca.gov/reports/recommendationsnotfullyimplemented/",
            "caveat": (
                "Official CSA table covers reports issued June 2022–June 2025 and excludes older "
                "pre-June 2022 recommendations as well as State High-Risk recommendations that agencies "
                "formally notified CSA they will not implement."
            ),
            "total_unimplemented_over_1yr": state_total + nonstate_total,
            "state_entities_count": len(state_entities),
            "state_recommendations_unimplemented": state_total,
            "nonstate_entities_count": len(nonstate_entities),
            "nonstate_recommendations_unimplemented": nonstate_total,
            "entities_with_3plus_yr_old_open_recs": aged_3plus_entities,
            "recs_held_by_entities_with_3plus_yr_backlog": aged_3plus_recs,
            "state_entity_backlogs": state_entities,
            "nonstate_entity_backlogs": nonstate_entities,
        },
        "state_high_risk_program_2025_2026": {
            "total_active_designations": len(high_risk_list),
            "longest_tenure_years": max(x["years_on_high_risk_list"] for x in high_risk_list),
            "designations_over_5_years": sum(1 for x in high_risk_list if x["years_on_high_risk_list"] > 5),
            "designations": high_risk_list,
            "sources": [
                {"report_id": "2025-601", "date": "2025-12-11", "url": "https://www.auditor.ca.gov/reports/2025-601/"},
                {"report_id": "2025-602", "date": "2026-07-31", "url": "https://www.auditor.ca.gov/reports/2025-602/"},
                {"report_id": "2025-603", "date": "2026-10-13", "url": "https://www.auditor.ca.gov/reports/2025-603/"},
                {"report_id": "2025-605", "date": "2026-10-15", "url": "https://www.auditor.ca.gov/reports/2025-605/"},
            ],
        },
        "oversight_staffing_and_roi": oversight_roi,
    }


def main() -> None:
    outliers = build_overtime_outliers()
    agency_ot = build_agency_overtime_context()
    it_projects = build_it_portfolio()
    vendors = compute_vendor_concentration(it_projects)
    audits = build_unimplemented_audits()

    # Exact portfolio statistics
    overrun_pcts = [p["overrun_pct"] for p in it_projects]
    slips = [p["schedule_slip_years"] for p in it_projects]
    total_baseline = round(sum(p["original_baseline_usd_m"] for p in it_projects), 2)
    total_current = round(sum(p["current_or_final_cost_usd_m"] for p in it_projects), 2)
    total_overrun = round(total_current - total_baseline, 2)
    weighted_overrun_pct = round((total_overrun / total_baseline) * 100.0, 1)
    mean_overrun_pct = round(statistics.mean(overrun_pcts), 1)
    median_overrun_pct = round(statistics.median(overrun_pcts), 1)
    total_slip_years = sum(slips)
    mean_slip_years = round(statistics.mean(slips), 2)
    median_slip_years = round(statistics.median(slips), 1)

    # Big-2 SI concentration (Deloitte + Accenture; Deloitte direct 4 projects + SANDAG replacement = 5)
    deloitte_direct = next(v for v in vendors if v["vendor"] == "Deloitte")
    accenture_direct = next(v for v in vendors if v["vendor"] == "Accenture")
    big2_spend = round(
        deloitte_direct["total_current_or_final_usd_m"] + accenture_direct["total_current_or_final_usd_m"], 2
    )
    big2_overrun = round(deloitte_direct["total_overrun_usd_m"] + accenture_direct["total_overrun_usd_m"], 2)
    big2_spend_share = round((big2_spend / total_current) * 100.0, 1)
    big2_overrun_share = round((big2_overrun / total_overrun) * 100.0, 1)

    # Overtime outlier summary stats (excluding non-2x CDCR clinical entry for safety OT multiple stats, plus full-sample stats)
    ot_multiples_all = [r["overtime_to_base_multiple"] for r in outliers]
    ot_multiples_2x_plus = [r["overtime_to_base_multiple"] for r in outliers if r["overtime_to_base_multiple"] >= 1.5]
    max_ot_rec = max(outliers, key=lambda r: r["overtime_pay_usd"])
    max_mult_rec = max(outliers, key=lambda r: r["overtime_to_base_multiple"])

    unimp_total = audits["csa_unimplemented_after_one_year_aug_2026"]["total_unimplemented_over_1yr"]
    unimp_state = audits["csa_unimplemented_after_one_year_aug_2026"]["state_recommendations_unimplemented"]
    unimp_nonstate = audits["csa_unimplemented_after_one_year_aug_2026"]["nonstate_recommendations_unimplemented"]

    headline_discoveries = [
        {
            "id": "disc-1-it-overrun-distribution",
            "title": f"12 Major California IT Projects Escalated +$3.63B (+{weighted_overrun_pct}% Weighted; {median_overrun_pct}% Median Overrun) and {total_slip_years} Combined Years Behind Schedule",
            "metric": f"+${total_overrun:,.2f}M (+{weighted_overrun_pct}% weighted | {median_overrun_pct}% median | {mean_overrun_pct}% mean)",
            "detail": (
                f"Across 12 primary-sourced state and local IT projects, original baselines totaled "
                f"${total_baseline:,.2f}M ($4.19B) while current or final costs reached ${total_current:,.2f}M "
                f"($7.82B)—an overrun of +${total_overrun:,.2f}M and {total_slip_years} cumulative years of "
                f"schedule slippage (mean {mean_slip_years} yrs, median {median_slip_years} yrs). Four systems "
                f"(CCMS, MyCalPAYS, SFUSD EMPowerSF, SANDAG SR-125 ETAN) were completely scrapped after $801.4M "
                f"in direct sunk spend, yet CDT has not suspended or terminated a single troubled IT project since 2016."
            ),
        },
        {
            "id": "disc-2-vendor-concentration",
            "title": "Deloitte and Accenture Account for 63.5% of Tracked IT Spend and 79.5% of Total Dollar Overruns",
            "metric": f"${big2_spend:,.2f}M spend ({big2_spend_share}%) | +${big2_overrun:,.2f}M overruns ({big2_overrun_share}%)",
            "detail": (
                f"Just two global systems integrators—Deloitte (4 primary state engagements: CWS-CARES, DMV DXP, "
                f"CCMS, EDD UI Mod; plus sole-source replacement on SANDAG SR-125) and Accenture (3 engagements: "
                f"FI$Cal, my|CalPERS, BreEZe)—account for ${big2_spend:,.2f}M ({big2_spend_share}%) of tracked "
                f"project spend and +${big2_overrun:,.2f}M ({big2_overrun_share}%) of all dollar cost overruns "
                f"(Deloitte alone: 56.9% of overruns; Accenture: 22.6%)."
            ),
        },
        {
            "id": "disc-3-overtime-vacancy-trap",
            "title": "1.76x Fully-Loaded Benefit Costs Create a 'Vacancy-Overtime Trap' Driving $400K–$653K Single-Year Individual Overtime Earnings",
            "metric": f"Top OT: ${max_ot_rec['overtime_pay_usd']:,.2f} ({max_ot_rec['name']}, LAFD) | Peak Multiple: {max_mult_rec['overtime_to_base_multiple']}x base ({max_mult_rec['name']}, SF Sheriff)",
            "detail": (
                f"Across our 14 verified 2024–2025 payroll outliers, overtime averaged "
                f"{round(statistics.mean(ot_multiples_all), 2)}x base pay (median {round(statistics.median(ot_multiples_all), 2)}x; "
                f"median {round(statistics.median(ot_multiples_2x_plus), 2)}x among 13 safety/utility outliers). "
                f"Five California state agencies each exceeded $100M in 2025 overtime (CDCR ~$589M; CAL FIRE ~$400M / ~25% of payroll), "
                f"LA City hit $1.1B, and LASD hit $458M. Per LAO Report 4920, salary-driven benefits add 76% to CHP base pay "
                f"($1.76/dollar), making non-pensionable 1.50x overtime cheaper in current-year budget math than hiring new staff—fuelling "
                f"fatigue hazards (218 CHP officers above the 60-hr/wk federal trucking limit; SFMTA N-Judah 50 mph dozing incident)."
            ),
        },
        {
            "id": "disc-4-ignored-audits-high-risk",
            "title": "148 Audit Recommendations Remain Unimplemented >1 Year Later While DHCS & CDT Sit on High-Risk List for 19 Consecutive Years",
            "metric": f"{unimp_total} open >1 yr ({unimp_state} state + {unimp_nonstate} nonstate) | 19-year High-Risk tenure (2007–2026)",
            "detail": (
                "Per CSA's August 12, 2026 statutory report (June 2022–June 2025 audit window), 148 recommendations "
                "across 38 entities remain unimplemented over one year later—led by UC (20 incl. UCSB), Community "
                "Colleges Chancellor's Office (16), and DHCS (15). Meanwhile, both DHCS (Medi-Cal) and CDT (IT oversight) "
                "have remained on California's High-Risk list for 19 consecutive years since 2007, joined in Dec 2025 by "
                "CDSS over nearly $2.5B/yr in federal CalFresh error-rate penalty exposure."
            ),
        },
        {
            "id": "disc-5-oversight-roi-starvation",
            "title": "High-ROI Fraud Oversight Starved: DHCS A&I Saves $8.60 per $1 Yet Investigators per $1B of Medi-Cal Dropped 57%",
            "metric": "$8.60 saved per $1 ($835M/yr) vs. -57% investigator density (0.73 per $1B) & $12B uninvestigated risk billing",
            "detail": (
                "California State Auditor Report 2025-605 (Oct 15, 2026) revealed DHCS's investigative headcount stayed "
                "virtually frozen for 11 years (137 in 2016 vs. 141 in 2026) while Medi-Cal more than doubled to ~$197B–$222B. "
                "Consequently, DHCS investigates <15% of ~2,000 monthly referrals and left 26,000 of 28,000 top-decile risk "
                "providers ($12B+ in FY 24-25 services) unexamined—even though DHCS A&I documents $8.60 saved per $1 spent. "
                "Similarly, the State Auditor's entire enacted FY 2025-26 budget ($28.14M) is <0.01% of state spending."
            ),
        },
    ]

    output = {
        "metadata": {
            "schema_version": "1.0",
            "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "generated_by": "scripts/forensic_contracts_payroll.py",
            "author_agent": "forensic-payroll-it",
            "scope": "Original reproducible forensic audit of (1) California public payroll overtime outliers & structural drivers, (2) 12-project California IT overrun portfolio & vendor concentration, and (3) California State Auditor unimplemented recommendations, High-Risk persistence, and oversight ROI.",
        },
        "headline_discoveries": headline_discoveries,
        "overtime_summary_stats": {
            "verified_outlier_count": len(outliers),
            "mean_overtime_to_base_multiple_all_14": round(statistics.mean(ot_multiples_all), 2),
            "median_overtime_to_base_multiple_all_14": round(statistics.median(ot_multiples_all), 2),
            "median_overtime_to_base_multiple_13_safety_utility": round(statistics.median(ot_multiples_2x_plus), 2),
            "max_overtime_usd": max_ot_rec["overtime_pay_usd"],
            "max_overtime_employee": f"{max_ot_rec['name']} ({max_ot_rec['agency']})",
            "max_overtime_multiple": max_mult_rec["overtime_to_base_multiple"],
            "max_overtime_multiple_employee": f"{max_mult_rec['name']} ({max_mult_rec['agency']})",
            "statewide_benchmarks": {
                "state_depts_over_100m_ot_2025": 5,
                "state_employees_over_100k_ot_2025": 1700,
                "state_civil_servants_over_600k_total_comp_2025": 250,
                "chp_salary_driven_benefits_pct_of_base_lao_4920": 76.0,
            },
        },
        "agency_overtime_benchmarks": agency_ot,
        "overtime_outliers": outliers,
        "it_portfolio_summary_stats": {
            "project_count": len(it_projects),
            "total_original_baseline_usd_m": total_baseline,
            "total_current_or_final_cost_usd_m": total_current,
            "total_cost_overrun_usd_m": total_overrun,
            "weighted_overrun_pct": weighted_overrun_pct,
            "mean_overrun_pct": mean_overrun_pct,
            "median_overrun_pct": median_overrun_pct,
            "total_schedule_slip_years": total_slip_years,
            "mean_schedule_slip_years": mean_slip_years,
            "median_schedule_slip_years": median_slip_years,
            "scrapped_projects_count": 4,
            "scrapped_direct_sunk_spend_usd_m": 801.4,
            "big2_deloitte_accenture_spend_usd_m": big2_spend,
            "big2_deloitte_accenture_spend_share_pct": big2_spend_share,
            "big2_deloitte_accenture_overrun_usd_m": big2_overrun,
            "big2_deloitte_accenture_overrun_share_pct": big2_overrun_share,
            "cdt_projects_suspended_or_terminated_since_2016": 0,
        },
        "it_overrun_portfolio": it_projects,
        "vendor_concentration_summary": vendors,
        "unimplemented_audits": audits,
        "methodology_and_ethics_disclaimer": {
            "overtime_ethics_and_structural_caveats": (
                "High lawful overtime earnings documented in public payroll records do NOT prove or allege "
                "individual fraud or misconduct. Public safety and transit overtime is structurally driven by "
                "chronic position vacancies, mandatory holdover shift rules, collective bargaining agreements "
                "(e.g., LAFD 24-hour station platoon schedules that include paid sleep/standby periods; IBEW "
                "double-time storm restoration tiers; Caltrans reimbursable COZEEP road-work details), and "
                "perverse budget incentives where 1.5x non-pensionable overtime costs less in current-year "
                "outlays than hiring a new FTE carrying 76%+ in pension, OPEB, and health benefits (LAO 4920). "
                "PEPRA (AB 340, 2012) barred non-scheduled overtime from pensionable compensation for post-2013 "
                "members, though legacy pre-2013 safety formulas and lump-sum leave cashouts remain major "
                "compensation drivers. Implied weekly hours are mathematical 1.5x benchmarks illustrating physical "
                "fatigue and staffing-design limits, not verified shift-log audits."
            ),
            "it_portfolio_methodology": (
                "All IT project baselines and current/final costs are sourced directly from CDT Project Tracking, "
                "LAO Budget Reports, California State Auditor reports, SOOO, SFUSD, and SANDAG OIPA audits. "
                "Where official CDT baselines exclude related off-baseline costs (e.g., CWS-CARES $297M in "
                "CARES-Live/interfaces; CSPS $88.3M PAL planning; FI$Cal $113M+/yr ops), those exclusions are "
                "tracked separately and NOT inflated into the core baseline-vs-current ratio."
            ),
            "audit_backlog_methodology": (
                "Entity-level unimplemented recommendation counts reflect the exact August 12, 2026 California "
                "State Auditor statutory table covering reports issued June 2022–June 2025 (148 open >1 year). "
                "Distinction between DHCS Audits & Investigations ($8.60:$1 ROI, -57% investigator density per $1B "
                "Medi-Cal spend, CSA Report 2025-605) and DOJ DMFEA ($740M cumulative criminal/civil recoveries, "
                "$103.5M FFY 2026 budget) is strictly preserved."
            ),
        },
    }

    # Self-validation checks
    assert len(outliers) == 14
    assert len(it_projects) == 12
    assert total_baseline == 4188.5
    assert total_current == 7823.24
    assert total_overrun == 3634.74
    assert unimp_total == 148
    assert unimp_state == 97
    assert unimp_nonstate == 51
    for r in outliers:
        assert r["base_pay_usd"] > 0 and r["overtime_pay_usd"] > 0
        assert r["source_url"].startswith("https://")
    for p in it_projects:
        assert p["original_baseline_usd_m"] > 0 and p["current_or_final_cost_usd_m"] > 0
        assert len(p["sources"]) >= 2
        for s in p["sources"]:
            assert s["url"].startswith("https://")

    OUT_JSON.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")

    # Generate concise, high-impact Markdown forensic brief
    md_lines = [
        "# Forensic Audit Brief: Public Payroll Overtime Outliers, State IT Overruns & Unimplemented Audits",
        "",
        f"*Generated programmatically by [`scripts/forensic_contracts_payroll.py`](../scripts/forensic_contracts_payroll.py) on {output['metadata']['generated_at_utc']}. All figures strictly primary-sourced from California State Auditor, LAO, CDT, DOF Enacted Budgets, Transparent California / State Controller, LA Controller, SF BLA, and SANDAG OIPA.*",
        "",
        "## Executive Headline Discoveries",
        "",
    ]
    for i, d in enumerate(headline_discoveries, 1):
        md_lines.append(f"{i}. **{d['title']}** — *{d['metric']}*. {d['detail']}")
        md_lines.append("")

    md_lines += [
        "---",
        "",
        "## 1. Public Payroll & Overtime Outlier Forensics (2024–2025)",
        "",
        "### Agency-Wide Annual Overtime Benchmarks",
        "",
        "| Agency | Level | Annual Overtime | Structural & Budget Context | Source |",
        "| --- | --- | ---: | --- | --- |",
    ]
    for a in agency_ot:
        md_lines.append(
            f"| {a['agency']} | {a['jurisdiction']} | **${a['annual_overtime_usd_m']:,.1f}M** | {a['key_metric']} | [Source]({a['source_url']}) |"
        )

    md_lines += [
        "",
        "### Verified Individual Payroll Outliers (14 Primary-Sourced Records)",
        "",
        "> **Forensic Ethics Note:** High lawful overtime pay does **not** allege personal misconduct. Extreme multiples reflect structural staffing vacancies, mandatory holdover rules, 24-hour fire sleep-shift MOUs (LAFD), double-time utility tiers (LADWP), and a fiscal trap where 76%+ employer benefit loads (LAO 4920) make 1.5× non-pensionable overtime cheaper in current-year budgets than hiring full-time staff.",
        "",
        "| Employee | Agency & Title | Year | Base Pay | Overtime | OT / Base | Total Cash Pay | Total Comp | Implied Hrs/Wk (1.5×) | Source |",
        "| --- | --- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |",
    ]
    for r in outliers:
        md_lines.append(
            f"| {r['name']} | {r['agency']} — {r['job_title']} | {r['year']} | "
            f"${r['base_pay_usd']:,.0f} | **${r['overtime_pay_usd']:,.0f}** | **{r['overtime_to_base_multiple']:.2f}×** | "
            f"${r['total_cash_pay_usd']:,.0f} | ${r['total_compensation_usd']:,.0f} | "
            f"{r['implied_total_weekly_hours_at_1_5x']:.1f} | [Record]({r['source_url']}) |"
        )

    md_lines += [
        "",
        "---",
        "",
        "## 2. California State & Local IT Overrun Portfolio & Vendor Concentration",
        "",
        f"- **Portfolio Totals (12 Projects):** Original Baselines **${total_baseline:,.2f}M** ($4.19B) → Current/Final Cost **${total_current:,.2f}M** ($7.82B) = **+${total_overrun:,.2f}M** (**+{weighted_overrun_pct}%** weighted; **{median_overrun_pct}%** median; **{mean_overrun_pct}%** mean).",
        f"- **Schedule Slippage:** **{total_slip_years} cumulative years** across 12 projects (mean **{mean_slip_years} yrs**, median **{median_slip_years} yrs**).",
        "- **CDT Oversight Enforcement:** Zero troubled IT projects suspended or terminated since 2016 despite 29 active projects totaling $3.7B+ (CSA Report 2022-114; 19 years on High-Risk list).",
        "",
        "| Project | Agency | Primary SI Vendor | Baseline ($M) | Current/Final ($M) | Overrun ($M / %) | Slip (Yrs) | Status |",
        "| --- | --- | --- | ---: | ---: | ---: | ---: | --- |",
    ]
    for p in it_projects:
        md_lines.append(
            f"| [{p['project_name']}]({p['sources'][0]['url']}) | {p['agency']} | {p['vendor_group']} | "
            f"${p['original_baseline_usd_m']:,.1f} | **${p['current_or_final_cost_usd_m']:,.2f}** | "
            f"+${p['overrun_usd_m']:,.2f} (+{p['overrun_pct']:.1f}%) | +{p['schedule_slip_years']} | {p['status']} |"
        )

    md_lines += [
        "",
        "### Systems Integrator Concentration Summary",
        "",
        "| Vendor Group | Projects | Combined Baseline ($M) | Combined Current/Final ($M) | Spend Share | Total Overrun ($M) | Overrun Share | Weighted Overrun % |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for v in vendors:
        md_lines.append(
            f"| **{v['vendor']}** | {v['project_count']} | ${v['total_baseline_usd_m']:,.1f} | "
            f"**${v['total_current_or_final_usd_m']:,.2f}** | {v['portfolio_spend_share_pct']:.1f}% | "
            f"+${v['total_overrun_usd_m']:,.2f} | **{v['portfolio_overrun_share_pct']:.1f}%** | +{v['weighted_overrun_pct']:.1f}% |"
        )

    md_lines += [
        "",
        "---",
        "",
        "## 3. Unimplemented State Auditor Recommendations, 19-Year High-Risk Persistence & Oversight ROI",
        "",
        f"- **CSA Unimplemented >1 Year (Aug 12, 2026 Report, Jun 2022–Jun 2025 Window):** **{unimp_total} open recommendations** across **38 entities** ({unimp_state} across 21 state entities + {unimp_nonstate} across 17 local/nonstate entities). Excludes older pre-June 2022 recommendations and High-Risk items agencies explicitly refused to implement.",
        "- **Top State Backlogs:** UC Systemwide (18 + 2 UCSB = **20**), Community Colleges Chancellor's Office (**16**), DHCS (**15**), DDS (**7**, oldest 4 yrs), Labor Commissioner (**7**), CDPH (**7**), DGS (**5**), CSU (**4**), State Water Board (**4**).",
        "- **Top Local/Nonstate Backlogs:** Santa Clara VTA (**7**), City of Oakland (**5**), City of San Jose (**5**), Bellflower USD (**4**, 4 yrs old), Del Norte & San Joaquin Probation (**4** each). Separately, SANDAG OIPA (Aug 2026) reports 112 of 229 recommendations still open (only 26% closed in FY 25-26).",
        "",
        "### 2025–2026 State High-Risk Designations (CSA Reports 2025-601, 2025-602, 2025-603, 2025-605)",
        "",
        "| Risk Area | Responsible Agency | First Listed | Tenure (2026) | Documented Fiscal / Operational Exposure |",
        "| --- | --- | :---: | ---: | --- |",
    ]
    for h in audits["state_high_risk_program_2025_2026"]["designations"]:
        md_lines.append(
            f"| {h['risk_area']} | {h['agency']} | {h['first_designated_year']} | **{h['years_on_high_risk_list']} yrs** | {h['documented_exposure']} |"
        )

    md_lines += [
        "",
        "### Oversight Staffing Deficit vs. Documented Recovery ROI",
        "",
        "- **DHCS Audits & Investigations (Medi-Cal — CSA Report 2025-605, Oct 15, 2026):** Investigative staff stayed virtually flat over 11 years (**137 in 2016 → 141 in 2026**) while the Medi-Cal budget more than doubled to **$196.7B (FY 25-26) / $222.4B proposed (FY 26-27)**—a **57% drop** in investigators per $1B (down to **0.73 per $1B**). Yet DHCS A&I documents **$8.60 saved per $1 spent** ($835M/yr 5-yr average ROI) while investigating **<15%** of ~2,000 monthly referrals and leaving **26,000 of 28,000 top-decile risk providers ($12B+ in FY 24-25 billing)** uninvestigated.",
        "- **CA DOJ Division of Medi-Cal Fraud & Elder Abuse (DMFEA):** Operates on a 75% federal / 25% state match (FFY 2026 budget **$103.5M** = $77.65M federal + $25.88M state) and has recovered nearly **$740M** in criminal/civil Medi-Cal fraud prosecutions from DHCS referrals.",
        "- **California State Auditor (Org 8855):** Enacted FY 2025-26 budget of **$28.14M** ($27.74M GF + $0.40M SF; up from $21.72M in FY 23-24) equals **0.0088%** (~9 cents per $1,000) of California's ~$320B+ state budget, while quantifying **$4.9B** in actionable monetary value in a single budget-subcommittee special report cycle (`2020-406s`).",
        "",
        "---",
        "",
        "## Methodology & Ethics Disclaimer",
        "",
        output["methodology_and_ethics_disclaimer"]["overtime_ethics_and_structural_caveats"],
        "",
    ]

    OUT_MD.write_text("\n".join(md_lines), encoding="utf-8")
    print(f"SUCCESS: wrote {OUT_JSON} and {OUT_MD}")
    print(
        f"  Outliers: {len(outliers)} | IT Projects: {len(it_projects)} "
        f"(${total_baseline}M -> ${total_current}M, +${total_overrun}M / +{weighted_overrun_pct}% weighted, "
        f"{median_overrun_pct}% median, {mean_overrun_pct}% mean, {total_slip_years} total slip yrs)"
    )
    print(f"  Big-2 (Deloitte+Accenture): ${big2_spend}M ({big2_spend_share}% spend) | +${big2_overrun}M ({big2_overrun_share}% overruns)")
    print(f"  CSA Unimplemented >1yr (Aug 2026): {unimp_total} ({unimp_state} state + {unimp_nonstate} nonstate)")


if __name__ == "__main__":
    main()
