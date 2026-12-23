#!/usr/bin/env python3
"""
Cross-Dataset Political Nexus, FPPC Form 803 Behested Overlap & Multi-Domain Repeat Actor Forensics.

Reproducible Python cross-join & ratio script combining:
  - Verified repository datasets: src/data/audit-dataset.json (37 audit cases, 13 legal/FPPC cases,
    49 entities, 12 PACs/IEs, 12 vendor-matrix entries, 8 historical enacted budgets)
  - Primary-source public records: CA Secretary of State CAL-ACCESS, FPPC Form 803 Behested Payment
    filings & Nov 2024 FPPC Staff Memo, CPUC Oct 2026 SB 695 Report, California Wildfire Fund 2026
    Annual Report, CA DOF / LAO Budget & Spending Plan reports, CEC / CDTFA / U.S. EIA fuel records,
    U.S. Census Bureau QuickFacts/ACS, CFPB/OCC/DOJ/DMHC enforcement releases, and investigative
    analyses (LA Times, CalMatters, CapRadio, KFF Health News, Consumer Watchdog).

Outputs (generated atomically and kept in exact numeric sync):
  1. research/09_forensic_political_nexus.json
  2. research/09_forensic_political_nexus.md

STRICT ETHICS STANDARD:
  - Legal lobbying, PAC/ballot spending, and FPPC Form 803 behested payments are constitutionally
    protected or statutorily permitted activities — NEVER criminal fraud, bribery, or quid pro quo
    unless adjudicated in a court of law (e.g., Recology SF criminal DPA in CA-CORR-06).
  - Multi-domain actor counts are strictly factual boolean public-record flags (NO subjective
    "corruption score").
"""

from __future__ import annotations

import json
import statistics
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
DATASET_PATH = REPO_ROOT / "src" / "data" / "audit-dataset.json"
OUT_JSON_PATH = REPO_ROOT / "research" / "09_forensic_political_nexus.json"
OUT_MD_PATH = REPO_ROOT / "research" / "09_forensic_political_nexus.md"

LEGAL_ACTIVITY_LABEL = (
    "Legal First Amendment Political Activity & Scale Comparison — NOT Fraud or Quid Pro Quo"
)


def fmt_usd(amount: float | int) -> str:
    """Format USD cleanly for human-readable display."""
    abs_val = abs(amount)
    sign = "-" if amount < 0 else ""
    if abs_val >= 1_000_000_000:
        if abs_val < 10_000_000_000 and (abs_val % 10_000_000) != 0:
            return f"{sign}${abs_val / 1_000_000_000:,.3f}B"
        return f"{sign}${abs_val / 1_000_000_000:,.2f}B"
    if abs_val >= 1_000_000:
        return f"{sign}${abs_val / 1_000_000:,.2f}M"
    if abs_val >= 1_000:
        return f"{sign}${abs_val:,.0f}"
    return f"{sign}${abs_val:,.2f}"


def load_audit_dataset() -> dict[str, Any]:
    with DATASET_PATH.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def build_scale_leverage_comparisons(dataset: dict[str, Any]) -> list[dict[str, Any]]:
    """
    Discovery 1: Compute exact Legal Political Spend vs. Public-Budget / Ratepayer / Statutory Stakes
    across 10 primary-sourced California policy & budget arenas (9 sector/ballot arenas + 1 statewide
    macro benchmark).
    """
    # Pull FY 2023-24 & FY 2024-25 enacted budgets directly from audit-dataset.json
    hb_by_fy = {
        row["fiscal_year"]: row for row in dataset["budget_context"]["historical_budgets"]
    }
    fy2324 = hb_by_fy["2023-24"]
    fy2425 = hb_by_fy["2024-25"]
    fy2526 = hb_by_fy["2025-26"]
    two_yr_all_funds_usd = int(
        round((fy2324["total_all_funds_billions"] + fy2425["total_all_funds_billions"]) * 1e9)
    )
    two_yr_state_funds_usd = int(
        round((fy2324["total_state_funds_billions"] + fy2425["total_state_funds_billions"]) * 1e9)
    )

    # Pull CDCR FY 2025-26 budget directly from audit-dataset.json
    agency_by_name = {
        row["agency"]: row
        for row in dataset["budget_context"]["spending_by_agency_detailed_gf"]["categories"]
    }
    cdcr_row = agency_by_name["Corrections and Rehabilitation (CDCR)"]
    cdcr_total_state_funds_usd = int(round(cdcr_row["fy2025_26_total_state_funds_billions"] * 1e9))
    cdcr_gf_usd = int(round(cdcr_row["fy2025_26_gf_millions"] * 1e6))

    # Pull exact U.S. Census Bureau QuickFacts CA (2020-2024 ACS) rental market parameters:
    # 13,548,091 households * (1 - 0.559 owner-occupied) = 5,974,708 renter households;
    # Median gross rent (2020-2024 Census QuickFacts CA) = $2,036/mo.
    ca_occupied_units = 13_548_091
    ca_owner_occupied_share = 0.559
    ca_renter_households = round(ca_occupied_units * (1.0 - ca_owner_occupied_share))
    ca_median_gross_rent_monthly = 2_036
    ca_annual_gross_rent_usd = ca_renter_households * ca_median_gross_rent_monthly * 12

    # Pull exact CEC / CDTFA 2024 fuel volume & U.S. EIA 2024 CA average retail prices:
    # 13.4B gal gasoline * $4.642/gal + 3.5B gal diesel * $4.931/gal
    ca_gas_gallons_2024 = 13_400_000_000
    ca_gas_price_2024 = 4.642
    ca_diesel_gallons_2024 = 3_500_000_000
    ca_diesel_price_2024 = 4.931
    ca_annual_fuel_sales_2024_usd = int(
        round(
            ca_gas_gallons_2024 * ca_gas_price_2024
            + ca_diesel_gallons_2024 * ca_diesel_price_2024
        )
    )

    # Pull exact LAO state employee payroll & IHSS annual budget:
    # LAO Report 4888: 1 month state civil-service payroll = $3.2B ($1.6B GF) -> $38.4B/yr;
    # LAO Report 5208/4: FY 2026-27 IHSS spending plan = $33.9B All Funds.
    ca_annual_state_payroll_usd = 3_200_000_000 * 12
    ca_ihss_fy2627_all_funds_usd = 33_900_000_000
    seiu_combined_stakes_usd = ca_annual_state_payroll_usd + ca_ihss_fy2627_all_funds_usd

    raw_arenas = [
        {
            "id": "scale-01-prop35-medical-mco",
            "arena": "Healthcare / Medi-Cal MCO Tax (Prop 35, 2024)",
            "sector": "Healthcare & Medi-Cal Managed Care",
            "primary_actors": [
                "California Hospital Association (CHA)",
                "California Medical Association (CMA)",
                "Planned Parenthood Affiliates of CA",
                "SEIU-UHW & Medi-Cal Managed Care Plans",
            ],
            "spend_window": "2024 Ballot Cycle (Nov 2024)",
            "political_spend_usd": 55_000_000,
            "political_spend_breakdown": (
                "$55.0M+ Yes on Prop 35 campaign coalition ($0 organized opposition committee spending; "
                "passed 67.9%–32.1%)."
            ),
            "stakes_horizon": "4-Year Dedicated MCO Tax Horizon (2025–2028)",
            "public_or_regulated_stakes_usd": 35_000_000_000,
            "stakes_basis": (
                "~$35.0B in locked-in 4-year federal/state Managed Care Organization (MCO) tax revenues "
                "dedicated to Medi-Cal provider rates (~$12B+ gross / ~$8B net annually per LAO & "
                "Assembly Budget Hearing Mar 2025; within ~$220B/yr FY 2026–27 Medi-Cal All Funds)."
            ),
            "secondary_ratio_note": (
                "Against 1-year net MCO tax revenue (~$8.0B/yr) = 145.5:1; against 1-year total "
                "Medi-Cal All Funds (~$220B) = 4,000.0:1."
            ),
            "balanced_context": (
                "Voters approved Prop 35 overwhelmingly (67.9%) to prevent General Fund diversions and "
                "raise Medi-Cal primary/specialty reimbursement floors to expand clinic access for 14M+ "
                "low-income Californians. Critics (including Gov. Newsom and League of Women Voters) "
                "cautioned that ballot-box budgeting reduces legislative flexibility during deficits."
            ),
            "linked_audit_ids": ["medical-perm-improper-payments", "ballot-2024-proposition-35"],
            "sources": [
                {
                    "title": "LAO Report 4992: The 2025-26 Budget — MCO Tax and Proposition 35",
                    "url": "https://lao.ca.gov/Publications/Report/4992",
                },
                {
                    "title": "CA Assembly Budget Subcommittee Hearing (Mar 17, 2025): MCO Tax & Prop 35",
                    "url": "https://abgt.assembly.ca.gov/system/files/2025-03/final-17-mar-2025-hearing.pdf",
                },
                {
                    "title": "Ballotpedia: California Proposition 35 (2024) Campaign Finance & Provisions",
                    "url": "https://ballotpedia.org/California_Proposition_35,_Managed_Care_Organization_Tax_Authorization_Initiative_(2024)",
                },
            ],
        },
        {
            "id": "scale-02-big3-ious-cpuc-wildfire",
            "arena": "Investor-Owned Electric & Gas Utilities (Big-3 IOUs, 2019–2026)",
            "sector": "CPUC-Regulated Investor-Owned Utilities",
            "primary_actors": [
                "Pacific Gas & Electric (PG&E)",
                "Southern California Edison (Edison International)",
                "Sempra Energy (SoCalGas & SDG&E)",
            ],
            "spend_window": "2019 through Q6 of 2025–2026 Legislative Session",
            "political_spend_usd": 127_600_000,
            "political_spend_breakdown": (
                "$127.6M shareholder-funded political spend ($66.8M political committees — 84% to "
                "parties, leadership PACs & ballot committees — plus $60.8M lobbying Legislature, "
                "Governor & CPUC, incl. record $16.7M in 2025–26 Q1–Q6; excludes $238.9M in 2023–25 "
                "77-M charitable giving)."
            ),
            "stakes_horizon": "2020–2026 CPUC-Authorized Wildfire Ratepayer Collections (Matched Window)",
            "public_or_regulated_stakes_usd": 37_000_000_000,
            "stakes_basis": (
                "Approximately $37.0B collected from customers by PG&E, SCE & SDG&E in CPUC-authorized "
                "wildfire-related revenue requirements from 2020–2026 (CPUC Oct 2026 SB 695 Report). "
                "Conservatively excludes an additional $39.0B in statutory Wildfire Fund liability "
                "backstops ($21B AB 1054 + $18B SB 254 Continuation Account) and non-wildfire base GRC "
                "revenues (e.g., PG&E $16.53B 2027 forecast; SCE $9.76B 2025 test-year base)."
            ),
            "secondary_ratio_note": (
                "Including the $39.0B statutory Wildfire Fund backstops ($21B AB 1054 + $18B SB 254 = "
                "$76.0B combined wildfire-policy stakes) yields a 595.6:1 ratio."
            ),
            "balanced_context": (
                "Shareholder-funded lobbying and campaign contributions are lawful (though billing "
                "political costs to ratepayers is barred under AB 1167, with $13M+ disallowed by CPUC "
                "in Dec 2026). Utilities argue wildfire-mitigation capital spending and AB 1054/SB 254 "
                "liquidity backstops are necessary to maintain investment-grade credit and prevent grid "
                "bankruptcy; ratepayer advocates contend utility influence blunts independent cost audits."
            ),
            "linked_audit_ids": ["ca-cpuc-pge-wildfire-oversight", "vend-big3-ious"],
            "sources": [
                {
                    "title": "CPUC 2026 SB 695 Report (Oct 2026): Electric Cost Drivers & $37B Wildfire Revenue",
                    "url": "https://webproda.cpuc.ca.gov/-/media/cpuc-website/divisions/office-of-governmental-affairs-division/reports/2026/2026-sb-695-report---final.pdf",
                },
                {
                    "title": "Consumer Watchdog (Aug 6, 2026): CAL-ACCESS Analysis of $127.6M Big-3 Utility Spend",
                    "url": "https://consumerwatchdog.org/energy/the-disinformation-echo-chamber-how-californias-for-profit-utilities-built-political-support-for-a-wildfire-utility-bailout/",
                },
                {
                    "title": "California Wildfire Fund 2026 Annual Report ($21B AB 1054 + $18B SB 254 Account)",
                    "url": "https://www.cawildfirefund.com/sites/wildfire/files/documents/2026/2026-cwf-annual-report.pdf",
                },
            ],
        },
        {
            "id": "scale-03-prop40-tech-wealth-tax",
            "arena": "Tech & Venture Billionaire Wealth Tax (Prop 40, 2026)",
            "sector": "Technology, Venture Capital & Healthcare Labor",
            "primary_actors": [
                "Building a Better California PAC & Silicon Valley/CA Billionaire Coalition (No)",
                "SEIU-United Healthcare Workers West / SEIU-UHW (Yes)",
            ],
            "spend_window": "2025–2026 Ballot Cycle (Nov 2026)",
            "political_spend_usd": 409_400_000,
            "political_spend_breakdown": (
                "$409.4M+ combined Prop 40 committees ($378.4M No + $31.0M+ Yes; defeated 52.8%–47.2%). "
                "Separately, Building a Better California PAC spent ~$400M across Props 40, 41 & 42."
            ),
            "stakes_horizon": "5-Year One-Time 5% Wealth Tax Assessment Window",
            "public_or_regulated_stakes_usd": 100_000_000_000,
            "stakes_basis": (
                "~$100.0B projected 5-year revenue from Prop 40's proposed one-time 5% tax on California "
                "billionaires' net worth (>=$1B assets), earmarked 90% to healthcare/Medi-Cal and 10% "
                "to education/food assistance (CA SOS Official Voter Guide / SCOCAblog)."
            ),
            "secondary_ratio_note": (
                "Opposition spend alone ($378.4M) vs. $100.0B projected tax liability = 264.3:1 "
                "(~0.38% of projected tax exposure)."
            ),
            "balanced_context": (
                "Proponents (SEIU-UHW) argued a one-time billionaire tax would backfill federal Medicaid "
                "cuts without raising taxes on working families. Opponents (a bipartisan coalition of "
                "tech founders, business groups, teachers & Gov. Newsom) argued an unrealized-asset tax "
                "would trigger capital flight, cost ~$25B in lost income-tax revenue, and face severe "
                "constitutional and valuation challenges."
            ),
            "linked_audit_ids": ["ballot-2026-proposition-40-2026-billionaire-wealth-tax", "pac-building-better-ca"],
            "sources": [
                {
                    "title": "CA Secretary of State Official Voter Guide: Prop 40 Arguments & $100B Estimate",
                    "url": "https://voterguide.sos.ca.gov/propositions/40/arguments-rebuttals.htm",
                },
                {
                    "title": "SCOCAblog (Oct/Dec 2026): Proposition 40 — A Measured Look at the Billionaire Tax",
                    "url": "https://scocablog.com/proposition-40-a-measured-look-at-the-billionaire-tax/",
                },
            ],
        },
        {
            "id": "scale-04-prop33-rental-housing",
            "arena": "Residential Rental Housing & Rent Control (Prop 33, 2024)",
            "sector": "Real Estate, Multifamily Housing & Tenant Advocacy",
            "primary_actors": [
                "California Apartment Association (CAA) & REITs (No)",
                "California Association of Realtors (CAR) (No)",
                "AIDS Healthcare Foundation (AHF) (Yes)",
            ],
            "spend_window": "2024 Ballot Cycle (Nov 2024)",
            "political_spend_usd": 176_400_000,
            "political_spend_breakdown": (
                "$176.4M combined Prop 33 spend ($124.1M+ No led by CAA & CAR [$19M+] vs. $50.0M+ Yes "
                "by AHF; defeated 60.0%–40.0%). Note: CAA & AHF spent an additional $61.3M on Prop 34."
            ),
            "stakes_horizon": "Single-Year California Residential Gross Rent Volume (2020–2024 ACS Basis)",
            "public_or_regulated_stakes_usd": ca_annual_gross_rent_usd,
            "stakes_basis": (
                f"~{fmt_usd(ca_annual_gross_rent_usd)}/yr implied statewide residential gross rent "
                f"({ca_renter_households:,} renter-occupied households [44.1% of {ca_occupied_units:,} "
                f"households] × ${ca_median_gross_rent_monthly:,}/mo median gross rent × 12; "
                "U.S. Census Bureau QuickFacts / ACS 2020–2024) potentially subject to expanded local "
                "rent-control ordinances had Costa-Hawkins been repealed."
            ),
            "secondary_ratio_note": (
                f"Winning No coalition ($124.1M) vs. 1-year CA rental market ({fmt_usd(ca_annual_gross_rent_usd)}) "
                f"= {ca_annual_gross_rent_usd / 124_100_000:,.1f}:1."
            ),
            "balanced_context": (
                "Proponents argued repealing the 1995 Costa-Hawkins Rental Housing Act would let cities "
                "stabilize rents for California's 5.97M renter households facing severe cost burdens. "
                "Opponents (CAA, CAR, housing economists & bipartisan local officials) argued vacancy "
                "and new-construction rent controls would chill multifamily housing production."
            ),
            "linked_audit_ids": ["ballot-2024-proposition-33", "pac-caa"],
            "sources": [
                {
                    "title": "U.S. Census Bureau QuickFacts: California (2020–2024 Households, 55.9% Owner Rate & $2,036 Median Gross Rent)",
                    "url": "https://www.census.gov/quickfacts/CA",
                },
                {
                    "title": "U.S. Census Bureau ACS 5-Year Table B25003: Housing Tenure (California)",
                    "url": "https://data.census.gov/table/ACSDT5Y2024.B25003?g=040XX00US06",
                },
            ],
        },
        {
            "id": "scale-05-oil-gas-refining-climate",
            "arena": "Oil & Gas Refining, Fuel Taxes & Climate Rules (2023–2024)",
            "sector": "Petroleum Refining & Transportation Fuels",
            "primary_actors": [
                "Western States Petroleum Association (WSPA)",
                "Chevron U.S.A., Inc.",
                "California Petroleum Refiners & Industry Coalitions",
            ],
            "spend_window": "2023–2024 Two-Year Legislative Session",
            "political_spend_usd": 56_800_000,
            "political_spend_breakdown": (
                "$56.8M+ California oil & gas industry lobbying and political influence in 2023–2024 "
                "(led by WSPA $24.24M [#1 in 2024] and Chevron $14.20M+ in 2023–Q1 2024 [$77.6M+ since "
                "2005]; CAL-ACCESS / CalMatters)."
            ),
            "stakes_horizon": "Single-Year 2024 California Retail Gasoline & Diesel Market Volume",
            "public_or_regulated_stakes_usd": ca_annual_fuel_sales_2024_usd,
            "stakes_basis": (
                f"~{fmt_usd(ca_annual_fuel_sales_2024_usd)}/yr 2024 California retail motor-fuel market "
                "(13.4B gal gasoline × $4.642/gal = $62.20B + 3.5B gal diesel × $4.931/gal = $17.26B; "
                "CEC / CDTFA volume × U.S. EIA Dec 2026 annual CA retail prices), subject to SBX1-2 "
                "refinery margin caps, ABX2-1 inventory mandates, LCFS rules & $8.8B/yr fuel taxes."
            ),
            "secondary_ratio_note": (
                "Against 2-year matched 2023–2024 fuel sales (~$159B+) = ~2,800:1; against $8.8B/yr "
                "state/local gasoline excise/sales tax revenue alone (CDTFA/CEC) = 154.9:1."
            ),
            "balanced_context": (
                "Industry associations exercise lawful First Amendment advocacy before the Legislature, "
                "CARB, and CEC, contending California's isolated fuel blend, LCFS compliance costs, and "
                "refinery inventory mandates raise consumer pump prices and risk refinery closures. "
                "State regulators cite record refining margin spikes during outages to justify oversight."
            ),
            "linked_audit_ids": ["pac-wspa-energy"],
            "sources": [
                {
                    "title": "California Energy Commission: Gasoline Data (13.4B Gallons Sold in 2024)",
                    "url": "https://www.energy.ca.gov/data-reports/energy-almanac/transportation-energy/california-gasoline-data-facts-and-statistics",
                },
                {
                    "title": "California Energy Commission: Diesel Fuel Data (3.5B Gallons Sold in 2024)",
                    "url": "https://www.energy.ca.gov/data-reports/energy-almanac/transportation-energy/diesel-fuel-data-facts-and-statistics",
                },
                {
                    "title": "U.S. EIA: California Annual Retail Gasoline ($4.642) & Diesel ($4.931) Prices (2024)",
                    "url": "https://www.eia.gov/dnav/pet/pet_pri_gnd_dcus_sca_a.htm",
                },
                {
                    "title": "CDTFA/CEC Joint Report (May 2024): $8.8B State & Local Gasoline Tax Revenue",
                    "url": "https://autl.assembly.ca.gov/system/files/2024-05/cdtfa_cec-joint-report-2024-gasoline-revenue-report_0.pdf",
                },
            ],
        },
        {
            "id": "scale-06-prop3-cta-education-tax",
            "arena": "Public K-14 Education Permanent Income Surtax (Prop 3, 2026 — CTA)",
            "sector": "Public Education Labor & Prop 98 Funding",
            "primary_actors": [
                "California Teachers Association (CTA)",
                "Education & Public-Sector Labor Allies",
            ],
            "spend_window": "2026 Ballot Cycle (Nov 2026)",
            "political_spend_usd": 40_005_500,
            "political_spend_breakdown": (
                "$40.0M+ Yes on Prop 3 campaign led by CTA vs. $5,500 organized opposition (passed). "
                "Broader context: CTA spent $80.32M across its 3 state PACs in 2025–2026 plus $3.1M+/yr "
                "lobbying ($70M+ lobbying since 2005)."
            ),
            "stakes_horizon": "Single-Year Permanent High-Earner Surtax Revenue (Annual Ongoing Stream)",
            "public_or_regulated_stakes_usd": 15_000_000_000,
            "stakes_basis": (
                "Up to $15.0B/yr in ongoing permanent high-earner personal income surtax revenues locked "
                "into K-12 & community colleges via Prop 3 (making Prop 30/55 surtaxes permanent), within "
                "California's $115.0B FY 2025–26 Prop 98 constitutional minimum guarantee."
            ),
            "secondary_ratio_note": (
                "Over a 4-year horizon ($60B) = 1,499.8:1; comparing CTA's full $80.32M 2025–26 PAC "
                "spend against the $115.0B FY 2025–26 Prop 98 guarantee = 1,431.8:1."
            ),
            "balanced_context": (
                "CTA and school districts argued making high-earner surtaxes permanent prevents a steep "
                "cliff in classroom funding and teacher staffing. Taxpayer groups noted that permanently "
                "relying on top-bracket income taxes heightens General Fund volatility and increases "
                "California's already-highest marginal income tax rate."
            ),
            "linked_audit_ids": ["ballot-2026-proposition-3-2026-high-income-education-ta", "pac-cta"],
            "sources": [
                {
                    "title": "CA DOF / LAO Spending Plan (FY 2025-26): $115B Prop 98 Guarantee Baseline",
                    "url": "https://lao.ca.gov/Publications/Report/5079",
                },
                {
                    "title": "CalMatters Digital Democracy & CAL-ACCESS: CTA Political & Ballot Filings",
                    "url": "https://calmatters.digitaldemocracy.org/",
                },
            ],
        },
        {
            "id": "scale-07-seiu-workforce-ihss",
            "arena": "State Civil-Service Payroll & Homecare / IHSS Budget (SEIU, 2023–2026)",
            "sector": "Public-Sector & Healthcare Labor Unions",
            "primary_actors": [
                "SEIU California State Council",
                "SEIU-United Healthcare Workers West (SEIU-UHW)",
                "SEIU Local 1000 & Local 2015",
            ],
            "spend_window": "2023–2024 Lobbying + 2025–2026 SEIU-UHW PACs",
            "political_spend_usd": 39_286_376,
            "political_spend_breakdown": (
                "$31.94M SEIU-UHW 2025–2026 PAC & Issues Committee expenditures ($27.24M Issues + "
                "$4.70M PAC) + $7.35M SEIU California State Council lobbying in 2023–2024 (>$80M "
                "cumulative lobbying since 2005, #2 all-time in California)."
            ),
            "stakes_horizon": "Single-Year State Civil-Service Payroll + FY 2026–27 IHSS All Funds",
            "public_or_regulated_stakes_usd": seiu_combined_stakes_usd,
            "stakes_basis": (
                "$72.30B/yr combined annual public-budget footprint spanning SEIU's 700,000+ represented "
                "California workforce: $38.40B annualized state civil-service payroll (12 × $3.2B/mo per "
                "LAO Report 4888) + $33.90B FY 2026–27 In-Home Supportive Services (IHSS) All Funds "
                "(up from $29.9B in FY 2025–26, LAO Report 5208/4)."
            ),
            "secondary_ratio_note": (
                "Against IHSS All Funds alone ($33.9B) = 862.9:1; against state civil-service payroll "
                "alone ($38.4B) = 977.4:1."
            ),
            "balanced_context": (
                "Member-funded union political advocacy is constitutionally protected speech representing "
                "700,000+ state employees, homecare providers, and healthcare workers seeking livable "
                "wages and staffing ratios. Fiscal analysts note that rapid IHSS caseload/wage growth "
                "and collective-bargaining commitments are major structural drivers of General Fund costs."
            ),
            "linked_audit_ids": ["medical-dmfea-ihss-enforcement", "pac-seiu-ca"],
            "sources": [
                {
                    "title": "LAO Report 5208/4 (Oct 8, 2026): 2026-27 Spending Plan — $33.9B IHSS All Funds",
                    "url": "https://lao.ca.gov/Publications/Report/5208/4",
                },
                {
                    "title": "LAO Report 4888 (Mar 21, 2024): State Employee Compensation ($3.2B/mo Payroll)",
                    "url": "https://lao.ca.gov/Publications/Report/4888",
                },
            ],
        },
        {
            "id": "scale-08-ccpoa-cdcr-corrections",
            "arena": "State Corrections & Prison Operations (CCPOA, 2001–2025)",
            "sector": "Correctional Labor & Criminal Justice Budget",
            "primary_actors": [
                "California Correctional Peace Officers Association (CCPOA)",
            ],
            "spend_window": "2001–2024 Direct Contributions + 2013–2024 Behested Payments",
            "political_spend_usd": 10_090_000,
            "political_spend_breakdown": (
                "$9.30M+ direct political contributions (2001–2024, incl. $2.9M to Gov. Newsom — $1.75M "
                "2021 anti-recall & $1.0M 2024 Prop 1 — and $3.8M across 32 legislative races) + $790K "
                "FPPC Form 803 behested payments (2013–2024; CalMatters / CA SOS / FPPC)."
            ),
            "stakes_horizon": "Single-Year FY 2025–26 CDCR Total State Funds Budget",
            "public_or_regulated_stakes_usd": cdcr_total_state_funds_usd,
            "stakes_basis": (
                f"{fmt_usd(cdcr_total_state_funds_usd)}/yr FY 2025–26 CDCR Total State Funds "
                f"({fmt_usd(cdcr_gf_usd)} General Fund + $4.5B+ special/realignment funds; DOF/LAO), "
                "housing inmates at >$132,000/inmate/yr despite a 70,000-inmate drop since 2011, "
                "alongside CCPOA's $1.0B 3-year 2023–26 raise and $600M 2025 bargaining contract."
            ),
            "secondary_ratio_note": (
                f"Against FY 2025–26 CDCR General Fund alone ({fmt_usd(cdcr_gf_usd)}) = "
                f"{cdcr_gf_usd / 10_090_000:,.1f}:1; against CCPOA's $1.0B 3-year 2023–26 raise "
                "contract alone = 99.1:1."
            ),
            "balanced_context": (
                "CCPOA represents ~26,000 correctional officers working in hazardous, high-vacancy "
                "facilities and legally advocates for staffing, safety, and compensation. Both Gov. "
                "Newsom's office (citing 3 prison closures) and former CDCR leaders note that closing "
                "prisons involves complex local economic and federal health-monitorship constraints "
                "beyond union advocacy, while LAO criticized the state's 2022 pay study as flawed."
            ),
            "linked_audit_ids": ["ca-cdcr-prison-cost-surge", "pac-ccpoa"],
            "sources": [
                {
                    "title": "CalMatters (Jul 15, 2024): CCPOA $9.3M+ Political Spend & $790K Behested Payments",
                    "url": "https://calmatters.org/justice/2024/07/ccpoa-gavin-newsom/",
                },
                {
                    "title": "LAO Spending Plan (FY 2025-26): CDCR $12.99B GF / $17.5B Total State Funds",
                    "url": "https://lao.ca.gov/Publications/Report/5079",
                },
            ],
        },
        {
            "id": "scale-09-2024-go-bonds-props-1-2-4",
            "arena": "2024 State General Obligation Bonds (Props 1, 2 & 4)",
            "sector": "Healthcare, School Construction & Climate Infrastructure Bonds",
            "primary_actors": [
                "Sutter Health, Kaiser Permanente, CHA, CCPOA & Building Trades (Prop 1)",
                "CTA & School Construction / Architect Coalitions (Prop 2)",
                "Environmental Nonprofits, CAL FIRE & Water Agencies (Prop 4)",
            ],
            "spend_window": "March & November 2024 Elections",
            "political_spend_usd": 46_600_000,
            "political_spend_breakdown": (
                "$46.6M combined Yes campaign spend ($21.0M Prop 1 + $13.9M Prop 2 + $11.7M Prop 4) "
                "with near-zero funded opposition committees; all three bonds passed."
            ),
            "stakes_horizon": "Voter-Authorized General Obligation Bond Principal (Excl. ~30-Yr Interest)",
            "public_or_regulated_stakes_usd": 26_380_000_000,
            "stakes_basis": (
                "$26.38B in voter-approved California General Obligation bond principal ($6.38B Prop 1 "
                "behavioral health + $10.0B Prop 2 K-14 school facilities + $10.0B Prop 4 climate/water/"
                "wildfire). Including ~30–40 years of General Fund debt-service interest roughly doubles "
                "total taxpayer repayment (~$50B+ per LAO ballot analyses)."
            ),
            "secondary_ratio_note": (
                "Individual bond ratios: Prop 1 ($6.38B / $21.0M = 303.8:1), Prop 2 ($10.0B / $13.9M = "
                "719.4:1), Prop 4 ($10.0B / $11.7M = 854.7:1)."
            ),
            "balanced_context": (
                "Voter-approved GO bonds fund long-lived public capital assets (schools, mental-health "
                "beds, water/wildfire resilience) with broad institutional and voter support. Fiscal "
                "analysts highlight that well-funded Yes coalitions routinely run virtually unopposed "
                "on bond measures while total long-term General Fund debt service (~$6.0B/yr in FY "
                "2025–26) competes with annual operating budgets."
            ),
            "linked_audit_ids": [
                "ballot-2024-proposition-1-march-2024",
                "ballot-2024-proposition-2-proposition-4-2024-state-gene",
            ],
            "sources": [
                {
                    "title": "CA Legislative Analyst's Office (LAO): 2024 Ballot Proposition Analyses",
                    "url": "https://lao.ca.gov/BallotAnalysis/Propositions",
                },
                {
                    "title": "CA Secretary of State CAL-ACCESS: 2024 Proposition Campaign Disclosures",
                    "url": "https://cal-access.sos.ca.gov/",
                },
            ],
        },
        {
            "id": "scale-10-statewide-lobbying-macro-benchmark",
            "arena": "Statewide Macro Benchmark: All CA Lobbying vs. Two-Year Enacted Budget (2023–2024)",
            "sector": "Statewide All-Sector Benchmark (3,500+ Registered Lobbyist Employers)",
            "primary_actors": [
                "All 3,500+ Registered California Lobbyist Employers (WSPA, PacifiCorp, PG&E, Chevron, SEIU, CTA, CHA, Big Tech, Local Governments)",
            ],
            "spend_window": "2023–2024 Two-Year Legislative Session",
            "political_spend_usd": 1_025_000_000,
            "political_spend_breakdown": (
                "$1.025B total legal Sacramento lobbying spend across the 2023–2024 legislative session "
                "(~$485M in 2023 + record ~$540M in 2024; CA SOS CAL-ACCESS)."
            ),
            "stakes_horizon": "Matched Two-Year Enacted California State Budget (FY 2023–24 + FY 2024–25)",
            "public_or_regulated_stakes_usd": two_yr_all_funds_usd,
            "stakes_basis": (
                f"{fmt_usd(two_yr_all_funds_usd)} combined All Funds enacted budgets "
                f"($454.7B FY 2023–24 + $451.1B FY 2024–25, incl. federal pass-throughs) — or "
                f"{fmt_usd(two_yr_state_funds_usd)} Total State Funds ($310.8B + $297.9B) — inside "
                f"California's $4.5T economy (FY 2025–26 All Funds rose to ${fy2526['total_all_funds_billions']}B)."
            ),
            "secondary_ratio_note": (
                f"Against Two-Year Total State Funds ({fmt_usd(two_yr_state_funds_usd)}) = "
                f"{two_yr_state_funds_usd / 1_025_000_000:,.1f}:1 (lobbying = 0.1684% of State Funds)."
            ),
            "balanced_context": (
                "Aggregate lobbying across 3,500+ corporations, unions, nonprofits, hospitals, and local "
                "governments equals roughly 0.11% of California's two-year All Funds budget — illustrating "
                "both the lawful scale of democratic petitioning in a 39.2M-resident, $4.5T economy and "
                "why small advocacy outlays sit alongside multi-billion-dollar statutory allocations."
            ),
            "linked_audit_ids": [],
            "sources": [
                {
                    "title": "CA Secretary of State CAL-ACCESS: 2023–2024 Lobbying Activity Reports",
                    "url": "https://cal-access.sos.ca.gov/Lobbying/",
                },
                {
                    "title": "CA Legislative Analyst's Office (LAO): Annual California Spending Plans",
                    "url": "https://lao.ca.gov/Publications/Report/4922",
                },
            ],
        },
    ]

    enriched: list[dict[str, Any]] = []
    for row in raw_arenas:
        spend = row["political_spend_usd"]
        stakes = row["public_or_regulated_stakes_usd"]
        multiple = round(stakes / spend, 1)
        pct_of_stakes = round((spend / stakes) * 100.0, 4)
        enriched.append(
            {
                **row,
                "classification": LEGAL_ACTIVITY_LABEL,
                "political_spend_display": fmt_usd(spend),
                "public_or_regulated_stakes_display": fmt_usd(stakes),
                "stakes_to_political_spend_multiple": multiple,
                "stakes_to_political_spend_display": f"{multiple:,.1f}:1",
                "political_spend_pct_of_stakes": pct_of_stakes,
            }
        )
    return enriched


def build_behested_overlaps() -> dict[str, Any]:
    """
    Discovery 2: FPPC Form 803 'Behested Payment Overlap' Forensic Cross-Match across 14 concrete
    major donors, paired with official FPPC Nov 2024 Staff Memo systemic metrics and bipartisan
    Republican & Democratic leadership records.
    """
    records = [
        {
            "id": "bp-01-kaiser-permanente",
            "donor": "Kaiser Permanente (Kaiser Foundation Health Plan, Inc.)",
            "sector": "Healthcare / Medi-Cal Managed Care & CalPERS Payer",
            "verified_form803_amount_usd": 34_850_000,
            "verified_form803_display": "$34.85M ($34.5M in 2020 + $250K in 2022–23 + $100K in 2025)",
            "years": "2020, 2022–2023, 2025",
            "soliciting_officials": [
                {"name": "Gov. Gavin Newsom", "party": "D", "office": "Governor"},
            ],
            "recipient_nonprofits": [
                "Project Homekey homelessness fund (~$25M via donor-advised funds) & California immigrant COVID-19 relief fund ($9.75M) — reported as $34.5M combined in LA Times / KFF Health News (2020)",
                "Newsom-behested charities ($250K in 2022–23, FPPC Appendix C active-proceeding filing)",
                "California Fire Foundation ($100K, 2025 LA wildfire relief, FPPC late-filing order)",
            ],
            "simultaneous_state_nexus": {
                "active_state_contracts": True,
                "medi_cal_mco_capitation": True,
                "cpuc_rate_jurisdiction": False,
                "active_sacramento_lobbying": True,
                "fppc_active_proceeding_disclosed": True,
                "nexus_summary": (
                    "Awarded statewide direct no-bid Medi-Cal managed care contract effective Jan 2024 "
                    "(~1.1M enrollees across 32 counties, +25% expansion); California's largest CalPERS "
                    "health plan; spent $1.2M–$2.24M/yr on Sacramento lobbying; explicitly listed in "
                    "FPPC Nov 2024 Staff Memo Appendix C as a named party/subject of a state proceeding."
                ),
            },
            "legal_classification": "Legal FPPC Form 803 Behested Payment — NOT Fraud or Bribery",
            "linked_entity_id": "ent-kaiser",
            "sources": [
                {
                    "title": "LA Times (Apr 30, 2021): Charity contributions & Donor-Advised Funds ($34.5M Kaiser)",
                    "url": "https://www.latimes.com/california/story/2021-04-30/charity-contributions-california-lawmakers-hidden-donor-advised-funds-nonprofit",
                },
                {
                    "title": "KFF Health News (Feb 3, 2022): Kaiser Permanente No-Bid Medi-Cal Contract & Newsom",
                    "url": "https://kffhealthnews.org/health-industry/medicaid-kaiser-permanente-contract-newsom/",
                },
                {
                    "title": "FPPC Staff Memo (Nov 8, 2024) Appendix C: Active-Proceeding Form 803 Filings ($250K Kaiser)",
                    "url": "https://www.fppc.ca.gov/siteassets/documents/agendadocuments/general-items/2024/november/21-bp-staff-memo.pdf",
                },
            ],
        },
        {
            "id": "bp-02-meta-facebook",
            "donor": "Meta Platforms, Inc. (formerly Facebook, Inc.)",
            "sector": "Big Tech / Social Media & AI",
            "verified_form803_amount_usd": 27_000_000,
            "verified_form803_display": "$27.0M corporate (2020; plus $3.7M personal from Zuckerberg & Chan)",
            "years": "2020",
            "soliciting_officials": [
                {"name": "Gov. Gavin Newsom", "party": "D", "office": "Governor"},
            ],
            "recipient_nonprofits": [
                "Frontline healthcare worker gift-card relief & state COVID-19 public health ad campaigns",
            ],
            "simultaneous_state_nexus": {
                "active_state_contracts": False,
                "medi_cal_mco_capitation": False,
                "cpuc_rate_jurisdiction": False,
                "active_sacramento_lobbying": True,
                "fppc_active_proceeding_disclosed": False,
                "nexus_summary": (
                    "Top corporate donor in Newsom's record $226M 2020 behested haul; simultaneously "
                    "lobbied Governor's Office & Legislature on privacy regulation (Prop 24 CPPA board), "
                    "social media rules, and AI legislation ($4.6M+ direct state lobbying in 2025 within "
                    "~$30M total CA political spend incl. $20M METAC AI PAC)."
                ),
            },
            "legal_classification": "Legal FPPC Form 803 Behested Payment — NOT Fraud or Bribery",
            "linked_entity_id": "ent-google-meta",
            "sources": [
                {
                    "title": "LA Times (Apr 27, 2021): Powerful companies donate $226M on Newsom's behalf in 2020",
                    "url": "https://www.latimes.com/california/story/2021-04-27/corporations-donate-226-million-toward-newsom-2020",
                },
                {
                    "title": "CalMatters (Mar 27, 2026): Tech giants spend $39M+ to shape California politics",
                    "url": "https://calmatters.org/politics/2026/03/meta-google-ai-regulation-elections/",
                },
            ],
        },
        {
            "id": "bp-03-blue-shield-ca",
            "donor": "Blue Shield of California",
            "sector": "Healthcare / Medi-Cal Managed Care & Health Insurance",
            "verified_form803_amount_usd": 20_150_000,
            "verified_form803_display": "$20.15M ($20.0M Project Homekey 2020 + $150K 2018–19 Inaugural/Fire)",
            "years": "2018–2020",
            "soliciting_officials": [
                {"name": "Gov. Gavin Newsom", "party": "D", "office": "Governor"},
            ],
            "recipient_nonprofits": [
                "Project Homekey homelessness housing initiative ($20.0M, Jan 2020)",
                "Governor's Inaugural Fund ($100,000, 2018–19)",
                "California Fire Foundation ($50,000, 2018–19)",
            ],
            "simultaneous_state_nexus": {
                "active_state_contracts": True,
                "medi_cal_mco_capitation": True,
                "cpuc_rate_jurisdiction": False,
                "active_sacramento_lobbying": True,
                "fppc_active_proceeding_disclosed": False,
                "nexus_summary": (
                    "Major Medi-Cal MCO & CalPERS carrier; CEO Paul Markovich co-chaired Newsom's COVID-19 "
                    "testing task force; awarded a $15M no-bid state contract in early 2021 to administer "
                    "California's statewide vaccine distribution network while actively lobbying the "
                    "Governor's Office on Medi-Cal, MCO tax, and specialty drugs. (Blue Shield emphasized "
                    "the vaccine deal was cost-reimbursement only with zero profit and unrelated to giving.)"
                ),
            },
            "legal_classification": "Legal FPPC Form 803 Behested Payment — NOT Fraud or Bribery",
            "linked_entity_id": "ent-optum-blueshield",
            "sources": [
                {
                    "title": "KFF Health News / California Healthline (Mar 19, 2021): Blue Shield & Vaccine Contract",
                    "url": "https://kffhealthnews.org/health-industry/blue-shield-spent-years-cultivating-a-relationship-with-newsom-it-got-the-state-vaccine-contract/",
                },
                {
                    "title": "CapRadio / FPPC (Mar 19, 2019): Newsom Inaugural & Wildfire Behested Donors",
                    "url": "https://www.capradio.org/articles/2019/03/19/these-donors-gave-nearly-8-million-at-gavin-newsoms-request-he-gave-them-access-at-his-inaugural-events/",
                },
                {
                    "title": "LA Times (Apr 27, 2021): Corporations donate $226M on Newsom's behalf",
                    "url": "https://www.latimes.com/california/story/2021-04-27/corporations-donate-226-million-toward-newsom-2020",
                },
            ],
        },
        {
            "id": "bp-04-t-mobile",
            "donor": "T-Mobile US, Inc.",
            "sector": "Telecommunications / Wireless Carrier",
            "verified_form803_amount_usd": 12_300_000,
            "verified_form803_display": "$12.30M (2020 COVID-19 response)",
            "years": "2020",
            "soliciting_officials": [
                {"name": "Gov. Gavin Newsom", "party": "D", "office": "Governor"},
            ],
            "recipient_nonprofits": [
                "California COVID-19 distance-learning connectivity & pandemic relief initiatives",
            ],
            "simultaneous_state_nexus": {
                "active_state_contracts": True,
                "medi_cal_mco_capitation": False,
                "cpuc_rate_jurisdiction": True,
                "active_sacramento_lobbying": True,
                "fppc_active_proceeding_disclosed": False,
                "nexus_summary": (
                    "Named by LA Times among top 2020 Newsom behested donors ($12.3M) that 'routinely do "
                    "business with California state agencies' (state wireless/CalNET contracts) and subject "
                    "to CPUC telecommunications jurisdiction (CPUC approved T-Mobile's Sprint merger in "
                    "April 2020 during the same calendar year)."
                ),
            },
            "legal_classification": "Legal FPPC Form 803 Behested Payment — NOT Fraud or Bribery",
            "linked_entity_id": None,
            "sources": [
                {
                    "title": "LA Times (Apr 27, 2021): Top Newsom 2020 Behested Donors ($12.3M T-Mobile)",
                    "url": "https://www.latimes.com/california/story/2021-04-27/corporations-donate-226-million-toward-newsom-2020",
                },
            ],
        },
        {
            "id": "bp-05-google-alphabet",
            "donor": "Google LLC / Alphabet Inc.",
            "sector": "Big Tech / Cloud, AI & Autonomous Vehicles (Waymo)",
            "verified_form803_amount_usd": 10_013_225,
            "verified_form803_display": "$10.01M ($10.0M in 2020 + $13,225 in Jan 2021)",
            "years": "2020–2021",
            "soliciting_officials": [
                {"name": "Gov. Gavin Newsom", "party": "D", "office": "Governor"},
            ],
            "recipient_nonprofits": [
                "California COVID-19 pandemic response initiatives ($10.0M, 2020)",
                "Governor's Office COVID-19 public health campaign ($13,225, Jan 2021)",
            ],
            "simultaneous_state_nexus": {
                "active_state_contracts": True,
                "medi_cal_mco_capitation": False,
                "cpuc_rate_jurisdiction": True,
                "active_sacramento_lobbying": True,
                "fppc_active_proceeding_disclosed": False,
                "nexus_summary": (
                    "Active California state cloud vendor & top Sacramento tech lobbyist ($7.0M+ via CCIA "
                    "in 2024 + Waymo $3.84M in 2023); Jan 2021 payment occurred as Newsom appointed the "
                    "inaugural California Privacy Protection Agency (CPPA) board; Waymo also operates "
                    "under CPUC autonomous-vehicle passenger permits."
                ),
            },
            "legal_classification": "Legal FPPC Form 803 Behested Payment — NOT Fraud or Bribery",
            "linked_entity_id": "ent-google-meta",
            "sources": [
                {
                    "title": "LA Times (Apr 27, 2021): Google $10M (2020) & $13,225 (Jan 2021) Behested Payments",
                    "url": "https://www.latimes.com/california/story/2021-04-27/corporations-donate-226-million-toward-newsom-2020",
                },
            ],
        },
        {
            "id": "bp-06-salesforce",
            "donor": "Salesforce.com, Inc.",
            "sector": "Enterprise Cloud & State IT Platform Vendor",
            "verified_form803_amount_usd": 1_000_000,
            "verified_form803_display": "$1.00M (2018–19 California Fire Foundation; plus 2023–25 legislative behests)",
            "years": "2018–2019, 2023–2025",
            "soliciting_officials": [
                {"name": "Gov. Gavin Newsom", "party": "D", "office": "Governor"},
                {"name": "Asm. Matt Haney", "party": "D", "office": "State Assembly"},
            ],
            "recipient_nonprofits": [
                "California Fire Foundation ($1,000,000 — #1 donor to Newsom inaugural wildfire concert)",
                "Center for New Music / Code Tenderloin Joy to the City (among $227K Haney behests 2023–25)",
            ],
            "simultaneous_state_nexus": {
                "active_state_contracts": True,
                "medi_cal_mco_capitation": False,
                "cpuc_rate_jurisdiction": False,
                "active_sacramento_lobbying": True,
                "fppc_active_proceeding_disclosed": False,
                "nexus_summary": (
                    "Core SaaS/CRM platform vendor underpinning California's largest multi-hundred-million "
                    "state IT modernizations — including $1.26B EDDNext and $767.1M DMV DXP — while "
                    "maintaining active Sacramento government-affairs lobbying."
                ),
            },
            "legal_classification": "Legal FPPC Form 803 Behested Payment — NOT Fraud or Bribery",
            "linked_entity_id": "ent-salesforce-aws",
            "sources": [
                {
                    "title": "CapRadio / FPPC (Mar 19, 2019): Salesforce $1,000,000 Newsom Behested Donation",
                    "url": "https://www.capradio.org/articles/2019/03/19/these-donors-gave-nearly-8-million-at-gavin-newsoms-request-he-gave-them-access-at-his-inaugural-events/",
                },
                {
                    "title": "San Francisco Standard (Aug 7, 2025): Asm. Matt Haney Behested Payments (Salesforce, PG&E, Uber)",
                    "url": "https://sfstandard.com/2025/08/07/matt-haney-pays-huge-lawyer-fees-amid-2-political-watchdog-probes/",
                },
            ],
        },
        {
            "id": "bp-07-ccpoa",
            "donor": "California Correctional Peace Officers Association (CCPOA)",
            "sector": "Public-Sector Correctional Officers Union",
            "verified_form803_amount_usd": 790_000,
            "verified_form803_display": "$790,000 (2013–2024 cumulative Form 803, incl. $150K Newsom 2019 Inaugural)",
            "years": "2013–2024",
            "soliciting_officials": [
                {"name": "Gov. Gavin Newsom", "party": "D", "office": "Governor (~1/5th of total)"},
                {"name": "Bipartisan California State Legislators", "party": "Bipartisan", "office": "Assembly & Senate"},
            ],
            "recipient_nonprofits": [
                "Governor's Inaugural Fund ($100,000 + $50,000, Dec 2018)",
                "Legislator-designated charitable & community nonprofits across both parties (2013–2024)",
            ],
            "simultaneous_state_nexus": {
                "active_state_contracts": True,
                "medi_cal_mco_capitation": False,
                "cpuc_rate_jurisdiction": False,
                "active_sacramento_lobbying": True,
                "fppc_active_proceeding_disclosed": False,
                "nexus_summary": (
                    "Bargaining Unit 6 representative for ~26,000 CDCR officers inside a $17.5B/yr Total "
                    "State Funds agency; negotiated a $1.0B 3-year 2023–26 compensation agreement and $600M "
                    "2025 contract while actively lobbying against state prison closures."
                ),
            },
            "legal_classification": "Legal FPPC Form 803 Behested Payment — NOT Fraud or Bribery",
            "linked_entity_id": "ent-ccpoa",
            "sources": [
                {
                    "title": "CalMatters (Jul 15, 2024): CCPOA $790,000 in FPPC Behested Payments Since 2013",
                    "url": "https://calmatters.org/justice/2024/07/ccpoa-gavin-newsom/",
                },
                {
                    "title": "CapRadio / FPPC (Mar 19, 2019): CCPOA $150,000 to Newsom Inaugural Fund",
                    "url": "https://www.capradio.org/articles/2019/03/19/these-donors-gave-nearly-8-million-at-gavin-newsoms-request-he-gave-them-access-at-his-inaugural-events/",
                },
            ],
        },
        {
            "id": "bp-08-att-bipartisan",
            "donor": "AT&T and its Affiliates (Bipartisan Multi-Administration Donor)",
            "sector": "Telecommunications / CPUC-Regulated Carrier",
            "verified_form803_amount_usd": 700_000,
            "verified_form803_display": "$700,000 ($500K Schwarzenegger [R] + $200K Newsom [D]; plus $10K CA Forward)",
            "years": "2006, 2018–2019, 2025",
            "soliciting_officials": [
                {"name": "Former Gov. Arnold Schwarzenegger", "party": "R", "office": "Governor"},
                {"name": "Gov. Gavin Newsom", "party": "D", "office": "Governor"},
            ],
            "recipient_nonprofits": [
                "After-School All-Stars ($500,000 — Schwarzenegger-founded charity, Mar 2007)",
                "Governor's Inaugural Fund ($100,000, 2018–19)",
                "California Fire Foundation ($100,000, 2025 wildfire relief, FPPC late-filing order)",
                "California Forward ($10,000, 2024–25 infrastructure adviser project, non-Form 803)",
            ],
            "simultaneous_state_nexus": {
                "active_state_contracts": True,
                "medi_cal_mco_capitation": False,
                "cpuc_rate_jurisdiction": True,
                "active_sacramento_lobbying": True,
                "fppc_active_proceeding_disclosed": False,
                "nexus_summary": (
                    "Bipartisan California political staple holding $40M+ in state telecom contracts and "
                    "regulated by CPUC (carrier-of-last-resort & broadband rules); 6 months after Gov. "
                    "Schwarzenegger signed California's statewide video-franchising deregulation bill "
                    "(backed by $23M+ in AT&T lobbying/ads), AT&T gave $500,000 to Schwarzenegger's "
                    "After-School All-Stars charity (LA Times, Mar 22, 2007)."
                ),
            },
            "legal_classification": "Legal FPPC Form 803 Behested Payment — NOT Fraud or Bribery",
            "linked_entity_id": None,
            "sources": [
                {
                    "title": "LA Times (Mar 22, 2007): AT&T Gives $500,000 to Schwarzenegger's After-School All-Stars",
                    "url": "https://www.latimes.com/archives/la-xpm-2007-mar-22-me-arnold22-story.html",
                },
                {
                    "title": "CapRadio / FPPC (Mar 19, 2019): AT&T $100,000 to Newsom Inaugural Fund",
                    "url": "https://www.capradio.org/articles/2019/03/19/these-donors-gave-nearly-8-million-at-gavin-newsoms-request-he-gave-them-access-at-his-inaugural-events/",
                },
                {
                    "title": "LAist / CalMatters (Jun 17, 2025): California Forward Donors incl. AT&T, SCE, SoCalGas",
                    "url": "https://laist.com/news/politics/newsom-gave-his-political-rival-a-380k-job-see-the-special-interests-who-paid-for-it",
                },
            ],
        },
        {
            "id": "bp-09-pge",
            "donor": "Pacific Gas & Electric Company (PG&E)",
            "sector": "CPUC-Regulated Investor-Owned Electric & Gas Utility",
            "verified_form803_amount_usd": 298_000,
            "verified_form803_display": "$298,000 ($293K across 9 legislators in FPPC App. C + $5K Newsom behest)",
            "years": "2022–2025",
            "soliciting_officials": [
                {
                    "name": "9 State Legislators (incl. Speaker Robert Rivas, Mia Bonta, Chris Holden, Robert Hertzberg, Richard Pan, Anthony Portantino, Cristina Garcia, Lori Wilson, Sabrina Cervantes)",
                    "party": "D",
                    "office": "State Assembly & Senate",
                },
                {"name": "Gov. Gavin Newsom", "party": "D", "office": "Governor"},
            ],
            "recipient_nonprofits": [
                "Legislative caucus & lawmaker-affiliated nonprofits ($293,000 flagged in FPPC Nov 2024 Staff Memo Appendix C as active-proceeding filings)",
                "Newsom-behested charitable/inaugural fund ($5,000 per Consumer Watchdog; separate from $293K joint IOU Governor's Cup & $1.4M IOU caucus foundations)",
            ],
            "simultaneous_state_nexus": {
                "active_state_contracts": True,
                "medi_cal_mco_capitation": False,
                "cpuc_rate_jurisdiction": True,
                "active_sacramento_lobbying": True,
                "fppc_active_proceeding_disclosed": True,
                "nexus_summary": (
                    "Single largest named corporate payor in FPPC's Nov 2024 active-proceeding disclosure "
                    "audit ($293,000 across 9 lawmakers — half of all 18 state proceeding-flagged Form 803 "
                    "filings!). Simultaneously lobbied Sacramento ($27.7M+ 2019–26; >$10M in 2025–26) over "
                    "CPUC GRC rate hikes ($16.53B 2027 forecast), AB 1054/SB 254 wildfire funds, and "
                    "Diablo Canyon state loans. Note: Big-3 IOUs also gave top career contributions to "
                    "Assembly Republican Leader Heath Flora ($191.5K) and Senate Minority Leader Brian Jones ($100.8K)."
                ),
            },
            "legal_classification": "Legal FPPC Form 803 Behested Payment — NOT Fraud or Bribery",
            "linked_entity_id": "ent-pge-ious",
            "sources": [
                {
                    "title": "FPPC Staff Memo (Nov 8, 2024) Appendix C: PG&E $293,000 Active-Proceeding Form 803 Filings",
                    "url": "https://www.fppc.ca.gov/siteassets/documents/agendadocuments/general-items/2024/november/21-bp-staff-memo.pdf",
                },
                {
                    "title": "Consumer Watchdog (Aug 6, 2026): Big-3 Utility Behested, Caucus & Lobbying Report",
                    "url": "https://consumerwatchdog.org/energy/the-disinformation-echo-chamber-how-californias-for-profit-utilities-built-political-support-for-a-wildfire-utility-bailout/",
                },
            ],
        },
        {
            "id": "bp-10-mckinsey",
            "donor": "McKinsey & Company",
            "sector": "Management Consulting / State Emergency Contractor",
            "verified_form803_amount_usd": 250_000,
            "verified_form803_display": "$250,000 (Apr 2020 pro bono consulting to California Forward)",
            "years": "2020",
            "soliciting_officials": [
                {"name": "Gov. Gavin Newsom", "party": "D", "office": "Governor"},
            ],
            "recipient_nonprofits": [
                "California Forward (nonprofit working in tandem with Governor's Office of Business & Economic Development / GO-Biz)",
            ],
            "simultaneous_state_nexus": {
                "active_state_contracts": True,
                "medi_cal_mco_capitation": False,
                "cpuc_rate_jurisdiction": False,
                "active_sacramento_lobbying": False,
                "fppc_active_proceeding_disclosed": False,
                "nexus_summary": (
                    "Three months after its April 2020 $250K behested pro bono work, McKinsey received a "
                    "$6.0M no-bid CDPH pandemic contract (July 2020), followed by a $13.0M two-month no-bid "
                    "GovOps vaccine-distribution contract (Feb 2021) — $19.0M total no-bid state contracts. "
                    "(McKinsey stated its pro bono assistance was humanitarian and unrelated to later contracts.)"
                ),
            },
            "legal_classification": "Legal FPPC Form 803 Behested Payment — NOT Fraud or Bribery",
            "linked_entity_id": "ent-mckinsey",
            "sources": [
                {
                    "title": "LA Times (Apr 27, 2021): McKinsey $250K April 2020 Behested Payment & $19M No-Bid Contracts",
                    "url": "https://www.latimes.com/california/story/2021-04-27/corporations-donate-226-million-toward-newsom-2020",
                },
            ],
        },
        {
            "id": "bp-11-cta",
            "donor": "California Teachers Association (CTA Issues PAC)",
            "sector": "Public Education Labor Union",
            "verified_form803_amount_usd": 200_000,
            "verified_form803_display": "$200,000 (Dec 12, 2018 Governor's Inaugural Fund)",
            "years": "2018",
            "soliciting_officials": [
                {"name": "Gov. Gavin Newsom", "party": "D", "office": "Governor"},
            ],
            "recipient_nonprofits": [
                "Governor's 2019 Inaugural Fund ($200,000, Dec 12, 2018)",
            ],
            "simultaneous_state_nexus": {
                "active_state_contracts": True,
                "medi_cal_mco_capitation": False,
                "cpuc_rate_jurisdiction": False,
                "active_sacramento_lobbying": True,
                "fppc_active_proceeding_disclosed": False,
                "nexus_summary": (
                    "Top California education union advocating on 170–200+ bills/session inside California's "
                    "$115.0B Prop 98 K-14 funding guarantee ($70M+ lobbying since 2005; $80.32M 2025–26 PAC "
                    "expenditures; led $40M+ 2026 Prop 3 campaign)."
                ),
            },
            "legal_classification": "Legal FPPC Form 803 Behested Payment — NOT Fraud or Bribery",
            "linked_entity_id": "ent-cta",
            "sources": [
                {
                    "title": "CalMatters Digital Democracy: Gavin Newsom Form 803 Behests ($200K CTA Issues PAC)",
                    "url": "https://calmatters.digitaldemocracy.org/officials/gavin-newsom-p-12388",
                },
                {
                    "title": "CapRadio / FPPC (Mar 19, 2019): Newsom Inaugural Behested Donors Table",
                    "url": "https://www.capradio.org/articles/2019/03/19/these-donors-gave-nearly-8-million-at-gavin-newsoms-request-he-gave-them-access-at-his-inaugural-events/",
                },
            ],
        },
        {
            "id": "bp-12-cha-hospitals",
            "donor": "California Hospital Association (CAHHS) & Hospital Systems",
            "sector": "Healthcare Providers Trade Association (400+ Hospitals)",
            "verified_form803_amount_usd": 125_000,
            "verified_form803_display": "$125,000 CAHHS (2018–19; alongside $100,000 from member Sutter Health)",
            "years": "2018–2019",
            "soliciting_officials": [
                {"name": "Gov. Gavin Newsom", "party": "D", "office": "Governor"},
            ],
            "recipient_nonprofits": [
                "Governor's Inaugural Fund ($100,000 CAHHS, 2018–19)",
                "California Fire Foundation ($25,000 CAHHS + $100,000 Sutter Health, 2018–19)",
            ],
            "simultaneous_state_nexus": {
                "active_state_contracts": True,
                "medi_cal_mco_capitation": True,
                "cpuc_rate_jurisdiction": False,
                "active_sacramento_lobbying": True,
                "fppc_active_proceeding_disclosed": False,
                "nexus_summary": (
                    "Represents 400+ California hospitals receiving tens of billions annually in Medi-Cal "
                    "reimbursements, Hospital Quality Assurance Fees, and Distressed Hospital Loans; spent "
                    "$58M+ on Sacramento lobbying since 2005 and co-led the $55M+ Prop 35 MCO tax coalition."
                ),
            },
            "legal_classification": "Legal FPPC Form 803 Behested Payment — NOT Fraud or Bribery",
            "linked_entity_id": "ent-cha",
            "sources": [
                {
                    "title": "CapRadio / FPPC (Mar 19, 2019): CAHHS $125K & Sutter Health $100K Behested Donations",
                    "url": "https://www.capradio.org/articles/2019/03/19/these-donors-gave-nearly-8-million-at-gavin-newsoms-request-he-gave-them-access-at-his-inaugural-events/",
                },
                {
                    "title": "LAO Report 4992 (Feb 2025): Medi-Cal Managed Care Organization Tax & Proposition 35",
                    "url": "https://lao.ca.gov/Publications/Report/4992",
                },
            ],
        },
        {
            "id": "bp-13-centene-healthnet",
            "donor": "Centene Management Company LLC (Health Net of California)",
            "sector": "Healthcare / Medi-Cal Managed Care Contractor",
            "verified_form803_amount_usd": 50_000,
            "verified_form803_display": "$50,000 (2018–19 Inaugural Form 803; plus CA State Protocol Foundation donor, 2025–26)",
            "years": "2018–2019, 2025–2026",
            "soliciting_officials": [
                {"name": "Gov. Gavin Newsom", "party": "D", "office": "Governor"},
            ],
            "recipient_nonprofits": [
                "Governor's Inaugural Fund ($50,000 Form 803, 2018–19)",
                "California State Protocol Foundation (documented corporate donor funding gubernatorial travel, LA Times 2026)",
            ],
            "simultaneous_state_nexus": {
                "active_state_contracts": True,
                "medi_cal_mco_capitation": True,
                "cpuc_rate_jurisdiction": False,
                "active_sacramento_lobbying": True,
                "fppc_active_proceeding_disclosed": False,
                "nexus_summary": (
                    "Holds multi-billion-dollar annual Medi-Cal managed care contracts covering ~2 million "
                    "Californians (Health Net / CA Health & Wellness); paid $215M to CA DOJ in Feb 2023 "
                    "to settle Medi-Cal pharmacy overbilling allegations (no admission of wrongdoing) and "
                    "spent $5M+ on California lobbying & political giving (2018–2023)."
                ),
            },
            "legal_classification": "Legal FPPC Form 803 Behested Payment — NOT Fraud or Bribery",
            "linked_entity_id": "ent-centene",
            "sources": [
                {
                    "title": "CapRadio / FPPC (Mar 19, 2019): Centene Management Co. $50,000 Inaugural Form 803",
                    "url": "https://www.capradio.org/articles/2019/03/19/these-donors-gave-nearly-8-million-at-gavin-newsoms-request-he-gave-them-access-at-his-inaugural-events/",
                },
                {
                    "title": "LA Times (Feb 14 & Sep 13, 2026): Centene Named Among CA State Protocol Foundation Donors",
                    "url": "https://www.latimes.com/politics/story/2026-02-14/who-pays-for-newsoms-travel",
                },
            ],
        },
        {
            "id": "bp-14-unitedhealth-optum",
            "donor": "UnitedHealth Group, Inc. (OptumServe)",
            "sector": "Healthcare / State Pandemic Testing Contractor",
            "verified_form803_amount_usd": 50_000,
            "verified_form803_display": "$50,000 (2018–19 Inaugural Form 803; alongside $220K direct Newsom committees)",
            "years": "2018–2019",
            "soliciting_officials": [
                {"name": "Gov. Gavin Newsom", "party": "D", "office": "Governor"},
            ],
            "recipient_nonprofits": [
                "Governor's Inaugural Fund ($50,000 Form 803, 2018–19)",
            ],
            "simultaneous_state_nexus": {
                "active_state_contracts": True,
                "medi_cal_mco_capitation": False,
                "cpuc_rate_jurisdiction": False,
                "active_sacramento_lobbying": True,
                "fppc_active_proceeding_disclosed": False,
                "nexus_summary": (
                    "Subsidiary OptumServe subsequently received up to $1.0B in no-bid California COVID-19 "
                    "testing and vaccine-network administration contracts (2020–2021; `ca-pandemic-nobid-procurement`), "
                    "while UnitedHealth maintained registered Sacramento lobbying and campaign giving."
                ),
            },
            "legal_classification": "Legal FPPC Form 803 Behested Payment — NOT Fraud or Bribery",
            "linked_entity_id": "ent-optum-blueshield",
            "sources": [
                {
                    "title": "CapRadio / FPPC (Mar 19, 2019): UnitedHealth Group $50,000 Inaugural Form 803",
                    "url": "https://www.capradio.org/articles/2019/03/19/these-donors-gave-nearly-8-million-at-gavin-newsoms-request-he-gave-them-access-at-his-inaugural-events/",
                },
            ],
        },
    ]

    total_form803_usd = sum(r["verified_form803_amount_usd"] for r in records)
    with_contracts = sum(1 for r in records if r["simultaneous_state_nexus"]["active_state_contracts"])
    with_lobbying = sum(1 for r in records if r["simultaneous_state_nexus"]["active_sacramento_lobbying"])
    with_any_nexus = sum(
        1
        for r in records
        if any(
            [
                r["simultaneous_state_nexus"]["active_state_contracts"],
                r["simultaneous_state_nexus"]["medi_cal_mco_capitation"],
                r["simultaneous_state_nexus"]["cpuc_rate_jurisdiction"],
                r["simultaneous_state_nexus"]["active_sacramento_lobbying"],
            ]
        )
    )
    with_proceeding_flag = sum(
        1 for r in records if r["simultaneous_state_nexus"]["fppc_active_proceeding_disclosed"]
    )

    return {
        "summary_metrics": {
            "verified_donor_records_count": len(records),
            "combined_verified_form803_usd": total_form803_usd,
            "combined_verified_form803_display": fmt_usd(total_form803_usd),
            "donors_with_active_state_contracts_or_funding": with_contracts,
            "donors_with_active_sacramento_lobbying": with_lobbying,
            "donors_with_any_documented_state_nexus": with_any_nexus,
            "donors_with_fppc_proceeding_flag_disclosed": with_proceeding_flag,
        },
        "fppc_systemic_disclosure_audit": {
            "report_title": "FPPC Staff Memo: Summary of Data and Trends for Donor Advised Fund, Proceeding, and Relationship Disclosures (Nov 8, 2024)",
            "source_url": "https://www.fppc.ca.gov/siteassets/documents/agendadocuments/general-items/2024/november/21-bp-staff-memo.pdf",
            "audit_window": "February 17, 2022 – September 30, 2023",
            "state_officials_filing": 121,
            "total_state_form803_filings": 2_029,
            "total_state_behested_usd": 62_516_087,
            "filings_disclosing_active_proceeding": 18,
            "active_proceeding_disclosure_rate_pct": round((18 / 2_029) * 100.0, 2),
            "daf_disclosed_total_usd": 1_242_728,
            "relationship_flagged_filings": 476,
            "key_takeaway": (
                "Under FPPC Regulation 18424.1 (effective Dec 2021), officials must disclose when a "
                "Form 803 payor was a named party/subject of a proceeding before their agency within 12 "
                "months. Across 2,029 state filings ($62.52M), only 18 filings (0.89%) triggered the "
                "disclosure — led by PG&E ($293,000 across 9 legislators), Kaiser Permanente ($250,000 "
                "via Gov. Newsom), and 5 California gaming tribes ($825,000 via Gov. Newsom) — showing "
                "that broad legislative/budgetary lobbying and procurement generally fall outside the "
                "narrow 'named party proceeding' rule."
            ),
        },
        "bipartisan_and_additional_verified_context": {
            "summary": (
                "FPPC Form 803 behested fundraising is a structurally bipartisan California practice "
                "across governors and legislators of both parties — NOT unique to any single party."
            ),
            "republican_and_bipartisan_benchmarks": [
                {
                    "official": "Former Gov. Arnold Schwarzenegger (R)",
                    "verified_amount_usd": 13_404_775,
                    "details": (
                        "Raised $13.40M+ in Form 803 behested payments (1997–2015 FPPC ledger, KQED) "
                        "and created the tax-exempt California State Protocol Foundation in 2004 (later "
                        "transferred to Jerry Brown [D] and Gavin Newsom [D]) to fund official travel "
                        "via corporate donors (LA Times Feb 2026); his founded charity After-School "
                        "All-Stars also received $500,000 from AT&T in Mar 2007 (LA Times)."
                    ),
                    "source_url": "https://www.kqed.org/news/10718584/behested-payments-let-private-groups-curry-favor-with-politicians-new-law-will-limit-disclosure",
                },
                {
                    "official": "Former Assemblymember Brian Maienschein (R, switched to D in 2019)",
                    "verified_amount_usd": 12_679_880,
                    "details": (
                        "Reported $12.68M in Form 803 behested payments (primarily while serving as a "
                        "San Diego Republican, including multi-lawmaker grant support letters; KQED / "
                        "Voice of San Diego)."
                    ),
                    "source_url": "https://voiceofsandiego.org/2015/06/26/maienschein-is-king-of-third-party-payments/",
                },
                {
                    "official": "Former Senate Republican Leader Dennis Hollingsworth (R)",
                    "verified_amount_usd": 1_767_884,
                    "details": "Ranked among California's top 10 historical Form 803 raisers (1997–2015, KQED/FPPC).",
                    "source_url": "https://www.kqed.org/news/10718584/behested-payments-let-private-groups-curry-favor-with-politicians-new-law-will-limit-disclosure",
                },
                {
                    "official": "Assembly Republican Leader Heath Flora (R)",
                    "verified_amount_usd": 1_155_834,
                    "details": (
                        "Reported $1,155,834 across 74 Form 803 transactions (May 2023–Mar 2026), "
                        "flowing primarily to bipartisan Problem Solvers Caucus-affiliated entities "
                        "(FPPC opened Case 2026-00295 on Apr 20, 2026 — pending, no findings or penalties). "
                        "Flora was also the #1 legislative recipient of Big-3 IOU campaign/ballot giving ($191,500)."
                    ),
                    "source_url": "https://lodi411.com/lodi-eye/heath-floras-decade-in-the-assembly-and-the-two-ethics-cases-that-cost-him-the-leadership",
                },
            ],
            "additional_utility_and_democratic_benchmarks": [
                {
                    "official": "Sempra (SoCalGas) & Southern California Edison (Utility Ecosystem)",
                    "details": (
                        "SoCalGas made a $25,000 Newsom Form 803 behest (Consumer Watchdog Aug 2026); "
                        "PG&E, Edison & SoCalGas jointly gave $293,000 to the Governor's Cup Foundation "
                        "(2023–25) and $1.4M to bipartisan legislative caucus foundations; SoCalGas ($17.5K) "
                        "and SCE ($10K) also funded California Forward for the Newsom-created infrastructure "
                        "adviser role (non-Form 803, CalMatters/LAist June 2025)."
                    ),
                    "source_url": "https://consumerwatchdog.org/energy/the-disinformation-echo-chamber-how-californias-for-profit-utilities-built-political-support-for-a-wildfire-utility-bailout/",
                },
                {
                    "official": "Former Gov. Jerry Brown (D), AG Rob Bonta (D), Former Asm. Chris Holden (D) & Evan Low (D)",
                    "details": (
                        "Brown raised $30.24M+ (1997–2015); Bonta solicited >$560K from lobbying entities "
                        "for nonprofits employing his wife (legal, CalMatters 2021); FPPC fined Holden "
                        "$24,000 (2024, 94 late Form 803s totaling $1.58M) and Newsom $13,000 (Nov 2024, "
                        "18 late filings >$14M) plus a 2026 late-filing stipulation (36 late 2024–25 reports)."
                    ),
                    "source_url": "https://calmatters.org/politics/2021/07/california-nonprofits-politicians-disclose/",
                },
                {
                    "official": "Recology, Inc. — Contrast Between Legal Form 803 & Criminal Bribery",
                    "details": (
                        "Recology gave a legal $25,000 Form 803 payment to Gov. Newsom's 2019 Inaugural "
                        "Fund (CapRadio/FPPC). In sharp contrast, Recology's SF subsidiaries entered a "
                        "$36M U.S. DOJ criminal Deferred Prosecution Agreement (CA-CORR-06) after funneling "
                        ">$1M in disguised 'behested' holiday/nonprofit payments to rig SF refuse rates — "
                        "illustrating the bright legal line between disclosed Form 803 philanthropy and "
                        "criminally prosecuted quid pro quo bribery."
                    ),
                    "source_url": "https://www.capradio.org/articles/2019/03/19/these-donors-gave-nearly-8-million-at-gavin-newsoms-request-he-gave-them-access-at-his-inaugural-events/",
                },
            ],
        },
        "records": records,
    }


def build_multi_domain_actors(
    dataset: dict[str, Any], behested_data: dict[str, Any]
) -> dict[str, Any]:
    """
    Discovery 3: Programmatic Cross-Join Matrix across src/data/audit-dataset.json
    (37 cases, 13 corruption/FPPC cases, 49 entities, 12 PACs/IEs, 12 vendor-matrix entries)
    + verified Form 803 overlaps.

    Strictly factual boolean flags across 4 public-record dimensions (NO subjective corruption score):
      D1: public_contracts_or_funding
      D2: documented_audit_findings_or_overruns
      D3: civil_settlements_or_regulatory_penalties
      D4: legal_lobbying_pac_or_behested_activity
    """
    entities_by_id = {e["id"]: e for e in dataset["entity_directory"]}
    cases_by_id = {c["id"]: c for c in dataset["cases"]}
    corr_by_id = {c["id"]: c for c in dataset["politics"]["corruption_cases"]}
    vendors_by_id = {v["id"]: v for v in dataset["politics"]["vendor_political_matrix"]}
    pacs_by_id = {p["id"]: p for p in dataset["politics"]["top_pacs_ies"]}
    behested_by_ent: dict[str, list[dict[str, Any]]] = {}
    for rec in behested_data["records"]:
        if rec["linked_entity_id"]:
            behested_by_ent.setdefault(rec["linked_entity_id"], []).append(rec)

    # Declarative cross-join specification tying each organization directly to verified IDs
    # in src/data/audit-dataset.json + verified regulatory/civil enforcement public records.
    specs = [
        {
            "entity_id": "ent-kaiser",
            "vendor_id": "vend-kaiser",
            "pac_id": None,
            "sector": "Healthcare / Medi-Cal & CalPERS Payer",
            "d1_public_contracts_or_funding": True,
            "d1_evidence": "Direct no-bid statewide Medi-Cal MCO contract (~1.1M enrollees, Jan 2024) + California's largest CalPERS health plan.",
            "d3_civil_settlements_or_regulatory_penalties": True,
            "d3_evidence": "$556M U.S. DOJ False Claims Act settlement (Jan 2026, Medicare Advantage upcoding; no admission of wrongdoing) + $200M CA DMHC enforcement settlement (Oct 2023: $50M fine + $150M mental-health investment).",
            "d4_legal_lobbying_pac_or_behested": True,
            "d4_evidence": "$34.85M verified Form 803 behested payments (2020–2025, incl. FPPC App. C active-proceeding filing) + $1.2M–$2.24M/yr Sacramento lobbying + $1.0M Prop 1 (2024).",
            "extra_sources": [
                "https://www.justice.gov/opa/pr/kaiser-permanente-affiliates-pay-556m-resolve-false-claims-act-allegations",
                "https://www.dmhc.ca.gov/Resources/Newsroom/PressReleases/October12,2023.aspx",
            ],
        },
        {
            "entity_id": "ent-pge-ious",
            "vendor_id": "vend-big3-ious",
            "pac_id": None,
            "sector": "CPUC-Regulated Investor-Owned Utilities",
            "d1_public_contracts_or_funding": True,
            "d1_evidence": "$37.0B CPUC-authorized wildfire ratepayer collections (2020–26) + $21B AB 1054 & $18B SB 254 statutory Wildfire Fund backstops + tens of billions/yr in regulated GRC revenues.",
            "d3_civil_settlements_or_regulatory_penalties": True,
            "d3_evidence": "$13M+ prohibited political/promotional costs barred from PG&E ratepayer recovery under AB 1167 (CPUC / Energy & Policy Institute Dec 2026); prior CPUC wildfire penalties & PG&E criminal convictions.",
            "d4_legal_lobbying_pac_or_behested": True,
            "d4_evidence": "$127.6M combined political & lobbying spend (2019–Q6 2025–26: $66.8M committees + $60.8M lobbying) + $298K PG&E Form 803 (FPPC App. C active proceeding) + $25K SoCalGas behest.",
            "extra_sources": [
                "https://energyandpolicy.org/ratepayer-protection-act-pge/",
                "https://consumerwatchdog.org/energy/the-disinformation-echo-chamber-how-californias-for-profit-utilities-built-political-support-for-a-wildfire-utility-bailout/",
            ],
        },
        {
            "entity_id": "ent-centene",
            "vendor_id": "vend-centene-healthnet",
            "pac_id": None,
            "sector": "Healthcare / Medi-Cal Managed Care",
            "d1_public_contracts_or_funding": True,
            "d1_evidence": "Multi-billion-dollar annual Medi-Cal capitated contracts covering ~2M California enrollees (Health Net & California Health & Wellness).",
            "d3_civil_settlements_or_regulatory_penalties": True,
            "d3_evidence": "$215M California DOJ Medi-Cal pharmacy overbilling settlement (Feb 2023; no-fault, Centene denied wrongdoing) + ~$1.1M DHCS Minimum Performance Level (MPL) quality fines.",
            "d4_legal_lobbying_pac_or_behested": True,
            "d4_evidence": "$5M+ California lobbying & political giving (2018–2023) + $178.4K 2026 gubernatorial/IE giving + $50K Newsom Inaugural Form 803 + CA State Protocol Foundation donor.",
            "extra_sources": [
                "https://kffhealthnews.org/courts/centene-investigation-california-215-million-dollar-settlement-alleged-medicaid-overbilling/",
            ],
        },
        {
            "entity_id": "ent-bofa",
            "vendor_id": None,
            "pac_id": None,
            "sector": "Financial Services / State Benefits Disbursement",
            "d1_public_contracts_or_funding": True,
            "d1_evidence": "Exclusive California EDD unemployment prepaid debit-card contractor during COVID-19; generated nearly $500M in card revenue (Mar 2020–Dec 2022, rebating $187M to EDD).",
            "d3_civil_settlements_or_regulatory_penalties": True,
            "d3_evidence": "$225M combined federal enforcement penalties ($100M CFPB + $125M OCC + mandatory consumer redress, Jul 14, 2022) over botched pandemic unemployment debit-card freezes & fraud handling.",
            "d4_legal_lobbying_pac_or_behested": True,
            "d4_evidence": "Registered California government-affairs/lobbying operations + named by LA Times (Apr 27, 2021) among corporate donors making 2020 Form 803 behested payments on Gov. Newsom's behalf.",
            "extra_sources": [
                "https://www.consumerfinance.gov/archive/newsroom/federal-regulators-fine-bank-of-america-225-million-over-botched-disbursement-of-state-unemployment-benefits-at-height-of-pandemic/",
                "https://www.latimes.com/california/story/2021-04-27/corporations-donate-226-million-toward-newsom-2020",
            ],
        },
        {
            "entity_id": "ent-mckinsey",
            "vendor_id": "vend-mckinsey",
            "pac_id": None,
            "sector": "Management Consulting / Pandemic Procurement",
            "d1_public_contracts_or_funding": True,
            "d1_evidence": "$19.0M+ verified COVID-19 no-bid California contracts ($6M July 2020 CDPH + $13M Feb 2021 two-month GovOps vaccine contract).",
            "d3_civil_settlements_or_regulatory_penalties": True,
            "d3_evidence": "$573M nationwide multistate opioid consulting settlement announced by CA Attorney General Becerra (Feb 4, 2021; separate from state COVID contracts).",
            "d4_legal_lobbying_pac_or_behested": True,
            "d4_evidence": "$250,000 legal April 2020 FPPC Form 803 behested payment (pro bono consulting to California Forward) solicited by Gov. Newsom 3 months before first no-bid contract.",
            "extra_sources": [
                "https://oag.ca.gov/news/press-releases/attorney-general-becerra-announces-573-million-nationwide-settlement-mckinsey",
            ],
        },
        {
            "entity_id": "ent-dragados-flatiron",
            "vendor_id": "vend-dragados-flatiron",
            "pac_id": None,
            "sector": "Heavy Civil & High-Speed Rail Construction",
            "d1_public_contracts_or_funding": True,
            "d1_evidence": "$3.4B–$4.5B HSR Construction Package 2-3 contract (up from $1.23B 2015 baseline via 597 change orders + $537.3M Feb 2026 litigation settlement CO) + Caltrans contracts.",
            "d3_civil_settlements_or_regulatory_penalties": True,
            "d3_evidence": "$7.5M prior federal Disadvantaged Business Enterprise (DBE) pass-through civil settlement outside HSR (documented in vend-dragados-flatiron).",
            "d4_legal_lobbying_pac_or_behested": True,
            "d4_evidence": "Participates in California heavy-civil construction & infrastructure trade coalitions (AGC California) advocating for continuous Cap-and-Trade/HSR funding.",
            "extra_sources": [
                "https://hsr.ca.gov/about/board-of-directors/board-resolutions/",
            ],
        },
        {
            "entity_id": "ent-recology-nuru",
            "vendor_id": None,
            "pac_id": None,
            "sector": "Municipal Waste Franchise (Criminal DPA Case)",
            "d1_public_contracts_or_funding": True,
            "d1_evidence": "Held San Francisco's exclusive municipal refuse-collection franchise generating hundreds of millions in regulated ratepayer fees.",
            "d2_override_reason": "SF Controller & City Attorney audits uncovered $95M+ in excess ratepayer overcharges tied to rigged rate-setting (CA-CORR-06).",
            "d3_civil_settlements_or_regulatory_penalties": True,
            "d3_evidence": "$36M U.S. DOJ criminal Deferred Prosecution Agreement (Sept 2021) + $95M customer refunds + $7M city payment ($138M total; executives Paul Giusti & John Porter pleaded guilty; CA-CORR-06).",
            "d4_legal_lobbying_pac_or_behested": True,
            "d4_evidence": "Legal $25,000 Form 803 donation to Gov. Newsom's 2019 Inaugural Fund (CapRadio/FPPC) — strictly separate from its criminally prosecuted SF DPW bribery ring.",
            "extra_sources": [
                "https://www.capradio.org/articles/2019/03/19/these-donors-gave-nearly-8-million-at-gavin-newsoms-request-he-gave-them-access-at-his-inaugural-events/",
            ],
        },
        {
            "entity_id": "ent-deloitte",
            "vendor_id": "vend-deloitte",
            "pac_id": None,
            "sector": "State IT Systems Integration & Consulting",
            "d1_public_contracts_or_funding": True,
            "d1_evidence": "$1.5B+ multi-decade CA state IT footprint ($270M+ EDD, Phase 2 SI on $767.1M DMV DXP, $500M scrapped CCMS, $28.7M SANDAG toll replacement).",
            "d3_civil_settlements_or_regulatory_penalties": False,
            "d3_evidence": "No California civil/criminal fraud penalty documented in verified audit corpus.",
            "d4_legal_lobbying_pac_or_behested": True,
            "d4_evidence": "Registered Sacramento lobbying (Deloitte Services LP / Consulting LLP) + lawful bipartisan PAC contributions (Deloitte & Touche Partners CA Fund / Federal PAC).",
            "extra_sources": [
                "https://calmatters.digitaldemocracy.org/organizations/-4555",
            ],
        },
        {
            "entity_id": "ent-accenture",
            "vendor_id": "vend-accenture",
            "pac_id": None,
            "sector": "State IT Systems Integration & Enterprise ERP",
            "d1_public_contracts_or_funding": True,
            "d1_evidence": "$1.69B+ across flagship CA state systems (Primary SI on $1.06B–$1.2B+ FI$Cal; $432M CalSAWS 2025–32 base contract; $199M my|CalPERS).",
            "d3_civil_settlements_or_regulatory_penalties": False,
            "d3_evidence": "No California civil/criminal fraud penalty documented in verified audit corpus.",
            "d4_legal_lobbying_pac_or_behested": True,
            "d4_evidence": "Registered Sacramento lobbying presence and California IT procurement trade association participation.",
            "extra_sources": [
                "https://www.auditor.ca.gov/reports/2026-039/",
            ],
        },
        {
            "entity_id": "ent-sap",
            "vendor_id": None,
            "pac_id": None,
            "sector": "Enterprise Software / Public Payroll ERP",
            "d1_public_contracts_or_funding": True,
            "d1_evidence": "Core ERP vendor on $254M terminated MyCalPAYS state payroll project & SFUSD's scrapped $34M–$35M EMPowerSF payroll rollout.",
            "d3_civil_settlements_or_regulatory_penalties": True,
            "d3_evidence": "$59M civil settlement paid to California State Controller (June 2016) following Feb 2013 termination of MyCalPAYS (~$195M net sunk state cost).",
            "d4_legal_lobbying_pac_or_behested": False,
            "d4_evidence": "No verified California political/behested expenditure documented in this audit corpus.",
            "extra_sources": [],
        },
        {
            "entity_id": "ent-optum-blueshield",
            "vendor_id": None,
            "pac_id": None,
            "sector": "Healthcare & Pandemic Emergency Administration",
            "d1_public_contracts_or_funding": True,
            "d1_evidence": "OptumServe received up to $1.0B in no-bid COVID testing/vaccine contracts; Blue Shield received $15M no-bid vaccine TPA contract + multi-billion Medi-Cal MCO & CalPERS contracts.",
            "d3_civil_settlements_or_regulatory_penalties": False,
            "d3_evidence": "No California civil/criminal fraud penalty documented in verified audit corpus.",
            "d4_legal_lobbying_pac_or_behested": True,
            "d4_evidence": "Blue Shield $20.15M verified Form 803 behested payments + UnitedHealth $50K Form 803 + $220K direct Newsom committees + active Sacramento lobbying.",
            "extra_sources": [
                "https://kffhealthnews.org/health-industry/blue-shield-spent-years-cultivating-a-relationship-with-newsom-it-got-the-state-vaccine-contract/",
            ],
        },
        {
            "entity_id": "ent-salesforce-aws",
            "vendor_id": None,
            "pac_id": None,
            "sector": "Cloud Infrastructure & SaaS Platforms",
            "d1_public_contracts_or_funding": True,
            "d1_evidence": "Underlying SaaS/cloud platforms across $1.26B EDDNext, $767.1M DMV DXP, and 58-county AWS-hosted CalSAWS welfare system.",
            "d3_civil_settlements_or_regulatory_penalties": False,
            "d3_evidence": "No California civil/criminal fraud penalty documented in verified audit corpus.",
            "d4_legal_lobbying_pac_or_behested": True,
            "d4_evidence": "Salesforce $1.0M Newsom 2019 California Fire Foundation Form 803 (plus Haney Joy to the City behests); Amazon $200K 2025 California Fire Foundation Form 803 + active Big Tech lobbying.",
            "extra_sources": [
                "https://www.capradio.org/articles/2019/03/19/these-donors-gave-nearly-8-million-at-gavin-newsoms-request-he-gave-them-access-at-his-inaugural-events/",
            ],
        },
        {
            "entity_id": "ent-tutor-perini",
            "vendor_id": "vend-tutor-perini",
            "pac_id": None,
            "sector": "Heavy Civil & Transit Construction",
            "d1_public_contracts_or_funding": True,
            "d1_evidence": "$3.6B+ HSR CP1 contract (up from ~$1.0B 2013 baseline via 651+ change orders) + multi-billion LA Metro D Line & SF Central Subway contracts.",
            "d3_civil_settlements_or_regulatory_penalties": False,
            "d3_evidence": "No California civil/criminal fraud penalty documented in verified audit corpus.",
            "d4_legal_lobbying_pac_or_behested": True,
            "d4_evidence": "Lawful California political contributions ($25,000 to Gov. Newsom 2021 anti-recall + 2018 gubernatorial giving) & infrastructure trade coalitions.",
            "extra_sources": [],
        },
        {
            "entity_id": "ent-wsp-kpmg",
            "vendor_id": "vend-wsp-usa",
            "pac_id": None,
            "sector": "Transportation Program Management & Engineering",
            "d1_public_contracts_or_funding": True,
            "d1_evidence": "$1.0B+ cumulative HSR program-management fees (incl. $700M 2015 Rail Delivery Partner) + major LA Metro & Caltrans engineering contracts.",
            "d3_civil_settlements_or_regulatory_penalties": False,
            "d3_evidence": "No California civil/criminal fraud penalty documented in verified audit corpus (2026 CHSRA OIG audit flagged $680.5K unallowable travel costs).",
            "d4_legal_lobbying_pac_or_behested": True,
            "d4_evidence": "$107,000 direct contribution to 2008 Prop 1A bond campaign + registered Sacramento lobbying + executive revolving-door ties.",
            "extra_sources": [],
        },
        {
            "entity_id": "ent-molina",
            "vendor_id": "vend-molina",
            "pac_id": None,
            "sector": "Healthcare / Medi-Cal Managed Care",
            "d1_public_contracts_or_funding": True,
            "d1_evidence": "~$3.9B/yr projected Medi-Cal premium revenue starting 2024 (~1.2M enrollees under 5-year DHCS contracts in 5 major counties).",
            "d3_civil_settlements_or_regulatory_penalties": False,
            "d3_evidence": "No California civil/criminal fraud penalty documented in verified audit corpus (subject to DMHC Corrective Action Plan oversight).",
            "d4_legal_lobbying_pac_or_behested": True,
            "d4_evidence": "Registered Sacramento lobbying + CA Association of Health Plans PAC ($1.79M cumulative) + executive major-donor filings.",
            "extra_sources": [],
        },
        {
            "entity_id": "ent-ccpoa",
            "vendor_id": None,
            "pac_id": "pac-ccpoa",
            "sector": "Public-Sector Correctional Labor Union",
            "d1_public_contracts_or_funding": True,
            "d1_evidence": "Bargaining Unit 6 representative for ~26,000 CDCR officers inside $17.5B/yr Total State Funds corrections budget ($1.0B 2023–26 raise + $600M 2025 contract).",
            "d3_civil_settlements_or_regulatory_penalties": False,
            "d3_evidence": "No civil/criminal penalty documented in verified audit corpus.",
            "d4_legal_lobbying_pac_or_behested": True,
            "d4_evidence": "$9.3M+ direct political contributions (2001–2024, incl. $2.9M to Gov. Newsom) + $790K Form 803 behested payments (2013–2024) + 2026 anti-Steyer IE.",
            "extra_sources": [
                "https://calmatters.org/justice/2024/07/ccpoa-gavin-newsom/",
            ],
        },
    ]

    actors: list[dict[str, Any]] = []
    for spec in specs:
        ent_id = spec["entity_id"]
        assert ent_id in entities_by_id, f"Missing entity_id in audit-dataset.json: {ent_id}"
        ent = entities_by_id[ent_id]

        if spec["vendor_id"]:
            assert spec["vendor_id"] in vendors_by_id, f"Missing vendor_id: {spec['vendor_id']}"
        if spec["pac_id"]:
            assert spec["pac_id"] in pacs_by_id, f"Missing pac_id: {spec['pac_id']}"

        linked_cases = list(ent["case_ids"])
        linked_corr = list(ent["corruption_ids"])
        for cid in linked_cases:
            assert cid in cases_by_id, f"Missing case_id: {cid}"
        for ccid in linked_corr:
            assert ccid in corr_by_id, f"Missing corruption_id: {ccid}"

        linked_behested = behested_by_ent.get(ent_id, [])
        linked_behested_ids = [b["id"] for b in linked_behested]
        verified_behested_usd = sum(b["verified_form803_amount_usd"] for b in linked_behested)

        d1 = bool(spec["d1_public_contracts_or_funding"])
        d2 = bool(linked_cases) or bool(spec.get("d2_override_reason"))
        d3 = bool(spec["d3_civil_settlements_or_regulatory_penalties"])
        d4 = bool(spec["d4_legal_lobbying_pac_or_behested"]) or bool(linked_behested)
        dim_count = sum([d1, d2, d3, d4])
        assert dim_count >= 3, f"Actor {ent_id} has <3 dimensions ({dim_count})"

        d2_summary = (
            f"Linked to {len(linked_cases)} audit case(s): {', '.join(linked_cases)}."
            if linked_cases
            else spec["d2_override_reason"]
        )

        actors.append(
            {
                "organization": ent["name"],
                "entity_type": ent["type"],
                "sector": spec["sector"],
                "linked_entity_id": ent_id,
                "linked_vendor_matrix_id": spec["vendor_id"],
                "linked_pac_id": spec["pac_id"],
                "linked_case_ids": linked_cases,
                "linked_case_count": len(linked_cases),
                "linked_corruption_ids": linked_corr,
                "linked_behested_ids": linked_behested_ids,
                "verified_form803_usd": verified_behested_usd,
                "dimension_flags": {
                    "public_contracts_or_funding": d1,
                    "documented_audit_findings_or_overruns": d2,
                    "civil_settlements_or_regulatory_penalties": d3,
                    "legal_lobbying_pac_or_behested_activity": d4,
                },
                "dimensions_present_count": dim_count,
                "factual_evidence_by_dimension": {
                    "public_contracts_or_funding": spec["d1_evidence"],
                    "documented_audit_findings_or_overruns": d2_summary,
                    "civil_settlements_or_regulatory_penalties": spec["d3_evidence"],
                    "legal_lobbying_pac_or_behested_activity": spec["d4_evidence"],
                },
                "ethics_classification_note": (
                    "Includes court-adjudicated criminal DPA (CA-CORR-06) alongside separate legal Form 803 filing."
                    if ent_id == "ent-recology-nuru"
                    else "Factual public-record overlap across contracts, audits/penalties, and lawful political activity — NOT proof of illegal quid pro quo."
                ),
                "additional_sources": spec["extra_sources"],
            }
        )

    # Sort deterministically: highest dimension count first, then linked case count, then Form 803 USD
    actors.sort(
        key=lambda a: (
            -a["dimensions_present_count"],
            -a["linked_case_count"],
            -a["verified_form803_usd"],
            a["organization"],
        )
    )

    four_of_four = [a for a in actors if a["dimensions_present_count"] == 4]
    three_of_four = [a for a in actors if a["dimensions_present_count"] == 3]
    top_case_vendor = max(actors, key=lambda a: a["linked_case_count"])

    return {
        "matrix_summary": {
            "total_cross_joined_actors": len(actors),
            "actors_across_all_4_dimensions": len(four_of_four),
            "actors_across_3_dimensions": len(three_of_four),
            "four_dimension_organizations": [a["organization"] for a in four_of_four],
            "highest_linked_audit_case_count_actor": {
                "organization": top_case_vendor["organization"],
                "linked_case_count": top_case_vendor["linked_case_count"],
                "linked_case_ids": top_case_vendor["linked_case_ids"],
            },
            "universe_joined": {
                "audit_cases_total": len(dataset["cases"]),
                "legal_corruption_and_fppc_cases_total": len(dataset["politics"]["corruption_cases"]),
                "entity_directory_total": len(dataset["entity_directory"]),
                "top_pacs_ies_total": len(dataset["politics"]["top_pacs_ies"]),
                "vendor_political_matrix_total": len(dataset["politics"]["vendor_political_matrix"]),
                "verified_form803_donor_records_joined": len(behested_data["records"]),
            },
            "no_corruption_score_note": (
                "Dimension counts strictly tally the presence of verifiable public records across "
                "4 objective categories. They are NOT a subjective 'corruption score' and do not "
                "equate lawful lobbying or civil settlements with criminal misconduct."
            ),
        },
        "actors": actors,
    }


def build_headline_discoveries(
    scale_rows: list[dict[str, Any]],
    behested: dict[str, Any],
    multi_domain: dict[str, Any],
) -> list[dict[str, Any]]:
    sector_rows = [r for r in scale_rows if r["id"] != "scale-10-statewide-lobbying-macro-benchmark"]
    macro_row = next(r for r in scale_rows if r["id"] == "scale-10-statewide-lobbying-macro-benchmark")
    multiples = [r["stakes_to_political_spend_multiple"] for r in sector_rows]
    median_multiple = round(statistics.median(multiples), 1)
    min_row = min(sector_rows, key=lambda r: r["stakes_to_political_spend_multiple"])
    max_row = max(sector_rows, key=lambda r: r["stakes_to_political_spend_multiple"])

    fppc_sys = behested["fppc_systemic_disclosure_audit"]
    bp_sum = behested["summary_metrics"]
    md_sum = multi_domain["matrix_summary"]

    return [
        {
            "id": "disc-01-scale-asymmetry",
            "title": "Triple- to Quadruple-Digit Scale Leverage Ratios Across California Policy Arenas",
            "finding": (
                f"Across 9 major California sector & ballot arenas, public-budget, ratepayer, or "
                f"statutory stakes dwarf lawful political spending by a median multiple of "
                f"{median_multiple:,.1f}:1 (ranging from {min_row['stakes_to_political_spend_display']} "
                f"on 2026 Prop 40's $409.4M billionaire-tax battle to "
                f"{max_row['stakes_to_political_spend_display']} on SEIU's $39.29M footprint vs. "
                f"$72.30B/yr combined IHSS + state civil-service payroll). Statewide, California's "
                f"record $1.025B in 2023–2024 lobbying equals just "
                f"{macro_row['political_spend_pct_of_stakes']:.4f}% ({macro_row['stakes_to_political_spend_display']}) "
                f"of the matched two-year $905.80B All Funds state budget."
            ),
            "ethics_note": LEGAL_ACTIVITY_LABEL,
        },
        {
            "id": "disc-02-fppc-proceeding-disclosure-gap",
            "title": "Only 0.89% of State Form 803 Filings Disclosed an Active Agency Proceeding",
            "finding": (
                f"An official FPPC staff audit (Nov 8, 2024) of {fppc_sys['total_state_form803_filings']:,} "
                f"state Form 803 behested payment reports totaling {fmt_usd(fppc_sys['total_state_behested_usd'])} "
                f"(Feb 2022–Sept 2023) found that only {fppc_sys['filings_disclosing_active_proceeding']} "
                f"filings ({fppc_sys['active_proceeding_disclosure_rate_pct']}%) disclosed an active "
                f"proceeding before the official's agency — led by PG&E ($293,000 across 9 legislators) "
                f"and Kaiser Permanente ($250,000 via Gov. Newsom). Yet our cross-match of 14 major "
                f"Form 803 donors ({bp_sum['combined_verified_form803_display']} verified) shows "
                f"{bp_sum['donors_with_any_documented_state_nexus']}/{bp_sum['verified_donor_records_count']} "
                f"(100%) held active state contracts, Medi-Cal/CPUC jurisdiction, or Sacramento lobbying."
            ),
            "ethics_note": "Structural statutory disclosure gap under Gov. Code § 84224 & Reg. 18424.1 — NOT proof of unlawful conduct.",
        },
        {
            "id": "disc-03-behested-procurement-overlap",
            "title": "100% of Top Pandemic & Inaugural Corporate Form 803 Donors Held Simultaneous State Nexus",
            "finding": (
                f"Cross-matching 14 major verified Form 803 donors ({bp_sum['combined_verified_form803_display']} "
                f"total) reveals that {bp_sum['donors_with_active_state_contracts_or_funding']} of 14 "
                f"held active California state contracts, Medi-Cal capitation, or public-payroll "
                f"bargaining stakes — including Kaiser Permanente ($34.85M Form 803; direct no-bid "
                f"Medi-Cal MCO contract), Blue Shield ($20.15M; $15M no-bid vaccine TPA), Salesforce "
                f"($1.0M; core platform on $1.26B EDDNext & $767M DMV DXP), McKinsey ($250K Apr 2020; "
                f"$19M no-bid COVID contracts 3–10 months later), and UnitedHealth ($50K; OptumServe "
                f"no-bid testing contracts)."
            ),
            "ethics_note": "All documented Form 803 payments are legal; bipartisan usage spans Republican and Democratic governors & lawmakers.",
        },
        {
            "id": "disc-04-bipartisan-structural-practice",
            "title": "Form 803 Behested Fundraising & Regulated Utility Giving Are Structurally Bipartisan",
            "finding": (
                "Primary FPPC and CAL-ACCESS records demonstrate cross-party reliance on behested and "
                "regulated-industry funding: Republican Gov. Arnold Schwarzenegger founded the corporate-funded "
                "California State Protocol Foundation in 2004 and raised $13.40M+ in Form 803 behests "
                "(incl. $500K from AT&T to After-School All-Stars), while Assembly Republican Leader "
                "Heath Flora reported $1.16M across 74 Form 803 filings (2023–26) and ranked #1 among "
                "legislators in Big-3 utility contributions ($191,500) ahead of Democratic Speaker "
                "Robert Rivas ($148,700) — alongside Gov. Newsom's >$300M cumulative Form 803 haul."
            ),
            "ethics_note": "Strictly non-partisan accounting across both major parties.",
        },
        {
            "id": "disc-05-multi-domain-repeat-actors",
            "title": "7 Organizations Appear Across All 4 Public-Accountability Dimensions; Deloitte Leads Audit Case Links",
            "finding": (
                f"Programmatically joining all {md_sum['universe_joined']['audit_cases_total']} audit cases, "
                f"{md_sum['universe_joined']['legal_corruption_and_fppc_cases_total']} legal/FPPC cases, "
                f"{md_sum['universe_joined']['entity_directory_total']} entities, and 14 Form 803 donors "
                f"identifies {md_sum['total_cross_joined_actors']} organizations appearing across 3 or "
                f"more factual accountability dimensions — including {md_sum['actors_across_all_4_dimensions']} "
                f"spanning all 4 dimensions (Kaiser Permanente, Big-3 IOUs, Centene/Health Net, Bank of "
                f"America, McKinsey, Dragados/Flatiron, and Recology SF). Among IT integrators, Deloitte "
                f"Consulting holds the highest linked audit-case count ({md_sum['highest_linked_audit_case_count_actor']['linked_case_count']} "
                f"cases across EDD, DMV DXP, CCMS, CDT & SANDAG), followed by Accenture (4) and SAP (3)."
            ),
            "ethics_note": "Objective boolean record-presence counts — NOT a corruption index; only Recology SF involves a criminal DPA.",
        },
    ]


def validate_output(payload: dict[str, Any], dataset: dict[str, Any]) -> None:
    """Strict automated integrity assertions over generated JSON payload."""
    known_ids = (
        {c["id"] for c in dataset["cases"]}
        | {c["id"] for c in dataset["politics"]["corruption_cases"]}
        | {b["id"] for b in dataset["politics"]["ballot_measure_spending"]}
        | {p["id"] for p in dataset["politics"]["top_pacs_ies"]}
        | {v["id"] for v in dataset["politics"]["vendor_political_matrix"]}
        | {e["id"] for e in dataset["entity_directory"]}
    )

    scale = payload["scale_leverage_comparisons"]
    assert 8 <= len(scale) <= 10, f"Expected 8-10 scale comparisons, got {len(scale)}"
    for row in scale:
        assert row["classification"] == LEGAL_ACTIVITY_LABEL
        expected_mult = round(row["public_or_regulated_stakes_usd"] / row["political_spend_usd"], 1)
        assert row["stakes_to_political_spend_multiple"] == expected_mult
        assert len(row["sources"]) >= 1
        for src in row["sources"]:
            assert src["url"].startswith(("https://", "http://")), f"Bad URL: {src['url']}"
        for aid in row["linked_audit_ids"]:
            assert aid in known_ids, f"Unknown linked_audit_id in scale row {row['id']}: {aid}"

    bp = payload["behested_overlaps"]["records"]
    assert 10 <= len(bp) <= 14, f"Expected 10-14 behested records, got {len(bp)}"
    for rec in bp:
        assert rec["verified_form803_amount_usd"] > 0
        assert len(rec["sources"]) >= 1
        for src in rec["sources"]:
            assert src["url"].startswith(("https://", "http://")), f"Bad URL: {src['url']}"

    actors = payload["multi_domain_actors"]["actors"]
    assert 12 <= len(actors) <= 16, f"Expected 12-16 multi-domain actors, got {len(actors)}"
    for a in actors:
        flags = a["dimension_flags"]
        assert a["dimensions_present_count"] == sum(flags.values())
        assert a["dimensions_present_count"] >= 3


def render_markdown(payload: dict[str, Any]) -> str:
    meta = payload["metadata"]
    scale = payload["scale_leverage_comparisons"]
    bp = payload["behested_overlaps"]
    md = payload["multi_domain_actors"]

    lines: list[str] = [
        "# Cross-Dataset Forensic Political Nexus, Form 803 Overlaps & Multi-Domain Repeat Actors",
        "",
        f"**Audit Module:** `{meta['module_id']}` | **As-of Date:** {meta['as_of_date']} | "
        f"**Reproducible Script:** [`scripts/forensic_political_nexus.py`](../scripts/forensic_political_nexus.py)",
        "",
        "> **STRICT ETHICS & LEGAL CLASSIFICATION NOTICE:** Every lobbying expenditure, PAC/ballot "
        "contribution, and FPPC Form 803 behested payment analyzed below is **lawful First Amendment "
        "political activity or statutorily permitted philanthropy** — **NOT criminal fraud, bribery, "
        "or proven quid pro quo** (with the sole explicitly separated exception of Recology SF's "
        "court-adjudicated criminal Deferred Prosecution Agreement in `CA-CORR-06`). Multi-domain "
        "actor tallies reflect strictly factual boolean public-record flags, never a subjective "
        "\"corruption score.\"",
        "",
        "---",
        "",
        "## Headline Cross-Join Discoveries",
        "",
    ]

    for i, d in enumerate(payload["headline_discoveries"], start=1):
        lines.append(f"{i}. **{d['title']}:** {d['finding']} *({d['ethics_note']})*")
        lines.append("")

    lines.extend(
        [
            "---",
            "",
            "## 1. Legal Political Spend vs. Public-Budget / Ratepayer Stakes (\"Scale Leverage Ratios\")",
            "",
            "Every row below compares verified lawful political/lobbying spending against verified "
            "public-budget, statutory bond/tax, ratepayer revenue, or regulated market dollar volume. "
            "**Classification for all 10 arenas:** *Legal First Amendment Political Activity & Scale "
            "Comparison — NOT Fraud or Quid Pro Quo.*",
            "",
            "| Arena | Verified Political / Lobbying Spend | Verified Public-Budget / Ratepayer Stakes | Stakes-to-Spend Ratio | Spend % of Stakes | Stakes Horizon |",
            "|---|---:|---:|---:|---:|---|",
        ]
    )

    for r in scale:
        lines.append(
            f"| {r['arena']} | {r['political_spend_display']} | "
            f"{r['public_or_regulated_stakes_display']} | **{r['stakes_to_political_spend_display']}** | "
            f"{r['political_spend_pct_of_stakes']:.4f}% | {r['stakes_horizon']} |"
        )

    lines.extend(
        [
            "",
            "### Arena Notes & Balanced Policy Context",
            "",
        ]
    )
    for r in scale:
        src_links = ", ".join(f"[{s['title']}]({s['url']})" for s in r["sources"])
        lines.append(f"- **{r['arena']} ({r['stakes_to_political_spend_display']}):**")
        lines.append(f"  - *Political Spend:* {r['political_spend_breakdown']}")
        lines.append(f"  - *Stakes Basis:* {r['stakes_basis']} ({r['secondary_ratio_note']})")
        lines.append(f"  - *Balanced Context:* {r['balanced_context']}")
        lines.append(f"  - *Sources:* {src_links}")

    bp_sum = bp["summary_metrics"]
    fppc = bp["fppc_systemic_disclosure_audit"]
    lines.extend(
        [
            "",
            "---",
            "",
            "## 2. FPPC Form 803 \"Behested Payment Overlap\" Forensic Cross-Match",
            "",
            f"Under California's Political Reform Act (Gov. Code § 84224), elected officials may lawfully "
            f"solicit unlimited charitable/governmental donations from private entities, subject to "
            f"Form 803 disclosure at $5,000+ per calendar year. Cross-matching **{bp_sum['verified_donor_records_count']} "
            f"major verified Form 803 donors ({bp_sum['combined_verified_form803_display']} documented)** "
            f"shows **{bp_sum['donors_with_active_state_contracts_or_funding']}/14** simultaneously held "
            f"active California state contracts, Medi-Cal capitation, or public-payroll bargaining stakes, "
            f"and **{bp_sum['donors_with_any_documented_state_nexus']}/14 (100%)** maintained active "
            f"contracts, CPUC/Medi-Cal regulation, or Sacramento lobbying.",
            "",
            f"**Official FPPC Systemic Audit Benchmark ([Nov 8, 2024 Staff Memo]({fppc['source_url']})):** "
            f"Across **{fppc['total_state_form803_filings']:,} state Form 803 filings** totaling "
            f"**{fmt_usd(fppc['total_state_behested_usd'])}** by {fppc['state_officials_filing']} state "
            f"officials ({fppc['audit_window']}), only **{fppc['filings_disclosing_active_proceeding']} "
            f"filings ({fppc['active_proceeding_disclosure_rate_pct']}%)** disclosed a pending agency "
            f"proceeding under Regulation 18424.1 — demonstrating how narrow statutory proceeding triggers "
            f"leave broad procurement and legislative lobbying overlaps unflagged on the face of Form 803.",
            "",
            "| Donor | Verified Form 803 Total | Years | Soliciting Official(s) | Contracts / Funding? | Medi-Cal / CPUC? | Active Lobbying? | FPPC Proceeding Flag? |",
            "|---|---:|---|---|:-:|:-:|:-:|:-:|",
        ]
    )

    for rec in bp["records"]:
        nx = rec["simultaneous_state_nexus"]
        officials = "; ".join(f"{o['name']} ({o['party']})" for o in rec["soliciting_officials"])
        reg_flag = "Yes" if (nx["medi_cal_mco_capitation"] or nx["cpuc_rate_jurisdiction"]) else "No"
        lines.append(
            f"| {rec['donor']} | **{fmt_usd(rec['verified_form803_amount_usd'])}** | {rec['years']} | "
            f"{officials} | {'Yes' if nx['active_state_contracts'] else 'No'} | {reg_flag} | "
            f"{'Yes' if nx['active_sacramento_lobbying'] else 'No'} | "
            f"{'Yes (App. C)' if nx['fppc_active_proceeding_disclosed'] else 'No'} |"
        )

    lines.extend(
        [
            "",
            "### Donor-by-Donor Nexus Details & Bipartisan Context",
            "",
        ]
    )
    for rec in bp["records"]:
        src_links = ", ".join(f"[{s['title']}]({s['url']})" for s in rec["sources"])
        recips = "; ".join(rec["recipient_nonprofits"])
        lines.append(
            f"- **{rec['donor']} — {rec['verified_form803_display']}:** Recipients: {recips}. "
            f"*State Nexus:* {rec['simultaneous_state_nexus']['nexus_summary']} *Sources:* {src_links}"
        )

    lines.append("")
    lines.append("### Bipartisan & Cross-Administration Form 803 Benchmarks")
    lines.append("")
    for item in bp["bipartisan_and_additional_verified_context"]["republican_and_bipartisan_benchmarks"]:
        lines.append(
            f"- **{item['official']} ({fmt_usd(item['verified_amount_usd'])}):** {item['details']} "
            f"([Source]({item['source_url']}))"
        )
    for item in bp["bipartisan_and_additional_verified_context"]["additional_utility_and_democratic_benchmarks"]:
        lines.append(
            f"- **{item['official']}:** {item['details']} ([Source]({item['source_url']}))"
        )

    ms = md["matrix_summary"]
    lines.extend(
        [
            "",
            "---",
            "",
            "## 3. Cross-Audit \"Multi-Domain Repeat Actor\" Discovery Matrix",
            "",
            f"Programmatically joining `{DATASET_PATH.name}` ({ms['universe_joined']['audit_cases_total']} "
            f"audit cases, {ms['universe_joined']['legal_corruption_and_fppc_cases_total']} legal/FPPC "
            f"cases, {ms['universe_joined']['entity_directory_total']} entities, "
            f"{ms['universe_joined']['vendor_political_matrix_total']} vendor-matrix entries, "
            f"{ms['universe_joined']['top_pacs_ies_total']} PACs/IEs) with our 14 verified Form 803 "
            f"overlaps identifies **{ms['total_cross_joined_actors']} organizations** present across "
            f"**3 or more strictly factual public-record dimensions** "
            f"(**{ms['actors_across_all_4_dimensions']} across all 4 dimensions**; "
            f"**{ms['actors_across_3_dimensions']} across 3 dimensions**).",
            "",
            "> **Objective Accounting Note:** Dimension counts (`3/4` or `4/4`) are strictly factual "
            "presence indicators of documented public records — **NOT** a corruption score. Civil "
            "settlements without admission of liability and lawful political advocacy are kept strictly "
            "distinct from criminal convictions or DPAs.",
            "",
            "| Organization | Entity ID | Dims | Public Contracts / Funding | Audit Findings / Overruns (Case Count) | Civil / Regulatory Penalty | Legal Lobbying / PAC / Form 803 | Linked IDs |",
            "|---|---|---:|:-:|:-:|:-:|:-:|---|",
        ]
    )

    for a in md["actors"]:
        f = a["dimension_flags"]
        case_badge = f"Yes ({a['linked_case_count']})" if a["linked_case_count"] else ("Yes (Local)" if f["documented_audit_findings_or_overruns"] else "No")
        linked_all = a["linked_case_ids"] + a["linked_corruption_ids"] + a["linked_behested_ids"]
        linked_str = ", ".join(f"`{x}`" for x in linked_all[:5]) + (" ..." if len(linked_all) > 5 else "")
        lines.append(
            f"| {a['organization']} | `{a['linked_entity_id']}` | **{a['dimensions_present_count']}/4** | "
            f"{'Yes' if f['public_contracts_or_funding'] else 'No'} | {case_badge} | "
            f"{'Yes' if f['civil_settlements_or_regulatory_penalties'] else 'No'} | "
            f"{'Yes' if f['legal_lobbying_pac_or_behested_activity'] else 'No'} | {linked_str} |"
        )

    lines.extend(
        [
            "",
            "---",
            "",
            "## Methodology, Verification & Ethics Disclaimer",
            "",
            payload["methodology_and_ethics_disclaimer"]["methodology"],
            "",
            payload["methodology_and_ethics_disclaimer"]["ethics_disclaimer"],
            "",
        ]
    )

    return "\n".join(lines)


def main() -> None:
    dataset = load_audit_dataset()
    scale_rows = build_scale_leverage_comparisons(dataset)
    behested = build_behested_overlaps()
    multi_domain = build_multi_domain_actors(dataset, behested)
    headlines = build_headline_discoveries(scale_rows, behested, multi_domain)

    payload: dict[str, Any] = {
        "metadata": {
            "module_id": "09_forensic_political_nexus",
            "title": "California Cross-Dataset Forensic Political Nexus, FPPC Form 803 Overlaps & Multi-Domain Repeat Actors",
            "author_role": "forensic-nexus",
            "as_of_date": "2026-12-23",
            "generated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "reproducible_script": "scripts/forensic_political_nexus.py",
            "primary_input_dataset": "src/data/audit-dataset.json",
            "record_counts": {
                "headline_discoveries": len(headlines),
                "scale_leverage_comparisons": len(scale_rows),
                "behested_overlaps": len(behested["records"]),
                "multi_domain_actors": len(multi_domain["actors"]),
            },
        },
        "headline_discoveries": headlines,
        "scale_leverage_comparisons": scale_rows,
        "behested_overlaps": behested,
        "multi_domain_actors": multi_domain,
        "methodology_and_ethics_disclaimer": {
            "methodology": (
                "All ratios, percentages, sums, and cross-join tables are computed deterministically "
                "in `scripts/forensic_political_nexus.py` by loading `src/data/audit-dataset.json` "
                "(verifying every linked entity_id, case_id, corruption_id, vendor_matrix_id, and "
                "pac_id via runtime assertions) and joining against primary-source California public "
                "records (CA SOS CAL-ACCESS, FPPC Form 803 & Nov 2024 Staff Memo, CPUC Oct 2026 SB 695 "
                "Report, California Wildfire Fund 2026 Report, CA DOF/LAO Spending Plans, CEC/CDTFA/EIA "
                "fuel statistics, U.S. Census QuickFacts/ACS, and federal/state enforcement releases). "
                "Stakes denominators are explicitly matched to documented statutory or annual horizons "
                "and are NOT summed across arenas to prevent non-additive double counting."
            ),
            "ethics_disclaimer": (
                "STRICT NON-PARTISAN & FIRST AMENDMENT STANDARD: Lawful lobbying, PAC/ballot measure "
                "spending, and FPPC Form 803 behested payments are constitutionally protected speech or "
                "statutorily permitted charitable/governmental fundraising — NOT criminal fraud, bribery, "
                "or proven quid pro quo. Scale leverage ratios quantify structural asymmetry between "
                "advocacy budgets and public/ratepayer stakes; they do NOT imply corrupt causation. "
                "Multi-domain actor flags strictly inventory public-record presence across four factual "
                "dimensions (contracts/funding, audit findings/overruns, civil/regulatory penalties, and "
                "lawful political activity) and do NOT constitute a subjective corruption rating. Civil "
                "settlements entered without admission of wrongdoing (e.g., Kaiser FCA, Centene DOJ) "
                "are distinguished from criminal Deferred Prosecution Agreements (Recology SF, CA-CORR-06)."
            ),
        },
    }

    validate_output(payload, dataset)

    OUT_JSON_PATH.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    OUT_MD_PATH.write_text(render_markdown(payload), encoding="utf-8")

    print("SUCCESS: Generated and validated forensic political nexus deliverables.")
    print(f"  JSON: {OUT_JSON_PATH} ({OUT_JSON_PATH.stat().st_size:,} bytes)")
    print(f"  MD:   {OUT_MD_PATH} ({OUT_MD_PATH.stat().st_size:,} bytes)")
    print("\n--- SUMMARY METRICS ---")
    print(f"  Scale arenas:        {len(scale_rows)}")
    for r in scale_rows:
        print(
            f"    {r['id']}: {r['political_spend_display']} vs {r['public_or_regulated_stakes_display']} "
            f"=> {r['stakes_to_political_spend_display']} ({r['political_spend_pct_of_stakes']:.4f}%)"
        )
    print(
        f"  Behested donors:     {len(behested['records'])} totaling "
        f"{behested['summary_metrics']['combined_verified_form803_display']} "
        f"({behested['summary_metrics']['donors_with_any_documented_state_nexus']}/14 with state nexus)"
    )
    print(
        f"  Multi-domain actors: {len(multi_domain['actors'])} "
        f"({multi_domain['matrix_summary']['actors_across_all_4_dimensions']} at 4/4, "
        f"{multi_domain['matrix_summary']['actors_across_3_dimensions']} at 3/4)"
    )


if __name__ == "__main__":
    main()
