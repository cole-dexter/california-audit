#!/usr/bin/env python3
"""
build_dataset.py — Repeatable Data Synthesis & Integrity Pipeline
for the California Public Spending Audit interactive website.

Reads:
  - research/01_verified_fraud.json
  - research/02_waste_and_overruns.json
  - research/03_money_and_politics.json
  - data/budget_context.json

Produces:
  - src/data/audit-dataset.json  (normalized, deduplicated, cross-linked, schema-validated)
  - src/data/SCHEMA.md           (exact schema reference with live counts and sample records)
"""

from __future__ import annotations

import json
import math
import re
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
RESEARCH_DIR = ROOT / "research"
DATA_DIR = ROOT / "data"
OUT_DIR = ROOT / "src" / "data"

FRAUD_PATH = RESEARCH_DIR / "01_verified_fraud.json"
WASTE_PATH = RESEARCH_DIR / "02_waste_and_overruns.json"
POLITICS_PATH = RESEARCH_DIR / "03_money_and_politics.json"
BUDGET_PATH = DATA_DIR / "budget_context.json"

OUT_JSON = OUT_DIR / "audit-dataset.json"
OUT_SCHEMA = OUT_DIR / "SCHEMA.md"

VALID_DOMAINS = {
    "Fraud & Improper Payments",
    "Homelessness & Housing",
    "Infrastructure & Transit",
    "IT & Procurement",
    "Healthcare & Public Benefits",
    "Corrections & Utilities",
}

VALID_TAXONOMY_IDS = {
    "confirmed_fraud",
    "estimated_fraud",
    "improper_payments",
    "unverified_spending",
    "cost_overruns",
    "legal_political",
}

VALID_CORRUPTION_STATUS_BUCKETS = {
    "Convicted / Sentenced",
    "Guilty Plea",
    "Pending Indictment",
    "FPPC Civil Fine",
}


def load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def infer_publisher_from_source(src: dict[str, Any]) -> str:
    pub = (src.get("publisher") or "").strip()
    if pub:
        return pub
    title = (src.get("title") or "").strip()
    url = (src.get("url") or "").strip()
    # Check title prefixes like "DOJ USAO-CDCA: ...", "CalMatters: ..."
    if ":" in title:
        prefix = title.split(":", 1)[0].strip()
        if 2 <= len(prefix) <= 45 and not prefix.lower().startswith("http"):
            return prefix
    if " — " in title:
        prefix = title.split(" — ", 1)[0].strip()
        if 2 <= len(prefix) <= 60:
            return prefix
    host = urlparse(url).netloc.lower().replace("www.", "")
    host_map = {
        "justice.gov": "U.S. Department of Justice",
        "oig.hhs.gov": "U.S. HHS Office of Inspector General",
        "auditor.ca.gov": "California State Auditor",
        "information.auditor.ca.gov": "California State Auditor",
        "bsa.ca.gov": "California State Auditor",
        "lao.ca.gov": "California Legislative Analyst's Office (LAO)",
        "ebudget.ca.gov": "California Department of Finance",
        "dof.ca.gov": "California Department of Finance",
        "bcp.dof.ca.gov": "California Department of Finance",
        "calmatters.org": "CalMatters",
        "latimes.com": "Los Angeles Times",
        "laist.com": "LAist",
        "kqed.org": "KQED",
        "fppc.ca.gov": "Fair Political Practices Commission (FPPC)",
        "ballotpedia.org": "Ballotpedia",
        "ocdistrictattorney.gov": "Orange County District Attorney",
        "courthousenews.com": "Courthouse News Service",
        "consumerwatchdog.org": "Consumer Watchdog",
        "calsaws.org": "CalSAWS JPA",
        "stocktonia.org": "Stocktonia / CalMatters",
        "kalw.org": "KALW Public Media",
        "californiaradicaltransparency.com": "California Radical Transparency",
        "gov.ca.gov": "Office of Governor Gavin Newsom",
        "lhc.ca.gov": "Little Hoover Commission",
    }
    return host_map.get(host, host or "Primary Source")


def normalize_source(src: dict[str, Any]) -> dict[str, str]:
    url = (src.get("url") or "").strip()
    if not (url.startswith("https://") or url.startswith("http://")):
        raise ValueError(f"Invalid source URL: {url!r}")
    report_id = (src.get("report_id") or "").strip()
    if report_id.upper() == "N/A":
        report_id = ""
    return {
        "title": (src.get("title") or "").strip(),
        "publisher": infer_publisher_from_source(src),
        "date": (src.get("date") or "").strip(),
        "report_id": report_id,
        "url": url,
    }


def dedup_sources(sources: list[dict[str, Any]]) -> list[dict[str, str]]:
    seen: dict[str, dict[str, str]] = {}
    order: list[str] = []
    for raw in sources:
        norm = normalize_source(raw)
        key = norm["url"].rstrip("/")
        if key not in seen:
            seen[key] = norm
            order.append(key)
        else:
            existing = seen[key]
            if not existing["report_id"] and norm["report_id"]:
                existing["report_id"] = norm["report_id"]
            if len(norm["title"]) > len(existing["title"]):
                existing["title"] = norm["title"]
            if not existing["date"] and norm["date"]:
                existing["date"] = norm["date"]
    return [seen[k] for k in order]


def build_taxonomy() -> list[dict[str, str]]:
    return [
        {
            "id": "confirmed_fraud",
            "label": "Confirmed Criminal Fraud",
            "short_label": "Confirmed Fraud",
            "color_key": "crimson",
            "description": "Criminal convictions, guilty pleas, final criminal or civil restitution judgments, and verified electronic benefit thefts reimbursed by the State.",
            "badge_tone": "danger",
        },
        {
            "id": "estimated_fraud",
            "label": "Estimated / Suspected Fraud",
            "short_label": "Estimated Fraud",
            "color_key": "amber",
            "description": "Official agency fraud estimates, State Auditor flagged fraud exposure, and active criminal indictments where defendants are presumed innocent pending trial.",
            "badge_tone": "warning",
        },
        {
            "id": "improper_payments",
            "label": "Improper Payments & Error Exposure",
            "short_label": "Improper Payments",
            "color_key": "ochre",
            "description": "Overpayments, underpayments, unallowable reimbursements, and insufficient-documentation errors measured under federal/state compliance standards (CMS PERM, USDA SNAP PER, DOL PIIA) — not solely criminal fraud.",
            "badge_tone": "caution",
        },
        {
            "id": "unverified_spending",
            "label": "Unverified / Unaccounted Outcomes",
            "short_label": "Unverified Outcomes",
            "color_key": "slate",
            "description": "Public allocations and pass-through grants where auditors found missing outcome tracking, weak contract monitoring, or lack of verified cost-effectiveness — not proof that funds were stolen or produced zero services.",
            "badge_tone": "neutral",
        },
        {
            "id": "cost_overruns",
            "label": "Cost Overruns & Scrapped Projects",
            "short_label": "Cost Overruns",
            "color_key": "cobalt",
            "description": "Multi-year capital infrastructure, state IT modernization, and operating escalations with documented baseline resets, schedule slippage, or terminated sunk expenditures.",
            "badge_tone": "info",
        },
        {
            "id": "legal_political",
            "label": "Legal Political & Lobbying Flows",
            "short_label": "Legal Political",
            "color_key": "teal",
            "description": "Constitutionally protected or statutorily permitted lobbying, ballot measure campaigns, independent expenditures, and Form 803 behested payments — strictly separated from bribery or criminal corruption.",
            "badge_tone": "accent",
        },
    ]


def build_headline_metrics() -> list[dict[str, str]]:
    return [
        {
            "id": "kpi-edd-pandemic-fraud",
            "label": "EDD Pandemic Fraud Range",
            "value_display": "$20.0B–$32.6B",
            "sublabel": "Estimated fraud; $5.9B+ recovered (733 convictions)",
            "taxonomy_id": "estimated_fraud",
            "context_note": "Majority in federal self-certified PUA out of ~$177B paid (2020–21); EDD also logged ~$8.9B unverified claims. Excludes separate $1.5B CY 2023–24 improper payments.",
            "source_short": "CA State Auditor 2020-628.2 / EDD 2026",
        },
        {
            "id": "kpi-homelessness-unverified",
            "label": "Homelessness Unverified Allocation",
            "value_display": "$24.0B",
            "sublabel": "FY 2018–23 allocated; 3 of 5 audited programs lacked outcome data",
            "taxonomy_id": "unverified_spending",
            "context_note": "Allocated across 30+ programs and 9 agencies; Homekey & CalWORKs HSP were likely cost-effective, while HHAP, SRAP & ERF lacked consistent outcome data.",
            "source_short": "CA State Auditor 2023-102.1 (Apr 2024)",
        },
        {
            "id": "kpi-hsr-escalation",
            "label": "High-Speed Rail Escalation",
            "value_display": "$33B → $126B–$231B",
            "sublabel": "$15.88B spent through Aug 2026; zero mainline track laid",
            "taxonomy_id": "cost_overruns",
            "context_note": "Multi-decade Phase 1 projected capital cost (+282% to +601% from 2008 Prop 1A); Merced–Bakersfield segment est. $35.7B–$45.3B; $4.18B federal grants revoked in 2025.",
            "source_short": "CHSRA 2026 Business Plan / OIG / LAO",
        },
        {
            "id": "kpi-confirmed-non-edd-fraud",
            "label": "Confirmed Non-EDD Fraud & Recoveries",
            "value_display": "$1.90B–$2.07B",
            "sublabel": "Medi-Cal DMFEA/Rx, EBT theft, CalRecycle CRV, A3 Education",
            "taxonomy_id": "confirmed_fraud",
            "context_note": "Strictly excludes EDD pandemic recoveries to prevent double-counting. Comprises $1.16B+ DMFEA recoveries, $361M EBT theft, $178.7M Randall Rx, $140.5M+ CRV, $50M–$80M A3, SBA/FEMA.",
            "source_short": "HHS-OIG / US DOJ / CA DOJ / CDSS (2021–26)",
        },
        {
            "id": "kpi-lobbying-spend",
            "label": "California Lobbying Spend (Legal)",
            "value_display": "$1.025B",
            "sublabel": "2023–24 legislative session; record ~$540M in 2024",
            "taxonomy_id": "legal_political",
            "context_note": "Lawful, constitutionally protected lobbying across 3,500+ employers (led by WSPA $24.2M, PacifiCorp $18.4M, PG&E, Chevron, SEIU, CTA) — strictly distinct from corruption.",
            "source_short": "CA Secretary of State CAL-ACCESS / CalMatters",
        },
        {
            "id": "kpi-budget-baseline",
            "label": "FY 2026–27 State Budget Baseline",
            "value_display": "$351.7B / $507.5B",
            "sublabel": "State Funds / All Funds (incl. $155.8B Federal) — scale benchmark",
            "taxonomy_id": "legal_political",
            "context_note": "Scale denominator for California's $4.5T economy (4th largest globally, 39.2M residents): 1% of All Funds = $5.08B; Medi-Cal alone is ~$220B/yr All Funds.",
            "source_short": "CA DOF eBudget / LAO Report 5197 (2026)",
        },
    ]


# Explicit normalization configuration for all 31 unified cases
CASE_CONFIG: dict[str, dict[str, Any]] = {
    # --- From 01_verified_fraud.json (15 cases) ---
    "edd-pandemic-ui-fraud": {
        "short_title": "EDD Pandemic UI Fraud",
        "domain": "Fraud & Improper Payments",
        "taxonomy_id": "estimated_fraud",
        "severity_label": "Estimated Fraud",
        "amount_basis": "Estimated fraudulent payouts out of ~$177B pandemic UI paid (EDD $20B likely fraud floor to $32.6B external estimate; excludes $8.9B separate unverified eligibility)",
        "original_estimate_usd": None,
        "recovered_usd": 5900000000,
        "is_subset": False,
        "subset_of": None,
        "private_insurer_excluded": False,
        "private_insurer_excluded_note": None,
        "overlap_note": "Encompasses edd-prison-inmate-claims ($400M–$810M subset); separate from post-pandemic CY 2023–24 improper payments ($1.5B).",
    },
    "edd-prison-inmate-claims": {
        "short_title": "EDD Prison Inmate Claims (Subset)",
        "domain": "Fraud & Improper Payments",
        "taxonomy_id": "estimated_fraud",
        "severity_label": "Estimated Fraud (Subset)",
        "amount_basis": "Inmate-matched UI claims Jan–Nov 2020 (~$400M CA state prisons to ~$810M incl. jails/out-of-state); SUBSET already inside EDD $20B–$32.6B range",
        "original_estimate_usd": None,
        "recovered_usd": None,
        "is_subset": True,
        "subset_of": "edd-pandemic-ui-fraud",
        "private_insurer_excluded": False,
        "private_insurer_excluded_note": None,
        "overlap_note": "Strict subset of edd-pandemic-ui-fraud; excluded from aggregate fraud totals to prevent double-counting.",
    },
    "edd-post-pandemic-improper-payments": {
        "short_title": "Post-Pandemic EDD Improper Payments",
        "domain": "Fraud & Improper Payments",
        "taxonomy_id": "improper_payments",
        "severity_label": "Improper Payments",
        "amount_basis": "Federal PIIA regular UI improper payments across CY 2023–2024 (>10% federal threshold; includes >$500M estimated claimant fraud in 2024 alone)",
        "original_estimate_usd": None,
        "recovered_usd": None,
        "is_subset": False,
        "subset_of": None,
        "private_insurer_excluded": False,
        "private_insurer_excluded_note": None,
        "overlap_note": None,
    },
    "medical-pharmacy-fraud-randall": {
        "short_title": "Medi-Cal Rx $269M Pharmacy Fraud",
        "domain": "Healthcare & Public Benefits",
        "taxonomy_id": "confirmed_fraud",
        "severity_label": "Confirmed Criminal Fraud",
        "amount_basis": "$178.75M actually paid by Medi-Cal on $269.12M in bogus prescription claims; guilty plea & 30-year federal prison sentence (Sept 2026)",
        "original_estimate_usd": None,
        "recovered_usd": None,
        "is_subset": False,
        "subset_of": None,
        "private_insurer_excluded": False,
        "private_insurer_excluded_note": None,
        "overlap_note": "Federal asset forfeiture proceedings underway; distinct from FY 2021–2025 DMFEA recoveries.",
    },
    "medical-hospice-fraud-la": {
        "short_title": "LA Hospice Fraud & Operation Skip Trace",
        "domain": "Healthcare & Public Benefits",
        "taxonomy_id": "estimated_fraud",
        "severity_label": "Active Indictment / Audit Risk",
        "amount_basis": "$267M alleged fraudulent Medi-Cal billing across 14 straw-owned LA hospice companies (21 charged Apr 2026; defendants presumed innocent pending trial)",
        "original_estimate_usd": None,
        "recovered_usd": None,
        "is_subset": False,
        "subset_of": None,
        "private_insurer_excluded": False,
        "private_insurer_excluded_note": None,
        "overlap_note": "51 prior hospice convictions by CA DOJ DMFEA are included within medical-dmfea-ihss-enforcement.",
    },
    "medical-dmfea-ihss-enforcement": {
        "short_title": "CA DOJ DMFEA Medi-Cal & IHSS Enforcement",
        "domain": "Healthcare & Public Benefits",
        "taxonomy_id": "confirmed_fraud",
        "severity_label": "Confirmed Fraud Recoveries",
        "amount_basis": "Verified criminal & civil Medi-Cal recoveries FY 2021–2025 ($1.159B+) plus $4.5M Oct 2026 statewide IHSS felony sweep (103 cases) & $1.2M June 2026 takedown",
        "original_estimate_usd": None,
        "recovered_usd": 1159100000,
        "is_subset": False,
        "subset_of": None,
        "private_insurer_excluded": False,
        "private_insurer_excluded_note": None,
        "overlap_note": None,
    },
    "medical-perm-improper-payments": {
        "short_title": "Medi-Cal PERM & Provider Oversight",
        "domain": "Healthcare & Public Benefits",
        "taxonomy_id": "improper_payments",
        "severity_label": "Improper Payments / High-Risk",
        "amount_basis": "$2.0B identified provider overpayments (FY21–25, $300M unrecovered) to ~$16B/yr PERM exposure (~8% Cycle 2 rate on ~$200B spend; ~77% documentation error, NOT solely fraud)",
        "original_estimate_usd": None,
        "recovered_usd": 4000000000,
        "is_subset": False,
        "subset_of": None,
        "private_insurer_excluded": False,
        "private_insurer_excluded_note": None,
        "overlap_note": "Merged with CSA 2025-605 High-Risk provider payment oversight findings from Waste Dossier (ca-high-risk-oversight-2025-2026) to avoid duplicate case entries.",
    },
    "ccc-ghost-student-financial-aid": {
        "short_title": "Community College 'Ghost Student' Aid Fraud",
        "domain": "Fraud & Improper Payments",
        "taxonomy_id": "estimated_fraud",
        "severity_label": "Estimated Fraud",
        "amount_basis": "~$33M+ college-reported federal Pell & state financial aid losses (AY 2021–22 to 2025–26); CSA Report 2025-119 warns of substantial underreporting",
        "original_estimate_usd": None,
        "recovered_usd": None,
        "is_subset": False,
        "subset_of": None,
        "private_insurer_excluded": False,
        "private_insurer_excluded_note": None,
        "overlap_note": None,
    },
    "a3-education-charter-fraud": {
        "short_title": "A3 Education Charter School Fraud",
        "domain": "Fraud & Improper Payments",
        "taxonomy_id": "confirmed_fraud",
        "severity_label": "Confirmed Criminal Fraud",
        "amount_basis": "$50M–$80M funneled to insider firms out of ~$400M total state charter revenue (11 defendants prosecuted; ~$240M public funds recovered + $37.5M+ fines)",
        "original_estimate_usd": None,
        "recovered_usd": 240000000,
        "is_subset": False,
        "subset_of": None,
        "private_insurer_excluded": False,
        "private_insurer_excluded_note": None,
        "overlap_note": None,
    },
    "cdss-ebt-skimming-theft": {
        "short_title": "CalFresh & CalWORKs EBT Skimming Theft",
        "domain": "Healthcare & Public Benefits",
        "taxonomy_id": "confirmed_fraud",
        "severity_label": "Confirmed Benefit Theft",
        "amount_basis": "$361M+ verified electronic benefit theft reimbursed Sept 2021–Aug 2024 ($242M CalWORKs cash + $119M CalFresh food; reduced 83% by Nov 2025 via chip cards)",
        "original_estimate_usd": None,
        "recovered_usd": None,
        "is_subset": False,
        "subset_of": None,
        "private_insurer_excluded": False,
        "private_insurer_excluded_note": None,
        "overlap_note": None,
    },
    "cdss-calfresh-payment-error-rate": {
        "short_title": "CalFresh (SNAP) Payment Error Exposure",
        "domain": "Healthcare & Public Benefits",
        "taxonomy_id": "improper_payments",
        "severity_label": "Improper Payments / High-Risk",
        "amount_basis": "~$1.32B–$1.64B/yr administrative payment errors (10.98% FFY 2024 PER, both over- & underpayments; NOT fraud), triggering up to $2.45B–$2.5B/yr state penalty risk under OBBBA",
        "original_estimate_usd": None,
        "recovered_usd": None,
        "is_subset": False,
        "subset_of": None,
        "private_insurer_excluded": False,
        "private_insurer_excluded_note": None,
        "overlap_note": "Merged with CSA 2025-601 High-Risk designation and 2026–2027 Audit Plan from Waste Dossier (ca-high-risk-oversight-2025-2026) to eliminate duplication.",
    },
    "calrecycle-crv-container-fraud": {
        "short_title": "CalRecycle CRV Container Smuggling Fraud",
        "domain": "Fraud & Improper Payments",
        "taxonomy_id": "confirmed_fraud",
        "severity_label": "Confirmed Criminal Fraud",
        "amount_basis": "$140.5M final RSA judgment/restitution order plus $24.6M in major interstate smuggling prosecutions ($10M AZ, $7.6M Golden Empire, $7M+ West Coast Waste)",
        "original_estimate_usd": None,
        "recovered_usd": 140500000,
        "is_subset": False,
        "subset_of": None,
        "private_insurer_excluded": False,
        "private_insurer_excluded_note": None,
        "overlap_note": None,
    },
    "la-healthcare-takedown-2026": {
        "short_title": "2026 DOJ LA Healthcare Takedown",
        "domain": "Healthcare & Public Benefits",
        "taxonomy_id": "estimated_fraud",
        "severity_label": "Active Federal Indictments",
        "amount_basis": "$272M direct federal Medicare allegations ($138M hospice + $134M atherectomy); $1.872B total includes $1.6B private-insurer SUD EKRA fraud EXCLUDED from public-fund totals",
        "original_estimate_usd": None,
        "recovered_usd": None,
        "is_subset": False,
        "subset_of": None,
        "private_insurer_excluded": True,
        "private_insurer_excluded_note": "$1.6B of the $1.872B October 2026 Los Angeles DOJ takedown targeted private health insurers under EKRA (20 sham addiction-treatment facilities) and is explicitly excluded from California public-program fraud totals; only the $272M Medicare portion is counted in public-fund estimates.",
        "overlap_note": "Also referenced an additional co-conspirator indictment tied to the separate $269M Medi-Cal Randall pharmacy case.",
    },
    "ca-sba-covid-loan-fraud-2025-2026": {
        "short_title": "California SBA & COVID Relief Fraud (2025–26)",
        "domain": "Fraud & Improper Payments",
        "taxonomy_id": "confirmed_fraud",
        "severity_label": "Confirmed Criminal & Civil Fraud",
        "amount_basis": "$15.26M confirmed 2026 CA federal convictions & civil FCA settlements up to $27.01M including $11.75M paid in indicted My Community Testing case",
        "original_estimate_usd": None,
        "recovered_usd": 6670000,
        "is_subset": False,
        "subset_of": None,
        "private_insurer_excluded": False,
        "private_insurer_excluded_note": None,
        "overlap_note": None,
    },
    "la-wildfire-fema-fraud-2025-2026": {
        "short_title": "2025 LA Wildfires FEMA Disaster Fraud",
        "domain": "Fraud & Improper Payments",
        "taxonomy_id": "confirmed_fraud",
        "severity_label": "Confirmed Criminal Fraud",
        "amount_basis": "~$240K–$250K verified across 11+ federal & LA County DA felony disaster-fraud prosecutions (Eaton & Palisades fires; early guilty pleas & 21-month federal sentence)",
        "original_estimate_usd": None,
        "recovered_usd": None,
        "is_subset": False,
        "subset_of": None,
        "private_insurer_excluded": False,
        "private_insurer_excluded_note": None,
        "overlap_note": None,
    },
    # --- From 02_waste_and_overruns.json (16 non-duplicate cases) ---
    "ca-homelessness-24b-state-audit": {
        "short_title": "Statewide $24B Homelessness Audit",
        "domain": "Homelessness & Housing",
        "taxonomy_id": "unverified_spending",
        "severity_label": "Unverified Outcomes",
        "amount_basis": "$24.0B allocated FY 2018–19 to FY 2022–23 across 30+ state programs; 3 of 5 audited programs lacked consistent outcome data to prove cost-effectiveness (NOT proven fraud)",
        "original_estimate_usd": None,
        "recovered_usd": None,
        "is_subset": False,
        "subset_of": None,
        "private_insurer_excluded": False,
        "private_insurer_excluded_note": None,
        "overlap_note": "State HHAP and Homekey pass-through grants inside this $24B allocation partially overlap local budgets audited in LAHSA and SF HSH.",
    },
    "la-lahsa-oversight-breakdown": {
        "short_title": "LAHSA Fiscal Controls Collapse",
        "domain": "Homelessness & Housing",
        "taxonomy_id": "unverified_spending",
        "severity_label": "Unverified Spending / Control Failure",
        "amount_basis": "$2.3B–$2.4B audited City of LA homelessness spending (4-yr Alvarez & Marsal review); $50.8M unrecovered Measure H advances ($2.5M recouped); ~$350M/yr County pullout",
        "original_estimate_usd": None,
        "recovered_usd": 2500000,
        "is_subset": False,
        "subset_of": None,
        "private_insurer_excluded": False,
        "private_insurer_excluded_note": None,
        "overlap_note": "Combines City of LA, LA County Measure H, federal HUD, and state pass-through grants (partially overlaps ca-homelessness-24b-state-audit); also links to criminal prosecution of Soofer/Abundant Blessings (CA-CORR-11).",
    },
    "la-prop-hhh-per-unit-cost-overruns": {
        "short_title": "LA Prop HHH Per-Unit Cost Escalation",
        "domain": "Homelessness & Housing",
        "taxonomy_id": "cost_overruns",
        "severity_label": "Cost Escalation",
        "amount_basis": "$1.2B voter-approved supportive housing bond where total per-unit development costs climbed to $596K avg and up to $837K/unit (city bond share averaged $132K–$150K/unit)",
        "original_estimate_usd": 1200000000,
        "recovered_usd": None,
        "is_subset": False,
        "subset_of": None,
        "private_insurer_excluded": False,
        "private_insurer_excluded_note": None,
        "overlap_note": None,
    },
    "sf-homelessness-nonprofit-contract-oversight": {
        "short_title": "SF HSH No-Bid Nonprofit Contracting",
        "domain": "Homelessness & Housing",
        "taxonomy_id": "unverified_spending",
        "severity_label": "Oversight Weaknesses",
        "amount_basis": "$650M–$846M/yr SF HSH budget reliant on 159 no-bid contracts across 52 nonprofits ($4.5M+ HomeRise misallocations; Urban Alchemy watchlist; 5,756 stable exits of 15,292 outflows)",
        "original_estimate_usd": None,
        "recovered_usd": None,
        "is_subset": False,
        "subset_of": None,
        "private_insurer_excluded": False,
        "private_insurer_excluded_note": None,
        "overlap_note": "Includes state pass-through grants partially counted in ca-homelessness-24b-state-audit alongside local SF General Fund and Prop C taxes.",
    },
    "ca-high-speed-rail-cost-overruns": {
        "short_title": "California High-Speed Rail Escalation",
        "domain": "Infrastructure & Transit",
        "taxonomy_id": "cost_overruns",
        "severity_label": "Major Cost Overrun & Delay",
        "amount_basis": "Multi-decade Phase 1 projected capital cost ($126.1B optimized to $231.3B full design vs. $33B in 2008); $15.884B cumulative cash spent through Aug 2026 with zero mainline track laid",
        "original_estimate_usd": 33000000000,
        "recovered_usd": None,
        "is_subset": False,
        "subset_of": None,
        "private_insurer_excluded": False,
        "private_insurer_excluded_note": None,
        "overlap_note": "Projected multi-decade capital budget — NOT money already spent ($15.884B spent through Aug 2026). Companion OIG governance abuses tracked in ca-hsr-oig-governance-waste-2026.",
    },
    "ca-fiscal-accounting-overruns": {
        "short_title": "FI$Cal Overruns & Late Financial Reports",
        "domain": "IT & Procurement",
        "taxonomy_id": "cost_overruns",
        "severity_label": "Cost Overrun & 20-Yr Rollout",
        "amount_basis": "$1.063B–$1.2B+ development cost (vs. $617M 2012 SPR 4 baseline) plus $113M+/yr O&M; ACFR late on High-Risk list 2020–2026; 8 agencies deferred to 2032",
        "original_estimate_usd": 617000000,
        "recovered_usd": None,
        "is_subset": False,
        "subset_of": None,
        "private_insurer_excluded": False,
        "private_insurer_excluded_note": None,
        "overlap_note": "Tracked within CDT's broader IT oversight portfolio (ca-state-it-oversight-cdt-portfolio).",
    },
    "ca-mycalpays-scrapped-and-csps": {
        "short_title": "MyCalPAYS ($254M Scrapped) & $1.24B CSPS",
        "domain": "IT & Procurement",
        "taxonomy_id": "cost_overruns",
        "severity_label": "Scrapped Project & Successor",
        "amount_basis": "$254M direct sunk spend on scrapped MyCalPAYS ($59M recouped from SAP) plus $1.241B approved baseline for successor CSPS payroll system (awarded to CGI Mar 2025)",
        "original_estimate_usd": 371000000,
        "recovered_usd": 59000000,
        "is_subset": False,
        "subset_of": None,
        "private_insurer_excluded": False,
        "private_insurer_excluded_note": None,
        "overlap_note": "Successor CSPS is tracked within CDT's active IT oversight portfolio.",
    },
    "ca-eddnext-modernization": {
        "short_title": "EDDNext $1.26B IT Modernization",
        "domain": "IT & Procurement",
        "taxonomy_id": "cost_overruns",
        "severity_label": "IT Portfolio Oversight Risk",
        "amount_basis": "$1.258B estimated multi-year portfolio cost (Jan 2025) to replace legacy COBOL benefits systems; LAO flagged $105M internal reallocations and ICMS/IDM procurement delays",
        "original_estimate_usd": None,
        "recovered_usd": None,
        "is_subset": False,
        "subset_of": None,
        "private_insurer_excluded": False,
        "private_insurer_excluded_note": None,
        "overlap_note": "Tracked within CDT's broader state IT oversight portfolio.",
    },
    "ca-dmv-dxp-overruns": {
        "short_title": "DMV DXP IT Cost Doubling (+97%)",
        "domain": "IT & Procurement",
        "taxonomy_id": "cost_overruns",
        "severity_label": "Cost Overrun & 3-Yr Delay",
        "amount_basis": "$767.14M approved total project cost (nearly double the $388.9M 2020 baseline, +97%) with completion pushed nearly 3 years from June 2026 to March 2029",
        "original_estimate_usd": 388900000,
        "recovered_usd": None,
        "is_subset": False,
        "subset_of": None,
        "private_insurer_excluded": False,
        "private_insurer_excluded_note": None,
        "overlap_note": "Tracked within CDT's broader state IT oversight portfolio.",
    },
    "ca-ccms-scrapped-court-it": {
        "short_title": "CCMS $500M Scrapped Court IT",
        "domain": "IT & Procurement",
        "taxonomy_id": "cost_overruns",
        "severity_label": "Scrapped Historic IT Benchmark",
        "amount_basis": "~$500M spent over 10 years (plus $8.6M wind-down) before Judicial Council abandoned CCMS in 2012 as projected lifetime cost hit $1.9B–$2.0B (vs. $260M initial estimate)",
        "original_estimate_usd": 260000000,
        "recovered_usd": None,
        "is_subset": False,
        "subset_of": None,
        "private_insurer_excluded": False,
        "private_insurer_excluded_note": None,
        "overlap_note": "Historic benchmark (2002–2012) cited by auditors alongside MyCalPAYS as foundational context for modern CDT IT governance.",
    },
    "ca-pandemic-nobid-procurement": {
        "short_title": "COVID-19 $3.7B+ No-Bid Contracts",
        "domain": "IT & Procurement",
        "taxonomy_id": "unverified_spending",
        "severity_label": "Emergency No-Bid Oversight Gap",
        "amount_basis": "$3.7B–$4.0B+ emergency no-bid pandemic contracts ($1.7B PerkinElmer lab closed early; $1B BYD mask deal with $247M refund; $1B OptumServe; CalVax swelled 25x to $173.2M)",
        "original_estimate_usd": None,
        "recovered_usd": 247000000,
        "is_subset": False,
        "subset_of": None,
        "private_insurer_excluded": False,
        "private_insurer_excluded_note": None,
        "overlap_note": None,
    },
    "ca-cdcr-prison-cost-surge": {
        "short_title": "CDCR $142K/Inmate Cost Surge & Overtime",
        "domain": "Corrections & Utilities",
        "taxonomy_id": "cost_overruns",
        "severity_label": "Operating Cost Surge",
        "amount_basis": "$13.6B (FY25–26) to $14.6B (FY26–27) annual CDCR operating budget; per-inmate cost up +190% to $142K/yr with ~15,000 empty beds, $2.5B deferred maintenance & $521M–$589M/yr overtime",
        "original_estimate_usd": None,
        "recovered_usd": None,
        "is_subset": False,
        "subset_of": None,
        "private_insurer_excluded": False,
        "private_insurer_excluded_note": None,
        "overlap_note": "Annual operating budget for active prison operations — NOT pure waste; LAO estimates closing ~5 additional prisons could save ~$1B+/yr.",
    },
    "ca-water-dams-levees-and-delta-conveyance": {
        "short_title": "Water Infrastructure: $28B Dams & $20.1B Delta Tunnel",
        "domain": "Infrastructure & Transit",
        "taxonomy_id": "cost_overruns",
        "severity_label": "Cost Escalation & High-Risk Backlog",
        "amount_basis": "$20.12B projected Delta Conveyance tunnel (+25% from $16B 2020 est., ratepayer-funded) & $28B statewide dam repair backlog (57 poor/unsatisfactory dams; zero DWR fines)",
        "original_estimate_usd": 16000000000,
        "recovered_usd": None,
        "is_subset": False,
        "subset_of": None,
        "private_insurer_excluded": False,
        "private_insurer_excluded_note": None,
        "overlap_note": "Projected multi-decade capital cost & deferred statewide maintenance backlog — NOT current-year General Fund expenditure.",
    },
    "ca-cpuc-pge-wildfire-oversight": {
        "short_title": "CPUC Utility Ratepayer & Wildfire Audits",
        "domain": "Corrections & Utilities",
        "taxonomy_id": "unverified_spending",
        "severity_label": "Regulatory Oversight Weaknesses",
        "amount_basis": "$456M interim PG&E rate hike (Nov 2026) amid escalating wildfire cost recovery; $13M+ prohibited political costs barred under AB 1167; CSA 2025-114 Palisades/Eaton fire audit",
        "original_estimate_usd": None,
        "recovered_usd": None,
        "is_subset": False,
        "subset_of": None,
        "private_insurer_excluded": False,
        "private_insurer_excluded_note": None,
        "overlap_note": "Ratepayer-funded utility charges overseen by CPUC rather than direct state General Fund outlays.",
    },
    "ca-state-it-oversight-cdt-portfolio": {
        "short_title": "CDT $3.7B State IT Oversight Portfolio",
        "domain": "IT & Procurement",
        "taxonomy_id": "unverified_spending",
        "severity_label": "Systemic IT Oversight Gap",
        "amount_basis": "$3.7B statewide tracked IT portfolio across 29 active projects (20 agencies); CSA Report 2022-114 found CDT halted or suspended zero troubled projects since 2016",
        "original_estimate_usd": None,
        "recovered_usd": None,
        "is_subset": False,
        "subset_of": None,
        "private_insurer_excluded": False,
        "private_insurer_excluded_note": None,
        "overlap_note": "Portfolio-level oversight case that encompasses individual projects (FI$Cal, DMV DXP, EDDNext, CSPS) tracked separately.",
    },
    "ca-hsr-oig-governance-waste-2026": {
        "short_title": "CHSRA OIG Travel & Legal Adviser Violations",
        "domain": "Infrastructure & Transit",
        "taxonomy_id": "improper_payments",
        "severity_label": "Unallowable Payments / Governance Waste",
        "amount_basis": "$2.2M+ legal/financial-adviser contract violations ($1.3M to CEO's friend; $126K rate-cap overbilling refunded by KPMG) + $680.5K unallowable consultant travel",
        "original_estimate_usd": None,
        "recovered_usd": 126000,
        "is_subset": False,
        "subset_of": None,
        "private_insurer_excluded": False,
        "private_insurer_excluded_note": None,
        "overlap_note": "Governance/invoice-abuse investigation inside CHSRA (separate from capital cost escalation in ca-high-speed-rail-cost-overruns).",
    },
}


def normalize_case(raw: dict[str, Any], source_dossier: str) -> dict[str, Any]:
    cid = raw["id"]
    cfg = CASE_CONFIG[cid]
    where_list = []
    for w in raw.get("where_money_went", []):
        where_list.append(
            {
                "entity": w["entity"].strip(),
                "role": w["role"].strip(),
                "amount_note": w["amount_note"].strip(),
                "entity_type": (w.get("type") or w.get("entity_type") or "Other").strip(),
            }
        )
    case_obj: dict[str, Any] = {
        "id": cid,
        "title": raw["title"].strip(),
        "short_title": cfg["short_title"],
        "domain": cfg["domain"],
        "taxonomy_id": cfg["taxonomy_id"],
        "severity_label": cfg["severity_label"],
        "agency": raw["agency"].strip(),
        "amount_low_usd": raw["amount_low_usd"],
        "amount_high_usd": raw["amount_high_usd"],
        "amount_display": raw["amount_display"].strip(),
        "amount_basis": cfg["amount_basis"],
        "original_estimate_usd": cfg["original_estimate_usd"],
        "recovered_usd": cfg["recovered_usd"],
        "timeframe": raw["timeframe"].strip(),
        "region": raw.get("location_region", "Statewide").strip(),
        "is_subset": cfg["is_subset"],
        "subset_of": cfg["subset_of"],
        "private_insurer_excluded": cfg["private_insurer_excluded"],
        "private_insurer_excluded_note": cfg["private_insurer_excluded_note"],
        "overlap_note": cfg["overlap_note"],
        "source_dossier": source_dossier,
        "summary": raw["summary"].strip(),
        "where_money_went": where_list,
        "oversight_findings": [f.strip() for f in raw.get("oversight_findings", [])],
        "agency_response": raw["agency_response"].strip(),
        "reforms_status": raw["reforms_status"].strip(),
        "sources": dedup_sources(raw.get("sources", [])),
    }
    return case_obj


def build_cases(fraud_data: dict[str, Any], waste_data: dict[str, Any]) -> list[dict[str, Any]]:
    cases: list[dict[str, Any]] = []
    overlap_waste_case: dict[str, Any] | None = None

    for raw in fraud_data["cases"]:
        cases.append(normalize_case(raw, "01_verified_fraud"))

    for raw in waste_data["cases"]:
        if raw["id"] == "ca-high-risk-oversight-2025-2026":
            overlap_waste_case = raw
            continue
        cases.append(normalize_case(raw, "02_waste_and_overruns"))

    # Deduplicate CSA 2025-601 / 2025-605 overlap by merging unique findings, audit plan, and URLs cleanly
    if overlap_waste_case is not None:
        audit_plan_sources = dedup_sources(overlap_waste_case.get("sources", []))
        audit_plan_note = (
            "State Auditor's Jan 2026–Dec 2027 High-Risk Audit Plan schedules dedicated in-depth audits of "
            "CDSS CalFresh error reduction, DHCS Medi-Cal eligibility (Report 2025-604 pending), and "
            "DHCS provider payment practices (2025-605 follow-up)."
        )
        rec_tracker_finding = (
            "CA State Auditor Recommendations Tracker (Aug 12, 2026): Continues to flag dozens of "
            "statewide audit recommendations left unimplemented more than one year after issuance."
        )
        for c in cases:
            if c["id"] == "cdss-calfresh-payment-error-rate":
                c["oversight_findings"].append(rec_tracker_finding)
                c["reforms_status"] = c["reforms_status"] + " " + audit_plan_note
                c["sources"] = dedup_sources(
                    c["sources"]
                    + [s for s in audit_plan_sources if "2025-601" in s["url"] or "2025-601" in s["report_id"]]
                )
            elif c["id"] == "medical-perm-improper-payments":
                c["oversight_findings"].append(rec_tracker_finding)
                c["reforms_status"] = c["reforms_status"] + " " + audit_plan_note
                c["sources"] = dedup_sources(c["sources"] + audit_plan_sources)

    return cases


def build_sankey_views() -> dict[str, Any]:
    """
    Constructs 4 mathematically clean, flow-conserved 3-column Sankey views:
    - overview: FY 2026-27 $507.5B All-Funds State Budget -> Sectors -> Delivery & Audit Exposure
    - fraud: Verified Fraud & Improper Payments ($27.3B baseline floor) -> Classification -> Recovery/Destination
    - waste: Unverified Spending, Overruns & Scrapped Projects ($53.3B cash/baseline) -> Audit Finding -> Recipients
    - politics: Legal Political Money vs. Criminal Corruption ($3.33B) -> Channel -> Policy/Budget Arena

    Every col 0 node's value_m == sum(outgoing links).
    Every col 1 node's value_m == sum(incoming links) == sum(outgoing links).
    Every col 2 node's value_m == sum(incoming links).
    """
    overview = {
        "id": "overview",
        "title": "California's $507.5B Budget & Audited Risk Exposure",
        "subtitle": "FY 2026–27 Enacted All-Funds Budget: Funding Sources → Major Sectors → Delivery & Oversight Exposure",
        "unit_note": "Values in $M (FY 2026–27 Enacted Budget: $251.5B GF + $95.1B Special + $5.1B Bond + $155.8B Federal = $507.5B All Funds). Audited risk bands represent annual exposure/oversight pools, NOT proven criminal losses.",
        "columns": ["Funding Sources", "Major Budget Sectors", "Delivery & Audit Exposure"],
        "nodes": [
            # Col 0 (Total = 507,500)
            {
                "id": "ov_pit",
                "col": 0,
                "label": "Personal Income Tax (GF)",
                "sublabel": "61.5% of General Fund revenue",
                "value_m": 145600,
                "display_value": "$145.6B",
                "color_key": "cobalt",
                "description": "Highly volatile top-1% capital-gains & equity-driven revenue ($145.6B FY 2026–27).",
                "case_ids": [],
            },
            {
                "id": "ov_other_gf",
                "col": 0,
                "label": "Corp, Sales & Other GF",
                "sublabel": "Plus GF reserves & transfers",
                "value_m": 105900,
                "display_value": "$105.9B",
                "color_key": "slate",
                "description": "Corporation tax ($45.2B), sales & use tax ($35.6B), other GF revenues & fund transfers totaling $251.5B GF.",
                "case_ids": [],
            },
            {
                "id": "ov_special_bond",
                "col": 0,
                "label": "Special & Bond Funds",
                "sublabel": "Gas taxes, Cap-and-Invest, fees, bonds",
                "value_m": 100200,
                "display_value": "$100.2B",
                "color_key": "teal",
                "description": "$95.1B Special Funds + $5.1B Bond Funds (MCO tax, transportation taxes, GGRF, Prop 1/2/4 bonds).",
                "case_ids": ["ca-high-speed-rail-cost-overruns", "ca-dmv-dxp-overruns"],
            },
            {
                "id": "ov_federal",
                "col": 0,
                "label": "Federal Pass-Through Funds",
                "sublabel": "Medicaid, SNAP, UI, Transit, Pell",
                "value_m": 155800,
                "display_value": "$155.8B",
                "color_key": "amber",
                "description": "Federal matching and grant funds flowing through California's budget (~$155.8B in FY 2026–27).",
                "case_ids": ["medical-perm-improper-payments", "cdss-calfresh-payment-error-rate"],
            },
            # Col 1 (Total = 507,500)
            {
                "id": "ov_hhs",
                "col": 1,
                "label": "Health & Human Services",
                "sublabel": "Medi-Cal (~$220B), CalFresh, IHSS",
                "value_m": 250000,
                "display_value": "$250.0B",
                "color_key": "crimson",
                "description": "#1 General Fund category ($93.7B GF, $39.2B Special, $117.1B Federal); Medi-Cal covers 14M+ Californians.",
                "case_ids": [
                    "medical-perm-improper-payments",
                    "medical-dmfea-ihss-enforcement",
                    "medical-pharmacy-fraud-randall",
                    "medical-hospice-fraud-la",
                    "cdss-ebt-skimming-theft",
                    "cdss-calfresh-payment-error-rate",
                ],
            },
            {
                "id": "ov_k12",
                "col": 1,
                "label": "K–12 Education (Prop 98)",
                "sublabel": "~1,000 school districts & charters",
                "value_m": 106000,
                "display_value": "$106.0B",
                "color_key": "cobalt",
                "description": "$91.1B General Fund plus Special/Bond ($2.9B) and Federal ($12.0B) education funding.",
                "case_ids": ["a3-education-charter-fraud"],
            },
            {
                "id": "ov_highered",
                "col": 1,
                "label": "Higher Education",
                "sublabel": "UC, CSU, 116 Community Colleges",
                "value_m": 39000,
                "display_value": "$39.0B",
                "color_key": "teal",
                "description": "$26.7B General Fund plus Special/Bond ($5.3B) and Federal financial aid ($7.0B).",
                "case_ids": ["ccc-ghost-student-financial-aid"],
            },
            {
                "id": "ov_infra",
                "col": 1,
                "label": "Transportation, Rail & Water",
                "sublabel": "Caltrans, CHSRA, DWR, DMV",
                "value_m": 40500,
                "display_value": "$40.5B",
                "color_key": "ochre",
                "description": "Heavily Special/Bond & Federal financed ($27.5B Special/Bond, $10.0B Federal, $3.0B GF).",
                "case_ids": [
                    "ca-high-speed-rail-cost-overruns",
                    "ca-water-dams-levees-and-delta-conveyance",
                    "ca-dmv-dxp-overruns",
                ],
            },
            {
                "id": "ov_corrections",
                "col": 1,
                "label": "Corrections & Public Safety",
                "sublabel": "CDCR ($142K/inmate/yr)",
                "value_m": 19500,
                "display_value": "$19.5B",
                "color_key": "slate",
                "description": "$14.4B General Fund plus $4.6B Special/Realignment & $0.5B Federal across 30+ institutions.",
                "case_ids": ["ca-cdcr-prison-cost-surge"],
            },
            {
                "id": "ov_housing_gov",
                "col": 1,
                "label": "Housing, Labor, IT & Gov Ops",
                "sublabel": "EDD, HCD/Cal ICH, FI$Cal, CDT, Courts",
                "value_m": 52500,
                "display_value": "$52.5B",
                "color_key": "amber",
                "description": "Housing & homelessness agencies, EDD/Labor, state IT modernization, General Government & Judicial.",
                "case_ids": [
                    "ca-homelessness-24b-state-audit",
                    "edd-pandemic-ui-fraud",
                    "edd-post-pandemic-improper-payments",
                    "ca-fiscal-accounting-overruns",
                    "ca-eddnext-modernization",
                    "ca-mycalpays-scrapped-and-csps",
                ],
            },
            # Col 2 (Total = 507,500)
            {
                "id": "ov_core_delivery",
                "col": 2,
                "label": "Core Public Services & Delivery",
                "sublabel": "Baseline schools, healthcare, roads, courts",
                "value_m": 438000,
                "display_value": "$438.0B",
                "color_key": "teal",
                "description": "The ~86% majority of California's annual budget funding routine public services, schools, healthcare care delivery, and operations.",
                "case_ids": [],
            },
            {
                "id": "ov_high_risk_benefits",
                "col": 2,
                "label": "High-Risk Benefits Error Exposure",
                "sublabel": "Medi-Cal PERM, CalFresh PER, EDD UI",
                "value_m": 36000,
                "display_value": "$36.0B/yr pool",
                "color_key": "amber",
                "description": "Annual audited improper-payment & high-risk oversight exposure (Medi-Cal ~$16B PERM + $12B uninvestigated top-decile providers + CalFresh/EDD error pools; mostly documentation/eligibility error, not all fraud).",
                "case_ids": [
                    "medical-perm-improper-payments",
                    "cdss-calfresh-payment-error-rate",
                    "edd-post-pandemic-improper-payments",
                    "ccc-ghost-student-financial-aid",
                ],
            },
            {
                "id": "ov_local_unverified",
                "col": 2,
                "label": "Local Pass-Through & Unverified Grants",
                "sublabel": "58 counties, 44 CoCs, nonprofits",
                "value_m": 15500,
                "display_value": "$15.5B/yr pool",
                "color_key": "slate",
                "description": "Decentralized county, city, and nonprofit pass-through grants where State Auditor flagged missing outcome verification (e.g., $24B 5-year homelessness spend).",
                "case_ids": [
                    "ca-homelessness-24b-state-audit",
                    "la-lahsa-oversight-breakdown",
                    "sf-homelessness-nonprofit-contract-oversight",
                ],
            },
            {
                "id": "ov_capital_overruns",
                "col": 2,
                "label": "Capital, IT & Fixed-Cost Overrun Pool",
                "sublabel": "HSR, Water, FI$Cal, CSPS, DXP, CDCR",
                "value_m": 18000,
                "display_value": "$18.0B/yr pool",
                "color_key": "cobalt",
                "description": "Annual capital infrastructure, IT modernization, and fixed-facility prison/utility spending flagged for baseline resets and cost escalation.",
                "case_ids": [
                    "ca-high-speed-rail-cost-overruns",
                    "ca-water-dams-levees-and-delta-conveyance",
                    "ca-fiscal-accounting-overruns",
                    "ca-mycalpays-scrapped-and-csps",
                    "ca-dmv-dxp-overruns",
                    "ca-cdcr-prison-cost-surge",
                ],
            },
        ],
        "links": [
            # Col 0 -> Col 1 (exact sum to each Col 0 and Col 1 node)
            # ov_pit (145,600)
            {"source": "ov_pit", "target": "ov_hhs", "value_m": 54200, "display_value": "$54.2B", "label": "PIT → HHS", "note": "57.9% GF share to Medi-Cal & social services", "taxonomy_id": "legal_political", "case_ids": ["medical-perm-improper-payments"]},
            {"source": "ov_pit", "target": "ov_k12", "value_m": 52700, "display_value": "$52.7B", "label": "PIT → K–12", "note": "Prop 98 constitutional school guarantee", "taxonomy_id": "legal_political", "case_ids": []},
            {"source": "ov_pit", "target": "ov_highered", "value_m": 15500, "display_value": "$15.5B", "label": "PIT → Higher Ed", "note": "UC, CSU, CCC General Fund support", "taxonomy_id": "legal_political", "case_ids": []},
            {"source": "ov_pit", "target": "ov_corrections", "value_m": 8400, "display_value": "$8.4B", "label": "PIT → Corrections", "note": "CDCR General Fund allocation", "taxonomy_id": "legal_political", "case_ids": ["ca-cdcr-prison-cost-surge"]},
            {"source": "ov_pit", "target": "ov_housing_gov", "value_m": 14800, "display_value": "$14.8B", "label": "PIT → Housing/Gov", "note": "General Fund share to housing, labor, IT, courts", "taxonomy_id": "legal_political", "case_ids": ["ca-homelessness-24b-state-audit"]},
            # ov_other_gf (105,900)
            {"source": "ov_other_gf", "target": "ov_hhs", "value_m": 39500, "display_value": "$39.5B", "label": "Other GF → HHS", "note": "Remainder of $93.7B HHS General Fund", "taxonomy_id": "legal_political", "case_ids": []},
            {"source": "ov_other_gf", "target": "ov_k12", "value_m": 38400, "display_value": "$38.4B", "label": "Other GF → K–12", "note": "Remainder of $91.1B K–12 General Fund", "taxonomy_id": "legal_political", "case_ids": []},
            {"source": "ov_other_gf", "target": "ov_highered", "value_m": 11200, "display_value": "$11.2B", "label": "Other GF → Higher Ed", "note": "Remainder of $26.7B Higher Ed GF", "taxonomy_id": "legal_political", "case_ids": []},
            {"source": "ov_other_gf", "target": "ov_infra", "value_m": 3000, "display_value": "$3.0B", "label": "Other GF → Infra", "note": "GF share for natural resources, water & transit", "taxonomy_id": "legal_political", "case_ids": ["ca-water-dams-levees-and-delta-conveyance"]},
            {"source": "ov_other_gf", "target": "ov_corrections", "value_m": 6000, "display_value": "$6.0B", "label": "Other GF → Corrections", "note": "Remainder of $14.4B CDCR General Fund", "taxonomy_id": "legal_political", "case_ids": ["ca-cdcr-prison-cost-surge"]},
            {"source": "ov_other_gf", "target": "ov_housing_gov", "value_m": 7800, "display_value": "$7.8B", "label": "Other GF → Housing/Gov", "note": "Remainder of $22.6B Housing/Gov GF", "taxonomy_id": "legal_political", "case_ids": []},
            # ov_special_bond (100,200)
            {"source": "ov_special_bond", "target": "ov_hhs", "value_m": 39200, "display_value": "$39.2B", "label": "Special/Bond → HHS", "note": "MCO tax, Hospital QAF, Prop 1 behavioral health", "taxonomy_id": "legal_political", "case_ids": ["medical-perm-improper-payments"]},
            {"source": "ov_special_bond", "target": "ov_k12", "value_m": 2900, "display_value": "$2.9B", "label": "Special/Bond → K–12", "note": "Lottery & Prop 2 school facilities bond funds", "taxonomy_id": "legal_political", "case_ids": []},
            {"source": "ov_special_bond", "target": "ov_highered", "value_m": 5300, "display_value": "$5.3B", "label": "Special/Bond → Higher Ed", "note": "Special fees & higher-ed facility bonds", "taxonomy_id": "legal_political", "case_ids": []},
            {"source": "ov_special_bond", "target": "ov_infra", "value_m": 27500, "display_value": "$27.5B", "label": "Special/Bond → Infra", "note": "Gas taxes, DMV MVA, Cap-and-Invest HSR ($1B/yr), Prop 4", "taxonomy_id": "cost_overruns", "case_ids": ["ca-high-speed-rail-cost-overruns", "ca-dmv-dxp-overruns"]},
            {"source": "ov_special_bond", "target": "ov_corrections", "value_m": 4600, "display_value": "$4.6B", "label": "Special/Bond → Corrections", "note": "Public safety realignment & special funds", "taxonomy_id": "legal_political", "case_ids": ["ca-cdcr-prison-cost-surge"]},
            {"source": "ov_special_bond", "target": "ov_housing_gov", "value_m": 20700, "display_value": "$20.7B", "label": "Special/Bond → Housing/Gov", "note": "UI/DI special funds, housing bonds, regulatory funds", "taxonomy_id": "unverified_spending", "case_ids": ["ca-homelessness-24b-state-audit", "ca-eddnext-modernization"]},
            # ov_federal (155,800)
            {"source": "ov_federal", "target": "ov_hhs", "value_m": 117100, "display_value": "$117.1B", "label": "Federal → HHS", "note": "Federal Medicaid FMAP & USDA SNAP funds", "taxonomy_id": "improper_payments", "case_ids": ["medical-perm-improper-payments", "cdss-calfresh-payment-error-rate"]},
            {"source": "ov_federal", "target": "ov_k12", "value_m": 12000, "display_value": "$12.0B", "label": "Federal → K–12", "note": "Title I, IDEA, school nutrition grants", "taxonomy_id": "legal_political", "case_ids": []},
            {"source": "ov_federal", "target": "ov_highered", "value_m": 7000, "display_value": "$7.0B", "label": "Federal → Higher Ed", "note": "Federal Pell Grants & research aid", "taxonomy_id": "estimated_fraud", "case_ids": ["ccc-ghost-student-financial-aid"]},
            {"source": "ov_federal", "target": "ov_infra", "value_m": 10000, "display_value": "$10.0B", "label": "Federal → Infra", "note": "FHWA/FTA highway, transit & water grants", "taxonomy_id": "cost_overruns", "case_ids": ["ca-high-speed-rail-cost-overruns"]},
            {"source": "ov_federal", "target": "ov_corrections", "value_m": 500, "display_value": "$0.5B", "label": "Federal → Corrections", "note": "Federal public-safety reimbursements", "taxonomy_id": "legal_political", "case_ids": []},
            {"source": "ov_federal", "target": "ov_housing_gov", "value_m": 9200, "display_value": "$9.2B", "label": "Federal → Housing/Gov", "note": "HUD CoC, DOL UI administration & disaster grants", "taxonomy_id": "unverified_spending", "case_ids": ["la-lahsa-oversight-breakdown", "la-wildfire-fema-fraud-2025-2026"]},
            # Col 1 -> Col 2 (exact sum to each Col 1 and Col 2 node)
            # ov_hhs (250,000)
            {"source": "ov_hhs", "target": "ov_core_delivery", "value_m": 212500, "display_value": "$212.5B", "label": "HHS → Core Delivery", "note": "Routine Medi-Cal care, IHSS caregivers & CalFresh benefits", "taxonomy_id": "legal_political", "case_ids": []},
            {"source": "ov_hhs", "target": "ov_high_risk_benefits", "value_m": 32500, "display_value": "$32.5B", "label": "HHS → High-Risk Exposure", "note": "Medi-Cal PERM (~$16B), uninvestigated top-decile providers ($12B), CalFresh PER ($1.6B+) & FWA pool", "taxonomy_id": "improper_payments", "case_ids": ["medical-perm-improper-payments", "cdss-calfresh-payment-error-rate", "medical-hospice-fraud-la"]},
            {"source": "ov_hhs", "target": "ov_local_unverified", "value_m": 5000, "display_value": "$5.0B", "label": "HHS → Local Pass-Through", "note": "County behavioral health, CalAIM & homelessness-adjacent grants", "taxonomy_id": "unverified_spending", "case_ids": ["ca-homelessness-24b-state-audit"]},
            # ov_k12 (106,000)
            {"source": "ov_k12", "target": "ov_core_delivery", "value_m": 105500, "display_value": "$105.5B", "label": "K–12 → Core Schools", "note": "Public school operations across ~1,000 districts", "taxonomy_id": "legal_political", "case_ids": []},
            {"source": "ov_k12", "target": "ov_high_risk_benefits", "value_m": 500, "display_value": "$0.5B", "label": "K–12 → Charter Oversight", "note": "Historic A3 charter fraud ($400M) & attendance audit focus", "taxonomy_id": "confirmed_fraud", "case_ids": ["a3-education-charter-fraud"]},
            # ov_highered (39,000)
            {"source": "ov_highered", "target": "ov_core_delivery", "value_m": 38500, "display_value": "$38.5B", "label": "Higher Ed → Core Campuses", "note": "UC, CSU & CCC instruction and legitimate student aid", "taxonomy_id": "legal_political", "case_ids": []},
            {"source": "ov_highered", "target": "ov_high_risk_benefits", "value_m": 500, "display_value": "$0.5B", "label": "Higher Ed → Aid Fraud Risk", "note": "CCC ghost-student / bot Pell & state grant fraud risk pool", "taxonomy_id": "estimated_fraud", "case_ids": ["ccc-ghost-student-financial-aid"]},
            # ov_infra (40,500)
            {"source": "ov_infra", "target": "ov_core_delivery", "value_m": 30000, "display_value": "$30.0B", "label": "Infra → Routine Transit/Water", "note": "Highway maintenance, CHP, transit ops & water operations", "taxonomy_id": "legal_political", "case_ids": []},
            {"source": "ov_infra", "target": "ov_capital_overruns", "value_m": 10500, "display_value": "$10.5B", "label": "Infra → Overrun/Backlog Pool", "note": "HSR ($1B+/yr GGRF), Delta Tunnel, dam backlog, DMV DXP", "taxonomy_id": "cost_overruns", "case_ids": ["ca-high-speed-rail-cost-overruns", "ca-water-dams-levees-and-delta-conveyance", "ca-dmv-dxp-overruns"]},
            # ov_corrections (19,500)
            {"source": "ov_corrections", "target": "ov_core_delivery", "value_m": 16000, "display_value": "$16.0B", "label": "CDCR → Core Operations", "note": "Active prison operations, rehabilitation & receivership care", "taxonomy_id": "legal_political", "case_ids": []},
            {"source": "ov_corrections", "target": "ov_capital_overruns", "value_m": 3500, "display_value": "$3.5B", "label": "CDCR → Empty Beds & Overtime", "note": "~15K empty beds, $521M/yr overtime & $2.5B deferred maintenance", "taxonomy_id": "cost_overruns", "case_ids": ["ca-cdcr-prison-cost-surge"]},
            # ov_housing_gov (52,500)
            {"source": "ov_housing_gov", "target": "ov_core_delivery", "value_m": 35500, "display_value": "$35.5B", "label": "Gov Ops → Core Services", "note": "Courts, tax administration, emergency response & core agencies", "taxonomy_id": "legal_political", "case_ids": []},
            {"source": "ov_housing_gov", "target": "ov_high_risk_benefits", "value_m": 2500, "display_value": "$2.5B", "label": "EDD → High-Risk UI Exposure", "note": "Post-pandemic UI improper payments (~$1.5B/2yr) & legacy risk", "taxonomy_id": "improper_payments", "case_ids": ["edd-post-pandemic-improper-payments", "edd-pandemic-ui-fraud"]},
            {"source": "ov_housing_gov", "target": "ov_local_unverified", "value_m": 10500, "display_value": "$10.5B", "label": "Housing → Unverified Grants", "note": "HHAP, Homekey & local CoC/nonprofit pass-through streams", "taxonomy_id": "unverified_spending", "case_ids": ["ca-homelessness-24b-state-audit", "la-lahsa-oversight-breakdown", "sf-homelessness-nonprofit-contract-oversight"]},
            {"source": "ov_housing_gov", "target": "ov_capital_overruns", "value_m": 4000, "display_value": "$4.0B", "label": "IT → Modernization Portfolio", "note": "FI$Cal, CSPS ($1.24B), EDDNext ($1.26B) & CDT $3.7B portfolio", "taxonomy_id": "cost_overruns", "case_ids": ["ca-fiscal-accounting-overruns", "ca-mycalpays-scrapped-and-csps", "ca-eddnext-modernization", "ca-state-it-oversight-cdt-portfolio"]},
        ],
    }

    fraud = {
        "id": "fraud",
        "title": "Verified Fraud & Improper Payments Architecture (2018–2026)",
        "subtitle": "Public Programs → Strict Evidence Classification → Recovery & Unrecovered Status",
        "unit_note": "Values in $M using verified public-program baseline floors ($27.30B total across non-overlapping buckets: $20.57B Estimated Fraud, $1.91B Confirmed Fraud, $4.82B Improper Payments). Excludes $810M EDD inmate subset and $1.6B private-insurer EKRA scheme to prevent double-counting.",
        "columns": ["Public Program", "Evidence Classification", "Recovery & Loss Status"],
        "nodes": [
            # Col 0 (Total = 27,297)
            {
                "id": "fr_edd_pan",
                "col": 0,
                "label": "EDD Pandemic UI (2020–21)",
                "sublabel": "$20.0B floor ($32.6B high est.)",
                "value_m": 20000,
                "display_value": "$20.0B floor",
                "color_key": "amber",
                "description": "EDD confirmed ~$20B likely fraudulent out of ~$177B paid (up to $32.6B external est.); includes $400M–$810M prison-inmate subset.",
                "case_ids": ["edd-pandemic-ui-fraud", "edd-prison-inmate-claims"],
            },
            {
                "id": "fr_edd_post",
                "col": 0,
                "label": "EDD Post-Pandemic UI (2023–24)",
                "sublabel": "PIIA >10% improper rate",
                "value_m": 1500,
                "display_value": "$1.50B",
                "color_key": "ochre",
                "description": "CY 2023–2024 regular UI improper payments (~$1.5B, incl. >$500M estimated fraud in 2024 per CSA Report 2025-601).",
                "case_ids": ["edd-post-pandemic-improper-payments"],
            },
            {
                "id": "fr_medical",
                "col": 0,
                "label": "Medi-Cal (DHCS / DMFEA / CDPH)",
                "sublabel": "DMFEA, Rx, Hospice & overpayments",
                "value_m": 3605,
                "display_value": "$3.61B",
                "color_key": "crimson",
                "description": "$1.159B DMFEA recoveries + $178.7M Randall Rx + $267M Skip Trace hospice + $2.0B identified provider overpayments (excludes ~$16B/yr PERM doc-error ceiling).",
                "case_ids": [
                    "medical-dmfea-ihss-enforcement",
                    "medical-pharmacy-fraud-randall",
                    "medical-hospice-fraud-la",
                    "medical-perm-improper-payments",
                ],
            },
            {
                "id": "fr_cdss",
                "col": 0,
                "label": "CDSS CalFresh & CalWORKs",
                "sublabel": "EBT theft + 10.98% SNAP PER",
                "value_m": 1681,
                "display_value": "$1.68B",
                "color_key": "ochre",
                "description": "$361M verified EBT card-skimming theft (FY21–24) + $1.32B/yr CalFresh administrative payment errors (risks $2.45B/yr OBBBA penalty).",
                "case_ids": ["cdss-ebt-skimming-theft", "cdss-calfresh-payment-error-rate"],
            },
            {
                "id": "fr_other",
                "col": 0,
                "label": "Medicare, CRV, Education & Relief",
                "sublabel": "LA Medicare, CRV, A3, CCC, SBA, FEMA",
                "value_m": 511,
                "display_value": "$511M",
                "color_key": "crimson",
                "description": "$272M LA Medicare takedown + $140.5M CalRecycle CRV + $50M A3 charter + $33M CCC ghost students + $15.3M SBA + $0.24M LA Wildfire FEMA.",
                "case_ids": [
                    "la-healthcare-takedown-2026",
                    "calrecycle-crv-container-fraud",
                    "a3-education-charter-fraud",
                    "ccc-ghost-student-financial-aid",
                    "ca-sba-covid-loan-fraud-2025-2026",
                    "la-wildfire-fema-fraud-2025-2026",
                ],
            },
            # Col 1 (Total = 27,297)
            {
                "id": "fr_cat_est",
                "col": 1,
                "label": "Estimated / Suspected Fraud",
                "sublabel": "Agency estimates & active indictments",
                "value_m": 20572,
                "display_value": "$20.57B floor",
                "color_key": "amber",
                "description": "Exact public-program floor ($20.57B–$33.17B range): EDD pandemic UI ($20B), LA Medicare ($272M), Skip Trace hospice ($267M), CCC ghost students ($33M).",
                "case_ids": [
                    "edd-pandemic-ui-fraud",
                    "edd-prison-inmate-claims",
                    "la-healthcare-takedown-2026",
                    "medical-hospice-fraud-la",
                    "ccc-ghost-student-financial-aid",
                ],
            },
            {
                "id": "fr_cat_conf",
                "col": 1,
                "label": "Confirmed Criminal Fraud",
                "sublabel": "Convictions, pleas, judgments, EBT theft",
                "value_m": 1905,
                "display_value": "$1.90B–$2.07B",
                "color_key": "crimson",
                "description": "Non-EDD confirmed public-program criminal fraud & reimbursed theft: DMFEA, EBT skimming, Randall Rx, CRV, A3 Education, SBA, FEMA.",
                "case_ids": [
                    "medical-dmfea-ihss-enforcement",
                    "cdss-ebt-skimming-theft",
                    "medical-pharmacy-fraud-randall",
                    "calrecycle-crv-container-fraud",
                    "a3-education-charter-fraud",
                    "ca-sba-covid-loan-fraud-2025-2026",
                    "la-wildfire-fema-fraud-2025-2026",
                ],
            },
            {
                "id": "fr_cat_imp",
                "col": 1,
                "label": "Improper Payments & Errors",
                "sublabel": "Overpayments & documentation gaps",
                "value_m": 4820,
                "display_value": "$4.82B floor",
                "color_key": "ochre",
                "description": "Compliance-measured improper payments ($4.82B floor to $19.14B PERM ceiling): Medi-Cal provider overpayments ($2B), EDD CY23–24 ($1.5B), CalFresh PER ($1.32B).",
                "case_ids": [
                    "medical-perm-improper-payments",
                    "edd-post-pandemic-improper-payments",
                    "cdss-calfresh-payment-error-rate",
                ],
            },
            # Col 2 (Total = 27,297)
            {
                "id": "fr_out_recovered",
                "col": 2,
                "label": "Recovered / Ordered Restitution",
                "sublabel": "Clawed back or final judgments",
                "value_m": 8956,
                "display_value": "$8.96B+",
                "color_key": "teal",
                "description": "$5.90B EDD recovered + $1.70B Medi-Cal identified overpayments recovered + $1.16B DMFEA + $140.5M CRV order + A3 & SBA FCA recoveries.",
                "case_ids": [
                    "edd-pandemic-ui-fraud",
                    "medical-dmfea-ihss-enforcement",
                    "medical-perm-improper-payments",
                    "a3-education-charter-fraud",
                    "calrecycle-crv-container-fraud",
                ],
            },
            {
                "id": "fr_out_unrec_fraud",
                "col": 2,
                "label": "Unrecovered Fraud & Active Cases",
                "sublabel": "Transnational rings, skimmers, trials",
                "value_m": 15221,
                "display_value": "$15.22B+",
                "color_key": "crimson",
                "description": "$14.10B unrecovered EDD pandemic fraud floor + $572M active criminal indictments/bot fraud + $549M unrecovered confirmed theft (EBT skimming, Randall forfeiture pending).",
                "case_ids": [
                    "edd-pandemic-ui-fraud",
                    "cdss-ebt-skimming-theft",
                    "medical-pharmacy-fraud-randall",
                    "medical-hospice-fraud-la",
                    "la-healthcare-takedown-2026",
                    "ccc-ghost-student-financial-aid",
                ],
            },
            {
                "id": "fr_out_admin_err",
                "col": 2,
                "label": "Administrative & Eligibility Errors",
                "sublabel": "Unrecovered non-criminal & mixed errors",
                "value_m": 3120,
                "display_value": "$3.12B+",
                "color_key": "slate",
                "description": "CalFresh wage-calculation errors ($1.32B/yr), EDD post-pandemic improper payments ($1.5B), and $300M unrecovered Medi-Cal provider overpayments.",
                "case_ids": [
                    "cdss-calfresh-payment-error-rate",
                    "edd-post-pandemic-improper-payments",
                    "medical-perm-improper-payments",
                ],
            },
        ],
        "links": [
            # Col 0 -> Col 1
            {"source": "fr_edd_pan", "target": "fr_cat_est", "value_m": 20000, "display_value": "$20.0B", "label": "EDD Pandemic → Estimated Fraud", "note": "EDD confirmed likely fraud floor ($32.6B external high est.)", "taxonomy_id": "estimated_fraud", "case_ids": ["edd-pandemic-ui-fraud", "edd-prison-inmate-claims"]},
            {"source": "fr_edd_post", "target": "fr_cat_imp", "value_m": 1500, "display_value": "$1.50B", "label": "EDD 2023–24 → Improper Payments", "note": ">10% federal PIIA threshold (incl. >$500M 2024 fraud)", "taxonomy_id": "improper_payments", "case_ids": ["edd-post-pandemic-improper-payments"]},
            {"source": "fr_medical", "target": "fr_cat_conf", "value_m": 1338, "display_value": "$1.34B", "label": "Medi-Cal → Confirmed Fraud", "note": "$1.159B DMFEA recoveries + $178.7M Randall pharmacy conviction", "taxonomy_id": "confirmed_fraud", "case_ids": ["medical-dmfea-ihss-enforcement", "medical-pharmacy-fraud-randall"]},
            {"source": "fr_medical", "target": "fr_cat_est", "value_m": 267, "display_value": "$267M", "label": "Medi-Cal → Estimated/Indicted", "note": "Operation Skip Trace LA hospice ring (21 charged Apr 2026)", "taxonomy_id": "estimated_fraud", "case_ids": ["medical-hospice-fraud-la"]},
            {"source": "fr_medical", "target": "fr_cat_imp", "value_m": 2000, "display_value": "$2.00B", "label": "Medi-Cal → Improper Payments", "note": "DHCS identified provider overpayments FY21–25 (~$16B/yr PERM ceiling)", "taxonomy_id": "improper_payments", "case_ids": ["medical-perm-improper-payments"]},
            {"source": "fr_cdss", "target": "fr_cat_conf", "value_m": 361, "display_value": "$361M", "label": "CDSS → Confirmed EBT Theft", "note": "$242M CalWORKs + $119M CalFresh skimmed (cut 83% by 2025)", "taxonomy_id": "confirmed_fraud", "case_ids": ["cdss-ebt-skimming-theft"]},
            {"source": "fr_cdss", "target": "fr_cat_imp", "value_m": 1320, "display_value": "$1.32B/yr", "label": "CDSS → CalFresh PER Errors", "note": "10.98% FFY24 error rate (over- & underpayments; NOT fraud)", "taxonomy_id": "improper_payments", "case_ids": ["cdss-calfresh-payment-error-rate"]},
            {"source": "fr_other", "target": "fr_cat_est", "value_m": 305, "display_value": "$305M", "label": "Medicare/CCC → Estimated Fraud", "note": "$272M LA Medicare takedown + $33M CCC ghost students", "taxonomy_id": "estimated_fraud", "case_ids": ["la-healthcare-takedown-2026", "ccc-ghost-student-financial-aid"]},
            {"source": "fr_other", "target": "fr_cat_conf", "value_m": 206, "display_value": "$206M", "label": "CRV/A3/SBA/FEMA → Confirmed", "note": "$140.5M CRV + $50M A3 + $15.3M SBA + $0.24M FEMA", "taxonomy_id": "confirmed_fraud", "case_ids": ["calrecycle-crv-container-fraud", "a3-education-charter-fraud", "ca-sba-covid-loan-fraud-2025-2026", "la-wildfire-fema-fraud-2025-2026"]},
            # Col 1 -> Col 2
            {"source": "fr_cat_est", "target": "fr_out_recovered", "value_m": 5900, "display_value": "$5.90B+", "label": "Estimated Fraud → Recovered", "note": "EDD pandemic UI recoveries via card sweeps, Treasury & prosecutions", "taxonomy_id": "estimated_fraud", "case_ids": ["edd-pandemic-ui-fraud"]},
            {"source": "fr_cat_est", "target": "fr_out_unrec_fraud", "value_m": 14672, "display_value": "$14.67B+", "label": "Estimated Fraud → Unrecovered / Pending", "note": "$14.1B unrecovered EDD floor + $572M active LA/CCC cases", "taxonomy_id": "estimated_fraud", "case_ids": ["edd-pandemic-ui-fraud", "medical-hospice-fraud-la", "la-healthcare-takedown-2026", "ccc-ghost-student-financial-aid"]},
            {"source": "fr_cat_conf", "target": "fr_out_recovered", "value_m": 1356, "display_value": "$1.36B+", "label": "Confirmed Fraud → Recovered / Judged", "note": "DMFEA $1.16B + CRV $140.5M judgment + A3 & SBA FCA recoveries", "taxonomy_id": "confirmed_fraud", "case_ids": ["medical-dmfea-ihss-enforcement", "calrecycle-crv-container-fraud", "a3-education-charter-fraud", "ca-sba-covid-loan-fraud-2025-2026"]},
            {"source": "fr_cat_conf", "target": "fr_out_unrec_fraud", "value_m": 549, "display_value": "$549M", "label": "Confirmed Fraud → Unrecovered / Forfeiture", "note": "$361M state-reimbursed EBT theft + $178.7M Randall forfeiture pending", "taxonomy_id": "confirmed_fraud", "case_ids": ["cdss-ebt-skimming-theft", "medical-pharmacy-fraud-randall"]},
            {"source": "fr_cat_imp", "target": "fr_out_recovered", "value_m": 1700, "display_value": "$1.70B", "label": "Improper Payments → Recovered", "note": "Medi-Cal identified provider overpayments recovered ($2.0B less $300M)", "taxonomy_id": "improper_payments", "case_ids": ["medical-perm-improper-payments"]},
            {"source": "fr_cat_imp", "target": "fr_out_admin_err", "value_m": 3120, "display_value": "$3.12B+", "label": "Improper Payments → Admin/Eligibility Errors", "note": "$1.5B EDD CY23–24 + $1.32B/yr CalFresh PER + $300M Medi-Cal", "taxonomy_id": "improper_payments", "case_ids": ["edd-post-pandemic-improper-payments", "cdss-calfresh-payment-error-rate", "medical-perm-improper-payments"]},
        ],
    }

    waste = {
        "id": "waste",
        "title": "Unverified Spending, Cost Overruns & Scrapped Projects",
        "subtitle": "Spending Domain → Audit Finding Classification → Primary Contractors & Recipients",
        "unit_note": "Values in $M using cash spent & active contract baselines ($53.34B total). Uses HSR's $15.88B cash spent through Aug 2026 (rather than $126B–$231B multi-decade projections) and excludes LAHSA/SF pass-through overlaps for clean visual scale.",
        "columns": ["Spending Domain", "Audit Finding Type", "Contractors & Recipients"],
        "nodes": [
            # Col 0 (Total = 53,344)
            {
                "id": "ws_homelessness",
                "col": 0,
                "label": "Homelessness & Housing",
                "sublabel": "$24B state + $1.2B LA Prop HHH",
                "value_m": 25200,
                "display_value": "$25.2B",
                "color_key": "slate",
                "description": "$24.0B FY 2018–23 statewide homelessness allocation + $1.2B LA Prop HHH bond (avg $596K/unit; up to $837K/unit). Local LAHSA ($2.4B) & SF HSH ($846M/yr) partially overlap state grants.",
                "case_ids": [
                    "ca-homelessness-24b-state-audit",
                    "la-lahsa-oversight-breakdown",
                    "la-prop-hhh-per-unit-cost-overruns",
                    "sf-homelessness-nonprofit-contract-oversight",
                ],
            },
            {
                "id": "ws_hsr",
                "col": 0,
                "label": "High-Speed Rail (Cash Spent)",
                "sublabel": "$15.88B spent ($126B–$231B Phase 1 est.)",
                "value_m": 15884,
                "display_value": "$15.88B spent",
                "color_key": "cobalt",
                "description": "$15.884B cumulative cash spent through Aug 2026 with zero mainline track laid; full Phase 1 escalated from $33B (2008) to $126.1B–$231.3B (2026).",
                "case_ids": ["ca-high-speed-rail-cost-overruns", "ca-hsr-oig-governance-waste-2026"],
            },
            {
                "id": "ws_it",
                "col": 0,
                "label": "State IT Modernization",
                "sublabel": "FI$Cal, CSPS, EDDNext, DXP + scrapped",
                "value_m": 5083,
                "display_value": "$5.08B",
                "color_key": "cobalt",
                "description": "$4.33B active major IT portfolio (FI$Cal $1.06B, CSPS $1.24B, EDDNext $1.26B, DMV DXP $767M) + $754M direct sunk spend on scrapped CCMS ($500M) & MyCalPAYS ($254M).",
                "case_ids": [
                    "ca-fiscal-accounting-overruns",
                    "ca-mycalpays-scrapped-and-csps",
                    "ca-eddnext-modernization",
                    "ca-dmv-dxp-overruns",
                    "ca-ccms-scrapped-court-it",
                    "ca-state-it-oversight-cdt-portfolio",
                ],
            },
            {
                "id": "ws_pandemic",
                "col": 0,
                "label": "Pandemic No-Bid Procurement",
                "sublabel": "Valencia Lab, BYD, OptumServe",
                "value_m": 3700,
                "display_value": "$3.70B+",
                "color_key": "amber",
                "description": "$3.7B+ emergency no-bid contracts ($1.7B PerkinElmer lab closed early, $1B BYD masks w/ $247M refund, $1B OptumServe, $173M CalVax).",
                "case_ids": ["ca-pandemic-nobid-procurement"],
            },
            {
                "id": "ws_corr_water_util",
                "col": 0,
                "label": "Corrections, Water & Utilities",
                "sublabel": "CDCR maint/OT + PG&E hike ($28B dams)",
                "value_m": 3477,
                "display_value": "$3.48B near-term",
                "color_key": "ochre",
                "description": "CDCR $2.5B deferred maintenance + $521M/yr custody overtime + $456M Nov 2026 PG&E interim hike (also tracks $28B dam repair backlog & $20.1B Delta Tunnel).",
                "case_ids": [
                    "ca-cdcr-prison-cost-surge",
                    "ca-water-dams-levees-and-delta-conveyance",
                    "ca-cpuc-pge-wildfire-oversight",
                ],
            },
            # Col 1 (Total = 53,344)
            {
                "id": "ws_type_unverified",
                "col": 1,
                "label": "Unverified Outcomes",
                "sublabel": "Missing cost-effectiveness data",
                "value_m": 24000,
                "display_value": "$24.0B",
                "color_key": "slate",
                "description": "3 of 5 audited state homelessness programs lacked outcome data; LAHSA & SF HSH audits revealed broken bed/invoice tracking.",
                "case_ids": [
                    "ca-homelessness-24b-state-audit",
                    "la-lahsa-oversight-breakdown",
                    "sf-homelessness-nonprofit-contract-oversight",
                ],
            },
            {
                "id": "ws_type_overrun",
                "col": 1,
                "label": "Cost Overruns & Delays",
                "sublabel": "Baseline resets & change orders",
                "value_m": 24434,
                "display_value": "$24.43B",
                "color_key": "cobalt",
                "description": "HSR ($15.88B cash spent; 1,100+ change orders), active IT overruns ($4.33B), CDCR fixed-cost/maintenance ($3.02B), Prop HHH ($1.2B).",
                "case_ids": [
                    "ca-high-speed-rail-cost-overruns",
                    "ca-fiscal-accounting-overruns",
                    "ca-dmv-dxp-overruns",
                    "ca-eddnext-modernization",
                    "ca-cdcr-prison-cost-surge",
                    "la-prop-hhh-per-unit-cost-overruns",
                    "ca-water-dams-levees-and-delta-conveyance",
                ],
            },
            {
                "id": "ws_type_scrapped",
                "col": 1,
                "label": "Scrapped / Terminated IT",
                "sublabel": "CCMS ($500M) + MyCalPAYS ($254M)",
                "value_m": 754,
                "display_value": "$754M sunk",
                "color_key": "crimson",
                "description": "Direct sunk expenditures on abandoned statewide IT systems ($59M recouped from SAP on MyCalPAYS).",
                "case_ids": ["ca-ccms-scrapped-court-it", "ca-mycalpays-scrapped-and-csps"],
            },
            {
                "id": "ws_type_oversight",
                "col": 1,
                "label": "Procurement & Rate Oversight Gaps",
                "sublabel": "No-bid waivers & utility pass-throughs",
                "value_m": 4156,
                "display_value": "$4.16B",
                "color_key": "amber",
                "description": "Emergency no-bid pandemic procurement ($3.7B+) and CPUC/IOU wildfire ratepayer oversight ($456M interim hike; $13M prohibited political costs barred).",
                "case_ids": ["ca-pandemic-nobid-procurement", "ca-cpuc-pge-wildfire-oversight"],
            },
            # Col 2 (Total = 53,344)
            {
                "id": "ws_rec_local",
                "col": 2,
                "label": "Counties, CoCs, Nonprofits & Builders",
                "sublabel": "44 CoCs, LAHSA, HomeRise, HHH devs",
                "value_m": 25200,
                "display_value": "$25.2B",
                "color_key": "slate",
                "description": "Local jurisdictions, Continuums of Care, shelter nonprofits, rental-aid landlords, and supportive housing developers.",
                "case_ids": [
                    "ca-homelessness-24b-state-audit",
                    "la-lahsa-oversight-breakdown",
                    "la-prop-hhh-per-unit-cost-overruns",
                    "sf-homelessness-nonprofit-contract-oversight",
                ],
            },
            {
                "id": "ws_rec_rail",
                "col": 2,
                "label": "Rail Civil & Engineering Contractors",
                "sublabel": "Dragados/Flatiron, Tutor Perini, WSP, Siemens",
                "value_m": 15884,
                "display_value": "$15.88B",
                "color_key": "cobalt",
                "description": "Heavy civil design-build joint ventures (96% of recent CHSRA outlays to 31 payees), rail delivery consultants, and trainset supplier Siemens.",
                "case_ids": ["ca-high-speed-rail-cost-overruns", "ca-hsr-oig-governance-waste-2026"],
            },
            {
                "id": "ws_rec_it",
                "col": 2,
                "label": "Enterprise IT Integrators & Cloud",
                "sublabel": "Deloitte, Accenture, CGI, SAP, Salesforce/AWS",
                "value_m": 5083,
                "display_value": "$5.08B",
                "color_key": "teal",
                "description": "Major systems integrators and SaaS/cloud vendors across FI$Cal, CSPS, EDDNext, DMV DXP, CCMS, and MyCalPAYS.",
                "case_ids": [
                    "ca-fiscal-accounting-overruns",
                    "ca-mycalpays-scrapped-and-csps",
                    "ca-eddnext-modernization",
                    "ca-dmv-dxp-overruns",
                    "ca-ccms-scrapped-court-it",
                    "ca-state-it-oversight-cdt-portfolio",
                ],
            },
            {
                "id": "ws_rec_emergency",
                "col": 2,
                "label": "Emergency Health & PPE Vendors",
                "sublabel": "PerkinElmer, BYD, OptumServe, Blue Shield",
                "value_m": 3700,
                "display_value": "$3.70B+",
                "color_key": "amber",
                "description": "No-bid pandemic testing, mask, and vaccination contractors ($247M refunded by BYD; Valencia Lab canceled early).",
                "case_ids": ["ca-pandemic-nobid-procurement"],
            },
            {
                "id": "ws_rec_util_cdcr",
                "col": 2,
                "label": "Prison Operations & Investor Utilities",
                "sublabel": "CDCR/CCPOA facilities & PG&E/IOUs",
                "value_m": 3477,
                "display_value": "$3.48B",
                "color_key": "ochre",
                "description": "CDCR custody overtime & deferred prison maintenance plus CPUC-regulated utility wildfire cost recovery.",
                "case_ids": ["ca-cdcr-prison-cost-surge", "ca-cpuc-pge-wildfire-oversight", "ca-water-dams-levees-and-delta-conveyance"],
            },
        ],
        "links": [
            # Col 0 -> Col 1
            {"source": "ws_homelessness", "target": "ws_type_unverified", "value_m": 24000, "display_value": "$24.0B", "label": "Homelessness → Unverified Outcomes", "note": "FY 2018–23 allocation across 30+ state programs", "taxonomy_id": "unverified_spending", "case_ids": ["ca-homelessness-24b-state-audit", "la-lahsa-oversight-breakdown", "sf-homelessness-nonprofit-contract-oversight"]},
            {"source": "ws_homelessness", "target": "ws_type_overrun", "value_m": 1200, "display_value": "$1.20B", "label": "Prop HHH → Per-Unit Cost Escalation", "note": "LA supportive housing bond ($596K avg; up to $837K/unit)", "taxonomy_id": "cost_overruns", "case_ids": ["la-prop-hhh-per-unit-cost-overruns"]},
            {"source": "ws_hsr", "target": "ws_type_overrun", "value_m": 15884, "display_value": "$15.88B spent", "label": "High-Speed Rail → Cost Escalation", "note": "1,100+ change orders; Phase 1 est. $126.1B–$231.3B", "taxonomy_id": "cost_overruns", "case_ids": ["ca-high-speed-rail-cost-overruns", "ca-hsr-oig-governance-waste-2026"]},
            {"source": "ws_it", "target": "ws_type_overrun", "value_m": 4329, "display_value": "$4.33B", "label": "Active IT → Overruns & Resets", "note": "FI$Cal ($1.06B), CSPS ($1.24B), EDDNext ($1.26B), DMV DXP ($767M)", "taxonomy_id": "cost_overruns", "case_ids": ["ca-fiscal-accounting-overruns", "ca-mycalpays-scrapped-and-csps", "ca-eddnext-modernization", "ca-dmv-dxp-overruns"]},
            {"source": "ws_it", "target": "ws_type_scrapped", "value_m": 754, "display_value": "$754M", "label": "Legacy IT → Scrapped Projects", "note": "CCMS ($500M) + MyCalPAYS ($254M; $59M recouped)", "taxonomy_id": "cost_overruns", "case_ids": ["ca-ccms-scrapped-court-it", "ca-mycalpays-scrapped-and-csps"]},
            {"source": "ws_pandemic", "target": "ws_type_oversight", "value_m": 3700, "display_value": "$3.70B+", "label": "Pandemic Deals → No-Bid Gaps", "note": "Waived competitive bidding across PPE, lab & vaccine contracts", "taxonomy_id": "unverified_spending", "case_ids": ["ca-pandemic-nobid-procurement"]},
            {"source": "ws_corr_water_util", "target": "ws_type_overrun", "value_m": 3021, "display_value": "$3.02B", "label": "CDCR → Maintenance & Overtime", "note": "$2.5B deferred prison maint + $521M annual custody overtime", "taxonomy_id": "cost_overruns", "case_ids": ["ca-cdcr-prison-cost-surge", "ca-water-dams-levees-and-delta-conveyance"]},
            {"source": "ws_corr_water_util", "target": "ws_type_oversight", "value_m": 456, "display_value": "$456M", "label": "Utilities → Ratepayer Oversight", "note": "Nov 2026 interim PG&E hike ($13M political costs barred)", "taxonomy_id": "unverified_spending", "case_ids": ["ca-cpuc-pge-wildfire-oversight"]},
            # Col 1 -> Col 2
            {"source": "ws_type_unverified", "target": "ws_rec_local", "value_m": 24000, "display_value": "$24.0B", "label": "Unverified → CoCs & Nonprofits", "note": "Pass-through grants to 44 CoCs, 58 counties, cities & CBOs", "taxonomy_id": "unverified_spending", "case_ids": ["ca-homelessness-24b-state-audit", "la-lahsa-oversight-breakdown", "sf-homelessness-nonprofit-contract-oversight"]},
            {"source": "ws_type_overrun", "target": "ws_rec_local", "value_m": 1200, "display_value": "$1.20B", "label": "HHH Escalation → Housing Builders", "note": "Supportive housing developers & layered financing", "taxonomy_id": "cost_overruns", "case_ids": ["la-prop-hhh-per-unit-cost-overruns"]},
            {"source": "ws_type_overrun", "target": "ws_rec_rail", "value_m": 15884, "display_value": "$15.88B", "label": "Rail Escalation → Civil JVs & Consultants", "note": "Dragados/Flatiron ($4.5B), Tutor Perini ($2.1B+), WSP, Siemens", "taxonomy_id": "cost_overruns", "case_ids": ["ca-high-speed-rail-cost-overruns", "ca-hsr-oig-governance-waste-2026"]},
            {"source": "ws_type_overrun", "target": "ws_rec_it", "value_m": 4329, "display_value": "$4.33B", "label": "IT Overruns → Systems Integrators", "note": "Accenture, CGI, Deloitte, Salesforce & AWS", "taxonomy_id": "cost_overruns", "case_ids": ["ca-fiscal-accounting-overruns", "ca-mycalpays-scrapped-and-csps", "ca-eddnext-modernization", "ca-dmv-dxp-overruns"]},
            {"source": "ws_type_overrun", "target": "ws_rec_util_cdcr", "value_m": 3021, "display_value": "$3.02B", "label": "Prison Surge → CDCR Workforce & Facilities", "note": "Custody overtime ($521M/yr) & 46 deferred capital projects ($2.5B)", "taxonomy_id": "cost_overruns", "case_ids": ["ca-cdcr-prison-cost-surge"]},
            {"source": "ws_type_scrapped", "target": "ws_rec_it", "value_m": 754, "display_value": "$754M", "label": "Scrapped IT → Legacy Integrators", "note": "Deloitte (CCMS $500M) & SAP/BearingPoint (MyCalPAYS $254M)", "taxonomy_id": "cost_overruns", "case_ids": ["ca-ccms-scrapped-court-it", "ca-mycalpays-scrapped-and-csps"]},
            {"source": "ws_type_oversight", "target": "ws_rec_emergency", "value_m": 3700, "display_value": "$3.70B+", "label": "No-Bid Deals → Emergency Vendors", "note": "PerkinElmer ($1.7B), BYD ($1B), OptumServe ($1B), Blue Shield", "taxonomy_id": "unverified_spending", "case_ids": ["ca-pandemic-nobid-procurement"]},
            {"source": "ws_type_oversight", "target": "ws_rec_util_cdcr", "value_m": 456, "display_value": "$456M", "label": "CPUC Oversight → Investor Utilities", "note": "PG&E interim rate hike & wildfire mitigation recovery", "taxonomy_id": "unverified_spending", "case_ids": ["ca-cpuc-pge-wildfire-oversight"]},
        ],
    }

    politics = {
        "id": "politics",
        "title": "Legal Political Money vs. Criminal Corruption (2018–2026)",
        "subtitle": "Funding Sector → Strictly Separated Legal vs. Illegal Channels → Policy & Budget Arena",
        "unit_note": "Values in $M ($3.33B total: $1.025B 2023–24 lobbying, $1.801B across 11 major ballot measures 2020–26, $300M cumulative Newsom behested payments, and $203M across 12 criminal corruption/indictment cases excluding Anaheim's voided $320M stadium deal). Legal political activity is NEVER conflated with bribery.",
        "columns": ["Funding Sector", "Legal vs. Illegal Channel", "Policy & Budget Arena"],
        "nodes": [
            # Col 0 (Total = 3,329)
            {
                "id": "pol_energy_util",
                "col": 0,
                "label": "Oil, Gas & Investor Utilities",
                "sublabel": "WSPA, Chevron, PG&E, Edison, PacifiCorp",
                "value_m": 130,
                "display_value": "$130M+",
                "color_key": "ochre",
                "description": "Top perennial lobbying spenders (WSPA $24.2M, PacifiCorp $18.4M, PG&E/Edison/Sempra $127.6M total political 2019–26, Chevron $14.2M).",
                "case_ids": ["ca-cpuc-pge-wildfire-oversight"],
            },
            {
                "id": "pol_health_labor",
                "col": 0,
                "label": "Healthcare & Public-Sector Unions",
                "sublabel": "CHA, CMA, SEIU, CTA, CCPOA",
                "value_m": 297,
                "display_value": "$297M+",
                "color_key": "teal",
                "description": "Medi-Cal providers/hospitals (Prop 35 $55M, Prop 1) & public unions (CTA Prop 3 $40M, SEIU-UHW Prop 40 $31M, plus $115M+ multi-session lobbying).",
                "case_ids": ["ca-cdcr-prison-cost-surge", "medical-perm-improper-payments"],
            },
            {
                "id": "pol_tech_realestate",
                "col": 0,
                "label": "Big Tech, Gig, Real Estate & Billionaires",
                "sublabel": "Prop 40 No, Prop 22, CAA, Google, Meta",
                "value_m": 1097,
                "display_value": "$1.10B",
                "color_key": "cobalt",
                "description": "Billionaire tax opposition ($378M Prop 40), gig platforms ($206M Prop 22), landlord coalition ($169M Props 33/34), Big Tech lobbying & 2020 pandemic behested gifts.",
                "case_ids": [],
            },
            {
                "id": "pol_gaming_civic",
                "col": 0,
                "label": "Gaming, Local Gov & Broad Employers",
                "sublabel": "Props 26/27, Prop 50, 3,400+ employers",
                "value_m": 1602,
                "display_value": "$1.60B",
                "color_key": "slate",
                "description": "Sports betting battle ($572M Props 26/27), Prop 50 redistricting, retail Prop 36, local governments ($55M+/yr), and 3,400+ registered lobbying employers.",
                "case_ids": [],
            },
            {
                "id": "pol_illicit",
                "col": 0,
                "label": "Criminal Corruption Defendants (Illegal)",
                "sublabel": "12 DOJ bribery, RICO & fraud cases",
                "value_m": 203,
                "display_value": "$203M (Illegal)",
                "color_key": "crimson",
                "description": "Prosecuted bribery & municipal/homelessness corruption: Recology ($138M), Holmes ($25.9M pending), Soofer ($23M), Do ($10M), Williamson, Huizar, Nuru, Kelly, Thao (excludes voided $320M Anaheim deal).",
                "case_ids": ["la-lahsa-oversight-breakdown"],
            },
            # Col 1 (Total = 3,329)
            {
                "id": "pol_chan_lobbying",
                "col": 1,
                "label": "Legal Lobbying (2023–24)",
                "sublabel": "Registered Sacramento advocacy",
                "value_m": 1025,
                "display_value": "$1.025B",
                "color_key": "teal",
                "description": "$485M in 2023 + record ~$540M in 2024 across 3,500+ registered employers (lawful & constitutionally protected).",
                "case_ids": [],
            },
            {
                "id": "pol_chan_ballot",
                "col": 1,
                "label": "Legal Ballot Campaigns (2020–26)",
                "sublabel": "11 major CA propositions",
                "value_m": 1801,
                "display_value": "$1.80B",
                "color_key": "cobalt",
                "description": "Combined spending across 11 major California ballot initiatives (Props 22, 26/27, 1, 2/4, 33, 34, 35, 36, 50, 40, 3).",
                "case_ids": [],
            },
            {
                "id": "pol_chan_behested",
                "col": 1,
                "label": "Legal Behested Payments",
                "sublabel": "Uncapped Form 803 charitable gifts",
                "value_m": 300,
                "display_value": "$300M+",
                "color_key": "amber",
                "description": "Cumulative Form 803 payments solicited by Gov. Newsom (2011–24, incl. $226M 2020 COVID record); used across both parties (Brown $30.2M, Schwarzenegger $13.4M).",
                "case_ids": [],
            },
            {
                "id": "pol_chan_corruption",
                "col": 1,
                "label": "Criminal Bribery & Fraud (Illegal)",
                "sublabel": "Convictions, pleas & indictments",
                "value_m": 203,
                "display_value": "$203M",
                "color_key": "crimson",
                "description": "Federal & state criminal prosecutions strictly separated from lawful political spending.",
                "case_ids": ["la-lahsa-oversight-breakdown"],
            },
            # Col 2 (Total = 3,329)
            {
                "id": "pol_arena_reg",
                "col": 2,
                "label": "Tax, Labor, AI & Regulatory Policy",
                "sublabel": "Ballot overrides & legislative bills",
                "value_m": 2280,
                "display_value": "$2.28B",
                "color_key": "cobalt",
                "description": "Wealth tax, gig-driver status, sports betting, rent control, redistricting, AI/tech rules, and general statutory regulation.",
                "case_ids": [],
            },
            {
                "id": "pol_arena_budget",
                "col": 2,
                "label": "Budget Earmarks & Rate-Setting",
                "sublabel": "Medi-Cal, Prop 98, CPUC, GGRF",
                "value_m": 546,
                "display_value": "$546M",
                "color_key": "teal",
                "description": "Direct budget nexus: Prop 35 ($35B Medi-Cal MCO tax), Prop 3 ($15B/yr Prop 98), Prop 1 ($6.38B bond), utility wildfire liability & rate recovery.",
                "case_ids": ["ca-cpuc-pge-wildfire-oversight", "ca-cdcr-prison-cost-surge", "medical-perm-improper-payments"],
            },
            {
                "id": "pol_arena_charities",
                "col": 2,
                "label": "Nonprofits & Protocol Foundations",
                "sublabel": "Disaster relief, travel & access debate",
                "value_m": 300,
                "display_value": "$300M+",
                "color_key": "amber",
                "description": "Charities, COVID relief funds, and protocol foundations — praised for mobilizing philanthropy, criticized as an uncapped access loophole.",
                "case_ids": [],
            },
            {
                "id": "pol_arena_prosecuted",
                "col": 2,
                "label": "Prosecuted Contracts & Restitution",
                "sublabel": "Prison sentences, fines & ratepayer refunds",
                "value_m": 203,
                "display_value": "$203M",
                "color_key": "crimson",
                "description": "Municipal contracts, refuse rates ($95M Recology refund + $36M DOJ fine), LA/OC COVID & homelessness contracts resulting in prison terms & asset forfeiture.",
                "case_ids": ["la-lahsa-oversight-breakdown"],
            },
        ],
        "links": [
            # Col 0 -> Col 1
            {"source": "pol_energy_util", "target": "pol_chan_lobbying", "value_m": 120, "display_value": "$120M", "label": "Energy/IOUs → Lobbying", "note": "WSPA, Chevron, PacifiCorp, PG&E, Edison, Sempra", "taxonomy_id": "legal_political", "case_ids": ["ca-cpuc-pge-wildfire-oversight"]},
            {"source": "pol_energy_util", "target": "pol_chan_behested", "value_m": 10, "display_value": "$10M", "label": "Energy/IOUs → Behested", "note": "Utility & energy charitable/coalition giving", "taxonomy_id": "legal_political", "case_ids": []},
            {"source": "pol_health_labor", "target": "pol_chan_lobbying", "value_m": 115, "display_value": "$115M", "label": "Health/Labor → Lobbying", "note": "SEIU, CTA, CHA, CMA, CCPOA Sacramento operations", "taxonomy_id": "legal_political", "case_ids": ["ca-cdcr-prison-cost-surge"]},
            {"source": "pol_health_labor", "target": "pol_chan_ballot", "value_m": 167, "display_value": "$167M", "label": "Health/Labor → Ballot Props", "note": "Prop 35 ($55M), Prop 3 ($40M), Prop 40 Yes ($31M), Prop 1 ($21M), Prop 2/22", "taxonomy_id": "legal_political", "case_ids": []},
            {"source": "pol_health_labor", "target": "pol_chan_behested", "value_m": 15, "display_value": "$15M", "label": "Health/Labor → Behested", "note": "Healthcare foundations & Blue Shield Form 803 giving", "taxonomy_id": "legal_political", "case_ids": []},
            {"source": "pol_tech_realestate", "target": "pol_chan_lobbying", "value_m": 95, "display_value": "$95M", "label": "Tech/Real Estate → Lobbying", "note": "Google/Waymo, Meta, CalChamber & industry groups", "taxonomy_id": "legal_political", "case_ids": []},
            {"source": "pol_tech_realestate", "target": "pol_chan_ballot", "value_m": 782, "display_value": "$782M", "label": "Tech/Real Estate → Ballot Props", "note": "Prop 40 No ($378M), Prop 22 Yes ($206M), CAA Props 33/34 ($169M), Prop 50", "taxonomy_id": "legal_political", "case_ids": []},
            {"source": "pol_tech_realestate", "target": "pol_chan_behested", "value_m": 220, "display_value": "$220M", "label": "Tech/Foundations → Behested", "note": "Meta ($27M), Google ($10M), T-Mobile, major foundations (2020 COVID surge)", "taxonomy_id": "legal_political", "case_ids": []},
            {"source": "pol_gaming_civic", "target": "pol_chan_lobbying", "value_m": 695, "display_value": "$695M", "label": "Broad Employers → Lobbying", "note": "Local governments ($55M+), cardrooms, retail & 3,400+ employers", "taxonomy_id": "legal_political", "case_ids": []},
            {"source": "pol_gaming_civic", "target": "pol_chan_ballot", "value_m": 852, "display_value": "$852M", "label": "Gaming/Civic → Ballot Props", "note": "Props 26/27 ($572M), Prop 50 ($162M), AHF ($67M), Prop 36 ($24M), Bonds", "taxonomy_id": "legal_political", "case_ids": []},
            {"source": "pol_gaming_civic", "target": "pol_chan_behested", "value_m": 55, "display_value": "$55M", "label": "Philanthropy → Behested", "note": "Community foundations & bipartisan legislative behested donors", "taxonomy_id": "legal_political", "case_ids": []},
            {"source": "pol_illicit", "target": "pol_chan_corruption", "value_m": 203, "display_value": "$203M", "label": "Defendants → Criminal Corruption", "note": "Illegal bribery, kickbacks, RICO & contract fraud (DOJ cases)", "taxonomy_id": "confirmed_fraud", "case_ids": ["la-lahsa-oversight-breakdown"]},
            # Col 1 -> Col 2
            {"source": "pol_chan_lobbying", "target": "pol_arena_reg", "value_m": 620, "display_value": "$620M", "label": "Lobbying → Regulatory Policy", "note": "AI, labor, privacy, environmental & business rulemakings", "taxonomy_id": "legal_political", "case_ids": []},
            {"source": "pol_chan_lobbying", "target": "pol_arena_budget", "value_m": 405, "display_value": "$405M", "label": "Lobbying → State Budget & Rates", "note": "CPUC utility rates, Medi-Cal/Prop 98, local subventions & GGRF", "taxonomy_id": "legal_political", "case_ids": ["ca-cpuc-pge-wildfire-oversight"]},
            {"source": "pol_chan_ballot", "target": "pol_arena_reg", "value_m": 1660, "display_value": "$1.66B", "label": "Ballot Campaigns → Tax & Policy Rules", "note": "Props 26/27, 40, 22, 50, 33/34, 36", "taxonomy_id": "legal_political", "case_ids": []},
            {"source": "pol_chan_ballot", "target": "pol_arena_budget", "value_m": 141, "display_value": "$141M", "label": "Ballot Campaigns → Budget Earmarks", "note": "Prop 35 ($55M), Prop 3 ($40M), Prop 2/4 ($25.6M), Prop 1 ($21M)", "taxonomy_id": "legal_political", "case_ids": []},
            {"source": "pol_chan_behested", "target": "pol_arena_charities", "value_m": 300, "display_value": "$300M+", "label": "Behested → Nonprofits & Foundations", "note": "Form 803 philanthropy, COVID aid & protocol foundations", "taxonomy_id": "legal_political", "case_ids": []},
            {"source": "pol_chan_corruption", "target": "pol_arena_prosecuted", "value_m": 203, "display_value": "$203M", "label": "Criminal Cases → Prosecuted Outcomes", "note": "Prison sentences, $138M Recology penalties/refunds, restitution orders", "taxonomy_id": "confirmed_fraud", "case_ids": ["la-lahsa-oversight-breakdown"]},
        ],
    }

    return {
        "overview": overview,
        "fraud": fraud,
        "waste": waste,
        "politics": politics,
    }


CORRUPTION_NORMALIZATION: dict[str, dict[str, str]] = {
    "CA-CORR-01": {
        "role": "Former Orange County Supervisor (District 1, 2015–2024)",
        "party": "Republican",
        "status_bucket": "Convicted / Sentenced",
        "date": "2025-06-09",
    },
    "CA-CORR-02": {
        "role": "Former LA City Councilmember (PLUM Chair) & Former LA Deputy Mayor",
        "party": "Democrat / Appointed",
        "status_bucket": "Convicted / Sentenced",
        "date": "2024-10-04",
    },
    "CA-CORR-03": {
        "role": "Former LA County Supervisor & LA City Councilmember",
        "party": "Democrat",
        "status_bucket": "Convicted / Sentenced",
        "date": "2026-08-03",
    },
    "CA-CORR-04": {
        "role": "Former LA City Councilmember (District 12, 2011–2018)",
        "party": "Republican",
        "status_bucket": "Convicted / Sentenced",
        "date": "2021-01-25",
    },
    "CA-CORR-05": {
        "role": "Former Director, San Francisco Dept. of Public Works (2011–2020)",
        "party": "Nonpartisan / Appointed",
        "status_bucket": "Convicted / Sentenced",
        "date": "2022-08-25",
    },
    "CA-CORR-06": {
        "role": "Private Waste-Management Monopoly Contractor (Executives Paul Giusti & John Porter)",
        "party": "Private Contractor",
        "status_bucket": "Guilty Plea",
        "date": "2021-09-09",
    },
    "CA-CORR-07": {
        "role": "Former General Manager, San Francisco Public Utilities Commission (SFPUC)",
        "party": "Nonpartisan / Appointed",
        "status_bucket": "Convicted / Sentenced",
        "date": "2024-03-19",
    },
    "CA-CORR-08": {
        "role": "Former Mayor of Anaheim (2018–2022)",
        "party": "Republican",
        "status_bucket": "Convicted / Sentenced",
        "date": "2025-03-28",
    },
    "CA-CORR-09": {
        "role": "Former Mayor of Oakland (2023–2024), Partner & Cal Waste Solutions Executives",
        "party": "Democrat / Private Contractor",
        "status_bucket": "Convicted / Sentenced",
        "date": "2026-12-22",
    },
    "CA-CORR-10": {
        "role": "Former Chief of Staff to Gov. Newsom, Former Becerra Chief of Staff & Consultant",
        "party": "Democrat",
        "status_bucket": "Convicted / Sentenced",
        "date": "2026-12-10",
    },
    "CA-CORR-11": {
        "role": "Nonprofit Executive Director (Soofer) & Subcontractor Referral Employee (Malone)",
        "party": "Nonprofit / Contractor",
        "status_bucket": "Guilty Plea",
        "date": "2026-09-16",
    },
    "CA-CORR-12": {
        "role": "Private Affordable-Housing Developer CFO (Holmes) & Real Estate Developer (Taylor)",
        "party": "Private Developer",
        "status_bucket": "Pending Indictment",
        "date": "2025-10-16",
    },
    "CA-FPPC-01": {
        "role": "Statewide & Legislative Officials (Civil/Administrative Disclosure Violations — Not Criminal)",
        "party": "Democrat (Statewide / Legislative)",
        "status_bucket": "FPPC Civil Fine",
        "date": "2025-02-07",
    },
}


def build_politics(pol_data: dict[str, Any]) -> dict[str, Any]:
    corruption_cases = []
    for raw in pol_data["corruption_cases"]:
        cid = raw["case_id"]
        norm = CORRUPTION_NORMALIZATION[cid]
        corruption_cases.append(
            {
                "id": cid,
                "name": raw["official_name"].strip(),
                "role": norm["role"],
                "party": norm["party"],
                "jurisdiction": raw["jurisdiction"].strip(),
                "status_bucket": norm["status_bucket"],
                "legal_status": raw["legal_status"].strip(),
                "amount_usd": raw["amount_usd"],
                "amount_display": raw["amount_display"].strip(),
                "date": norm["date"],
                "summary": raw["summary"].strip(),
                "money_flow": raw["money_flow"].strip(),
                "sources": dedup_sources(raw.get("sources", [])),
            }
        )

    lobbying = []
    for raw in pol_data["top_lobbying_spenders"]:
        entity = raw["entity"].strip()
        is_agg = entity.startswith("Statewide Aggregate")
        is_collective = entity.startswith("Local & Regional Governments")
        slug = re.sub(r"[^a-z0-9]+", "-", entity.lower()).strip("-")[:48]
        lobbying.append(
            {
                "id": f"lob-{slug}",
                "entity": entity,
                "sector": raw["sector"].strip(),
                "session_period": raw["session_period"].strip(),
                "amount_usd": raw["amount_usd"],
                "amount_display": raw["amount_display"].strip(),
                "is_aggregate": is_agg,
                "is_collective": is_collective,
                "public_budget_nexus": raw["public_budget_nexus"].strip(),
                "taxonomy_id": "legal_political",
                "sources": dedup_sources(raw.get("sources", [])),
            }
        )
    # Sort: aggregate first, then descending by amount_usd
    lobbying.sort(key=lambda x: (0 if x["is_aggregate"] else 1, -x["amount_usd"]))

    ballots = []
    for raw in pol_data["ballot_measure_spending"]:
        prop = raw["proposition"].strip()
        slug = re.sub(r"[^a-z0-9]+", "-", f"{raw['year']}-{prop}".lower()).strip("-")[:48]
        outcome = raw["outcome"].strip()
        outcome_bucket = (
            "Passed"
            if outcome.lower().startswith("passed") or outcome.lower().startswith("both passed")
            else "Defeated"
        )
        ballots.append(
            {
                "id": f"ballot-{slug}",
                "proposition": prop,
                "year": int(raw["year"]),
                "election_date": raw["election_date"].strip(),
                "topic": raw["topic"].strip(),
                "total_spent_usd": raw["total_spent_usd"],
                "total_spent_display": raw["total_spent_display"].strip(),
                "outcome": outcome,
                "outcome_bucket": outcome_bucket,
                "top_funders": [f.strip() for f in raw.get("top_funders", [])],
                "taxonomy_id": "legal_political",
                "sources": dedup_sources(raw.get("sources", [])),
            }
        )
    ballots.sort(key=lambda x: -x["total_spent_usd"])

    beh_raw = pol_data["behested_payments"]
    behested = {
        "category": beh_raw["category"],
        "taxonomy_id": "legal_political",
        "overview": beh_raw["overview"].strip(),
        "verified_totals": beh_raw["verified_totals"],
        "notable_examples": beh_raw["notable_examples"],
        "watchdog_critique": beh_raw["watchdog_critique"].strip(),
        "official_defense": beh_raw["official_defense"].strip(),
        "sources": dedup_sources(beh_raw.get("sources", [])),
    }

    ecosystems = []
    for raw in pol_data["recipient_ecosystems"]:
        ecosystems.append(
            {
                "id": raw["ecosystem_id"],
                "sector": raw["sector"].strip(),
                "category": raw["category"].strip(),
                "taxonomy_id": "legal_political",
                "key_entities": raw["key_entities"],
                "public_budget_scale": raw["public_budget_scale"].strip(),
                "legal_political_footprint": raw["legal_political_footprint"].strip(),
                "feedback_loop_mechanism": raw["feedback_loop_mechanism"].strip(),
                "sources": dedup_sources(raw.get("sources", [])),
            }
        )

    return {
        "executive_metrics": pol_data["executive_metrics"],
        "corruption_cases": corruption_cases,
        "top_lobbying_spenders": lobbying,
        "ballot_measure_spending": ballots,
        "behested_payments": behested,
        "recipient_ecosystems": ecosystems,
    }


def build_entity_directory() -> list[dict[str, Any]]:
    """Cross-audit index of 36 recurring agencies, contractors, interest groups, and corruption defendants."""
    return [
        # --- Public Agencies & Intermediaries (10) ---
        {
            "id": "ent-edd",
            "name": "Employment Development Department (EDD)",
            "type": "Public Agency",
            "role": "State administrator of Unemployment Insurance (UI), Disability Insurance & Paid Family Leave",
            "exposure_spend_note": "$20.0B–$32.6B pandemic UI fraud ($5.9B+ recovered), $1.5B CY 2023–24 improper payments, ~$21B federal UI loan debt ($643M FY25–26 GF interest), $1.26B EDDNext IT rebuild.",
            "political_activity_note": None,
            "case_ids": ["edd-pandemic-ui-fraud", "edd-prison-inmate-claims", "edd-post-pandemic-improper-payments", "ca-eddnext-modernization"],
            "corruption_ids": [],
        },
        {
            "id": "ent-dhcs",
            "name": "Department of Health Care Services (DHCS / Medi-Cal)",
            "type": "Public Agency",
            "role": "Administrator of Medi-Cal (~$220B/yr All Funds covering 14M+ Californians)",
            "exposure_spend_note": "On State High-Risk list since 2007 (expanded Oct 2026 to provider payments): $2.0B identified overpayments (FY21–25), ~$16B/yr PERM exposure, >26,000 uninvestigated top-decile providers ($12B billings), $178.7M Randall Rx fraud.",
            "political_activity_note": "Regulates Medi-Cal managed care plans and hospitals that spent $55M+ to pass Prop 35 (2024) locking in ~$35B in MCO tax provider reimbursements.",
            "case_ids": ["medical-perm-improper-payments", "medical-pharmacy-fraud-randall", "medical-hospice-fraud-la", "medical-dmfea-ihss-enforcement"],
            "corruption_ids": [],
        },
        {
            "id": "ent-cdss",
            "name": "California Department of Social Services (CDSS)",
            "type": "Public Agency",
            "role": "Supervises county-administered CalFresh (SNAP), CalWORKs & IHSS public assistance",
            "exposure_spend_note": "$361M+ reimbursed EBT skimming theft (cut 83% via 2025 chip cards); newly added to High-Risk list Dec 2025 over 10.98% CalFresh PER exposing CA to ~$2.45B–$2.5B/yr federal OBBBA penalties.",
            "political_activity_note": None,
            "case_ids": ["cdss-ebt-skimming-theft", "cdss-calfresh-payment-error-rate", "ca-homelessness-24b-state-audit"],
            "corruption_ids": [],
        },
        {
            "id": "ent-chsra",
            "name": "California High-Speed Rail Authority (CHSRA)",
            "type": "Public Agency",
            "role": "State agency building California's San Francisco–Los Angeles high-speed rail system",
            "exposure_spend_note": "Phase 1 escalated from $33B (2008) to $126.1B–$231.3B (2026); $15.88B spent through Aug 2026; $4.18B federal grants terminated in 2025; OIG flagged $2.9M+ travel/legal violations & Dec 2027 cash crunch.",
            "political_activity_note": "Backed by continuous $1B/yr Cap-and-Invest appropriations through 2045 supported by construction unions and engineering associations.",
            "case_ids": ["ca-high-speed-rail-cost-overruns", "ca-hsr-oig-governance-waste-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-lahsa",
            "name": "Los Angeles Homeless Services Authority (LAHSA)",
            "type": "Public Agency",
            "role": "Joint Powers Authority intermediary historically administering ~$647M–$800M+/yr in LA homelessness funds",
            "exposure_spend_note": "$2.3B–$2.4B audited City LA spend; $50.8M unrecovered Measure H advances; LA County pulled ~$350M/yr (July 2026) and HUD severed ~$150M+ federal funding (Nov 2026).",
            "political_activity_note": "Subcontracted CBO ecosystem backed LA County Measure A (~$1B/yr permanent sales tax) and statewide housing bonds; weak pass-through controls exploited in Abundant Blessings ($23M) fraud.",
            "case_ids": ["la-lahsa-oversight-breakdown", "ca-homelessness-24b-state-audit"],
            "corruption_ids": ["CA-CORR-11"],
        },
        {
            "id": "ent-cdcr",
            "name": "Dept. of Corrections & Rehabilitation (CDCR)",
            "type": "Public Agency",
            "role": "Operates California's 30+ state prisons and parole system",
            "exposure_spend_note": "$14.6B FY 2026–27 budget; per-inmate cost surged +190% to $142,000/yr; ~15,000 empty beds; $2.5B deferred maintenance; $521M–$589M/yr custody overtime; lacked pre-2021 EDD inmate cross-match.",
            "political_activity_note": "Correctional officers' union CCPOA contributed $9.3M+ over 20 years ($2.9M to Newsom, $300K Prop 36) and secured a $600M labor contract in June 2025.",
            "case_ids": ["ca-cdcr-prison-cost-surge", "edd-prison-inmate-claims"],
            "corruption_ids": [],
        },
        {
            "id": "ent-fiscal-sco",
            "name": "Department of FISCal & State Controller's Office (SCO)",
            "type": "Public Agency",
            "role": "Statewide financial accounting system (FI$Cal), disbursement, payroll & ACFR compilation",
            "exposure_spend_note": "$1.06B–$1.2B+ FI$Cal development + $113M+/yr O&M; chronically late ACFR on High-Risk list since 2020; $254M scrapped MyCalPAYS + $1.24B CSPS payroll successor.",
            "political_activity_note": None,
            "case_ids": ["ca-fiscal-accounting-overruns", "ca-mycalpays-scrapped-and-csps"],
            "corruption_ids": [],
        },
        {
            "id": "ent-cdt-dmv",
            "name": "CA Dept. of Technology (CDT) & Dept. of Motor Vehicles (DMV)",
            "type": "Public Agency",
            "role": "Statewide IT project approval/oversight (> $5M projects) and motor vehicle licensing/registration",
            "exposure_spend_note": "CDT on High-Risk list since 2015 ($3.7B portfolio, zero troubled projects halted since 2016); DMV DXP nearly doubled (+97%) from $388.9M to $767.1M and slipped to 2029.",
            "political_activity_note": None,
            "case_ids": ["ca-state-it-oversight-cdt-portfolio", "ca-dmv-dxp-overruns"],
            "corruption_ids": [],
        },
        {
            "id": "ent-dwr-caloes",
            "name": "Dept. of Water Resources (DWR) & Cal OES",
            "type": "Public Agency",
            "role": "State water infrastructure, dam safety, flood levees & emergency procurement/disaster response",
            "exposure_spend_note": "Water High-Risk since 2013: 57 poor/unsatisfactory dams ($28B repair backlog), 245 unapproved EAPs, $20.12B Delta Tunnel (+25%); Cal OES led $3.7B+ emergency no-bid COVID contracts.",
            "political_activity_note": None,
            "case_ids": ["ca-water-dams-levees-and-delta-conveyance", "ca-pandemic-nobid-procurement", "ca-cpuc-pge-wildfire-oversight"],
            "corruption_ids": [],
        },
        {
            "id": "ent-calich-hcd",
            "name": "Cal ICH & Dept. of Housing and Community Development (HCD)",
            "type": "Public Agency",
            "role": "Statewide homelessness policy coordination and Homekey / HHAP grant administration",
            "exposure_spend_note": "Oversaw/coordinated $24B FY 2018–23 homelessness allocation (3 of 5 audited programs lacked outcome data); HCD's $25.9M Thousand Oaks Homekey grant targeted in pending Shangri-La indictment.",
            "political_activity_note": "Elevated in FY 2026–27 into standalone California Housing & Homelessness Agency ($2.24B state funds) following BCSH split.",
            "case_ids": ["ca-homelessness-24b-state-audit"],
            "corruption_ids": ["CA-CORR-12"],
        },
        # --- Private Contractors & Vendors (12) ---
        {
            "id": "ent-deloitte",
            "name": "Deloitte Consulting LLP",
            "type": "Private Contractor",
            "role": "Major California IT systems integrator across EDD, DMV, Judicial Council & state agencies",
            "exposure_spend_note": "$270M+ in EDD contracts ($152M UI Online/PUA + $118M COVID incl. $55M no-bid call center); Phase 2 SI for $767M DMV DXP; primary developer on $500M scrapped CCMS court system.",
            "political_activity_note": "Maintains registered Sacramento lobbying operations and participates in state IT procurement trade groups (legal activity).",
            "case_ids": ["edd-pandemic-ui-fraud", "ca-eddnext-modernization", "ca-dmv-dxp-overruns", "ca-ccms-scrapped-court-it", "ca-state-it-oversight-cdt-portfolio"],
            "corruption_ids": [],
        },
        {
            "id": "ent-accenture",
            "name": "Accenture LLP",
            "type": "Private Contractor",
            "role": "Primary ERP systems integrator for FI$Cal, CalSAWS welfare platform & EDD anti-fraud support",
            "exposure_spend_note": "Primary SI on $1.06B+ FI$Cal (20-year rollout); $432M CalSAWS maintenance/enhancement base contract (2025–2032); partnered with Workday in losing 2025 CSPS bid protest.",
            "political_activity_note": "Registered Sacramento lobbying presence within multi-billion-dollar California public-benefits IT ecosystem (legal activity).",
            "case_ids": ["ca-fiscal-accounting-overruns", "edd-pandemic-ui-fraud", "ca-mycalpays-scrapped-and-csps", "ca-state-it-oversight-cdt-portfolio"],
            "corruption_ids": [],
        },
        {
            "id": "ent-dragados-flatiron",
            "name": "Dragados / Flatiron Joint Venture",
            "type": "Private Contractor",
            "role": "Heavy civil design-build contractor for High-Speed Rail CP 2-3 (65-mile Fresno–Bakersfield segment)",
            "exposure_spend_note": "Original $1.23B–$1.3B contract (2015) tripled to $4.5B across 597 design changes, including a closed-session $537.3M settlement (Change Order 427) approved Feb 2026.",
            "political_activity_note": "Part of major rail/infrastructure contractor & building-trades coalition supporting continuous state Cap-and-Invest funding (legal activity).",
            "case_ids": ["ca-high-speed-rail-cost-overruns", "ca-hsr-oig-governance-waste-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-tutor-perini",
            "name": "Tutor Perini / Zachry / Parsons Joint Venture",
            "type": "Private Contractor",
            "role": "Heavy civil design-build contractor for High-Speed Rail CP 1 (32-mile Madera–Fresno segment)",
            "exposure_spend_note": "Original ~$1.0B contract (2013) ballooned past $2.1B+ via hundreds of delay settlements and change orders.",
            "political_activity_note": "Made lawful state political contributions including $25K to Gov. Newsom's anti-recall committee.",
            "case_ids": ["ca-high-speed-rail-cost-overruns"],
            "corruption_ids": [],
        },
        {
            "id": "ent-sap",
            "name": "SAP Public Services",
            "type": "Private Contractor",
            "role": "Fired system integrator on California's scrapped 21st Century / MyCalPAYS state payroll project",
            "exposure_spend_note": "Terminated Feb 2013 after $254M total project spend; paid $59M settlement in June 2016 and dropped $23M in counterclaims, leaving ~$195M net state sunk cost.",
            "political_activity_note": None,
            "case_ids": ["ca-mycalpays-scrapped-and-csps", "ca-state-it-oversight-cdt-portfolio"],
            "corruption_ids": [],
        },
        {
            "id": "ent-cgi",
            "name": "CGI Technologies and Solutions Inc.",
            "type": "Private Contractor",
            "role": "Primary Solution Integrator awarded California State Payroll System (CSPS) contract in March 2025",
            "exposure_spend_note": "Lead vendor for $1.241B 6-year CSPS implementation replacing legacy payroll across 158 departments (contract award challenged in court by Workday/Accenture in Apr 2025).",
            "political_activity_note": None,
            "case_ids": ["ca-mycalpays-scrapped-and-csps", "ca-state-it-oversight-cdt-portfolio"],
            "corruption_ids": [],
        },
        {
            "id": "ent-perkinelmer",
            "name": "PerkinElmer Inc. (Valencia Branch Laboratory)",
            "type": "Private Contractor",
            "role": "No-bid operator of California's centralized COVID-19 diagnostic laboratory",
            "exposure_spend_note": "$1.7B annual no-bid contract (Aug 2020; renewed Nov 2021); processed only 1%–8% of CA COVID tests in first 10 months and cited for lab deficiencies before early April 2022 closure.",
            "political_activity_note": None,
            "case_ids": ["ca-pandemic-nobid-procurement"],
            "corruption_ids": [],
        },
        {
            "id": "ent-byd",
            "name": "BYD Global / BYD North America",
            "type": "Private Contractor",
            "role": "No-bid pandemic PPE supplier contracted for 300M N95 and 100M surgical masks",
            "exposure_spend_note": "$1.0B initial contract (Apr 2020) with $495M advance at $3.30/N95; required $247M refund after missing NIOSH certification deadlines before June 2020 certification.",
            "political_activity_note": None,
            "case_ids": ["ca-pandemic-nobid-procurement"],
            "corruption_ids": [],
        },
        {
            "id": "ent-bofa",
            "name": "Bank of America",
            "type": "Private Contractor",
            "role": "Exclusive prepaid unemployment debit card contractor for EDD during COVID-19 (replaced 2024–25)",
            "exposure_spend_note": "Generated nearly $500M in card revenue Mar 2020–Dec 2022 (rebating $187M to EDD); froze 344,000 accounts in Sept 2020 at EDD's direction; replaced by Money Network chip cards.",
            "political_activity_note": "Major regulated financial institution with registered California government affairs operations (legal).",
            "case_ids": ["edd-pandemic-ui-fraud"],
            "corruption_ids": [],
        },
        {
            "id": "ent-salesforce-aws",
            "name": "Salesforce & Amazon Web Services (AWS)",
            "type": "Private Contractor",
            "role": "Core cloud, PaaS, customer portal and contact center vendors for EDDNext, DMV DXP & CalSAWS",
            "exposure_spend_note": "Underlying SaaS/cloud platforms across $1.26B EDDNext, $767M DMV DXP, and AWS-hosted 58-county CalSAWS welfare platform.",
            "political_activity_note": "Part of Big Tech California lobbying ecosystem (legal activity).",
            "case_ids": ["ca-eddnext-modernization", "ca-dmv-dxp-overruns", "ca-state-it-oversight-cdt-portfolio"],
            "corruption_ids": [],
        },
        {
            "id": "ent-optum-blueshield",
            "name": "OptumServe (UnitedHealth) & Blue Shield of California",
            "type": "Private Contractor",
            "role": "No-bid COVID-19 testing/vaccination contractors & major Medi-Cal managed care insurers",
            "exposure_spend_note": "OptumServe received up to $1.0B in no-bid testing/vaccine contracts; Blue Shield received $15M no-bid contract managing statewide vaccine network projected up to $1B.",
            "political_activity_note": "Both are major lawful political & behested-payment donors (UnitedHealth $131K to Newsom committees; Blue Shield backed Prop 1 & Newsom behested COVID relief).",
            "case_ids": ["ca-pandemic-nobid-procurement", "medical-perm-improper-payments"],
            "corruption_ids": [],
        },
        {
            "id": "ent-wsp-kpmg",
            "name": "WSP USA, HNTB & KPMG LLP",
            "type": "Private Contractor",
            "role": "Rail program management engineers (WSP/HNTB) & financial/performance auditors (KPMG)",
            "exposure_spend_note": "WSP won $700M+ HSR Rail Delivery Partner contract (part of $896M to 13 HSR advisory firms FY24–26); KPMG audited late ACFR (2025-602) and refunded $126K in HSR subcontractor rate-cap overbilling.",
            "political_activity_note": None,
            "case_ids": ["ca-high-speed-rail-cost-overruns", "ca-hsr-oig-governance-waste-2026", "ca-fiscal-accounting-overruns"],
            "corruption_ids": [],
        },
        # --- Interest Groups, Unions & Corporations (8) ---
        {
            "id": "ent-wspa",
            "name": "Western States Petroleum Association (WSPA)",
            "type": "Interest Group & Utility",
            "role": "Oil & gas industry trade association — #1 California lobbying spender in 2024",
            "exposure_spend_note": "$24.24M+ spent on legal state lobbying in 2023–2024 ($6.94M in 2023; $17.3M+ in 2024).",
            "political_activity_note": "Lobbies Legislature, CARB & CEC on refinery margin caps (SBX1-2), fuel taxes & Cap-and-Invest; achieved desired outcome on 2/3 of 18 public-position bills in 2023–24 (legal).",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ent-chevron",
            "name": "Chevron U.S.A., Inc.",
            "type": "Interest Group & Utility",
            "role": "Oil & gas corporation — top-3 California lobbying spender in every session since 2011",
            "exposure_spend_note": "$11.20M in 2023 (#1 spender) + $3.0M in Q1 2024 ($77.6M+ cumulative legal lobbying since 2005).",
            "political_activity_note": "Lobbies CEC, CARB, CPUC & Legislature on Low Carbon Fuel Standard, refinery rules, climate disclosure & fuel taxes (legal).",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ent-pge-ious",
            "name": "PG&E, Southern California Edison & Sempra (Big-3 IOUs)",
            "type": "Interest Group & Utility",
            "role": "CPUC-regulated monopoly electric & gas utilities backed by $21B AB 1054 Wildfire Fund",
            "exposure_spend_note": "$456M interim PG&E rate hike (Nov 2026); $13M+ prohibited political costs stripped from PG&E rates under AB 1167; $2B+ 2025 SCE cost recovery.",
            "political_activity_note": "$127.6M total legal California political spend 2019–2026 ($66.8M committees + $60.8M lobbying; all-time record $16.7M lobbying in 2025–26 Q1–Q6; PG&E alone >$10M).",
            "case_ids": ["ca-cpuc-pge-wildfire-oversight"],
            "corruption_ids": [],
        },
        {
            "id": "ent-seiu",
            "name": "SEIU California (State Council & SEIU-UHW)",
            "type": "Interest Group & Utility",
            "role": "Public & healthcare labor union representing 700,000+ CA workers (180,000+ state employees, IHSS)",
            "exposure_spend_note": "$7.35M legal lobbying in 2023–24 (>$80M since 2005 — #2 all-time spender); SEIU-UHW spent $31M+ backing 2026 Prop 40 (defeated billionaire tax).",
            "political_activity_note": "Lobbies Governor, Legislature & CalPERS on state payroll, Medi-Cal/IHSS funding & Prop 35; achieved ~70% bill success rate in 2023–24 (legal).",
            "case_ids": ["medical-dmfea-ihss-enforcement"],
            "corruption_ids": [],
        },
        {
            "id": "ent-cta",
            "name": "California Teachers Association (CTA)",
            "type": "Interest Group & Utility",
            "role": "Public education union — #4 all-time California lobbying spender",
            "exposure_spend_note": "$3.1M+ legal lobbying in 2024 ($70M+ since 2005); $40M+ backing 2026 Prop 3 (~$15B/yr permanent education tax); $3.3M+ to 2025 Prop 50; backed 2024 Prop 2 bond.",
            "political_activity_note": "Protects Prop 98 constitutional school funding guarantee (~40% of GF); achieved ~70% bill success rate in 2023–24 (legal).",
            "case_ids": ["a3-education-charter-fraud"],
            "corruption_ids": [],
        },
        {
            "id": "ent-calchamber",
            "name": "California Chamber of Commerce (CalChamber)",
            "type": "Interest Group & Utility",
            "role": "Broad employer & business trade association — #6 all-time lobbying spender",
            "exposure_spend_note": "$4.67M in 2023 & Q1 2024 ($61M+ cumulative legal lobbying since 2005).",
            "political_activity_note": "Lobbies on 150+ bills/yr plus Cal/OSHA, CPUC & Water Board on corporate taxes, PAGA/labor law & climate disclosure (legal).",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ent-cha",
            "name": "California Hospital Association (CHA)",
            "type": "Interest Group & Utility",
            "role": "Trade association representing 400+ California hospitals — #7 all-time lobbying spender",
            "exposure_spend_note": "$4.57M in 2023 & Q1 2024 ($58M+ cumulative legal lobbying since 2005); co-led $55M+ unopposed Prop 35 campaign (2024).",
            "political_activity_note": "Represents hospitals receiving tens of billions annually in Medi-Cal reimbursements & Hospital Quality Assurance Fees; backed Prop 1 & Prop 35 (legal).",
            "case_ids": ["medical-perm-improper-payments"],
            "corruption_ids": [],
        },
        {
            "id": "ent-google-meta",
            "name": "Google / Alphabet (incl. Waymo) & Meta Platforms",
            "type": "Interest Group & Utility",
            "role": "Big Tech & AI platforms driving California's 2024–2025 political spending surge",
            "exposure_spend_note": "Google/Waymo $10.84M legal lobbying (2023–24); Meta $4.6M+ 2025 lobbying within ~$30M CA political spend ($39M sector total in 2025); $37M+ combined 2020 COVID behested gifts.",
            "political_activity_note": "Lobbied on AI regulation (SB 1047 vetoed), autonomous trucks (AB 316 vetoed) & news payments (AB 886); major 2020 Form 803 philanthropic donors (legal).",
            "case_ids": [],
            "corruption_ids": [],
        },
        # --- Major Corruption Defendants (6) ---
        {
            "id": "ent-recology-nuru",
            "name": "Recology SF Subsidiaries & Mohammed Nuru Ring",
            "type": "Corruption / Fraud Defendant",
            "role": "San Francisco waste-management monopoly & former SF Public Works Director (12+ charged)",
            "exposure_spend_note": "$138M Recology penalties & ratepayer refunds ($95M overcharges + $7M city + $36M DOJ fine) tied to >$1.5M in bribes to Nuru (sentenced to 7 years federal prison).",
            "political_activity_note": "Funneled >$1M in disguised 'holiday' and nonprofit payments to rig SF refuse rate-setting (criminal bribery, NOT legal lobbying).",
            "case_ids": [],
            "corruption_ids": ["CA-CORR-05", "CA-CORR-06", "CA-CORR-07"],
        },
        {
            "id": "ent-huizar-chan",
            "name": "José Huizar & Raymond She Wah Chan",
            "type": "Corruption / Fraud Defendant",
            "role": "Former LA City Councilmember (PLUM Chair) & Former LA Deputy Mayor (CD-14 RICO Enterprise)",
            "exposure_spend_note": ">$1.5M in cash bribes, casino chips & sham loans plus $6.7M+ in corporate developer fines (Huizar 13 yrs prison; Chan 12 yrs prison).",
            "political_activity_note": "Traded downtown LA zoning/PLUM approvals for illegal PAC contributions, cash & luxury perks (criminal RICO conspiracy).",
            "case_ids": [],
            "corruption_ids": ["CA-CORR-02", "CA-CORR-04"],
        },
        {
            "id": "ent-andrew-do",
            "name": "Andrew Hoang Do (Viet America Society Scheme)",
            "type": "Corruption / Fraud Defendant",
            "role": "Former Orange County Supervisor (District 1, Republican)",
            "exposure_spend_note": "Steered >$10M in federal COVID-19 meal funds to daughter-affiliated nonprofit for $550K+ bribes (5 years prison; >$8.8M DOJ restitution; $3.7M recovered).",
            "political_activity_note": "Used county supervisor voting power to direct non-competitive COVID relief contracts in criminal bribery scheme.",
            "case_ids": [],
            "corruption_ids": ["CA-CORR-01"],
        },
        {
            "id": "ent-thao-duong",
            "name": "Sheng Thao & California Waste Solutions (Duong Family)",
            "type": "Corruption / Fraud Defendant",
            "role": "Former Mayor of Oakland (recalled Nov 2024), partner Andre Jones & recycling/housing executives",
            "exposure_spend_note": "$170,000 in proven bribes ($75K negative mailers + $95K no-show job) tied to Oakland recycling & modular housing contracts; all 4 convicted by federal jury Dec 22, 2026.",
            "political_activity_note": "Illegally disguised bribery via campaign mailers and no-show employment.",
            "case_ids": [],
            "corruption_ids": ["CA-CORR-09"],
        },
        {
            "id": "ent-williamson",
            "name": "Dana Williamson, Sean McCluskie & Greg Campbell",
            "type": "Corruption / Fraud Defendant",
            "role": "Former Chief of Staff to Gov. Newsom, former Becerra Chief of Staff & Sacramento consultant",
            "exposure_spend_note": "$225,000 stolen from dormant Xavier Becerra campaign accounts + $1.72M false business tax deductions (Williamson sentenced Dec 10, 2026 to 2 yrs prison + $729.5K restitution).",
            "political_activity_note": "Exploited dormant California campaign committee funds via sham consulting conduits.",
            "case_ids": [],
            "corruption_ids": ["CA-CORR-10"],
        },
        {
            "id": "ent-soofer-holmes",
            "name": "Alexander Soofer (Abundant Blessings) & Cody Holmes (Shangri-La)",
            "type": "Corruption / Fraud Defendant",
            "role": "LA homelessness charity director (guilty plea) & Homekey developer CFO (pending indictment)",
            "exposure_spend_note": "$23M+ LAHSA/SSG contracts ($10M+ pocketed by Soofer; guilty plea Sept 2026) & $25.9M HCD Homekey grant (Holmes charged Oct 2025; presumed innocent pending trial).",
            "political_activity_note": "Prosecuted by federal Homelessness Fraud & Corruption Task Force; highlights audit vulnerabilities in pass-through homelessness grants.",
            "case_ids": ["la-lahsa-oversight-breakdown", "ca-homelessness-24b-state-audit"],
            "corruption_ids": ["CA-CORR-11", "CA-CORR-12"],
        },
    ]


def classify_reform_status(status: str) -> str:
    s = status.lower()
    if s.startswith("proposed"):
        return "Proposed"
    if s.startswith("implemented"):
        return "Implemented"
    if "partially" in s or "in progress" in s or "in rollout" in s:
        return "In Progress"
    return "Enacted"


HIGH_RISK_CASE_MAP = [
    ["medical-perm-improper-payments", "medical-dmfea-ihss-enforcement", "medical-hospice-fraud-la", "medical-pharmacy-fraud-randall"],
    ["ca-state-it-oversight-cdt-portfolio"],
    ["ca-water-dams-levees-and-delta-conveyance"],
    ["ca-state-it-oversight-cdt-portfolio", "ca-dmv-dxp-overruns"],
    ["ca-fiscal-accounting-overruns"],
    ["ca-pandemic-nobid-procurement"],
    ["edd-post-pandemic-improper-payments", "edd-pandemic-ui-fraud", "ca-eddnext-modernization"],
    ["cdss-calfresh-payment-error-rate", "cdss-ebt-skimming-theft"],
]


def build_oversight_and_reforms(budget_data: dict[str, Any]) -> dict[str, Any]:
    hr_raw = budget_data["state_high_risk_list"]
    hr_items = []
    for idx, item in enumerate(hr_raw["items"]):
        hr_items.append(
            {
                "id": f"hr-{idx + 1:02d}",
                "agency_or_issue": item["agency_or_issue"],
                "on_list_since": item["on_list_since"],
                "years_on_list": 2026 - int(item["on_list_since"]),
                "status_2026": item["status_2026"],
                "key_metrics": item["key_metrics"],
                "reports": item["reports"],
                "related_case_ids": HIGH_RISK_CASE_MAP[idx] if idx < len(HIGH_RISK_CASE_MAP) else [],
            }
        )

    reforms = []
    for idx, r in enumerate(budget_data["reforms_tracker"]):
        reforms.append(
            {
                "id": f"ref-{idx + 1:02d}",
                "name": r["name"],
                "year": int(r["year"]),
                "domain": r["domain"],
                "status": r["status"],
                "status_bucket": classify_reform_status(r["status"]),
                "summary": r["summary"],
                "assessment": r["assessment"],
            }
        )

    return {
        "high_risk_list": {
            "source": hr_raw["source"],
            "total_active_designations": hr_raw["total_active_designations"],
            "other_area_monitored_not_yet_designated": hr_raw["other_area_monitored_not_yet_designated"],
            "items": hr_items,
        },
        "oversight_bodies": budget_data["oversight_ecosystem"],
        "structural_root_causes": budget_data["structural_root_causes"],
        "reforms_tracker": reforms,
    }


def build_all_sources(
    cases: list[dict[str, Any]],
    politics: dict[str, Any],
    budget_data: dict[str, Any],
) -> list[dict[str, str]]:
    by_url: dict[str, dict[str, Any]] = {}

    def register(raw_src: dict[str, Any], category: str) -> None:
        norm = normalize_source(raw_src)
        key = norm["url"].rstrip("/")
        if key not in by_url:
            by_url[key] = {
                **norm,
                "category": category,
            }
        else:
            existing = by_url[key]
            if not existing["report_id"] and norm["report_id"]:
                existing["report_id"] = norm["report_id"]
            if len(norm["title"]) > len(existing["title"]):
                existing["title"] = norm["title"]
            if norm["date"] > existing["date"]:
                existing["date"] = norm["date"]

    for c in cases:
        cat = "Fraud & Improper Payments" if c["source_dossier"] == "01_verified_fraud" else "Waste & Cost Overruns"
        for s in c["sources"]:
            register(s, cat)

    for cc in politics["corruption_cases"]:
        for s in cc["sources"]:
            register(s, "Politics & Corruption")
    for lob in politics["top_lobbying_spenders"]:
        for s in lob["sources"]:
            register(s, "Politics & Corruption")
    for bm in politics["ballot_measure_spending"]:
        for s in bm["sources"]:
            register(s, "Politics & Corruption")
    for s in politics["behested_payments"]["sources"]:
        register(s, "Politics & Corruption")
    for eco in politics["recipient_ecosystems"]:
        for s in eco["sources"]:
            register(s, "Politics & Corruption")

    for s in budget_data.get("sources", []):
        register(s, "Budget & Oversight")

    sorted_items = sorted(
        by_url.values(),
        key=lambda x: (x["date"] or "0000-00-00", x["publisher"].lower(), x["title"].lower()),
        reverse=True,
    )

    result = []
    for idx, item in enumerate(sorted_items, start=1):
        result.append(
            {
                "id": f"src-{idx:03d}",
                "title": item["title"],
                "publisher": item["publisher"],
                "date": item["date"],
                "report_id": item["report_id"],
                "url": item["url"],
                "category": item["category"],
            }
        )
    return result


def validate_dataset(dataset: dict[str, Any]) -> None:
    """Strict integrity assertions: schema keys, URLs, finite numbers, cross-references, Sankey flow conservation."""
    required_top = [
        "meta",
        "taxonomy",
        "headline_metrics",
        "budget_context",
        "cases",
        "sankey_views",
        "politics",
        "entity_directory",
        "oversight_and_reforms",
        "all_sources",
    ]
    for k in required_top:
        assert k in dataset, f"Missing top-level key: {k}"

    # 1. Check no NaN / Infinity anywhere and validate every URL
    url_count = 0

    def walk(obj: Any, path: str = "$") -> None:
        nonlocal url_count
        if isinstance(obj, float):
            assert math.isfinite(obj), f"Non-finite float at {path}: {obj}"
        elif isinstance(obj, dict):
            if "url" in obj:
                u = obj["url"]
                assert isinstance(u, str) and (u.startswith("https://") or u.startswith("http://")), (
                    f"Invalid URL at {path}.url: {u!r}"
                )
                url_count += 1
            for key, val in obj.items():
                walk(val, f"{path}.{key}")
        elif isinstance(obj, list):
            for idx, val in enumerate(obj):
                walk(val, f"{path}[{idx}]")

    walk(dataset)
    assert url_count > 100, f"Expected >100 verified URLs, found {url_count}"

    # 2. Validate taxonomy & headline metrics
    assert len(dataset["taxonomy"]) == 6
    tax_ids = {t["id"] for t in dataset["taxonomy"]}
    assert tax_ids == VALID_TAXONOMY_IDS
    assert len(dataset["headline_metrics"]) == 6
    for kpi in dataset["headline_metrics"]:
        assert kpi["taxonomy_id"] in VALID_TAXONOMY_IDS

    # 3. Validate cases
    case_ids = set()
    req_case_keys = [
        "id",
        "title",
        "short_title",
        "domain",
        "taxonomy_id",
        "severity_label",
        "agency",
        "amount_low_usd",
        "amount_high_usd",
        "amount_display",
        "amount_basis",
        "original_estimate_usd",
        "recovered_usd",
        "timeframe",
        "region",
        "is_subset",
        "summary",
        "where_money_went",
        "oversight_findings",
        "agency_response",
        "reforms_status",
        "sources",
    ]
    for c in dataset["cases"]:
        for rk in req_case_keys:
            assert rk in c, f"Case {c.get('id')} missing key {rk}"
        assert c["id"] not in case_ids, f"Duplicate case id: {c['id']}"
        case_ids.add(c["id"])
        assert c["domain"] in VALID_DOMAINS, f"Invalid domain {c['domain']} on {c['id']}"
        assert c["taxonomy_id"] in VALID_TAXONOMY_IDS, f"Invalid taxonomy {c['taxonomy_id']} on {c['id']}"
        assert isinstance(c["is_subset"], bool)
        assert c["amount_low_usd"] <= c["amount_high_usd"], f"Low > High on {c['id']}"
        assert len(c["sources"]) >= 1, f"Case {c['id']} has no sources"
        for w in c["where_money_went"]:
            for wk in ("entity", "role", "amount_note", "entity_type"):
                assert wk in w and w[wk], f"Bad where_money_went in {c['id']}: {w}"

    # Verify preserved subset and private-insurer flags
    inmate = next(c for c in dataset["cases"] if c["id"] == "edd-prison-inmate-claims")
    assert inmate["is_subset"] is True and inmate["subset_of"] == "edd-pandemic-ui-fraud"
    takedown = next(c for c in dataset["cases"] if c["id"] == "la-healthcare-takedown-2026")
    assert takedown["private_insurer_excluded"] is True and takedown["private_insurer_excluded_note"]

    # 4. Validate Sankey views (no cycles, col 0->1 / 1->2 only, value_m > 0, exact flow conservation)
    assert set(dataset["sankey_views"].keys()) == {"overview", "fraud", "waste", "politics"}
    for vid, view in dataset["sankey_views"].items():
        assert len(view["columns"]) == 3
        node_map = {}
        for n in view["nodes"]:
            assert n["id"] not in node_map, f"Duplicate node {n['id']} in {vid}"
            assert n["col"] in (0, 1, 2)
            assert n["value_m"] > 0
            for cid in n["case_ids"]:
                assert cid in case_ids, f"Unknown case_id {cid} in Sankey node {n['id']}"
            node_map[n["id"]] = n

        in_sum = {nid: 0 for nid in node_map}
        out_sum = {nid: 0 for nid in node_map}
        for lk in view["links"]:
            assert lk["source"] in node_map, f"Unknown link source {lk['source']} in {vid}"
            assert lk["target"] in node_map, f"Unknown link target {lk['target']} in {vid}"
            scol = node_map[lk["source"]]["col"]
            tcol = node_map[lk["target"]]["col"]
            assert (scol, tcol) in ((0, 1), (1, 2)), f"Invalid link direction {scol}->{tcol} in {vid}"
            assert lk["value_m"] > 0, f"Non-positive link value in {vid}"
            assert lk["taxonomy_id"] in VALID_TAXONOMY_IDS
            for cid in lk["case_ids"]:
                assert cid in case_ids, f"Unknown case_id {cid} in Sankey link {lk['label']}"
            out_sum[lk["source"]] += lk["value_m"]
            in_sum[lk["target"]] += lk["value_m"]

        for nid, n in node_map.items():
            if n["col"] == 0:
                assert out_sum[nid] == n["value_m"], f"{vid} col0 {nid}: out={out_sum[nid]} != val={n['value_m']}"
            elif n["col"] == 1:
                assert in_sum[nid] == n["value_m"], f"{vid} col1 {nid}: in={in_sum[nid]} != val={n['value_m']}"
                assert out_sum[nid] == n["value_m"], f"{vid} col1 {nid}: out={out_sum[nid]} != val={n['value_m']}"
            elif n["col"] == 2:
                assert in_sum[nid] == n["value_m"], f"{vid} col2 {nid}: in={in_sum[nid]} != val={n['value_m']}"

    # 5. Validate politics & corruption
    pol = dataset["politics"]
    corr_ids = set()
    assert len(pol["corruption_cases"]) == 13
    for cc in pol["corruption_cases"]:
        assert cc["status_bucket"] in VALID_CORRUPTION_STATUS_BUCKETS
        assert cc["id"] not in corr_ids
        corr_ids.add(cc["id"])
        assert isinstance(cc["amount_usd"], (int, float))
    assert len(pol["recipient_ecosystems"]) == 6
    assert len(pol["ballot_measure_spending"]) == 11

    # 6. Validate entity directory cross-references
    ent_ids = set()
    for ent in dataset["entity_directory"]:
        assert ent["id"] not in ent_ids
        ent_ids.add(ent["id"])
        for cid in ent["case_ids"]:
            assert cid in case_ids, f"Entity {ent['id']} references unknown case_id {cid}"
        for corid in ent["corruption_ids"]:
            assert corid in corr_ids, f"Entity {ent['id']} references unknown corruption_id {corid}"

    # 7. Validate High-Risk cross-references
    for hr in dataset["oversight_and_reforms"]["high_risk_list"]["items"]:
        for cid in hr["related_case_ids"]:
            assert cid in case_ids, f"High-Risk item {hr['id']} references unknown case_id {cid}"

    # 8. Validate JSON round-trip with strict allow_nan=False
    serialized = json.dumps(dataset, allow_nan=False)
    parsed = json.loads(serialized)
    assert len(parsed["cases"]) == len(dataset["cases"])


def generate_schema_md(dataset: dict[str, Any]) -> str:
    stats = dataset["meta"]["stats"]
    domain_counts: dict[str, int] = {}
    tax_counts: dict[str, int] = {}
    for c in dataset["cases"]:
        domain_counts[c["domain"]] = domain_counts.get(c["domain"], 0) + 1
        tax_counts[c["taxonomy_id"]] = tax_counts.get(c["taxonomy_id"], 0) + 1

    corr_buckets: dict[str, int] = {}
    for cc in dataset["politics"]["corruption_cases"]:
        corr_buckets[cc["status_bucket"]] = corr_buckets.get(cc["status_bucket"], 0) + 1

    ent_types: dict[str, int] = {}
    for e in dataset["entity_directory"]:
        ent_types[e["type"]] = ent_types.get(e["type"], 0) + 1

    sample_case = dataset["cases"][0]
    sample_corr = dataset["politics"]["corruption_cases"][0]
    sample_entity = dataset["entity_directory"][10]  # Deloitte
    sample_sankey_node = dataset["sankey_views"]["fraud"]["nodes"][0]
    sample_sankey_link = dataset["sankey_views"]["fraud"]["links"][0]

    lines = [
        "# California Public Spending Audit — Dataset Schema Reference",
        "",
        f"**File:** `src/data/audit-dataset.json`  ",
        f"**Generated by:** `scripts/build_dataset.py`  ",
        f"**As-of Date:** {dataset['meta']['as_of_date']}",
        "",
        "## Live Record Counts",
        "",
        "| Collection | Count | Notes |",
        "| --- | ---: | --- |",
        f"| `taxonomy` | {len(dataset['taxonomy'])} | Strictly separated classification buckets |",
        f"| `headline_metrics` | {len(dataset['headline_metrics'])} | Non-overlapping editorial KPI cards |",
        f"| `cases` | {stats['total_cases']} | Deduplicated audit cases (1 subset: `edd-prison-inmate-claims`) |",
        f"| `sankey_views` | {len(dataset['sankey_views'])} | Flow-conserved 3-column diagrams (`overview`, `fraud`, `waste`, `politics`) |",
        f"| `politics.corruption_cases` | {stats['corruption_cases']} | Criminal convictions, guilty pleas, pending indictments & FPPC fines |",
        f"| `politics.top_lobbying_spenders` | {len(dataset['politics']['top_lobbying_spenders'])} | 1 statewide aggregate (`is_aggregate: true`) + {stats['lobbying_entities']} entities/groups |",
        f"| `politics.ballot_measure_spending` | {stats['ballot_measures']} | Major California propositions (2020–2026) |",
        f"| `politics.recipient_ecosystems` | {len(dataset['politics']['recipient_ecosystems'])} | Public-contract & legal political feedback ecosystems |",
        f"| `entity_directory` | {len(dataset['entity_directory'])} | Cross-linked agencies, contractors, interest groups & defendants |",
        f"| `oversight_and_reforms.high_risk_list.items` | {stats['high_risk_areas']} | Active CA State Auditor High-Risk designations (Dec 2025–Oct 2026) |",
        f"| `oversight_and_reforms.oversight_bodies` | {len(dataset['oversight_and_reforms']['oversight_bodies'])} | State & federal oversight institutions |",
        f"| `oversight_and_reforms.reforms_tracker` | {stats['reforms']} | Enacted, in-progress & proposed accountability reforms |",
        f"| `all_sources` | {stats['unique_sources']} | Deduplicated, verified primary source URLs (`https://`) |",
        "",
        "---",
        "",
        "## Top-Level Structure",
        "",
        "```ts",
        "interface AuditDataset {",
        "  meta: Meta;",
        "  taxonomy: TaxonomyItem[];             // 6 items",
        "  headline_metrics: HeadlineMetric[];   // 6 non-overlapping KPI cards",
        "  budget_context: BudgetContext;        // FY 2019-20..2026-27 + macro + revenue",
        "  cases: AuditCase[];                   // 31 deduplicated cases",
        "  sankey_views: Record<'overview' | 'fraud' | 'waste' | 'politics', SankeyView>;",
        "  politics: PoliticsSection;",
        "  entity_directory: EntityRecord[];     // 36 cross-linked entities",
        "  oversight_and_reforms: OversightAndReforms;",
        f"  all_sources: SourceRecord[];          // {stats['unique_sources']} unique verified primary sources",
        "}",
        "```",
        "",
        "---",
        "",
        "## 1. `meta`",
        "",
        "- `title`, `subtitle`, `as_of_date` (`\"December 23, 2026\"`)",
        "- `methodology_note`: Strict evidentiary separation policy",
        "- `non_additive_warning`: Explicit warning against summing incompatible buckets",
        "- `stats`: `{ total_cases, corruption_cases, lobbying_entities, ballot_measures, high_risk_areas, reforms, unique_sources }`",
        "",
        "---",
        "",
        "## 2. `taxonomy` (6 Classifications)",
        "",
        "| `id` | `label` | `color_key` | `badge_tone` | Cases in `cases[]` |",
        "| --- | --- | --- | --- | ---: |",
    ]
    for t in dataset["taxonomy"]:
        cnt = tax_counts.get(t["id"], 0)
        note = str(cnt) if t["id"] != "legal_political" else "0 (in `politics`)"
        lines.append(f"| `{t['id']}` | {t['label']} | `{t['color_key']}` | `{t['badge_tone']}` | {note} |")

    lines += [
        "",
        "---",
        "",
        "## 3. `headline_metrics` (6 Non-Overlapping KPI Cards)",
        "",
        "Fields: `{ id, label, value_display, sublabel, taxonomy_id, context_note, source_short }`",
        "",
        "1. `kpi-edd-pandemic-fraud` — `$20.0B–$32.6B` (`estimated_fraud`)",
        "2. `kpi-homelessness-unverified` — `$24.0B` (`unverified_spending`)",
        "3. `kpi-hsr-escalation` — `$33B → $126B–$231B` (`cost_overruns`)",
        "4. `kpi-confirmed-non-edd-fraud` — `$1.90B–$2.07B` (`confirmed_fraud`)",
        "5. `kpi-lobbying-spend` — `$1.025B` (`legal_political`)",
        "6. `kpi-budget-baseline` — `$351.7B / $507.5B` (`legal_political`)",
        "",
        "---",
        "",
        "## 4. `budget_context`",
        "",
        "- `macro_context`: GDP (`$4.10T` 2024 / `$4.50T` 2025, rank #4), population (`39,234,686` July 2026), governance fragmentation (58 counties, 482 cities, 44 CoCs), per-capita & scale benchmarks",
        "- `historical_budgets`: 8 fiscal years (`2019-20` through `2026-27`) with `general_fund_billions`, `special_funds_billions`, `bond_funds_billions`, `total_state_funds_billions`, `federal_funds_billions`, `total_all_funds_billions`, `ending_bsa_reserve_billions`, `surplus_or_deficit_billions`",
        "- `spending_by_category_5area_general_fund`: 8 fiscal years broken into K–12, HHS, Higher Ed, CDCR, Other",
        "- `spending_by_agency_detailed_gf`: 15 agency categories comparing FY 2024–25 vs FY 2025–26 GF millions & share %",
        "- `outyear_fiscal_outlook`: LAO Nov 2026 Report 5214 (`-$2.0B` FY 27–28; `$15.0B+` structural deficits FY 28–29+)",
        "- `revenue_structure`: PIT / Corp / Sales / Other shares (`2024-25` to `2026-27`) + `volatility_drivers`",
        "",
        "---",
        "",
        f"## 5. `cases` ({stats['total_cases']} Deduplicated Audit Cases)",
        "",
        "### Domain Distribution",
        "",
        "| `domain` | Count |",
        "| --- | ---: |",
    ]
    for dom, cnt in sorted(domain_counts.items()):
        lines.append(f"| `{dom}` | {cnt} |")

    lines += [
        "",
        "### Integrity Flags on `cases[]`",
        "- `is_subset: true` & `subset_of: \"edd-pandemic-ui-fraud\"` on `edd-prison-inmate-claims` (exclude when summing fraud totals).",
        "- `private_insurer_excluded: true` & `private_insurer_excluded_note` on `la-healthcare-takedown-2026` ($1.6B EKRA private-insurer portion excluded from public-program totals).",
        "- `overlap_note`: string or `null` warning when local/portfolio cases partially overlap statewide allocations.",
        "- CSA 2025-601 / 2025-605 overlap from `02_waste_and_overruns.json` (`ca-high-risk-oversight-2025-2026`) cleanly merged into `cdss-calfresh-payment-error-rate` and `medical-perm-improper-payments`.",
        "",
        "### Exact Case Schema & Sample Item",
        "",
        "```json",
        json.dumps(
            {
                "id": sample_case["id"],
                "title": sample_case["title"],
                "short_title": sample_case["short_title"],
                "domain": sample_case["domain"],
                "taxonomy_id": sample_case["taxonomy_id"],
                "severity_label": sample_case["severity_label"],
                "agency": sample_case["agency"],
                "amount_low_usd": sample_case["amount_low_usd"],
                "amount_high_usd": sample_case["amount_high_usd"],
                "amount_display": sample_case["amount_display"],
                "amount_basis": sample_case["amount_basis"],
                "original_estimate_usd": sample_case["original_estimate_usd"],
                "recovered_usd": sample_case["recovered_usd"],
                "timeframe": sample_case["timeframe"],
                "region": sample_case["region"],
                "is_subset": sample_case["is_subset"],
                "subset_of": sample_case["subset_of"],
                "private_insurer_excluded": sample_case["private_insurer_excluded"],
                "private_insurer_excluded_note": sample_case["private_insurer_excluded_note"],
                "overlap_note": sample_case["overlap_note"],
                "summary": sample_case["summary"][:160] + "...",
                "where_money_went": sample_case["where_money_went"][:1],
                "oversight_findings": sample_case["oversight_findings"][:1],
                "agency_response": sample_case["agency_response"][:140] + "...",
                "reforms_status": sample_case["reforms_status"][:140] + "...",
                "sources": sample_case["sources"][:1],
            },
            indent=2,
            ensure_ascii=False,
        ),
        "```",
        "",
        "---",
        "",
        "## 6. `sankey_views` (`overview` | `fraud` | `waste` | `politics`)",
        "",
        "All 4 Sankey views are **strictly acyclic and 100% flow-conserved** (`col 0 → col 1 → col 2`, every `value_m > 0`, every Col 1 node satisfies `sum(in) == sum(out) == value_m`).",
        "",
        "| View Key | Title | Nodes | Links | Total Flow (`$M`) |",
        "| --- | --- | ---: | ---: | ---: |",
    ]
    for vid in ("overview", "fraud", "waste", "politics"):
        v = dataset["sankey_views"][vid]
        tot = sum(n["value_m"] for n in v["nodes"] if n["col"] == 0)
        lines.append(f"| `{vid}` | {v['title']} | {len(v['nodes'])} | {len(v['links'])} | {tot:,} |")

    lines += [
        "",
        "### Sample Sankey Node & Link",
        "",
        "```json",
        json.dumps({"node": sample_sankey_node, "link": sample_sankey_link}, indent=2, ensure_ascii=False),
        "```",
        "",
        "---",
        "",
        "## 7. `politics`",
        "",
        f"- `corruption_cases` ({len(dataset['politics']['corruption_cases'])} items): status buckets — "
        + ", ".join(f"`{k}`: {v}" for k, v in sorted(corr_buckets.items())),
        f"- `top_lobbying_spenders` ({len(dataset['politics']['top_lobbying_spenders'])} items): **NOTE:** Filter `!item.is_aggregate` before plotting individual spender bars (`is_aggregate: true` marks the `$1.025B` statewide total; `is_collective: true` marks Local & Regional Governments' `$55M+` collective figure).",
        f"- `ballot_measure_spending` ({len(dataset['politics']['ballot_measure_spending'])} items): sorted descending by `total_spent_usd`; includes `outcome_bucket` (`\"Passed\"` | `\"Defeated\"`).",
        "- `behested_payments`: `{ category, taxonomy_id, overview, verified_totals, notable_examples, watchdog_critique, official_defense, sources }`",
        f"- `recipient_ecosystems` ({len(dataset['politics']['recipient_ecosystems'])} items): `{{ id, sector, category, taxonomy_id, key_entities, public_budget_scale, legal_political_footprint, feedback_loop_mechanism, sources }}`",
        "",
        "### Sample Corruption Case",
        "",
        "```json",
        json.dumps(
            {
                **sample_corr,
                "summary": sample_corr["summary"][:160] + "...",
                "sources": sample_corr["sources"][:1],
            },
            indent=2,
            ensure_ascii=False,
        ),
        "```",
        "",
        "---",
        "",
        f"## 8. `entity_directory` ({len(dataset['entity_directory'])} Cross-Audit Entities)",
        "",
        "Entity types: " + ", ".join(f"`{k}` ({v})" for k, v in sorted(ent_types.items())),
        "",
        "```json",
        json.dumps(sample_entity, indent=2, ensure_ascii=False),
        "```",
        "",
        "---",
        "",
        "## 9. `oversight_and_reforms`",
        "",
        f"- `high_risk_list`: `{len(dataset['oversight_and_reforms']['high_risk_list']['items'])}` active High-Risk designations (with `years_on_list` & `related_case_ids`) + `other_area_monitored_not_yet_designated` (Cal ICH)",
        f"- `oversight_bodies`: `{len(dataset['oversight_and_reforms']['oversight_bodies'])}` agencies (CSA, LAO, SCO, LHC, FPPC, CDCR/HSR OIGs, Federal OIGs)",
        f"- `structural_root_causes`: `{len(dataset['oversight_and_reforms']['structural_root_causes'])}` systemic drivers",
        f"- `reforms_tracker`: `{len(dataset['oversight_and_reforms']['reforms_tracker'])}` reforms with `status_bucket` (`\"Enacted\"` | `\"Implemented\"` | `\"In Progress\"` | `\"Proposed\"`)",
        "",
        "---",
        "",
        f"## 10. `all_sources` ({stats['unique_sources']} Deduplicated Primary Sources)",
        "",
        "Fields: `{ id, title, publisher, date, report_id, url, category }`",
        "Categories: `\"Fraud & Improper Payments\"`, `\"Waste & Cost Overruns\"`, `\"Politics & Corruption\"`, `\"Budget & Oversight\"`.",
        "Every URL is validated to start with `https://` or `http://`.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    fraud_data = load_json(FRAUD_PATH)
    waste_data = load_json(WASTE_PATH)
    pol_data = load_json(POLITICS_PATH)
    budget_data = load_json(BUDGET_PATH)

    taxonomy = build_taxonomy()
    headline_metrics = build_headline_metrics()
    cases = build_cases(fraud_data, waste_data)
    sankey_views = build_sankey_views()
    politics = build_politics(pol_data)
    entity_directory = build_entity_directory()
    oversight_and_reforms = build_oversight_and_reforms(budget_data)
    all_sources = build_all_sources(cases, politics, budget_data)

    budget_context = {
        "metadata": budget_data["metadata"],
        "macro_context": budget_data["macro_context"],
        "historical_budgets": budget_data["historical_budgets"],
        "spending_by_category_5area_general_fund": budget_data["spending_by_category_5area_general_fund"],
        "spending_by_agency_detailed_gf": budget_data["spending_by_agency_detailed_gf"],
        "outyear_fiscal_outlook": budget_data["outyear_fiscal_outlook"],
        "revenue_structure": budget_data["revenue_structure"],
    }

    lobbying_entity_count = sum(1 for x in politics["top_lobbying_spenders"] if not x["is_aggregate"])

    meta = {
        "title": "California Public Spending Audit",
        "subtitle": "An Independent, Source-Verified Accounting of Fraud, Unaccounted Outcomes, Cost Overruns, and Political Money Flows (2018–2026)",
        "as_of_date": "December 23, 2026",
        "methodology_note": (
            "Strictly separates six non-interchangeable categories: (1) Confirmed Criminal Fraud (convictions, guilty pleas, "
            "final restitution judgments, and state-reimbursed electronic benefit thefts), (2) Estimated / Suspected Fraud "
            "(agency estimates, State Auditor risk flags, and active criminal indictments where defendants are presumed innocent), "
            "(3) Improper Payments & Error Exposure (compliance-measured overpayments, underpayments, and documentation gaps under "
            "CMS PERM, USDA SNAP PER, and DOL PIIA — NOT solely criminal fraud), (4) Unverified / Unaccounted Outcomes "
            "(allocations lacking consistent outcome verification), (5) Cost Overruns & Scrapped Projects, and (6) Legal Political "
            "& Lobbying Flows (constitutionally protected advocacy strictly separated from criminal bribery)."
        ),
        "non_additive_warning": (
            "DO NOT sum dollar figures across categories or cases into a single headline total. Specifically: "
            "(1) EDD prison-inmate claims ($400M–$810M) are a subset of EDD pandemic UI fraud ($20.0B–$32.6B); "
            "(2) The $1.6B EKRA portion of the Oct 2026 LA healthcare takedown targeted private insurers, not public funds; "
            "(3) High-Speed Rail ($126.1B–$231.3B) and Delta Conveyance ($20.1B) are multi-decade projected capital costs rather "
            "than cash already spent ($15.88B spent on HSR through Aug 2026); "
            "(4) Local homelessness audits (LAHSA, SF HSH) include state pass-through grants counted in the $24B statewide audit; and "
            "(5) Improper payment rates (CMS PERM, CalFresh PER) and unverified outcomes are not equivalent to proven criminal theft."
        ),
        "stats": {
            "total_cases": len(cases),
            "corruption_cases": len(politics["corruption_cases"]),
            "lobbying_entities": lobbying_entity_count,
            "ballot_measures": len(politics["ballot_measure_spending"]),
            "high_risk_areas": len(oversight_and_reforms["high_risk_list"]["items"]),
            "reforms": len(oversight_and_reforms["reforms_tracker"]),
            "unique_sources": len(all_sources),
        },
    }

    dataset = {
        "meta": meta,
        "taxonomy": taxonomy,
        "headline_metrics": headline_metrics,
        "budget_context": budget_context,
        "cases": cases,
        "sankey_views": sankey_views,
        "politics": politics,
        "entity_directory": entity_directory,
        "oversight_and_reforms": oversight_and_reforms,
        "all_sources": all_sources,
    }

    validate_dataset(dataset)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    with OUT_JSON.open("w", encoding="utf-8") as f:
        json.dump(dataset, f, indent=2, ensure_ascii=False, allow_nan=False)
        f.write("\n")

    schema_md = generate_schema_md(dataset)
    with OUT_SCHEMA.open("w", encoding="utf-8") as f:
        f.write(schema_md)

    print("SUCCESS: Built and validated California Public Spending Audit dataset.")
    print(f"  Output JSON  : {OUT_JSON} ({OUT_JSON.stat().st_size:,} bytes)")
    print(f"  Output Schema: {OUT_SCHEMA} ({OUT_SCHEMA.stat().st_size:,} bytes)")
    print("  Stats:")
    for k, v in meta["stats"].items():
        print(f"    {k}: {v}")
    print(f"    entity_directory: {len(entity_directory)}")
    print("  Sankey views (col 0 total $M):")
    for vid, v in sankey_views.items():
        tot = sum(n["value_m"] for n in v["nodes"] if n["col"] == 0)
        print(f"    {vid}: {len(v['nodes'])} nodes, {len(v['links'])} links, total={tot:,} $M")


if __name__ == "__main__":
    main()
