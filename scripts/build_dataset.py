#!/usr/bin/env python3
"""
build_dataset.py — Repeatable Data Synthesis & Integrity Pipeline
for the California Public Spending Audit interactive website (Phase 1 + Phase 2 + Phase 3 + Phase 4 + Phase 5 + Phase 6 + Phase 7).

Reads:
  - research/01_verified_fraud.json
  - research/02_waste_and_overruns.json
  - research/03_money_and_politics.json
  - research/04_county_regional_audits.json
  - research/05_campaigns_vendors_network.json
  - research/07_forensic_990_nonprofits.json
  - research/08_forensic_contracts_overtime.json
  - research/09_forensic_political_nexus.json
  - research/10_historical_2000_2017_fraud_corruption.json
  - research/11_historical_2000_2017_waste_overruns.json
  - research/12_forensic_26yr_discoveries.json
  - research/13_school_bonds_charters_hidden.json
  - research/14_hidden_healthcare_workerscomp_fraud.json
  - research/15_caltrans_ladwp_districts_hidden.json
  - research/16_forensic_deep_blindspots.json
  - research/17_climate_wildfire_cannabis_hidden.json
  - research/18_courts_housing_ports_hidden.json
  - research/19_ports_airports_transit_tax_hidden.json
  - research/20_uc_csu_calvet_parks_hidden.json
  - research/21_foster_childcare_cps_ag_hidden.json
  - research/22_cities_counties_courts_hidden.json
  - research/k12_charter_discoveries.json
  - research/energy_climate_discoveries.json
  - research/transit_ports_discoveries.json
  - research/local_justice_discoveries.json
  - src/data/forensic_wave8_output.json (generated via scripts/forensic_wave8_discoveries.py)
  - research/wave9_grants_healthcare.json
  - research/wave9_special_districts.json
  - research/wave9_nonprofit_crossmatch.json
  - research/wave9_procurement_fppc.json
  - src/data/forensic_wave9_output.json (generated via scripts/forensic_wave9_original.py)
  - research/wave10_healthcare_billing.json
  - research/wave10_payroll_pensions.json
  - research/wave10_procurement_anomalies.json
  - research/wave10_nonprofit_shells.json
  - src/data/forensic_wave10_output.json (generated via scripts/forensic_wave10_breakthroughs.py)
  - research/wave11_cms_dme_labs.json
  - research/wave11_water_housing_tax.json
  - research/wave11_disaster_federal.json
  - src/data/forensic_wave11_output.json (generated via scripts/forensic_wave11_unreported.py)
  - research/wave12_doj_oig_convictions.json
  - research/wave12_csa_whistleblower.json
  - research/wave12_oag_da_convictions.json
  - research/wave12_fppc_enforcement.json
  - src/data/forensic_wave12_output.json (generated via scripts/forensic_wave12_proven_fraud.py)
  - research/wave13_era_2000_2009.json
  - research/wave13_era_2010_2017.json
  - research/wave13_muni_tax_fraud.json
  - research/wave13_health_benefit_fraud.json
  - src/data/forensic_wave13_output.json (generated via scripts/forensic_wave13_complete_coverage.py)
  - research/wave14_ngo_claims.json
  - research/wave14_agency_claims.json
  - research/wave14_official_claims.json
  - research/wave14_contractor_bond_claims.json
  - src/data/forensic_wave14_output.json (generated via scripts/forensic_wave14_statement_crosschecks.py)
  - research/wave15_ngo_insider_990.json
  - research/wave15_revolving_door.json
  - research/wave15_special_districts_jpas.json
  - research/wave15_nobid_it_change_orders.json
  - research/wave15_statement_expansion.json
  - research/wave15_pension_spiking.json
  - src/data/forensic_wave15_output.json (generated via scripts/forensic_wave15_six_track_audit.py)
  - data/budget_context.json

Produces:
  - src/data/audit-dataset.json  (normalized, deduplicated, cross-linked, schema-validated)
  - src/data/SCHEMA.md           (exact schema reference with live counts and sample records)
"""

from __future__ import annotations

import copy
from decimal import Decimal
import json
import math
import re
import sys
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))
from forensic_wave8_discoveries import build_wave8_forensics
from forensic_wave9_original import build_wave9_forensics
from forensic_wave10_breakthroughs import build_wave10_forensics
from forensic_wave11_unreported import build_wave11_forensics
from forensic_wave12_proven_fraud import build_wave12_forensics
from forensic_wave13_complete_coverage import build_wave13_forensics
from forensic_wave14_statement_crosschecks import (
    VALID_STATEMENT_CATEGORIES,
    VALID_VERDICT_TIERS,
    build_wave14_forensics,
    normalize_statement_checks,
)
from forensic_wave15_six_track_audit import (
    build_wave15_forensics,
    normalize_wave15_statement_checks,
)
from forensic_wave16_original_breakthrough import (
    build_wave16_cases,
    build_wave16_entities,
    build_wave16_forensics,
    build_wave16_timeline_events,
)
from forensic_wave17_deep_breakthroughs import (
    build_wave17_cases,
    build_wave17_entities,
    build_wave17_forensics,
    build_wave17_timeline_events,
)
from forensic_wave18_breakthroughs import (
    build_wave18_cases,
    build_wave18_entities,
    build_wave18_forensics,
    build_wave18_timeline_events,
)
from forensic_wave19_breakthroughs import (
    build_wave19_cases,
    build_wave19_entities,
    build_wave19_forensics,
    build_wave19_timeline_events,
)
from forensic_wave20_breakthroughs import (
    build_wave20_cases,
    build_wave20_entities,
    build_wave20_forensics,
    build_wave20_timeline_events,
)
from forensic_wave21_breakthroughs import (
    build_wave21_cases,
    build_wave21_entities,
    build_wave21_forensics,
    build_wave21_timeline_events,
)
from forensic_wave22_breakthroughs import (
    build_wave22_cases,
    build_wave22_entities,
    build_wave22_forensics,
    build_wave22_timeline_events,
)
from forensic_wave23_breakthroughs import (
    build_wave23_cases,
    build_wave23_entities,
    build_wave23_forensics,
    build_wave23_timeline_events,
)
from forensic_wave24_breakthroughs import (
    build_wave24_cases,
    build_wave24_entities,
    build_wave24_forensics,
    build_wave24_timeline_events,
)
from forensic_wave25_breakthroughs import (
    build_wave25_cases,
    build_wave25_entities,
    build_wave25_forensics,
    build_wave25_timeline_events,
)
from forensic_wave26_breakthroughs import (
    build_wave26_cases,
    build_wave26_entities,
    build_wave26_forensics,
    build_wave26_timeline_events,
)
from forensic_wave27_breakthroughs import (
    build_wave27_cases,
    build_wave27_entities,
    build_wave27_forensics,
    build_wave27_timeline_events,
)

RESEARCH_DIR = ROOT / "research"
DATA_DIR = ROOT / "data"
OUT_DIR = ROOT / "src" / "data"

FRAUD_PATH = RESEARCH_DIR / "01_verified_fraud.json"
WASTE_PATH = RESEARCH_DIR / "02_waste_and_overruns.json"
POLITICS_PATH = RESEARCH_DIR / "03_money_and_politics.json"
COUNTY_PATH = RESEARCH_DIR / "04_county_regional_audits.json"
CAMPAIGNS_PATH = RESEARCH_DIR / "05_campaigns_vendors_network.json"
FORENSIC_990_PATH = RESEARCH_DIR / "07_forensic_990_nonprofits.json"
FORENSIC_OT_IT_PATH = RESEARCH_DIR / "08_forensic_contracts_overtime.json"
FORENSIC_NEXUS_PATH = RESEARCH_DIR / "09_forensic_political_nexus.json"
HIST_FRAUD_PATH = RESEARCH_DIR / "10_historical_2000_2017_fraud_corruption.json"
HIST_WASTE_PATH = RESEARCH_DIR / "11_historical_2000_2017_waste_overruns.json"
FORENSIC_LONG_PATH = RESEARCH_DIR / "12_forensic_26yr_discoveries.json"
PHASE5_EDU_PATH = RESEARCH_DIR / "13_school_bonds_charters_hidden.json"
PHASE5_HEALTH_PATH = RESEARCH_DIR / "14_hidden_healthcare_workerscomp_fraud.json"
PHASE5_INFRA_PATH = RESEARCH_DIR / "15_caltrans_ladwp_districts_hidden.json"
FORENSIC_BLINDSPOTS_PATH = RESEARCH_DIR / "16_forensic_deep_blindspots.json"
PHASE6_CLIMATE_PATH = RESEARCH_DIR / "17_climate_wildfire_cannabis_hidden.json"
PHASE6_LOCAL_PATH = RESEARCH_DIR / "18_courts_housing_ports_hidden.json"
PHASE7_PORTS_PATH = RESEARCH_DIR / "19_ports_airports_transit_tax_hidden.json"
PHASE7_UNI_PATH = RESEARCH_DIR / "20_uc_csu_calvet_parks_hidden.json"
PHASE7_WELF_PATH = RESEARCH_DIR / "21_foster_childcare_cps_ag_hidden.json"
PHASE7_MUNI_PATH = RESEARCH_DIR / "22_cities_counties_courts_hidden.json"
WAVE8_K12_PATH = RESEARCH_DIR / "k12_charter_discoveries.json"
WAVE8_ENERGY_PATH = RESEARCH_DIR / "energy_climate_discoveries.json"
WAVE8_TRANSIT_PATH = RESEARCH_DIR / "transit_ports_discoveries.json"
WAVE8_JUSTICE_PATH = RESEARCH_DIR / "local_justice_discoveries.json"
WAVE9_GRANTS_PATH = RESEARCH_DIR / "wave9_grants_healthcare.json"
WAVE9_SD_PATH = RESEARCH_DIR / "wave9_special_districts.json"
WAVE9_NONPROFIT_PATH = RESEARCH_DIR / "wave9_nonprofit_crossmatch.json"
WAVE9_PROC_PATH = RESEARCH_DIR / "wave9_procurement_fppc.json"
WAVE10_HEALTHCARE_PATH = RESEARCH_DIR / "wave10_healthcare_billing.json"
WAVE10_PAYROLL_PATH = RESEARCH_DIR / "wave10_payroll_pensions.json"
WAVE10_PROCUREMENT_PATH = RESEARCH_DIR / "wave10_procurement_anomalies.json"
WAVE10_NONPROFIT_PATH = RESEARCH_DIR / "wave10_nonprofit_shells.json"
WAVE11_CMS_PATH = RESEARCH_DIR / "wave11_cms_dme_labs.json"
WAVE11_WATER_HOUSING_PATH = RESEARCH_DIR / "wave11_water_housing_tax.json"
WAVE11_DISASTER_PATH = RESEARCH_DIR / "wave11_disaster_federal.json"
WAVE12_DOJ_OIG_PATH = RESEARCH_DIR / "wave12_doj_oig_convictions.json"
WAVE12_CSA_WB_PATH = RESEARCH_DIR / "wave12_csa_whistleblower.json"
WAVE12_OAG_DA_PATH = RESEARCH_DIR / "wave12_oag_da_convictions.json"
WAVE12_FPPC_PATH = RESEARCH_DIR / "wave12_fppc_enforcement.json"
WAVE13_ERA_2000_PATH = RESEARCH_DIR / "wave13_era_2000_2009.json"
WAVE13_ERA_2010_PATH = RESEARCH_DIR / "wave13_era_2010_2017.json"
WAVE13_MUNI_TAX_PATH = RESEARCH_DIR / "wave13_muni_tax_fraud.json"
WAVE13_HEALTH_BENEFIT_PATH = RESEARCH_DIR / "wave13_health_benefit_fraud.json"
WAVE14_NGO_PATH = RESEARCH_DIR / "wave14_ngo_claims.json"
WAVE14_AGENCY_PATH = RESEARCH_DIR / "wave14_agency_claims.json"
WAVE14_OFFICIAL_PATH = RESEARCH_DIR / "wave14_official_claims.json"
WAVE14_BOND_PATH = RESEARCH_DIR / "wave14_contractor_bond_claims.json"
WAVE15_NGO_PATH = RESEARCH_DIR / "wave15_ngo_insider_990.json"
WAVE15_REV_PATH = RESEARCH_DIR / "wave15_revolving_door.json"
WAVE15_SD_PATH = RESEARCH_DIR / "wave15_special_districts_jpas.json"
WAVE15_IT_PATH = RESEARCH_DIR / "wave15_nobid_it_change_orders.json"
WAVE15_EXP_PATH = RESEARCH_DIR / "wave15_statement_expansion.json"
WAVE15_PEN_PATH = RESEARCH_DIR / "wave15_pension_spiking.json"
BUDGET_PATH = DATA_DIR / "budget_context.json"

OUT_JSON = OUT_DIR / "audit-dataset.json"
OUT_SCHEMA = OUT_DIR / "SCHEMA.md"


def _remap_wave12_corruption_ids(payload: dict[str, Any], namespace: str) -> dict[str, Any]:
    """Deterministically namespace CA-CORR-W12-XX IDs to CA-CORR-W12-{namespace}-XX across all cross-refs."""
    out = copy.deepcopy(payload)
    id_map: dict[str, str] = {}
    for cc in out.get("new_corruption_cases", []):
        old_id = cc["id"].strip()
        if old_id.startswith("CA-CORR-W12-") and not old_id.startswith(f"CA-CORR-W12-{namespace}-"):
            suffix = old_id[len("CA-CORR-W12-"):]
            new_id = f"CA-CORR-W12-{namespace}-{suffix}"
            id_map[old_id] = new_id
            cc["id"] = new_id
    if not id_map:
        return out
    for ent in out.get("new_entities", []):
        if "corruption_ids" in ent:
            ent["corruption_ids"] = [id_map.get(cid.strip(), cid.strip()) for cid in ent["corruption_ids"]]
    for tl in out.get("new_timeline_events", []):
        if "linked_corruption_ids" in tl:
            tl["linked_corruption_ids"] = [id_map.get(cid.strip(), cid.strip()) for cid in tl["linked_corruption_ids"]]
    return out


def _remap_wave13_corruption_ids(payload: dict[str, Any], namespace: str) -> dict[str, Any]:
    """Deterministically namespace Wave 13 corruption IDs to CA-CORR-W13-{namespace}-XX across all cross-refs."""
    out = copy.deepcopy(payload)
    id_map: dict[str, str] = {}
    for cc in out.get("new_corruption_cases", []):
        old_id = cc["id"].strip()
        if old_id.startswith(f"CA-CORR-W13-{namespace}-"):
            continue
        if old_id.startswith("CA-CORR-W13-MT-"):
            suffix = old_id[len("CA-CORR-W13-MT-"):]
            new_id = f"CA-CORR-W13-{namespace}-{suffix}"
        elif old_id.startswith("CA-CORR-W13-"):
            suffix = old_id[len("CA-CORR-W13-"):]
            new_id = f"CA-CORR-W13-{namespace}-{suffix}"
        else:
            continue
        id_map[old_id] = new_id
        cc["id"] = new_id
    if not id_map:
        return out
    for ent in out.get("new_entities", []):
        if "corruption_ids" in ent:
            ent["corruption_ids"] = [id_map.get(cid.strip(), cid.strip()) for cid in ent["corruption_ids"]]
    for tl in out.get("new_timeline_events", []):
        if "linked_corruption_ids" in tl:
            tl["linked_corruption_ids"] = [id_map.get(cid.strip(), cid.strip()) for cid in tl["linked_corruption_ids"]]
    for fd in out.get("new_forensic_discoveries", []):
        for k, v in list(fd.items()):
            if isinstance(v, str):
                for old_id, new_id in id_map.items():
                    if old_id in v:
                        v = v.replace(old_id, new_id)
                fd[k] = v
    return out

VALID_ERAS = {
    "2000–2009",
    "2010–2017",
    "2018–2026",
}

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
    "Civil Fraud Settlement",
}

VALID_TIMELINE_TRACKS = {
    "fraud",
    "waste",
    "politics",
    "reforms",
}

VALID_NETWORK_GROUPS = {
    "agency",
    "vendor",
    "interest_group",
    "political_arena",
    "corruption_case",
}

VALID_NETWORK_EDGE_TYPES = {
    "public_contract",
    "audit_finding",
    "legal_political",
    "criminal_case",
}


def load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def sanitize_url(raw_url: str) -> str:
    url = (raw_url or "").strip()
    if not (url.startswith("https://") or url.startswith("http://")):
        raise ValueError(f"Invalid source URL: {url!r}")
    # Encode unencoded apostrophes and spaces cleanly (RFC 3986 hygiene; caveat #3)
    url = url.replace("'", "%27").replace(" ", "%20")
    if any(ch in url for ch in ('"', "<", ">", "\n", "\r", "\t")):
        raise ValueError(f"Malformed character in URL: {url!r}")
    return url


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
        "calmatters.digitaldemocracy.org": "CalMatters Digital Democracy",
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
        "transparencyusa.org": "Transparency USA",
        "adimpact.com": "AdImpact",
        "sf.gov": "City and County of San Francisco",
        "media.api.sf.gov": "San Francisco Office of the Controller",
        "sfdistrictattorney.org": "San Francisco District Attorney's Office",
        "fcmat.org": "Fiscal Crisis and Management Assistance Team (FCMAT)",
        "sfusd.edu": "San Francisco Unified School District",
        "sandiego.gov": "City of San Diego",
        "danewscenter.com": "San Diego County District Attorney's Office",
        "insidesandiego.org": "City of San Diego (Inside San Diego)",
        "patch.com": "Patch / City News Service",
        "caloptima.org": "CalOptima Health",
        "libraryarchives.metro.net": "LA Metro",
        "thesource.metro.net": "LA Metro (The Source)",
        "file.lacounty.gov": "County of Los Angeles",
        "lacounty.gov": "County of Los Angeles",
        "homeless.lacounty.gov": "Los Angeles County Homeless Initiative",
        "lacahsa.gov": "Los Angeles County Affordable Housing Solutions Agency (LACAHSA)",
        "sandag.org": "San Diego Association of Governments (SANDAG)",
        "acgov.org": "Alameda County",
        "oaklandauditor.com": "Office of the Oakland City Auditor",
        "contracosta.courts.ca.gov": "Contra Costa County Superior Court Civil Grand Jury",
        "ocgov.com": "County of Orange",
        "cityofsacramento.gov": "City of Sacramento Office of the City Auditor",
        "saccounty.gov": "Sacramento County",
        "hsr.ca.gov": "California High-Speed Rail Authority (CHSRA)",
        "oag.ca.gov": "California Department of Justice (OAG)",
        "calrecycle.ca.gov": "CalRecycle",
        "cpuc.ca.gov": "California Public Utilities Commission (CPUC)",
        "cfpnet.com": "California FAIR Plan Association",
        "hud.gov": "U.S. Department of Housing and Urban Development (HUD)",
        "transportation.gov": "U.S. Department of Transportation",
        "dmhc.ca.gov": "California Department of Managed Health Care (DMHC)",
        "kffhealthnews.org": "KFF Health News",
        "californiahealthline.org": "California Healthline",
        "healthcaredive.com": "Healthcare Dive",
        "enr.com": "Engineering News-Record (ENR)",
        "capradio.org": "CapRadio",
        "nextgov.com": "Nextgov/FCW",
        "washingtontechnology.com": "Washington Technology",
        "civsourceonline.com": "CivSource",
        "sec.gov": "U.S. Securities and Exchange Commission (EDGAR)",
        "ftb.ca.gov": "California Franchise Tax Board (FTB)",
        "hcd.ca.gov": "California Department of Housing and Community Development (HCD)",
        "smcgov.org": "County of San Mateo",
        "energyandpolicy.org": "Energy and Policy Institute",
        "cawildfirefund.com": "California Earthquake Authority / CA Wildfire Fund",
        "almanacnews.com": "CalMatters / The Almanac",
        "ktvu.com": "KTVU FOX 2",
        "lastchancealliance.org": "Last Chance Alliance",
        "prd.cdn.sos.ca.gov": "California Secretary of State",
        "edd.ca.gov": "California Employment Development Department (EDD)",
        "railway.supply": "Railway Supply",
        "osserva.io": "Osserva Municipal Fiscal Research",
        "issuu.com": "The Coast News",
        "offsite.aphex.co": "Aphex Megaprojects Analysis",
        "abgt.assembly.ca.gov": "California State Assembly Budget Committee",
        "d3n9y02raazwpg.cloudfront.net": "San Diego Association of Governments (SANDAG)",
        "projects.propublica.org": "ProPublica Nonprofit Explorer (IRS Form 990)",
        "philanthropy.org": "Philanthropy.org 990 Scout (IRS Form 990 / FAC)",
        "my.neighbor.org": "Father Joe's Villages (Public Form 990 Disclosure)",
        "sfstandard.com": "The San Francisco Standard",
        "transparentcalifornia.com": "Transparent California (Public Payroll)",
        "projecttracking.technology.ca.gov": "California Department of Technology (CDT Project Tracker)",
        "dev.projecttracking.technology.ca.gov": "California Department of Technology (CDT Project Tracker)",
        "sbud.senate.ca.gov": "California State Senate Budget Committee",
        "sooo.senate.ca.gov": "California State Senate Office of Oversight and Outcomes",
        "autl.assembly.ca.gov": "California State Assembly Utilities & Energy Committee",
        "firehouse.com": "Firehouse",
        "missionlocal.org": "Mission Local",
        "pleasantonweekly.com": "Pleasanton Weekly",
        "calpensions.com": "CalPensions",
        "govreport.net": "GovReport",
        "ncpipeline.substack.com": "North Coast Pipeline",
        "scocablog.com": "SCOCAblog",
        "abc10.com": "ABC10 Sacramento",
        "cal-access.sos.ca.gov": "California Secretary of State (CAL-ACCESS)",
        "voterguide.sos.ca.gov": "California Secretary of State (Voter Guide)",
        "census.gov": "U.S. Census Bureau",
        "data.census.gov": "U.S. Census Bureau",
        "consumerfinance.gov": "Consumer Financial Protection Bureau (CFPB)",
        "eia.gov": "U.S. Energy Information Administration (EIA)",
        "energy.ca.gov": "California Energy Commission (CEC)",
        "webproda.cpuc.ca.gov": "California Public Utilities Commission (CPUC)",
        "voiceofsandiego.org": "Voice of San Diego",
        "lodi411.com": "Lodi411",
    }
    return host_map.get(host, host or "Primary Source")


def normalize_source(src: dict[str, Any]) -> dict[str, str]:
    url = sanitize_url(src.get("url") or "")
    report_id = (src.get("report_id") or "").strip()
    if report_id.upper() == "N/A":
        report_id = ""
    return {
        "title": (src.get("title") or "").strip(),
        "publisher": infer_publisher_from_source({**src, "url": url}),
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


def build_headline_metrics(budget_data: dict[str, Any]) -> list[dict[str, str]]:
    official = budget_data["enacted_2026_27_dof"]
    state = official["state_total_millions"] / 1000
    total = official["all_funds_total_millions"] / 1000
    federal = official["fund_totals_millions"]["federal"] / 1000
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
            "value_display": f"${state:.1f}B / ${total:.1f}B",
            "sublabel": f"State Funds / All Funds (incl. ${federal:.1f}B Federal) — scale benchmark",
            "taxonomy_id": "legal_political",
            "context_note": f"Scale denominator for California's $4.5T economy (4th largest globally, 39.2M residents): 1% of All Funds = ${total / 100:.2f}B; Medi-Cal alone is ~$220B/yr All Funds.",
            "source_short": "CA DOF July 2026 Chart B, p. 2",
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


# Explicit historical era mapping for non-2018–2026 cases ("2000–2009" | "2010–2017" | "2018–2026")
CASE_ERA_MAP: dict[str, str] = {
    # 2000–2009 (6 cases: 5 Phase 4 + 1 Phase 5)
    "ca-energy-crisis-2000-2001": "2000–2009",
    "ca-oracle-nobid-software-scandal-2001": "2000–2009",
    "sd-municipal-pension-crisis-enron-by-the-sea": "2000–2009",
    "ca-bay-bridge-eastern-span-overrun": "2000–2009",
    "ca-ccms-scrapped-court-it": "2000–2009",
    "la-adhc-home-health-dme-fraud-wave": "2000–2009",
    # 2010–2017 (23 cases: 13 Phase 4 + 10 Phase 5)
    "pacific-hospital-operation-spinal-cap": "2010–2017",
    "city-of-bell-compensation-bond-fraud": "2010–2017",
    "city-of-beaumont-municipal-embezzlement": "2010–2017",
    "city-of-industry-no-bid-contracting-audit": "2010–2017",
    "central-basin-mwd-governance-audit": "2010–2017",
    "ca-school-bond-pay-to-play-sweetwater-centinela": "2010–2017",
    "la-county-assessor-noguez-tax-bribery": "2010–2017",
    "ca-state-parks-54m-hidden-surplus-2012": "2010–2017",
    "la-lausd-1-3b-ipad-rollout-procurement-probe": "2010–2017",
    "ca-dca-breeze-and-child-welfare-it-overruns": "2010–2017",
    "ca-ucop-175m-undisclosed-reserves-2017": "2010–2017",
    "ca-oroville-dam-spillway-failure-2017": "2010–2017",
    "sf-transbay-salesforce-transit-center-overruns": "2010–2017",
    "ca-school-capital-appreciation-bonds-poway-cabs": "2010–2017",
    "alum-rock-uesd-del-terra-bond-contracting": "2010–2017",
    "ca-charter-authorizer-blindspot-tvlc-oxford-prep": "2010–2017",
    "wccusd-1-6b-school-bond-forensic-audit": "2010–2017",
    "ca-drug-medi-cal-rehab-riviera-fraud": "2010–2017",
    "la-uwaydah-frontline-workers-comp-fraud": "2010–2017",
    "ca-compounding-pharmacy-tricare-kickback-rings": "2010–2017",
    "riverside-heidary-workers-comp-lien-mill-fraud": "2010–2017",
    "caltrans-sr710-surplus-homes-mismanagement": "2010–2017",
    "westlands-water-district-sec-enron-accounting-fraud": "2010–2017",
}


WAVE8_ERA_OVERRIDES: dict[str, str] = {
    "ca-airport-revenue-diversion-dot-oig": "2010–2017",
    "caltrans-district10-clint-gregory-fraud": "2010–2017",
}

DOMAIN_ALIASES: dict[str, str] = {
    "Housing & Homelessness": "Homelessness & Housing",
    "Cost Overruns & Waste": "Corrections & Utilities",
    "Education & Childcare": "Healthcare & Public Benefits",
    "Climate, Energy & Wildfire": "Corrections & Utilities",
    "Healthcare & Medi-Cal": "Healthcare & Public Benefits",
    "Social Services & Benefits": "Healthcare & Public Benefits",
    "Local Government & Nonprofit Contracting": "Fraud & Improper Payments",
    "oversight_and_governance": "Corrections & Utilities",
    "grant_and_contract_oversight": "Corrections & Utilities",
    "Local Government & Special Districts": "Fraud & Improper Payments",
    "Pensions & Public Payroll": "Fraud & Improper Payments",
    "State Operations & Workforce": "Fraud & Improper Payments",
    "Public Safety & Corrections": "Corrections & Utilities",
    "Energy & Utilities": "Corrections & Utilities",
    "Water & Natural Resources": "Corrections & Utilities",
    "Wildfire & Emergency Services": "Corrections & Utilities",
    "Healthcare & Public Hospitals": "Healthcare & Public Benefits",
}

TAXONOMY_ALIASES: dict[str, str] = {
    "nonprofit_mismanagement": "unverified_spending",
    "service_delivery_compliance_failure": "unverified_spending",
    "grant_administration_failure": "unverified_spending",
}


def normalize_text_key(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", str(text or "").lower()).strip()


def resolve_case_era(case_id: str, raw_era: str | None = None) -> str:
    if case_id in CASE_ERA_MAP:
        return CASE_ERA_MAP[case_id]
    if case_id in WAVE8_ERA_OVERRIDES:
        return WAVE8_ERA_OVERRIDES[case_id]
    if raw_era:
        cleaned = raw_era.strip().replace("-", "–")
        if cleaned in VALID_ERAS:
            return cleaned
    return "2018–2026"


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
        "era": resolve_case_era(cid),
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


def normalize_prebuilt_case(raw: dict[str, Any], source_dossier: str) -> dict[str, Any]:
    """Normalize a Phase 2–8 case that already follows the standard AuditCase schema."""
    raw_where = raw.get("where_money_went", [])
    where_list = []
    if isinstance(raw_where, str):
        if raw_where.strip():
            where_list.append(
                {
                    "entity": raw["agency"].strip(),
                    "role": "Primary Spending / Allocation Flow",
                    "amount_note": raw_where.strip(),
                    "entity_type": "Public Agency / Program Flow",
                }
            )
    else:
        for w in raw_where:
            if isinstance(w, str):
                if w.strip():
                    where_list.append(
                        {
                            "entity": raw["agency"].strip(),
                            "role": "Primary Spending / Allocation Flow",
                            "amount_note": w.strip(),
                            "entity_type": "Public Agency / Program Flow",
                        }
                    )
            else:
                where_list.append(
                    {
                        "entity": w["entity"].strip(),
                        "role": w["role"].strip(),
                        "amount_note": w["amount_note"].strip(),
                        "entity_type": (w.get("entity_type") or w.get("type") or "Other").strip(),
                    }
                )

    raw_findings = raw.get("oversight_findings", [])
    if isinstance(raw_findings, str):
        oversight_findings = [raw_findings.strip()] if raw_findings.strip() else []
    else:
        oversight_findings = [f.strip() for f in raw_findings if str(f).strip()]

    summary = raw["summary"].strip()
    reforms_status = raw["reforms_status"].strip()

    # Caveat #3 from verifier-research (#22): note Sept 2026 R-316945 amendment from 60-year to 65-year ground lease
    if raw["id"] == "sd-101-ash-street-scandal":
        summary = summary.replace(
            "a 60-year ground lease transferring 101 Ash Street",
            "a ground lease (initially 60 years under July 2025 R-316407, amended to 65 years under Sept 2026 R-316945) transferring 101 Ash Street",
        )
        reforms_status = reforms_status.replace(
            "under a 60-year ground lease",
            "under a ground lease (initially 60 years under R-316407, amended to 65 years under Sept 2026 R-316945)",
        )

    cid = raw["id"].strip()
    raw_domain = raw["domain"].strip()
    domain = DOMAIN_ALIASES.get(raw_domain, raw_domain)
    raw_taxonomy_id = raw["taxonomy_id"].strip()
    taxonomy_id = TAXONOMY_ALIASES.get(raw_taxonomy_id, raw_taxonomy_id)
    severity_label = raw["severity_label"].strip()

    # Evidentiary standard (Wave 9 verifier #153): Civil CA False Claims Act settlements
    # resolving qui tam allegations without criminal conviction or admission of liability
    # must be classified as improper_payments, never confirmed_fraud ("Confirmed Criminal Fraud").
    civil_fca_overrides = {
        "ca-quest-labcorp-medi-cal-fca-2011": (
            "improper_payments",
            "Civil CA FCA Settlement ($241M Quest + $49.5M LabCorp; No Criminal Conviction / No Liability Admission)",
            " Both civil California False Claims Act settlements resolved qui tam overbilling allegations without criminal conviction or admission of liability.",
        ),
        "ca-bp-energy-dgs-natural-gas-fca-2018": (
            "improper_payments",
            "Civil CA FCA Settlement ($102M; No Criminal Conviction / No Liability Admission)",
            " This civil California False Claims Act settlement resolved qui tam overbilling allegations without criminal conviction or admission of liability.",
        ),
        "ca-office-depot-schools-procurement-fca-2015": (
            "improper_payments",
            "Civil CA FCA Settlement ($68.5M; No Criminal Conviction / No Liability Admission)",
            " This civil California False Claims Act settlement resolved qui tam pricing allegations without criminal conviction or admission of liability.",
        ),
    }
    if cid in civil_fca_overrides:
        taxonomy_id, severity_label, caveat_suffix = civil_fca_overrides[cid]
        if "without criminal conviction" not in summary.lower():
            summary = summary + caveat_suffix

    return {
        "id": cid,
        "title": raw["title"].strip(),
        "short_title": raw["short_title"].strip(),
        "domain": domain,
        "taxonomy_id": taxonomy_id,
        "severity_label": severity_label,
        "agency": raw["agency"].strip(),
        "amount_low_usd": 0 if raw.get("amount_low_usd") is None else raw["amount_low_usd"],
        "amount_high_usd": 0 if raw.get("amount_high_usd") is None else raw["amount_high_usd"],
        "amount_display": raw["amount_display"].strip(),
        "amount_basis": raw["amount_basis"].strip(),
        "original_estimate_usd": raw.get("original_estimate_usd"),
        "recovered_usd": raw.get("recovered_usd"),
        "timeframe": raw["timeframe"].strip(),
        "era": resolve_case_era(cid, raw.get("era")),
        "region": raw["region"].strip(),
        "is_subset": bool(raw.get("is_subset", False)),
        "subset_of": raw.get("subset_of"),
        "private_insurer_excluded": bool(raw.get("private_insurer_excluded", False)),
        "private_insurer_excluded_note": raw.get("private_insurer_excluded_note"),
        "overlap_note": raw.get("overlap_note"),
        "source_dossier": source_dossier,
        "summary": summary,
        "where_money_went": where_list,
        "oversight_findings": oversight_findings,
        "agency_response": raw["agency_response"].strip(),
        "reforms_status": reforms_status,
        "sources": dedup_sources(raw.get("sources", [])),
    }


def build_cases(
    fraud_data: dict[str, Any],
    waste_data: dict[str, Any],
    county_data: dict[str, Any],
    hist_fraud_data: dict[str, Any],
    hist_waste_data: dict[str, Any],
    p5_edu_data: dict[str, Any],
    p5_health_data: dict[str, Any],
    p5_infra_data: dict[str, Any],
    p6_climate_data: dict[str, Any],
    p6_local_data: dict[str, Any],
    p7_ports_data: dict[str, Any],
    p7_uni_data: dict[str, Any],
    p7_welf_data: dict[str, Any],
    p7_muni_data: dict[str, Any],
    w8_k12_data: dict[str, Any],
    w8_energy_data: dict[str, Any],
    w8_transit_data: dict[str, Any],
    w8_justice_data: dict[str, Any],
    w9_grants_data: dict[str, Any],
    w9_sd_data: dict[str, Any],
    w9_nonprofit_data: dict[str, Any],
    w9_proc_data: dict[str, Any],
    w10_healthcare_data: dict[str, Any],
    w10_payroll_data: dict[str, Any],
    w10_procurement_data: dict[str, Any],
    w10_nonprofit_data: dict[str, Any],
    w11_cms_data: dict[str, Any],
    w11_water_housing_data: dict[str, Any],
    w11_disaster_data: dict[str, Any],
    w12_doj_data: dict[str, Any],
    w12_csa_data: dict[str, Any],
    w12_oag_data: dict[str, Any],
    w12_fppc_data: dict[str, Any],
    w13_e00_data: dict[str, Any],
    w13_e10_data: dict[str, Any],
    w13_mt_data: dict[str, Any],
    w13_hb_data: dict[str, Any],
    w14_ngo_data: dict[str, Any],
    w14_agy_data: dict[str, Any],
    w14_off_data: dict[str, Any],
    w14_bnd_data: dict[str, Any],
    w15_ngo_data: dict[str, Any],
    w15_rev_data: dict[str, Any],
    w15_sd_data: dict[str, Any],
    w15_it_data: dict[str, Any],
    w15_exp_data: dict[str, Any],
    w15_pen_data: dict[str, Any],
    w16_cases_payload: dict[str, Any],
    w17_cases_payload: dict[str, Any],
    w18_cases_payload: dict[str, Any],
    w19_cases_payload: dict[str, Any],
    w20_cases_payload: dict[str, Any],
    w21_cases_payload: dict[str, Any],
    w22_cases_payload: dict[str, Any],
    w23_cases_payload: dict[str, Any],
    w24_cases_payload: dict[str, Any],
    w25_cases_payload: dict[str, Any],
    w26_cases_payload: dict[str, Any],
    w27_cases_payload: dict[str, Any],
) -> list[dict[str, Any]]:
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

    # Merge Phase 2 local/regional cases (6 deduplicated cases -> 37 total)
    for raw in county_data.get("new_local_cases", []):
        cases.append(normalize_prebuilt_case(raw, "04_county_regional_audits"))

    # Merge Phase 4 historical 2000–2017 fraud & corruption cases (8 cases -> 45 total)
    for raw in hist_fraud_data.get("new_cases", []):
        cases.append(normalize_prebuilt_case(raw, "10_historical_2000_2017_fraud_corruption"))

    # Merge Phase 4 historical 2000–2017 waste & overrun cases (9 cases -> 54 total)
    for raw in hist_waste_data.get("new_cases", []):
        cases.append(normalize_prebuilt_case(raw, "11_historical_2000_2017_waste_overruns"))

    # Merge Phase 5 hidden & under-reported scandals (18 cases -> 72 total)
    for raw in p5_edu_data.get("new_cases", []):
        cases.append(normalize_prebuilt_case(raw, "13_school_bonds_charters_hidden"))
    for raw in p5_health_data.get("new_cases", []):
        cases.append(normalize_prebuilt_case(raw, "14_hidden_healthcare_workerscomp_fraud"))
    for raw in p5_infra_data.get("new_cases", []):
        cases.append(normalize_prebuilt_case(raw, "15_caltrans_ladwp_districts_hidden"))

    # Merge Phase 6 hidden climate/wildfire/cannabis & local/housing/transit scandals (12 cases -> 84 total)
    for raw in p6_climate_data.get("new_cases", []):
        cases.append(normalize_prebuilt_case(raw, "17_climate_wildfire_cannabis_hidden"))
    for raw in p6_local_data.get("new_cases", []):
        cases.append(normalize_prebuilt_case(raw, "18_courts_housing_ports_hidden"))

    # Merge Phase 7 "Leave No Stone Unturned" dossiers (22 cases -> 106 total)
    for raw in p7_ports_data.get("new_cases", []):
        cases.append(normalize_prebuilt_case(raw, "19_ports_airports_transit_tax_hidden"))
    for raw in p7_uni_data.get("new_cases", []):
        cases.append(normalize_prebuilt_case(raw, "20_uc_csu_calvet_parks_hidden"))
    for raw in p7_welf_data.get("new_cases", []):
        cases.append(normalize_prebuilt_case(raw, "21_foster_childcare_cps_ag_hidden"))
    for raw in p7_muni_data.get("new_cases", []):
        cases.append(normalize_prebuilt_case(raw, "22_cities_counties_courts_hidden"))

    # Merge Wave 8, Wave 9, Wave 10, Wave 11 & Wave 12 discovery dossiers with strict ID & normalized-title deduplication (28 + 20 + 14 + 9 + 30 cases -> 207 total)
    seen_ids = {c["id"] for c in cases}
    seen_titles = {normalize_text_key(c["title"]) for c in cases}
    for dossier_name, payload in (
        ("k12_charter_discoveries", w8_k12_data),
        ("energy_climate_discoveries", w8_energy_data),
        ("transit_ports_discoveries", w8_transit_data),
        ("local_justice_discoveries", w8_justice_data),
        ("wave9_grants_healthcare", w9_grants_data),
        ("wave9_special_districts", w9_sd_data),
        ("wave9_nonprofit_crossmatch", w9_nonprofit_data),
        ("wave9_procurement_fppc", w9_proc_data),
        ("wave10_healthcare_billing", w10_healthcare_data),
        ("wave10_payroll_pensions", w10_payroll_data),
        ("wave10_procurement_anomalies", w10_procurement_data),
        ("wave10_nonprofit_shells", w10_nonprofit_data),
        ("wave11_cms_dme_labs", w11_cms_data),
        ("wave11_water_housing_tax", w11_water_housing_data),
        ("wave11_disaster_federal", w11_disaster_data),
        ("wave12_doj_oig_convictions", w12_doj_data),
        ("wave12_csa_whistleblower", w12_csa_data),
        ("wave12_oag_da_convictions", w12_oag_data),
        ("wave12_fppc_enforcement", w12_fppc_data),
        ("wave13_era_2000_2009", w13_e00_data),
        ("wave13_era_2010_2017", w13_e10_data),
        ("wave13_muni_tax_fraud", w13_mt_data),
        ("wave13_health_benefit_fraud", w13_hb_data),
        ("wave14_ngo_claims", w14_ngo_data),
        ("wave14_agency_claims", w14_agy_data),
        ("wave14_official_claims", w14_off_data),
        ("wave14_contractor_bond_claims", w14_bnd_data),
        ("wave15_ngo_insider_990", w15_ngo_data),
        ("wave15_revolving_door", w15_rev_data),
        ("wave15_special_districts_jpas", w15_sd_data),
        ("wave15_nobid_it_change_orders", w15_it_data),
        ("wave15_statement_expansion", w15_exp_data),
        ("wave15_pension_spiking", w15_pen_data),
        ("wave16_original_breakthrough", w16_cases_payload),
        ("wave17_deep_breakthroughs", w17_cases_payload),
        ("wave18_breakthroughs", w18_cases_payload),
        ("wave19_breakthroughs", w19_cases_payload),
        ("wave20_breakthroughs", w20_cases_payload),
        ("wave21_breakthroughs", w21_cases_payload),
        ("wave22_breakthroughs", w22_cases_payload),
        ("wave23_breakthroughs", w23_cases_payload),
        ("wave24_breakthroughs", w24_cases_payload),
        ("wave25_breakthroughs", w25_cases_payload),
        ("wave26_breakthroughs", w26_cases_payload),
        ("wave27_breakthroughs", w27_cases_payload),
    ):
        for raw in payload.get("new_cases", []):
            norm_case = normalize_prebuilt_case(raw, dossier_name)
            if dossier_name.startswith(("wave10_", "wave11_")):
                assert norm_case["taxonomy_id"] in {"unverified_spending", "cost_overruns", "improper_payments"}, (
                    f"Wave 10/11 evidentiary guard failed on {norm_case['id']}: {norm_case['taxonomy_id']}"
                )
            elif dossier_name in ("wave12_doj_oig_convictions", "wave12_oag_da_convictions", "wave13_muni_tax_fraud", "wave13_health_benefit_fraud"):
                assert norm_case["taxonomy_id"] == "confirmed_fraud", (
                    f"Wave 12/13 criminal conviction guard failed on {norm_case['id']}: {norm_case['taxonomy_id']}"
                )
            elif dossier_name == "wave12_csa_whistleblower":
                assert norm_case["taxonomy_id"] in {"confirmed_fraud", "improper_payments"}, (
                    f"Wave 12 CSA whistleblower guard failed on {norm_case['id']}: {norm_case['taxonomy_id']}"
                )
            elif dossier_name == "wave12_fppc_enforcement":
                assert norm_case["taxonomy_id"] in {"improper_payments", "legal_political"}, (
                    f"Wave 12 FPPC civil stipulation guard failed on {norm_case['id']}: {norm_case['taxonomy_id']}"
                )
            elif dossier_name == "wave14_contractor_bond_claims":
                assert norm_case["taxonomy_id"] in {"improper_payments", "unverified_spending"}, (
                    f"Wave 14 civil SEC/FCA & ballot-outcome guard failed on {norm_case['id']}: {norm_case['taxonomy_id']}"
                )
            elif dossier_name == "wave15_ngo_insider_990":
                assert norm_case["taxonomy_id"] == "unverified_spending", (
                    f"Wave 15 IRS 990 disclosure guard failed on {norm_case['id']}: {norm_case['taxonomy_id']}"
                )
            elif dossier_name == "wave15_revolving_door":
                assert norm_case["taxonomy_id"] in {"improper_payments", "legal_political"}, (
                    f"Wave 15 revolving-door civil/lawful guard failed on {norm_case['id']}: {norm_case['taxonomy_id']}"
                )
            elif dossier_name == "wave15_nobid_it_change_orders":
                assert norm_case["taxonomy_id"] in {"cost_overruns", "unverified_spending", "improper_payments"}, (
                    f"Wave 15 no-bid IT guard failed on {norm_case['id']}: {norm_case['taxonomy_id']}"
                )
            elif dossier_name == "wave15_statement_expansion":
                assert norm_case["taxonomy_id"] in {"unverified_spending", "improper_payments"}, (
                    f"Wave 15 statement-expansion guard failed on {norm_case['id']}: {norm_case['taxonomy_id']}"
                )
            elif dossier_name == "wave16_original_breakthrough":
                assert norm_case["taxonomy_id"] in {"improper_payments", "unverified_spending"}, (
                    f"Wave 16 evidentiary guard failed on {norm_case['id']}: {norm_case['taxonomy_id']}"
                )
            elif dossier_name == "wave17_deep_breakthroughs":
                assert norm_case["taxonomy_id"] in {"improper_payments", "unverified_spending"}, (
                    f"Wave 17 evidentiary guard failed on {norm_case['id']}: {norm_case['taxonomy_id']}"
                )
            elif dossier_name == "wave18_breakthroughs":
                assert norm_case["taxonomy_id"] in {"improper_payments", "unverified_spending"}, (
                    f"Wave 18 evidentiary guard failed on {norm_case['id']}: {norm_case['taxonomy_id']}"
                )
            elif dossier_name == "wave19_breakthroughs":
                assert norm_case["taxonomy_id"] in {"improper_payments", "unverified_spending"}, (
                    f"Wave 19 evidentiary guard failed on {norm_case['id']}: {norm_case['taxonomy_id']}"
                )
            elif dossier_name == "wave20_breakthroughs":
                assert norm_case["taxonomy_id"] in {"improper_payments", "unverified_spending"}, (
                    f"Wave 20 evidentiary guard failed on {norm_case['id']}: {norm_case['taxonomy_id']}"
                )
            elif dossier_name == "wave21_breakthroughs":
                assert norm_case["taxonomy_id"] in {"improper_payments", "unverified_spending"}, (
                    f"Wave 21 evidentiary guard failed on {norm_case['id']}: {norm_case['taxonomy_id']}"
                )
            elif dossier_name == "wave22_breakthroughs":
                assert norm_case["taxonomy_id"] in {"improper_payments", "unverified_spending"}, (
                    f"Wave 22 evidentiary guard failed on {norm_case['id']}: {norm_case['taxonomy_id']}"
                )
            elif dossier_name == "wave23_breakthroughs":
                assert norm_case["taxonomy_id"] in {"improper_payments", "unverified_spending"}, (
                    f"Wave 23 evidentiary guard failed on {norm_case['id']}: {norm_case['taxonomy_id']}"
                )
            elif dossier_name == "wave24_breakthroughs":
                assert norm_case["taxonomy_id"] in {"improper_payments", "unverified_spending"}, (
                    f"Wave 24 evidentiary guard failed on {norm_case['id']}: {norm_case['taxonomy_id']}"
                )
            elif dossier_name == "wave25_breakthroughs":
                assert norm_case["taxonomy_id"] in {"improper_payments", "unverified_spending"}, (
                    f"Wave 25 evidentiary guard failed on {norm_case['id']}: {norm_case['taxonomy_id']}"
                )
            elif dossier_name == "wave26_breakthroughs":
                assert norm_case["taxonomy_id"] in {"improper_payments", "unverified_spending"}, (
                    f"Wave 26 evidentiary guard failed on {norm_case['id']}: {norm_case['taxonomy_id']}"
                )
            elif dossier_name == "wave27_breakthroughs":
                assert norm_case["taxonomy_id"] in {"improper_payments", "unverified_spending"}, (
                    f"Wave 27 evidentiary guard failed on {norm_case['id']}: {norm_case['taxonomy_id']}"
                )
            if norm_case["id"] == "clearlake-oaks-water-district-fema-fca-settlement-2023":
                assert norm_case["taxonomy_id"] == "improper_payments", (
                    f"Clearlake Oaks civil no-admission FCA guard failed: {norm_case['taxonomy_id']}"
                )
            if norm_case["id"] == "tenet-redding-medical-center-unnecessary-cardiac-fca-2003-2006":
                assert norm_case["taxonomy_id"] == "improper_payments", (
                    f"Tenet Redding civil FCA guard failed: {norm_case['taxonomy_id']}"
                )
            if norm_case["id"] == "ca-socal-sober-living-bathum-and-oc-ekra-convictions-2020-2025":
                assert norm_case["private_insurer_excluded"] is True, (
                    "Sober-living case must keep private_insurer_excluded=True"
                )
            tkey = normalize_text_key(norm_case["title"])
            if norm_case["id"] in seen_ids or tkey in seen_titles:
                continue
            seen_ids.add(norm_case["id"])
            seen_titles.add(tkey)
            cases.append(norm_case)

    return cases


REGION_HIST_ENRICH: dict[str, dict[str, list[str]]] = {
    "los-angeles": {
        "cases": [
            "pacific-hospital-operation-spinal-cap",
            "city-of-bell-compensation-bond-fraud",
            "city-of-industry-no-bid-contracting-audit",
            "central-basin-mwd-governance-audit",
            "ca-school-bond-pay-to-play-sweetwater-centinela",
            "la-county-assessor-noguez-tax-bribery",
            "la-lausd-1-3b-ipad-rollout-procurement-probe",
            # Phase 5 additions
            "celerity-educational-group-charter-fraud",
            "ca-drug-medi-cal-rehab-riviera-fraud",
            "la-uwaydah-frontline-workers-comp-fraud",
            "ca-compounding-pharmacy-tricare-kickback-rings",
            "la-adhc-home-health-dme-fraud-wave",
            "ca-dds-regional-centers-behavioral-health-telehealth",
            "riverside-heidary-workers-comp-lien-mill-fraud",
            "ladwp-billing-collusive-lawsuit-bribery",
            "caltrans-sr710-surplus-homes-mismanagement",
            # Phase 6 additions
            "ca-local-cannabis-licensing-bribery-wave",
            "cal-fire-wildfire-prevention-fuel-break-overstatement",
            "cpuc-ratepayer-solar-sgip-rate-oversight",
            "ca-rda-dissolution-asset-clawbacks",
            "southeast-la-municipal-bribery-south-gate-cudahy-lynwood",
            "ca-county-sheriff-inmate-welfare-fund-telecom-audits",
            "ca-lihtc-affordable-housing-cost-escalation",
            "ca-local-housing-authority-hud-oig-audits-fraud",
            # Phase 7 additions
            "lax-automated-people-mover-overruns",
            "polb-gerald-desmond-bridge-overrun",
            "ca-seaport-executive-corruption-and-oversight",
            "csu-1-5b-undisclosed-reserves-and-oversight-audits",
            "uc-admissions-favoritism-audit-varsity-blues",
            "state-bar-ca-girardi-regulatory-failure",
            "calvet-veterans-homes-and-west-la-va-land-use",
            "ca-foster-care-strtp-dcfs-contracting-audits",
            "ca-wic-snap-retailer-nutrition-fraud",
            # Wave 8 additions
            "montebello-usd-governance-bond-shredding-audit",
            "ca-k12-state-emergency-bailout-receiverships",
            "socalgas-aliso-canyon-methane-blowout-oversight",
            "calgem-orphan-idle-oil-well-bonding-deficit",
            "ca-airport-revenue-diversion-dot-oig",
            "bart-retail-and-port-contractor-federal-fraud",
            "la-city-county-liability-settlement-surge",
            "la-county-ab218-4-8b-juvenile-settlement-fraud-probe",
            "lasd-baca-tanaka-federal-jail-obstruction",
            "city-of-vernon-malkenhorst-pension-spiking-audit",
            "pasadena-underground-utility-fund-embezzlement",
            # Wave 9 additions
            "ca-global-wound-care-525m-fca-2026",
            "ca-behavioral-health-nonprofit-insolvency-oversight",
            # Wave 10 additions
            "ca-oig-2026-hospice-exclusion-surge-and-vanishing-wave",
            "ca-non-la-border-and-hha-post-acute-shell-clusters-2026",
            "ca-non-safety-municipal-overtime-multipliers-ladwp-lawa-sf-2025-2026",
            "ca-cdiac-post-ab182-cabs-and-acta-fee-outliers-2020-2026",
            "pacific-clinics-head-start-irs-auto-revocation-drawdowns",
            # Wave 11 additions
            "ca-cy2024-q4xxx-skin-substitute-billion-dollar-surge",
            "ca-socal-independent-labs-87798-pcr-drug-stacking-2024",
            "ca-dmepos-respiratory-trifecta-cgm-and-nemt-outliers-2024",
            "ca-usace-wildfire-debris-contractor-concentration-ecc-2017-2026",
            # Wave 12 additions
            "ca-cdca-navy-bid-rigging-wright-aragon-2026",
            "ca-cdca-usps-letter-carrier-treasury-edd-theft-2025",
            "ca-cdca-ndca-sba-ppp-rrf-eidl-convictions-2024-2025",
            "ca-cdca-edca-edd-ui-fraud-convictions-2025-2026",
            "csa-i2024-1-dhcs-check-loss-and-state-hiring-fraud-ring",
            "ca-fppc-lacfd-public-funds-campaign-wave-2025-2026",
            "ca-fppc-revolving-door-and-straw-donor-jimenez-north-star-treisman-2024-2026",
        ],
        "corruption": [
            "CA-CORR-HIST-03",
            "CA-CORR-HIST-05",
            # Phase 5 additions
            "CA-CORR-EDU-01",
            "CA-CORR-13",
            "CA-CORR-14",
            "CA-CORR-15",
            # Phase 6 additions
            "CA-CORR-CAN-02",
            "CA-CORR-CAN-03",
            "CA-CORR-LOC-01",
            "CA-CORR-LOC-02",
            "CA-CORR-LOC-03",
            "CA-CORR-LOC-04",
            # Phase 7 additions
            "CA-CORR-PORT-01",
            "CA-CORR-BAR-01",
            "CA-CORR-EDU-04",
            # Wave 8 additions
            "CA-CORR-JUST-01",
            "CA-CORR-JUST-03",
            "CA-CORR-JUST-05",
            # Wave 9 additions
            "CA-CORR-W9-01",
            # Wave 12 additions
            "CA-CORR-W12-DOJ-02",
            "CA-CORR-W12-DOJ-04",
            "CA-FPPC-05",
            "CA-FPPC-08",
        ],
    },
    "san-francisco": {
        "cases": [
            "ca-bay-bridge-eastern-span-overrun",
            "sf-transbay-salesforce-transit-center-overruns",
            # Phase 5 additions
            "alum-rock-uesd-del-terra-bond-contracting",
            "ca-dds-regional-centers-behavioral-health-telehealth",
            "caltrans-federal-bid-rigging-bribery-conspiracy",
            # Phase 6 additions
            "cpuc-ratepayer-solar-sgip-rate-oversight",
            "vta-bart-silicon-valley-phase2-and-oig",
            "ca-lihtc-affordable-housing-cost-escalation",
            "ca-local-housing-authority-hud-oig-audits-fraud",
            # Phase 7 additions
            "caltrain-electrification-pcep-overruns",
            "state-bar-ca-girardi-regulatory-failure",
            "sf-dbi-permit-bribery-ring",
            "santa-clara-sheriff-ccw-bribery",
            # Wave 8 additions
            "smcccd-galatolo-nunez-corruption-and-settlement",
            "pge-san-bruno-pipeline-felonies-cpuc-penalty",
            "sfmta-central-subway-overruns",
            "ca-airport-revenue-diversion-dot-oig",
            # Wave 9 additions
            "ca-behavioral-health-nonprofit-insolvency-oversight",
            "ca-county-grand-jury-special-district-governance-failures-2024-2026",
            # Wave 10 additions
            "ca-non-safety-municipal-overtime-multipliers-ladwp-lawa-sf-2025-2026",
            "ca-public-retirement-9yr-chronic-adc-deficiency-ucrp-jrs-ggt",
            "ca-rural-counties-and-transit-fy25-opeb-pension-inversion",
            # Wave 11 additions
            "ca-ctcac-lihtc-million-dollar-units-and-fee-concentration-2024-2026",
            "ca-usace-wildfire-debris-contractor-concentration-ecc-2017-2026",
            # Wave 12 additions
            "ca-edca-va-four-corners-health-luke-fraud-2026",
            "ca-ndca-bay-area-fha-hud-55m-mortgage-ring-2024",
            "ca-cdca-ndca-sba-ppp-rrf-eidl-convictions-2024-2025",
            "ca-sf-dhr-workers-comp-ellicott-ghost-vendor-2019-2026",
            "ca-fppc-sonoma-cloverdale-bagby-and-calfire-anderson-1090-2024-2026",
            "ca-fppc-education-officials-self-dealing-littrell-jaramillo-2024-2026",
        ],
        "corruption": [
            "CA-CORR-HIST-02",
            "CA-CORR-16",
            # Phase 7 additions
            "CA-CORR-MUNI-01",
            "CA-CORR-MUNI-02",
            # Wave 8 additions
            "CA-CORR-EDU-05",
            "CA-CORR-EN-02",
            "CA-CORR-TRANS-02",
            # Wave 12 additions
            "CA-CORR-W12-DOJ-06",
            "CA-CORR-W12-OAG-01",
            "CA-FPPC-06",
            "CA-FPPC-07",
        ],
    },
    "alameda-east-bay": {
        "cases": [
            "ca-bay-bridge-eastern-span-overrun",
            "ca-ucop-175m-undisclosed-reserves-2017",
            # Phase 5 additions
            "ca-charter-authorizer-blindspot-tvlc-oxford-prep",
            "wccusd-1-6b-school-bond-forensic-audit",
            "caltrans-federal-bid-rigging-bribery-conspiracy",
            # Phase 6 additions
            "ca-rda-dissolution-asset-clawbacks",
            "vta-bart-silicon-valley-phase2-and-oig",
            # Phase 7 additions
            "ca-seaport-executive-corruption-and-oversight",
            "uc-admissions-favoritism-audit-varsity-blues",
            "ca-foster-care-strtp-dcfs-contracting-audits",
            "ca-municipal-bankruptcies-stockton-sb-vallejo",
            # Wave 8 additions
            "ca-k12-state-emergency-bailout-receiverships",
            "dc-solar-billion-dollar-clean-energy-ponzi",
            "bart-retail-and-port-contractor-federal-fraud",
            "antioch-pittsburg-police-wire-fraud-civil-rights-ring",
            # Wave 9 additions
            "ca-kaiser-permanente-556m-ma-fca-2026",
            "ca-passthrough-conduit-hypergrowth-obligation-gap",
            # Wave 10 additions
            "ca-483-cities-fy25-retirement-inversion-csa-blindspot",
            "ca-rural-counties-and-transit-fy25-opeb-pension-inversion",
            # Wave 11 additions
            "ca-ctcac-lihtc-million-dollar-units-and-fee-concentration-2024-2026",
            # Wave 12 additions
            "ca-ndca-oakland-snap-trafficking-hassan-jury-2022",
            "ca-edca-va-four-corners-health-luke-fraud-2026",
            "ca-contracosta-confire-battalion-chief-manzo-payroll-2014-2024",
        ],
        "corruption": [
            "CA-CORR-16",
            # Wave 8 additions
            "CA-CORR-EN-01",
            "CA-CORR-TRANS-02",
            "CA-CORR-JUST-02",
            # Wave 12 additions
            "CA-CORR-W12-DOJ-05",
            "CA-CORR-W12-OAG-08",
        ],
    },
    "orange-county": {
        "cases": [
            "pacific-hospital-operation-spinal-cap",
            # Phase 5 additions
            "ca-charter-authorizer-blindspot-tvlc-oxford-prep",
            "ca-drug-medi-cal-rehab-riviera-fraud",
            "ca-compounding-pharmacy-tricare-kickback-rings",
            "riverside-heidary-workers-comp-lien-mill-fraud",
            "ocpa-cca-governance-procurement-audit",
            # Phase 6 additions
            "ca-county-sheriff-inmate-welfare-fund-telecom-audits",
            # Phase 7 additions
            "ca-wic-snap-retailer-nutrition-fraud",
            "oc-sheriff-carona-sd-strippergate-bribery",
            # Wave 8 additions
            "songs-san-onofre-ex-parte-settlement-scandal",
            "octa-oc-streetcar-overruns-grand-jury",
            # Wave 9 additions
            "ca-county-grand-jury-special-district-governance-failures-2024-2026",
            # Wave 12 additions
            "ca-cdca-usps-letter-carrier-treasury-edd-theft-2025",
            "ca-cdca-edca-edd-ui-fraud-convictions-2025-2026",
            "ca-fppc-ogulnick-santa-ana-developer-laundering-2025",
        ],
        "corruption": [
            "CA-CORR-EDU-02",
            # Phase 7 additions
            "CA-CORR-MUNI-04",
            # Wave 12 additions
            "CA-FPPC-04",
        ],
    },
    "san-diego": {
        "cases": [
            "ca-school-bond-pay-to-play-sweetwater-centinela",
            "sd-municipal-pension-crisis-enron-by-the-sea",
            # Phase 5 additions
            "ca-school-capital-appreciation-bonds-poway-cabs",
            "ca-compounding-pharmacy-tricare-kickback-rings",
            "ca-dds-regional-centers-behavioral-health-telehealth",
            # Phase 6 additions
            "cpuc-ratepayer-solar-sgip-rate-oversight",
            "ca-county-sheriff-inmate-welfare-fund-telecom-audits",
            # Phase 7 additions
            "uc-admissions-favoritism-audit-varsity-blues",
            "ca-subsidized-child-care-fraud-oversight",
            "oc-sheriff-carona-sd-strippergate-bribery",
            # Wave 8 additions
            "songs-san-onofre-ex-parte-settlement-scandal",
            # Wave 9 additions
            "borrego-health-fqhc-medi-cal-collapse",
            "sd-workforce-partnership-leverage-exec-comp",
            "ca-behavioral-health-nonprofit-insolvency-oversight",
            # Wave 10 additions
            "ca-rural-counties-and-transit-fy25-opeb-pension-inversion",
            # Wave 11 additions
            "ca-dmepos-respiratory-trifecta-cgm-and-nemt-outliers-2024",
            "ca-ctcac-lihtc-million-dollar-units-and-fee-concentration-2024-2026",
            # Wave 12 additions
            "ca-sdca-niwc-navy-sba8a-bribery-ring-2026",
            "edd-insider-bribery-and-repeat-offender-ui-fraud-convictions",
            "ca-sd-da-chula-vista-andrea-cardenas-ppp-edd-2020-2024",
        ],
        "corruption": [
            "CA-CORR-HIST-04",
            "CA-CORR-HIST-08",
            # Phase 7 additions
            "CA-CORR-MUNI-05",
            # Wave 8 additions
            "CA-CORR-EDU-06",
            # Wave 12 additions
            "CA-CORR-W12-DOJ-01",
            "CA-CORR-W12-CSA-02",
            "CA-CORR-W12-OAG-06",
        ],
    },
    "sacramento-capitol": {
        "cases": [
            "ca-energy-crisis-2000-2001",
            "ca-oracle-nobid-software-scandal-2001",
            "ca-state-parks-54m-hidden-surplus-2012",
            "ca-dca-breeze-and-child-welfare-it-overruns",
            "ca-ucop-175m-undisclosed-reserves-2017",
            # Phase 5 additions
            "highlands-community-charter-180m-state-audit-2025",
            "ca-middle-mile-broadband-cost-escalation",
            "caltrans-federal-bid-rigging-bribery-conspiracy",
            # Phase 6 additions
            "cal-fire-wildfire-prevention-fuel-break-overstatement",
            "carb-ggrf-zev-emissions-overstatement-audit",
            "swrcb-safer-drinking-water-dwr-drought-grants",
            "ca-csd-weatherization-recovery-grant-stalls",
            "ca-rda-dissolution-asset-clawbacks",
            "ca-county-sheriff-inmate-welfare-fund-telecom-audits",
            "ca-lihtc-affordable-housing-cost-escalation",
            # Phase 7 additions
            "ca-boe-sales-tax-misallocation-collapse",
            "ca-dmv-cdl-bribery-and-oversight-failures",
            "ca-enterprise-zones-tax-credit-waste-abolition",
            "calvet-veterans-homes-and-west-la-va-land-use",
            "edd-sdi-doctor-impersonation-fraud-wave",
            "ca-subsidized-child-care-fraud-oversight",
            "ca-dsh-cchcs-registry-staffing-ist-waitlist",
            # Wave 8 additions
            "ca-ucpath-payroll-it-overrun",
            "ca-lcff-supplemental-concentration-oversight-gap",
            "ca-calbright-college-startup-outcomes-audit",
            "ca-k12-inc-cava-virtual-charter-settlement",
            "cpuc-energy-efficiency-portfolio-oversight-2025",
            "oeis-cpuc-wildfire-grid-safety-certifications-audit",
            "hcd-housing-bond-monitoring-csa-2018-037",
            "caltrans-sb1-deferred-maintenance-oversight",
            # Wave 9 additions
            "dhcs-mfcu-overpayments-and-otp-oig-2026",
            "ca-bhcip-prop1-behavioral-health-targeting-lag-2026",
            "ca-stalled-grant-pipelines-broadband-water-calaim-2026",
            "ca-special-districts-sco-chronic-nonfiling-and-overhead-blindspot",
            "ca-dgs-ncb-sole-source-concentration-2018-2026",
            "ca-quest-labcorp-medi-cal-fca-2011",
            "ca-bp-energy-dgs-natural-gas-fca-2018",
            "ca-office-depot-schools-procurement-fca-2015",
            "ca-dvbe-program-concentration-oversight-gap",
            # Wave 10 additions
            "ca-483-cities-fy25-retirement-inversion-csa-blindspot",
            "ca-public-retirement-9yr-chronic-adc-deficiency-ucrp-jrs-ggt",
            "ca-scprs-sbdvbe-threshold-bunching-split-pos",
            "ca-cdiac-k12-school-bond-issuance-fee-extraction-2020-2026",
            # Wave 11 additions
            "ca-fema-pa-closeout-bottleneck-calrecycle-2017-2026",
            "ca-federal-mitigation-housing-bottleneck-hmgp-cdbgdr-2017-2026",
            "ca-fema-catz-management-cost-concentration-caloes-2017-2026",
            # Wave 12 additions
            "ca-cdca-edca-edd-ui-fraud-convictions-2025-2026",
            "cdph-office-of-aids-shell-company-invoice-kickback-ring",
            "edd-ui-branch-unused-mobile-devices-csa-i2025-1",
            "caltrans-forfeited-salary-advances-csa-i2021-1",
            "csa-i2024-1-dhcs-check-loss-and-state-hiring-fraud-ring",
            "csa-i2025-1-i2026-1-payroll-leave-calcard-and-procurement-violations",
            "ca-oag-calpers-najera-villanueva-retiree-theft-2017-2023",
            "ca-oag-caltrans-ada-bribery-alex-morales-2010-2021",
            "ca-fppc-ben-meng-calpers-blackstone-conflict-2024",
            "ca-fppc-prov39-john-kruger-recall-laundering-2026",
        ],
        "corruption": [
            "CA-CORR-HIST-01",
            "CA-CORR-HIST-02",
            "CA-CORR-HIST-03",
            "CA-CORR-16",
            # Phase 7 additions
            "CA-CORR-DMV-01",
            "CA-CORR-WELF-01",
            # Wave 8 additions
            "CA-CORR-EN-01",
            # Wave 12 additions
            "CA-CORR-W12-CSA-01",
            "CA-CORR-W12-OAG-04",
            "CA-CORR-W12-OAG-07",
            "CA-FPPC-02",
            "CA-FPPC-03",
        ],
    },
    "central-valley": {
        "cases": [
            "ca-oroville-dam-spillway-failure-2017",
            # Phase 5 additions
            "ca-charter-authorizer-blindspot-tvlc-oxford-prep",
            "westlands-water-district-sec-enron-accounting-fraud",
            # Phase 6 additions
            "swrcb-safer-drinking-water-dwr-drought-grants",
            # Phase 7 additions
            "ca-dmv-cdl-bribery-and-oversight-failures",
            "ca-dsh-cchcs-registry-staffing-ist-waitlist",
            "ca-municipal-bankruptcies-stockton-sb-vallejo",
            # Wave 8 additions
            "calgem-orphan-idle-oil-well-bonding-deficit",
            "caltrans-district10-clint-gregory-fraud",
            "tulare-inyo-healthcare-district-hcca-corruption",
            # Wave 9 additions
            "panoche-water-district-federal-water-theft-fraud",
            "fresno-eoc-reserve-depletion-governance-audit",
            "ca-special-districts-sco-chronic-nonfiling-and-overhead-blindspot",
            # Wave 10 additions
            "ca-rural-counties-and-transit-fy25-opeb-pension-inversion",
            "ca-wildfire-micro-conduits-zero-payroll-insolvency",
            # Wave 11 additions
            "ca-cy2024-q4xxx-skin-substitute-billion-dollar-surge",
            "ca-swrcb-safer-failing-water-funding-gap-and-cliff-2019-2026",
            "ca-fema-pa-closeout-bottleneck-calrecycle-2017-2026",
            # Wave 12 additions
            "ca-edca-va-four-corners-health-luke-fraud-2026",
            "cdcr-correctional-officer-and-lieutenant-contraband-bribery-convictions",
            "ca-fppc-lacfd-public-funds-campaign-wave-2025-2026",
            "ca-fppc-revolving-door-and-straw-donor-jimenez-north-star-treisman-2024-2026",
        ],
        "corruption": [
            "CA-CORR-EDU-03",
            # Phase 7 additions
            "CA-CORR-DMV-01",
            "CA-CORR-DMV-02",
            "CA-CORR-WELF-02",
            # Wave 8 additions
            "CA-CORR-TRANS-01",
            "CA-CORR-JUST-04",
            # Wave 9 additions
            "CA-CORR-SD-01",
            # Wave 12 additions
            "CA-CORR-W12-DOJ-03",
            "CA-CORR-W12-CSA-03",
        ],
    },
    "inland-empire-statewide": {
        "cases": [
            "city-of-beaumont-municipal-embezzlement",
            "ca-oroville-dam-spillway-failure-2017",
            "ca-energy-crisis-2000-2001",
            # Phase 5 additions
            "ca-school-capital-appreciation-bonds-poway-cabs",
            "ca-charter-authorizer-blindspot-tvlc-oxford-prep",
            "ca-drug-medi-cal-rehab-riviera-fraud",
            "riverside-heidary-workers-comp-lien-mill-fraud",
            "ca-middle-mile-broadband-cost-escalation",
            "ca-dds-regional-centers-behavioral-health-telehealth",
            # Phase 6 additions
            "ca-local-cannabis-licensing-bribery-wave",
            "cal-fire-wildfire-prevention-fuel-break-overstatement",
            "carb-ggrf-zev-emissions-overstatement-audit",
            "cpuc-ratepayer-solar-sgip-rate-oversight",
            "swrcb-safer-drinking-water-dwr-drought-grants",
            "ca-csd-weatherization-recovery-grant-stalls",
            "ca-rda-dissolution-asset-clawbacks",
            "ca-lihtc-affordable-housing-cost-escalation",
            # Phase 7 additions
            "ca-boe-sales-tax-misallocation-collapse",
            "csu-1-5b-undisclosed-reserves-and-oversight-audits",
            "ca-enterprise-zones-tax-credit-waste-abolition",
            "edd-sdi-doctor-impersonation-fraud-wave",
            "ca-dsh-cchcs-registry-staffing-ist-waitlist",
            "palm-springs-pougnet-developer-bribery",
            "ca-municipal-bankruptcies-stockton-sb-vallejo",
            "slo-county-hill-dayspring-cannabis-bribery",
            # Wave 8 additions
            "ca-ucpath-payroll-it-overrun",
            "ca-lcff-supplemental-concentration-oversight-gap",
            "ca-calbright-college-startup-outcomes-audit",
            "ca-k12-inc-cava-virtual-charter-settlement",
            "ca-k12-state-emergency-bailout-receiverships",
            "cpuc-energy-efficiency-portfolio-oversight-2025",
            "calgem-orphan-idle-oil-well-bonding-deficit",
            "oeis-cpuc-wildfire-grid-safety-certifications-audit",
            "hcd-housing-bond-monitoring-csa-2018-037",
            "caltrans-sb1-deferred-maintenance-oversight",
            "tulare-inyo-healthcare-district-hcca-corruption",
            # Wave 9 additions
            "palo-verde-healthcare-district-chapter9-bankruptcy-dhlp",
            "west-valley-water-district-sco-internal-controls-audit",
            "ca-stalled-grant-pipelines-broadband-water-calaim-2026",
            "ca-passthrough-conduit-hypergrowth-obligation-gap",
            "ca-dgs-ncb-sole-source-concentration-2018-2026",
            # Wave 10 additions
            "ca-oig-2026-hospice-exclusion-surge-and-vanishing-wave",
            "ca-non-la-border-and-hha-post-acute-shell-clusters-2026",
            "ca-temecula-medical-supplies-dme-oig-exclusion-2026",
            "marsell-wellness-center-orr-zero-990-blindspot",
            "ca-cdiac-post-ab182-cabs-and-acta-fee-outliers-2020-2026",
            "ca-marine-sanctuary-foundation-noaa-71m-exec-pay-spike",
            # Wave 11 additions
            "ca-cy2024-q4xxx-skin-substitute-billion-dollar-surge",
            "ca-socal-independent-labs-87798-pcr-drug-stacking-2024",
            "ca-ctcac-lihtc-million-dollar-units-and-fee-concentration-2024-2026",
            "ca-swrcb-safer-failing-water-funding-gap-and-cliff-2019-2026",
            "ca-fema-pa-closeout-bottleneck-calrecycle-2017-2026",
            "ca-federal-mitigation-housing-bottleneck-hmgp-cdbgdr-2017-2026",
            "ca-fema-catz-management-cost-concentration-caloes-2017-2026",
            "ca-usace-wildfire-debris-contractor-concentration-ecc-2017-2026",
            # Wave 12 additions
            "edd-insider-bribery-and-repeat-offender-ui-fraud-convictions",
            "cdcr-correctional-officer-and-lieutenant-contraband-bribery-convictions",
            "edd-ui-branch-unused-mobile-devices-csa-i2025-1",
            "caltrans-forfeited-salary-advances-csa-i2021-1",
            "csa-i2024-1-dhcs-check-loss-and-state-hiring-fraud-ring",
            "csa-i2025-1-i2026-1-payroll-leave-calcard-and-procurement-violations",
            "ca-oag-dmfea-inland-empire-hospice-canales-2013-2025",
            "ca-slo-county-it-supervisor-hibble-pcard-pc424-2017-2026",
            "ca-monterey-da-cckf-lolita-garcia-sarc-schools-2013-2020",
            "ca-fppc-lacfd-public-funds-campaign-wave-2025-2026",
            "ca-fppc-education-officials-self-dealing-littrell-jaramillo-2024-2026",
        ],
        "corruption": [
            "CA-CORR-HIST-06",
            "CA-CORR-HIST-07",
            # Phase 6 additions
            "CA-CORR-CAN-01",
            # Phase 7 additions
            "CA-CORR-MUNI-03",
            "CA-CORR-MUNI-06",
            # Wave 12 additions
            "CA-CORR-W12-OAG-02",
            "CA-CORR-W12-OAG-03",
            "CA-CORR-W12-OAG-05",
        ],
    },
}


def build_regions(county_data: dict[str, Any]) -> list[dict[str, Any]]:
    """Build normalized 8-region California regional audit array with computed case & corruption counts (incl. Phase 4–7 links)."""
    regions: list[dict[str, Any]] = []
    for raw in county_data["regions"]:
        rid = raw["id"].strip()
        linked_cases = [cid.strip() for cid in raw.get("linked_case_ids", [])]
        linked_corr = [cid.strip() for cid in raw.get("linked_corruption_ids", [])]
        enrich = REGION_HIST_ENRICH.get(rid, {})
        for cid in enrich.get("cases", []):
            if cid not in linked_cases:
                linked_cases.append(cid)
        for corid in enrich.get("corruption", []):
            if corid not in linked_corr:
                linked_corr.append(corid)
        regions.append(
            {
                "id": rid,
                "name": raw["name"].strip(),
                "short_name": raw["short_name"].strip(),
                "counties": [c.strip() for c in raw.get("counties", [])],
                "population_note": raw["population_note"].strip(),
                "local_budget_note": raw["local_budget_note"].strip(),
                "headline_finding": raw["headline_finding"].strip(),
                "exposure_summary": raw["exposure_summary"].strip(),
                "top_taxonomy_id": raw["top_taxonomy_id"].strip(),
                "linked_case_ids": linked_cases,
                "linked_corruption_ids": linked_corr,
                "case_count": len(linked_cases),
                "corruption_count": len(linked_corr),
                "key_entities": [e.strip() for e in raw.get("key_entities", [])],
                "sources": dedup_sources(raw.get("sources", [])),
            }
        )
    return regions


def build_sankey_views(budget_data: dict[str, Any]) -> dict[str, Any]:
    """
    Constructs 4 mathematically clean, flow-conserved 3-column Sankey views:
    - overview: FY 2026-27 enacted budget -> fund -> expenditure character (DOF Chart B/F)
    - fraud: Verified Fraud & Improper Payments ($27.3B baseline floor) -> Classification -> Recovery/Destination
    - waste: Unverified Spending, Overruns & Scrapped Projects ($53.3B cash/baseline) -> Audit Finding -> Recipients
    - politics: Legal Political Money vs. Criminal Corruption ($3.33B) -> Channel -> Policy/Budget Arena

    Every col 0 node's value_m == sum(outgoing links).
    Every col 1 node's value_m == sum(incoming links) == sum(outgoing links).
    Every col 2 node's value_m == sum(incoming links).
    """
    # Chart B/F are expenditure classifications, not a trace of particular taxes,
    # recipients, or audited risk pools. Keep those separate from this budget denominator.
    source = budget_data["enacted_2026_27_dof"]
    matrix = source["fund_by_character_millions"]
    fund_totals = source["fund_totals_millions"]
    character_totals = source["character_totals_millions"]
    exact = lambda values: sum(Decimal(str(v)) for v in values)
    assert exact(fund_totals.values()) == Decimal(str(source["all_funds_total_millions"]))
    assert exact(fund_totals[f] for f in ("general", "special", "bond")) == Decimal(str(source["state_total_millions"]))
    for fund, row in matrix.items():
        assert exact(row.values()) == Decimal(str(fund_totals[fund]))
    for character, total in character_totals.items():
        assert exact(row[character] for row in matrix.values()) == Decimal(str(total))

    funds = {"general": ("General Fund", "cobalt"), "special": ("Special Funds", "teal"),
             "bond": ("Bond Funds", "ochre"), "federal": ("Federal Funds", "amber")}
    characters = {"operations": ("State Operations", "cobalt"),
                  "assistance": ("Local Assistance", "teal"), "capital": ("Capital Outlay", "ochre"),
                  "not_classified": ("Not Classified", "slate")}
    def display(value):
        return f"${value / 1000:,.1f}B" if value >= 1000 else f"${value:,.1f}M"

    def node(id_, col, label, value, color, description):
        return {"id": id_, "col": col, "label": label, "sublabel": "DOF July 2026",
                "value_m": value, "display_value": display(value), "color_key": color,
                "description": description, "case_ids": []}

    def link(src, dst, label, value, note):
        return {"source": src, "target": dst, "label": label, "value_m": value,
                "display_value": display(value), "note": note, "taxonomy_id": "legal_political",
                "case_ids": []}

    total = source["all_funds_total_millions"]
    nodes = [node("ov_total", 0, "All Funds", total, "teal",
                  "California FY 2026–27 enacted expenditures, DOF Chart B, p. 2.")]
    links = []
    for fund, (label, color) in funds.items():
        value = fund_totals[fund]
        nodes.append(node("ov_" + fund, 1, label, value, color, "Fund total, DOF Chart B, p. 2."))
        links.append(link("ov_total", "ov_" + fund, "All Funds → " + label, value,
                          "Source: DOF July 2026 Chart B, p. 2."))
    for character, (label, color) in characters.items():
        value = character_totals[character]
        if not value:
            continue
        nodes.append(node("ov_" + character, 2, label, value, color,
                          "Expenditure character, DOF Chart F, p. 9; not a finding of waste or fraud."))
    for fund, row in matrix.items():
        for character, value in row.items():
            if value:
                links.append(link("ov_" + fund, "ov_" + character,
                                  funds[fund][0] + " → " + characters[character][0], value,
                                  "Directly reported expenditure classification: DOF July 2026 Chart F, p. 9."))
    overview = {
        "id": "overview",
        "title": f"California's {display(total)} Enacted All-Funds Budget",
        "subtitle": "FY 2026–27: All Funds → Fund Type → Expenditure Character",
        "unit_note": "Values in $M, displayed to rounded billions or millions. Source: California DOF July 2026 Charts B (p. 2) and F (p. 9). Budget estimates, not actual payments or traced tax receipts. The other views describe separate audit evidence, not subdivisions of this budget.",
        "columns": ["Enacted Budget", "Fund Type", "Expenditure Character"],
        "nodes": nodes, "links": links,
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


CORRUPTION_HIST_ERA_MAP: dict[str, str] = {
    "CA-CORR-HIST-01": "2010–2017",
    "CA-CORR-HIST-02": "2010–2017",
    "CA-CORR-HIST-03": "2010–2017",
    "CA-CORR-HIST-04": "2000–2009",
    "CA-CORR-HIST-05": "2010–2017",
    "CA-CORR-HIST-06": "2010–2017",
    "CA-CORR-HIST-07": "2010–2017",
    "CA-CORR-HIST-08": "2010–2017",
}


PHASE5_CORRUPTION_PARTY_MAP: dict[str, str] = {
    "CA-CORR-EDU-01": "Nonpartisan / Charter Nonprofit Executive",
    "CA-CORR-EDU-02": "Nonpartisan / Appointed",
    "CA-CORR-EDU-03": "Nonpartisan / Appointed",
    "CA-CORR-13": "Nonpartisan / Appointed",
    "CA-CORR-14": "Nonpartisan / Appointed",
    "CA-CORR-15": "Nonpartisan / Appointed & Outside Counsel",
    "CA-CORR-16": "Nonpartisan / Civil Service & Private Contractors",
}


def build_politics(
    pol_data: dict[str, Any],
    campaigns_data: dict[str, Any],
    hist_fraud_data: dict[str, Any],
    p5_edu_data: dict[str, Any],
    p5_infra_data: dict[str, Any],
    p6_climate_data: dict[str, Any],
    p6_local_data: dict[str, Any],
    p7_ports_data: dict[str, Any],
    p7_uni_data: dict[str, Any],
    p7_welf_data: dict[str, Any],
    p7_muni_data: dict[str, Any],
    w8_k12_data: dict[str, Any],
    w8_energy_data: dict[str, Any],
    w8_transit_data: dict[str, Any],
    w8_justice_data: dict[str, Any],
    w9_grants_data: dict[str, Any],
    w9_sd_data: dict[str, Any],
    w9_nonprofit_data: dict[str, Any],
    w9_proc_data: dict[str, Any],
    w12_doj_data: dict[str, Any],
    w12_csa_data: dict[str, Any],
    w12_oag_data: dict[str, Any],
    w12_fppc_data: dict[str, Any],
    w13_e00_data: dict[str, Any],
    w13_e10_data: dict[str, Any],
    w13_mt_data: dict[str, Any],
    w13_hb_data: dict[str, Any],
    w14_off_data: dict[str, Any],
    w14_bnd_data: dict[str, Any],
    w15_rev_data: dict[str, Any],
    w15_sd_data: dict[str, Any],
    w15_it_data: dict[str, Any],
    w15_pen_data: dict[str, Any],
) -> dict[str, Any]:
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
                "era": "2018–2026",
                "summary": raw["summary"].strip(),
                "money_flow": raw["money_flow"].strip(),
                "sources": dedup_sources(raw.get("sources", [])),
            }
        )

    # Merge Phase 4 historical 2000–2017 bipartisan corruption cases (8 cases -> 21 total)
    for raw in hist_fraud_data.get("new_corruption_cases", []):
        cid = raw["id"].strip()
        corruption_cases.append(
            {
                "id": cid,
                "name": raw["name"].strip(),
                "role": raw["role"].strip(),
                "party": raw["party"].strip(),
                "jurisdiction": raw["jurisdiction"].strip(),
                "status_bucket": raw["status_bucket"].strip(),
                "legal_status": raw["legal_status"].strip(),
                "amount_usd": raw["amount_usd"],
                "amount_display": raw["amount_display"].strip(),
                "date": raw["date"].strip(),
                "era": CORRUPTION_HIST_ERA_MAP[cid],
                "summary": raw["summary"].strip(),
                "money_flow": raw["money_flow"].strip(),
                "sources": dedup_sources(raw.get("sources", [])),
            }
        )

    # Merge Phase 5 verified federal corruption convictions (7 cases -> 28 total)
    for raw in list(p5_edu_data.get("new_corruption_cases", [])) + list(p5_infra_data.get("new_corruption_cases", [])):
        cid = raw["id"].strip()
        norm_party = PHASE5_CORRUPTION_PARTY_MAP.get(cid, "Nonpartisan / Appointed")
        corruption_cases.append(
            {
                "id": cid,
                "name": raw["name"].strip(),
                "role": raw["role"].strip(),
                "party": norm_party,
                "jurisdiction": raw["jurisdiction"].strip(),
                "status_bucket": raw["status_bucket"].strip(),
                "legal_status": raw["legal_status"].strip(),
                "amount_usd": raw["amount_usd"],
                "amount_display": raw["amount_display"].strip(),
                "date": raw["date"].strip(),
                "era": raw["era"].strip(),
                "summary": raw["summary"].strip(),
                "money_flow": raw["money_flow"].strip(),
                "sources": dedup_sources(raw.get("sources", [])),
            }
        )

    # Merge Phase 6 verified federal corruption convictions (7 cases -> 35 total)
    for raw in list(p6_climate_data.get("new_corruption_cases", [])) + list(p6_local_data.get("new_corruption_cases", [])):
        cid = raw["id"].strip()
        corruption_cases.append(
            {
                "id": cid,
                "name": raw["name"].strip(),
                "role": raw["role"].strip(),
                "party": raw["party"].strip(),
                "jurisdiction": raw["jurisdiction"].strip(),
                "status_bucket": raw["status_bucket"].strip(),
                "legal_status": raw["legal_status"].strip(),
                "amount_usd": raw["amount_usd"],
                "amount_display": raw["amount_display"].strip(),
                "date": raw["date"].strip(),
                "era": raw["era"].strip(),
                "summary": raw["summary"].strip(),
                "money_flow": raw["money_flow"].strip(),
                "sources": dedup_sources(raw.get("sources", [])),
            }
        )

    # Merge Phase 7 verified corruption convictions & guilty pleas (13 cases -> 48 total)
    for raw in (
        list(p7_ports_data.get("new_corruption_cases", []))
        + list(p7_uni_data.get("new_corruption_cases", []))
        + list(p7_welf_data.get("new_corruption_cases", []))
        + list(p7_muni_data.get("new_corruption_cases", []))
    ):
        cid = raw["id"].strip()
        party = re.sub(r"^Nonpartisan \((.+)\)$", r"Nonpartisan / \1", raw["party"].strip())
        corruption_cases.append(
            {
                "id": cid,
                "name": raw["name"].strip(),
                "role": raw["role"].strip(),
                "party": party,
                "jurisdiction": raw["jurisdiction"].strip(),
                "status_bucket": raw["status_bucket"].strip(),
                "legal_status": raw["legal_status"].strip(),
                "amount_usd": raw["amount_usd"],
                "amount_display": raw["amount_display"].strip(),
                "date": raw["date"].strip(),
                "era": raw["era"].strip(),
                "summary": raw["summary"].strip(),
                "money_flow": raw["money_flow"].strip(),
                "sources": dedup_sources(raw.get("sources", [])),
            }
        )

    # Merge Wave 8, Wave 9 & Wave 12 verified corruption/enforcement cases with strict ID & normalized-name deduplication (11 + 2 + 24 cases -> 85 total)
    seen_corr_ids = {c["id"] for c in corruption_cases}
    seen_corr_names = {normalize_text_key(c["name"]) for c in corruption_cases}
    for raw in (
        list(w8_k12_data.get("new_corruption_cases", []))
        + list(w8_energy_data.get("new_corruption_cases", []))
        + list(w8_transit_data.get("new_corruption_cases", []))
        + list(w8_justice_data.get("new_corruption_cases", []))
        + list(w9_grants_data.get("new_corruption_cases", []))
        + list(w9_sd_data.get("new_corruption_cases", []))
        + list(w9_nonprofit_data.get("new_corruption_cases", []))
        + list(w9_proc_data.get("new_corruption_cases", []))
        + list(w12_doj_data.get("new_corruption_cases", []))
        + list(w12_csa_data.get("new_corruption_cases", []))
        + list(w12_oag_data.get("new_corruption_cases", []))
        + list(w12_fppc_data.get("new_corruption_cases", []))
        + list(w13_e00_data.get("new_corruption_cases", []))
        + list(w13_e10_data.get("new_corruption_cases", []))
        + list(w13_mt_data.get("new_corruption_cases", []))
        + list(w13_hb_data.get("new_corruption_cases", []))
        + list(w14_off_data.get("new_corruption_cases", []))
        + list(w14_bnd_data.get("new_corruption_cases", []))
        + list(w15_rev_data.get("new_corruption_cases", []))
        + list(w15_sd_data.get("new_corruption_cases", []))
        + list(w15_it_data.get("new_corruption_cases", []))
        + list(w15_pen_data.get("new_corruption_cases", []))
    ):
        cid = raw["id"].strip()
        cname = raw["name"].strip()
        nkey = normalize_text_key(cname)
        if cid in seen_corr_ids or nkey in seen_corr_names:
            continue
        seen_corr_ids.add(cid)
        seen_corr_names.add(nkey)
        party = re.sub(r"^Nonpartisan \((.+)\)$", r"Nonpartisan / \1", raw["party"].strip())
        era = raw["era"].strip()
        if era == "2010–2023":
            era = "2010–2017"
        elif era not in VALID_ERAS:
            era = "2018–2026"
        raw_bucket = raw["status_bucket"].strip()
        if raw_bucket.startswith("Civil Fraud Settlement"):
            raw_bucket = "Civil Fraud Settlement"
        elif raw_bucket.startswith("Guilty Plea"):
            raw_bucket = "Guilty Plea"
        if cid.startswith("CA-FPPC-"):
            assert raw_bucket == "FPPC Civil Fine", (
                f"FPPC civil stipulation {cid} must have status_bucket='FPPC Civil Fine', got {raw_bucket!r}"
            )
        corruption_cases.append(
            {
                "id": cid,
                "name": cname,
                "role": raw["role"].strip(),
                "party": party,
                "jurisdiction": raw["jurisdiction"].strip(),
                "status_bucket": raw_bucket,
                "legal_status": raw["legal_status"].strip(),
                "amount_usd": raw["amount_usd"],
                "amount_display": raw["amount_display"].strip(),
                "date": raw["date"].strip(),
                "era": era,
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

    # --- Phase 2 additions from 05_campaigns_vendors_network.json ---
    election_2026_money = copy.deepcopy(campaigns_data["election_2026_money"])
    for party_row in election_2026_money.get("statewide_and_party_spending", {}).get("party_comparison_2025_2026", []):
        if party_row.get("source_url"):
            party_row["source_url"] = sanitize_url(party_row["source_url"])

    pac_entity_enrich = {
        "pac-caa": "ent-caa",
        "pac-car-crepac": "ent-car",
        "pac-ccpoa": "ent-ccpoa",
    }
    top_pacs_ies = []
    for raw in campaigns_data["top_pacs_ies"]:
        pac = copy.deepcopy(raw)
        pac["source_url"] = sanitize_url(pac["source_url"])
        if pac["id"] in pac_entity_enrich:
            pac["linked_entity_id"] = pac_entity_enrich[pac["id"]]
        top_pacs_ies.append(pac)

    vendor_entity_enrich = {
        "vend-ibm": "ent-ibm",
        "vend-mckinsey": "ent-mckinsey",
        "vend-centene-healthnet": "ent-centene",
        "vend-kaiser": "ent-kaiser",
        "vend-molina": "ent-molina",
    }
    vendor_political_matrix = []
    for raw in campaigns_data["vendor_political_matrix"]:
        vend = copy.deepcopy(raw)
        vend["sources"] = [sanitize_url(u) for u in vend.get("sources", [])]
        if vend["id"] in vendor_entity_enrich:
            vend["linked_entity_id"] = vendor_entity_enrich[vend["id"]]
        # Apply verifier-research (#22) caveat #4 cross-link enrichment
        if vend["id"] == "vend-deloitte":
            if "sandag-transnet-toll-road-audit" not in vend["linked_case_ids"]:
                vend["linked_case_ids"].append("sandag-transnet-toll-road-audit")
            if "SANDAG" not in vend["public_contract_funding"]["primary_agencies"]:
                vend["public_contract_funding"]["primary_agencies"].append("SANDAG")
        elif vend["id"] == "vend-tutor-perini":
            if "la-measure-a-metro-capital-overruns" not in vend["linked_case_ids"]:
                vend["linked_case_ids"].append("la-measure-a-metro-capital-overruns")
        vendor_political_matrix.append(vend)

    return {
        "executive_metrics": pol_data["executive_metrics"],
        "corruption_cases": corruption_cases,
        "top_lobbying_spenders": lobbying,
        "ballot_measure_spending": ballots,
        "behested_payments": behested,
        "recipient_ecosystems": ecosystems,
        "election_2026_money": election_2026_money,
        "top_pacs_ies": top_pacs_ies,
        "vendor_political_matrix": vendor_political_matrix,
    }


# Exact cross-link backfills from hist-verifier (#65) for 9 of the 18 Phase 4 timeline events
TIMELINE_BACKFILLS: dict[str, dict[str, list[str]]] = {
    "tl-2001-12-20-dwr-power-contracts": {
        "cases": ["ca-energy-crisis-2000-2001"],
        "corruption": [],
    },
    "tl-2002-04-16-oracle-ela-audit": {
        "cases": ["ca-oracle-nobid-software-scandal-2001"],
        "corruption": [],
    },
    "tl-2010-09-21-city-of-bell-charges": {
        "cases": ["city-of-bell-compensation-bond-fraud"],
        "corruption": ["CA-CORR-HIST-05"],
    },
    "tl-2013-02-26-parks-hidden-funds": {
        "cases": ["ca-state-parks-54m-hidden-surplus-2012"],
        "corruption": [],
    },
    "tl-2013-09-02-bay-bridge-east-span": {
        "cases": ["ca-bay-bridge-eastern-span-overrun"],
        "corruption": [],
    },
    "tl-2015-12-03-central-basin-audit": {
        "cases": ["central-basin-mwd-governance-audit"],
        "corruption": [],
    },
    "tl-2016-02-24-leland-yee-sentenced": {
        "cases": [],
        "corruption": ["CA-CORR-HIST-02", "CA-CORR-HIST-03"],
    },
    "tl-2016-05-17-beaumont-43m-charges": {
        "cases": ["city-of-beaumont-municipal-embezzlement"],
        "corruption": ["CA-CORR-HIST-06"],
    },
    "tl-2017-02-07-oroville-dam-spillway": {
        "cases": ["ca-oroville-dam-spillway-failure-2017"],
        "corruption": [],
    },
}


def build_timeline_events(
    campaigns_data: dict[str, Any],
    f12_data: dict[str, Any],
    f16_data: dict[str, Any],
    w8_k12_data: dict[str, Any],
    w8_energy_data: dict[str, Any],
    w8_transit_data: dict[str, Any],
    w8_justice_data: dict[str, Any],
    w9_grants_data: dict[str, Any],
    w9_sd_data: dict[str, Any],
    w9_nonprofit_data: dict[str, Any],
    w9_proc_data: dict[str, Any],
    w10_healthcare_data: dict[str, Any],
    w10_payroll_data: dict[str, Any],
    w10_procurement_data: dict[str, Any],
    w10_nonprofit_data: dict[str, Any],
    w11_cms_data: dict[str, Any],
    w11_water_housing_data: dict[str, Any],
    w11_disaster_data: dict[str, Any],
    w12_doj_data: dict[str, Any],
    w12_csa_data: dict[str, Any],
    w12_oag_data: dict[str, Any],
    w12_fppc_data: dict[str, Any],
    w13_e00_data: dict[str, Any],
    w13_e10_data: dict[str, Any],
    w13_mt_data: dict[str, Any],
    w13_hb_data: dict[str, Any],
    w15_ngo_data: dict[str, Any],
    w15_rev_data: dict[str, Any],
    w15_sd_data: dict[str, Any],
    w15_it_data: dict[str, Any],
    w15_pen_data: dict[str, Any],
    w16_timeline_payload: dict[str, Any],
    w17_timeline_payload: dict[str, Any],
    w18_timeline_payload: dict[str, Any],
    w19_timeline_payload: dict[str, Any],
    w20_timeline_payload: dict[str, Any],
    w21_timeline_payload: dict[str, Any],
    w22_timeline_payload: dict[str, Any],
    w23_timeline_payload: dict[str, Any],
    w24_timeline_payload: dict[str, Any],
    w25_timeline_payload: dict[str, Any],
    w26_timeline_payload: dict[str, Any],
    w27_timeline_payload: dict[str, Any],
) -> list[dict[str, Any]]:
    """Build chronologically sorted audit, politics, and accountability timeline (2001–2026)."""
    track_aliases = {
        "reform": "reforms",
        "oversight": "waste",
        "overrun": "waste",
        "audit": "waste",
        "enforcement": "fraud",
        "corruption": "politics",
    }
    events: list[dict[str, Any]] = []
    seen_tl_ids: set[str] = set()
    seen_tl_titles: set[str] = set()
    combined_raw = (
        list(campaigns_data["timeline_events"])
        + list(f12_data.get("new_timeline_events", []))
        + list(f16_data.get("new_timeline_events", []))
        + list(w8_k12_data.get("new_timeline_events", []))
        + list(w8_energy_data.get("new_timeline_events", []))
        + list(w8_transit_data.get("new_timeline_events", []))
        + list(w8_justice_data.get("new_timeline_events", []))
        + list(w9_grants_data.get("new_timeline_events", []))
        + list(w9_sd_data.get("new_timeline_events", []))
        + list(w9_nonprofit_data.get("new_timeline_events", []))
        + list(w9_proc_data.get("new_timeline_events", []))
        + list(w10_healthcare_data.get("new_timeline_events", []))
        + list(w10_payroll_data.get("new_timeline_events", []))
        + list(w10_procurement_data.get("new_timeline_events", []))
        + list(w10_nonprofit_data.get("new_timeline_events", []))
        + list(w11_cms_data.get("new_timeline_events", []))
        + list(w11_water_housing_data.get("new_timeline_events", []))
        + list(w11_disaster_data.get("new_timeline_events", []))
        + list(w12_doj_data.get("new_timeline_events", []))
        + list(w12_csa_data.get("new_timeline_events", []))
        + list(w12_oag_data.get("new_timeline_events", []))
        + list(w12_fppc_data.get("new_timeline_events", []))
        + list(w13_e00_data.get("new_timeline_events", []))
        + list(w13_e10_data.get("new_timeline_events", []))
        + list(w13_mt_data.get("new_timeline_events", []))
        + list(w13_hb_data.get("new_timeline_events", []))
        + list(w15_ngo_data.get("new_timeline_events", []))
        + list(w15_rev_data.get("new_timeline_events", []))
        + list(w15_sd_data.get("new_timeline_events", []))
        + list(w15_it_data.get("new_timeline_events", []))
        + list(w15_pen_data.get("new_timeline_events", []))
        + list(w16_timeline_payload.get("new_timeline_events", []))
        + list(w17_timeline_payload.get("new_timeline_events", []))
        + list(w18_timeline_payload.get("new_timeline_events", []))
        + list(w19_timeline_payload.get("new_timeline_events", []))
        + list(w20_timeline_payload.get("new_timeline_events", []))
        + list(w21_timeline_payload.get("new_timeline_events", []))
        + list(w22_timeline_payload.get("new_timeline_events", []))
        + list(w23_timeline_payload.get("new_timeline_events", []))
        + list(w24_timeline_payload.get("new_timeline_events", []))
        + list(w25_timeline_payload.get("new_timeline_events", []))
        + list(w26_timeline_payload.get("new_timeline_events", []))
        + list(w27_timeline_payload.get("new_timeline_events", []))
    )
    for raw in combined_raw:
        ev_id = raw["id"].strip()
        title = raw["title"].strip()
        tkey = normalize_text_key(title)
        if ev_id in seen_tl_ids or tkey in seen_tl_titles:
            continue
        seen_tl_ids.add(ev_id)
        seen_tl_titles.add(tkey)
        linked_cases = [cid.strip() for cid in raw.get("linked_case_ids", [])]
        linked_corr = [cid.strip() for cid in raw.get("linked_corruption_ids", [])]
        bf = TIMELINE_BACKFILLS.get(ev_id)
        if bf:
            for cid in bf["cases"]:
                if cid not in linked_cases:
                    linked_cases.append(cid)
            for corid in bf["corruption"]:
                if corid not in linked_corr:
                    linked_corr.append(corid)
        raw_track = raw["track"].strip()
        events.append(
            {
                "id": ev_id,
                "date": raw["date"].strip(),
                "year": int(raw["year"]),
                "track": track_aliases.get(raw_track, raw_track),
                "title": title,
                "amount_display": raw["amount_display"].strip(),
                "summary": raw["summary"].strip(),
                "linked_case_ids": linked_cases,
                "linked_corruption_ids": linked_corr,
                "source_url": sanitize_url(raw["source_url"]),
                "source_label": raw["source_label"].strip(),
            }
        )
    events.sort(key=lambda e: (e["date"], e["id"]))
    return events


def build_network_graph() -> dict[str, Any]:
    """
    Constructs a verified 39-node, 64-edge relationship network graph powering the
    interactive 'Follow the Money' Relationship Network Explorer.
    Strictly distinguishes 4 non-equivalent edge types:
      - public_contract  : Public Contract / Budget Flow
      - audit_finding    : Audit Finding / Overrun
      - legal_political  : Legal Political Spend (Not Fraud)
      - criminal_case    : Verified Criminal / Bribery Case
    """
    groups = [
        {
            "id": "agency",
            "label": "Public Agencies & Authorities",
            "color_key": "cobalt",
            "description": "State departments, regional transit/tolling authorities, and municipal intermediaries administering public funds.",
        },
        {
            "id": "vendor",
            "label": "Major State & Local Contractors",
            "color_key": "ochre",
            "description": "Private IT integrators, heavy-civil builders, consulting firms, and Medi-Cal managed care plans.",
        },
        {
            "id": "interest_group",
            "label": "Interest Groups, Unions & Utilities",
            "color_key": "teal",
            "description": "Registered lobbying employers, labor unions, trade associations, investor-owned utilities, and tech/VC PAC coalitions.",
        },
        {
            "id": "political_arena",
            "label": "Legal Political Arenas",
            "color_key": "slate",
            "description": "Lawful, publicly disclosed California lobbying, elections, ballot campaigns, party committees, and Form 803 behested payments.",
        },
        {
            "id": "corruption_case",
            "label": "Prosecuted Corruption Cases",
            "color_key": "crimson",
            "description": "Court-adjudicated bribery/RICO convictions, guilty pleas, and federal task-force indictments (presumed innocent where pending).",
        },
    ]

    edge_types = [
        {
            "id": "public_contract",
            "label": "Public Contract / Budget Flow",
            "color_key": "cobalt",
            "is_illegal": False,
            "description": "Documented state or local public contract, capitation agreement, or statutory budget/ratepayer nexus.",
        },
        {
            "id": "audit_finding",
            "label": "Audit Finding / Overrun",
            "color_key": "amber",
            "is_illegal": False,
            "description": "Audited cost escalation, scrapped IT project, internal-control failure, or civil/regulatory enforcement settlement (not criminal bribery).",
        },
        {
            "id": "legal_political",
            "label": "Legal Political Spend (Not Fraud)",
            "color_key": "teal",
            "is_illegal": False,
            "description": "Constitutionally protected lobbying, campaign/IE spending, ballot measures, or disclosed Form 803 behested gifts — strictly separated from corruption.",
        },
        {
            "id": "criminal_case",
            "label": "Verified Criminal / Bribery Case",
            "color_key": "crimson",
            "is_illegal": True,
            "description": "Federal or state criminal bribery, kickback, RICO, or grant-fraud prosecution (defendants on pending indictments presumed innocent).",
        },
    ]

    nodes = [
        # --- 1. Public Agencies & Authorities (10) ---
        {
            "id": "ng-ag-edd",
            "label": "EDD (Unemployment Insurance)",
            "short_label": "EDD",
            "group": "agency",
            "sector": "Labor & Benefits",
            "amount_display": "$20.0B–$32.6B est. fraud; $1.26B EDDNext",
            "weight": 10,
            "summary": "Administers California UI/DI/PFL; disbursed ~$177B in pandemic benefits ($20B–$32.6B est. fraud; $5.9B+ recovered), $1.5B CY23–24 improper payments, and $1.26B EDDNext rebuild.",
            "entity_id": "ent-edd",
            "case_ids": ["edd-pandemic-ui-fraud", "edd-prison-inmate-claims", "edd-post-pandemic-improper-payments", "ca-eddnext-modernization"],
            "corruption_ids": [],
        },
        {
            "id": "ng-ag-dhcs",
            "label": "DHCS / Medi-Cal & CalOptima",
            "short_label": "DHCS / Medi-Cal",
            "group": "agency",
            "sector": "Healthcare",
            "amount_display": "~$220B/yr All Funds (14M+ enrollees)",
            "weight": 10,
            "summary": "Administers Medi-Cal across managed care plans (Centene, Kaiser, Molina, CalOptima). On State High-Risk list since 2007 ($2.0B identified overpayments; ~$16B/yr PERM exposure).",
            "entity_id": "ent-dhcs",
            "case_ids": ["medical-perm-improper-payments", "medical-dmfea-ihss-enforcement", "medical-pharmacy-fraud-randall", "medical-hospice-fraud-la", "oc-caloptima-state-audit"],
            "corruption_ids": [],
        },
        {
            "id": "ng-ag-calich",
            "label": "Cal ICH / HCD (Homelessness)",
            "short_label": "Cal ICH / HCD",
            "group": "agency",
            "sector": "Homelessness & Housing",
            "amount_display": "$24.0B FY18–23 state allocation",
            "weight": 9,
            "summary": "Coordinated/administered $24B across 30+ state homelessness programs (CSA 2023-102.1 found 3 of 5 audited programs lacked consistent outcome data); elevated to standalone agency FY26–27.",
            "entity_id": "ent-calich-hcd",
            "case_ids": ["ca-homelessness-24b-state-audit"],
            "corruption_ids": ["CA-CORR-12"],
        },
        {
            "id": "ng-ag-lahsa",
            "label": "LAHSA (LA Homeless Services)",
            "short_label": "LAHSA",
            "group": "agency",
            "sector": "Homelessness & Housing",
            "amount_display": "$2.3B–$2.4B audited ($50.8M advances)",
            "weight": 8,
            "summary": "LA City/County JPA hit by Alvarez & Marsal control collapse; LA County exited (~$350M/yr moved to LA County HSH July 2026) and HUD permanently severed CoC status Nov 2026.",
            "entity_id": "ent-lahsa",
            "case_ids": ["la-lahsa-oversight-breakdown", "la-prop-hhh-per-unit-cost-overruns", "la-measure-a-metro-capital-overruns"],
            "corruption_ids": ["CA-CORR-11"],
        },
        {
            "id": "ng-ag-chsra",
            "label": "CHSRA (High-Speed Rail)",
            "short_label": "CHSRA",
            "group": "agency",
            "sector": "Infrastructure & Transit",
            "amount_display": "$15.88B spent ($126B–$231B Phase 1 est.)",
            "weight": 10,
            "summary": "Phase 1 projected cost escalated from $33B (2008) to $126.1B–$231.3B (2026) across >1,500 Central Valley change orders; $4.18B federal grants terminated in 2025; CEO resigned Oct 2026 after OIG audits.",
            "entity_id": "ent-chsra",
            "case_ids": ["ca-high-speed-rail-cost-overruns", "ca-hsr-oig-governance-waste-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ng-ag-fiscal-dmv",
            "label": "FI$Cal / SCO / DMV / CDT",
            "short_label": "FI$Cal / DMV / CDT",
            "group": "agency",
            "sector": "IT & Procurement",
            "amount_display": "$3.7B CDT portfolio + $754M scrapped IT",
            "weight": 9,
            "summary": "Core state IT & accounting agencies spanning FI$Cal ($1.06B–$1.2B+, 20-yr rollout), DMV DXP ($767M, +97%), CSPS ($1.24B after $254M scrapped MyCalPAYS), and $500M scrapped CCMS.",
            "entity_id": "ent-fiscal-sco",
            "case_ids": ["ca-fiscal-accounting-overruns", "ca-mycalpays-scrapped-and-csps", "ca-dmv-dxp-overruns", "ca-ccms-scrapped-court-it", "ca-state-it-oversight-cdt-portfolio"],
            "corruption_ids": [],
        },
        {
            "id": "ng-ag-cdcr",
            "label": "CDCR (State Prisons)",
            "short_label": "CDCR",
            "group": "agency",
            "sector": "Corrections",
            "amount_display": "$14.6B FY26–27 ($142K/inmate/yr)",
            "weight": 8,
            "summary": "Operates California's 30+ state prisons; per-inmate cost surged +190% to $142K/yr amid ~15,000 empty beds, $2.5B deferred maintenance, and $521M–$589M/yr custody overtime.",
            "entity_id": "ent-cdcr",
            "case_ids": ["ca-cdcr-prison-cost-surge", "edd-prison-inmate-claims"],
            "corruption_ids": [],
        },
        {
            "id": "ng-ag-sf-city",
            "label": "SF HSH, HRC & SFUSD",
            "short_label": "SF Agencies",
            "group": "agency",
            "sector": "Municipal / Education",
            "amount_display": "$650M–$846M/yr HSH; $4.6M HRC; $34M+ SFUSD",
            "weight": 7,
            "summary": "San Francisco agencies audited for 159 no-bid HSH nonprofit contracts, $4.6M ineligible HRC/Dream Keeper noncontract spend (pending DA charges), and $34M–$35M scrapped EMPowerSF payroll.",
            "entity_id": "ent-sf-hrc",
            "case_ids": ["sf-homelessness-nonprofit-contract-oversight", "sf-dream-keeper-initiative-audit", "sfusd-empowersf-payroll-failure"],
            "corruption_ids": ["CA-CORR-05", "CA-CORR-06", "CA-CORR-07"],
        },
        {
            "id": "ng-ag-lametro-sandag",
            "label": "LA Metro & SANDAG",
            "short_label": "LA Metro / SANDAG",
            "group": "agency",
            "sector": "Regional Transit",
            "amount_display": "$9.7B–$10B+ D Line; $33.5M SR-125 toll",
            "weight": 7,
            "summary": "Southern California regional transit authorities facing $1.8B+ D Line LOP growth, $24.2B Sepulveda heavy-rail estimate, and SANDAG's $33.5M SR-125 toll back-office replacement.",
            "entity_id": "ent-la-metro",
            "case_ids": ["la-measure-a-metro-capital-overruns", "sandag-transnet-toll-road-audit"],
            "corruption_ids": [],
        },
        {
            "id": "ng-ag-cpuc-dwr",
            "label": "CPUC, DWR & Cal OES",
            "short_label": "CPUC / DWR / OES",
            "group": "agency",
            "sector": "Utilities, Water & Emergency",
            "amount_display": "$28B dams; $20.1B tunnel; $3.7B+ COVID",
            "weight": 8,
            "summary": "Regulates Big-3 IOUs and $21B AB 1054 Wildfire Fund (CPUC), oversees $28B dam backlog & $20.1B Delta Tunnel (DWR), and executed $3.7B+ emergency no-bid pandemic contracts (Cal OES/CDPH).",
            "entity_id": "ent-dwr-caloes",
            "case_ids": ["ca-cpuc-pge-wildfire-oversight", "ca-water-dams-levees-and-delta-conveyance", "ca-pandemic-nobid-procurement"],
            "corruption_ids": [],
        },
        {
            "id": "ng-ag-local-gov",
            "label": "Counties & Cities (LA / OC / Oakland / SD)",
            "short_label": "Counties & Cities",
            "group": "agency",
            "sector": "Local Governments",
            "amount_display": "58 counties / 482 cities ($54B LA Co; $10.8B OC)",
            "weight": 9,
            "summary": "Decentralized county and municipal governments administering local budgets, zoning, waste franchises, COVID relief, and real-estate deals (incl. San Diego's $132M 101 Ash St. buyout) plus $55M+ collective legal lobbying.",
            "entity_id": None,
            "case_ids": ["sd-101-ash-street-scandal", "la-prop-hhh-per-unit-cost-overruns"],
            "corruption_ids": ["CA-CORR-01", "CA-CORR-02", "CA-CORR-03", "CA-CORR-04", "CA-CORR-08", "CA-CORR-09"],
        },
        # --- 2. Major State & Local Contractors (10) ---
        {
            "id": "ng-vn-deloitte",
            "label": "Deloitte Consulting LLP",
            "short_label": "Deloitte",
            "group": "vendor",
            "sector": "IT Systems Integration",
            "amount_display": "$1.5B+ multi-decade CA IT footprint",
            "weight": 9,
            "summary": "Built EDD UI Online ($270M+ EDD contracts), Phase 2 SI for $767M DMV DXP, primary developer on $500M scrapped CCMS, and $28.7M sole-source SANDAG SR-125 toll replacement. Registered Sacramento lobbyist (legal).",
            "entity_id": "ent-deloitte",
            "case_ids": ["edd-pandemic-ui-fraud", "ca-eddnext-modernization", "ca-dmv-dxp-overruns", "ca-ccms-scrapped-court-it", "ca-state-it-oversight-cdt-portfolio", "sandag-transnet-toll-road-audit"],
            "corruption_ids": [],
        },
        {
            "id": "ng-vn-accenture",
            "label": "Accenture LLP",
            "short_label": "Accenture",
            "group": "vendor",
            "sector": "ERP & Benefits IT",
            "amount_display": "$1.69B+ flagship CA contracts",
            "weight": 8,
            "summary": "Primary SI on $1.06B–$1.2B+ FI$Cal (20-year rollout), $432M CalSAWS maintenance contract (2025–2032), and EDD anti-fraud support. Registered Sacramento lobbyist (legal).",
            "entity_id": "ent-accenture",
            "case_ids": ["ca-fiscal-accounting-overruns", "edd-pandemic-ui-fraud", "ca-mycalpays-scrapped-and-csps", "ca-state-it-oversight-cdt-portfolio"],
            "corruption_ids": [],
        },
        {
            "id": "ng-vn-tutor-perini",
            "label": "Tutor Perini / Zachry / Parsons",
            "short_label": "Tutor Perini",
            "group": "vendor",
            "sector": "Heavy Civil Construction",
            "amount_display": "$3.6B+ HSR CP1; $2.87B LA D Line Sec 2",
            "weight": 8,
            "summary": "Heavy-civil design-build leader on HSR CP1 ($1.0B → $3.6B+ across 651+ change orders) and LA Metro D Line Section 2 ($2.44B → $2.87B proposed Nov 2026). Legal state political contributor.",
            "entity_id": "ent-tutor-perini",
            "case_ids": ["ca-high-speed-rail-cost-overruns", "la-measure-a-metro-capital-overruns"],
            "corruption_ids": [],
        },
        {
            "id": "ng-vn-dragados",
            "label": "Dragados / Flatiron JV",
            "short_label": "Dragados/Flatiron",
            "group": "vendor",
            "sector": "Heavy Civil Construction",
            "amount_display": "$3.4B–$4.5B HSR CP2-3 (+$537.3M Feb 2026)",
            "weight": 8,
            "summary": "Design-build contractor for HSR CP2-3 (65 miles): original $1.23B award tripled to $3.4B–$4.5B across 578–597 change orders including a $537.3M Feb 2026 settlement.",
            "entity_id": "ent-dragados-flatiron",
            "case_ids": ["ca-high-speed-rail-cost-overruns", "ca-hsr-oig-governance-waste-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ng-vn-wsp",
            "label": "WSP USA & HNTB",
            "short_label": "WSP / HNTB",
            "group": "vendor",
            "sector": "Engineering & Program Mgmt",
            "amount_display": "$1.0B+ cumulative HSR advisory fees",
            "weight": 7,
            "summary": "WSP USA held $700M+ HSR Rail Delivery Partner contract ($1B+ cumulative; $107K legal 2008 Prop 1A gift); HNTB served as SANDAG SR-125 toll oversight consultant.",
            "entity_id": "ent-wsp-kpmg",
            "case_ids": ["ca-high-speed-rail-cost-overruns", "ca-hsr-oig-governance-waste-2026", "sandag-transnet-toll-road-audit"],
            "corruption_ids": [],
        },
        {
            "id": "ng-vn-mckinsey",
            "label": "McKinsey & Company",
            "short_label": "McKinsey",
            "group": "vendor",
            "sector": "Management Consulting",
            "amount_display": "$19M+ no-bid COVID; $250K behested",
            "weight": 6,
            "summary": "Received $19M+ in no-bid 2020–21 pandemic contracts ($6M CDPH + $13M 2-month GovOps vaccine) after a legal $250K April 2020 Form 803 behested pro bono gift; also paid $573M nationwide opioid settlement.",
            "entity_id": "ent-mckinsey",
            "case_ids": ["ca-pandemic-nobid-procurement"],
            "corruption_ids": [],
        },
        {
            "id": "ng-vn-centene",
            "label": "Centene / Health Net",
            "short_label": "Centene",
            "group": "vendor",
            "sector": "Medi-Cal Managed Care",
            "amount_display": "~2M Medi-Cal enrollees; $215M settlement",
            "weight": 7,
            "summary": "Major Medi-Cal insurer; paid $215M CA DOJ pharmacy overbilling settlement (Feb 2023, no admission of wrongdoing). Legal political spend: $5M+ (2018–23) + $178.4K 2026 Becerra/IE.",
            "entity_id": "ent-centene",
            "case_ids": ["medical-perm-improper-payments"],
            "corruption_ids": [],
        },
        {
            "id": "ng-vn-kaiser",
            "label": "Kaiser Permanente",
            "short_label": "Kaiser",
            "group": "vendor",
            "sector": "Healthcare / Medi-Cal",
            "amount_display": "~1.1M Medi-Cal; $556M FCA / $200M DMHC",
            "weight": 8,
            "summary": "Direct no-bid Medi-Cal contract (2024) + top CalPERS plan; paid $556M DOJ Medicare Advantage FCA settlement (Jan 2026, no admission) & $200M DMHC behavioral-health settlement (2023). Legal $34.5M 2020 behested gifts + lobbying.",
            "entity_id": "ent-kaiser",
            "case_ids": ["medical-perm-improper-payments"],
            "corruption_ids": [],
        },
        {
            "id": "ng-vn-molina",
            "label": "Molina Healthcare",
            "short_label": "Molina",
            "group": "vendor",
            "sector": "Medi-Cal Managed Care",
            "amount_display": "~$3.9B/yr Medi-Cal revenue (~1.2M members)",
            "weight": 6,
            "summary": "Expanded to ~$3.9B/yr across 5 counties under 2024 DHCS Medi-Cal managed care contracts (subcontracting 50% of LA County to Health Net). Legal Sacramento lobbying & CAHP PAC participation.",
            "entity_id": "ent-molina",
            "case_ids": ["medical-perm-improper-payments"],
            "corruption_ids": [],
        },
        {
            "id": "ng-vn-cgi-sap",
            "label": "CGI, SAP & Infosys",
            "short_label": "CGI / SAP / Infosys",
            "group": "vendor",
            "sector": "Payroll & Enterprise IT",
            "amount_display": "$1.24B CSPS; $254M MyCalPAYS; $34M SFUSD",
            "weight": 7,
            "summary": "CGI won the $1.24B CSPS state payroll replacement (and $399M FTB EDR) after SAP's $254M MyCalPAYS was scrapped ($59M settlement); Infosys built SFUSD's scrapped $34M–$35M EMPowerSF on SAP.",
            "entity_id": "ent-cgi",
            "case_ids": ["ca-mycalpays-scrapped-and-csps", "sfusd-empowersf-payroll-failure", "ca-state-it-oversight-cdt-portfolio"],
            "corruption_ids": [],
        },
        # --- 3. Interest Groups, Unions & Utilities (8) ---
        {
            "id": "ng-ig-wspa-chevron",
            "label": "WSPA & Chevron (Oil & Gas)",
            "short_label": "WSPA / Chevron",
            "group": "interest_group",
            "sector": "Oil & Gas Industry",
            "amount_display": "$56.8M+ 2023–24 industry spend",
            "weight": 9,
            "summary": "Top California legal lobbying spenders (WSPA $24.2M+ 2023–24; Chevron $77.6M+ since 2005); Chevron & CRC gave $500K each to pro-Becerra 2026 IE. Strictly legal political activity.",
            "entity_id": "ent-wspa",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ng-ig-ious",
            "label": "Big-3 IOUs (PG&E / SCE / Sempra)",
            "short_label": "Big-3 IOUs",
            "group": "interest_group",
            "sector": "Regulated Utilities",
            "amount_display": "$127.6M legal political spend (2019–26)",
            "weight": 9,
            "summary": "CPUC-regulated utilities backed by $21B AB 1054 Wildfire Fund; spent $127.6M legally on lobbying & committees (2019–26) + co-funded $32.3M anti-Steyer 2026 IE. $13M+ political costs barred from PG&E rates under AB 1167.",
            "entity_id": "ent-pge-ious",
            "case_ids": ["ca-cpuc-pge-wildfire-oversight"],
            "corruption_ids": [],
        },
        {
            "id": "ng-ig-seiu",
            "label": "SEIU California (incl. SEIU-UHW)",
            "short_label": "SEIU CA",
            "group": "interest_group",
            "sector": "Healthcare & Public Labor",
            "amount_display": "$31.9M 2025–26 PACs; >$80M lobbying",
            "weight": 9,
            "summary": "Represents 700,000+ CA workers (state employees, IHSS caregivers); #2 all-time lobbying spender; backed defeated 2026 Prop 40 billionaire tax ($31M+) and gave max donations to Xavier Becerra (legal).",
            "entity_id": "ent-seiu",
            "case_ids": ["medical-dmfea-ihss-enforcement"],
            "corruption_ids": [],
        },
        {
            "id": "ng-ig-cta",
            "label": "California Teachers Assoc. (CTA)",
            "short_label": "CTA",
            "group": "interest_group",
            "sector": "Public Education Labor",
            "amount_display": "$80.3M 2025–26 PACs; $70M+ lobbying",
            "weight": 9,
            "summary": "Largest Prop 98 K–14 public-budget stakeholder (~$115B+/yr); spent $80.3M across Issues/IE/ABC PACs in 2025–26 and led $40M+ campaign passing 2026 Prop 3 school tax extension (legal).",
            "entity_id": "ent-cta",
            "case_ids": ["a3-education-charter-fraud"],
            "corruption_ids": [],
        },
        {
            "id": "ng-ig-cha-cma",
            "label": "CA Hospital Assoc. (CHA) & CMA",
            "short_label": "CHA / CMA",
            "group": "interest_group",
            "sector": "Hospitals & Physicians",
            "amount_display": "$55M Prop 35 (2024); $58M+ CHA lobbying",
            "weight": 8,
            "summary": "Bipartisan healthcare provider coalition that passed 2024 Prop 35 ($55M unopposed) locking billions in Medi-Cal MCO tax revenues to provider rates; backed Becerra & party committees (legal).",
            "entity_id": "ent-cha",
            "case_ids": ["medical-perm-improper-payments"],
            "corruption_ids": [],
        },
        {
            "id": "ng-ig-realtors-caa",
            "label": "CA Realtors (CAR) & Apartment Assoc. (CAA)",
            "short_label": "CAR / CAA",
            "group": "interest_group",
            "sector": "Real Estate & Housing",
            "amount_display": "$129M+ CAA (2024); $25.8M CAR (2025–26)",
            "weight": 8,
            "summary": "Real-estate powerhouses: CAA spent $129M+ defeating Prop 33 & passing Prop 34 (2024); CAR spent $25.8M in 2025–26 backing Prop 37, co-funding anti-Steyer IE, and maxing to Becerra (legal).",
            "entity_id": "ent-car",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ng-ig-tech-vc",
            "label": "Tech & Venture PACs (Meta / Google / Investors)",
            "short_label": "Tech / VC PACs",
            "group": "interest_group",
            "sector": "Big Tech & Venture Capital",
            "amount_display": "~$400M Prop 40–42 PAC + $51.5M leg. PACs",
            "weight": 10,
            "summary": "Finance & tech investors funded Building a Better California PAC (~$400M defeating Prop 40 / passing Prop 42), $51.5M+ in 2026 legislative PACs (Grow CA, CA Leads, Meta METAC), $29.5M pro-Mahan IEs & $37M+ 2020 behested gifts (legal).",
            "entity_id": "ent-google-meta",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ng-ig-ccpoa",
            "label": "CCPOA (Correctional Officers)",
            "short_label": "CCPOA",
            "group": "interest_group",
            "sector": "Corrections Labor",
            "amount_display": "$9.3M+ political + $790K behested",
            "weight": 7,
            "summary": "Represents ~26,000 CDCR officers inside a $14.6B corrections budget; spent $9.3M+ (2001–24 incl. $2.9M to Newsom), joined 2026 anti-Steyer IE, and secured ~$1B 3-year labor deal (legal).",
            "entity_id": "ent-ccpoa",
            "case_ids": ["ca-cdcr-prison-cost-surge"],
            "corruption_ids": [],
        },
        # --- 4. Legal Political Arenas (5) ---
        {
            "id": "ng-pa-lobbying",
            "label": "CA Lobbying ($1.025B / 2023–24)",
            "short_label": "CA Lobbying",
            "group": "political_arena",
            "sector": "Sacramento Advocacy",
            "amount_display": "$1.025B (2023–24); record ~$540M in 2024",
            "weight": 10,
            "summary": "Constitutionally protected lobbying across 3,500+ employers tracked in CAL-ACCESS targeting the Legislature, Governor, CPUC, CARB, DHCS, and state procurement agencies.",
            "entity_id": None,
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ng-pa-gov2026",
            "label": "2026 Governor's Race & IEs",
            "short_label": "2026 Gov Race",
            "group": "political_arena",
            "sector": "Statewide Elections",
            "amount_display": "$315.8M primary ads; $80M+ outside IEs",
            "weight": 10,
            "summary": "Most expensive gubernatorial race in U.S. history: Xavier Becerra (D, $40.9M + $22.1M IE) defeated Steve Hilton (R, $34.1M) 65.66%–34.34% after Tom Steyer self-funded $213M+ (legal political activity).",
            "entity_id": None,
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ng-pa-ballot",
            "label": "Ballot Measure Mega-Spend",
            "short_label": "Ballot Measures",
            "group": "political_arena",
            "sector": "Direct Democracy",
            "amount_display": "$1.0B+ Nov 2026; $1.8B+ (2020–26 core)",
            "weight": 10,
            "summary": "California's high-stakes initiative arena: Nov 2026 topped $1B (Prop 40 $409.4M+, Prop 41/42, Prop 3); prior cycles saw Props 26/27 ($572M), Prop 22 ($224M), Prop 50 ($191M), Props 33/34/35 ($293M).",
            "entity_id": None,
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ng-pa-behested",
            "label": "FPPC Form 803 Behested Payments",
            "short_label": "Behested (Form 803)",
            "group": "political_arena",
            "sector": "Charitable / Political Access",
            "amount_display": "$300M+ documented (2019–24)",
            "weight": 7,
            "summary": "Uncapped lawful charitable/governmental payments made at an official's behest (peaked at $226M–$230M in 2020 COVID relief); disclosed on FPPC Form 803. Praised for philanthropy, critiqued as access loophole.",
            "entity_id": None,
            "case_ids": [],
            "corruption_ids": ["CA-FPPC-01"],
        },
        {
            "id": "ng-pa-parties",
            "label": "Party Central Committees (CDP / CAGOP)",
            "short_label": "CDP & CAGOP",
            "group": "political_arena",
            "sector": "State Political Parties",
            "amount_display": "$105.1M combined 2025–26 spend",
            "weight": 8,
            "summary": "CA Democratic Party ($69.8M spent 2025–26; $995K to Becerra) and CA Republican Party ($35.3M spent; $1.34M to Hilton) plus independent GOP Legislative Action PAC ($6M+). Legal political activity.",
            "entity_id": None,
            "case_ids": [],
            "corruption_ids": [],
        },
        # --- 5. Prosecuted Corruption Cases (6) ---
        {
            "id": "ng-cc-andrew-do",
            "label": "Andrew Do / Orange County",
            "short_label": "Andrew Do (OC)",
            "group": "corruption_case",
            "sector": "County Bribery",
            "amount_display": ">$10M steered ($550K+ bribes; 5 yrs prison)",
            "weight": 8,
            "summary": "Former OC Supervisor (R) convicted & sentenced June 2025 to 5 years federal prison for steering >$10M in federal COVID relief to Viet America Society in exchange for $550K+ bribes routed through his daughters.",
            "entity_id": "ent-andrew-do",
            "case_ids": [],
            "corruption_ids": ["CA-CORR-01"],
        },
        {
            "id": "ng-cc-thao-duong",
            "label": "Sheng Thao & Duongs / Oakland",
            "short_label": "Thao / Duongs (Oak)",
            "group": "corruption_case",
            "sector": "Municipal Bribery",
            "amount_display": "$170K bribes (Convicted Dec 22, 2026)",
            "weight": 8,
            "summary": "Former Oakland Mayor (D), partner Andre Jones, and Cal Waste Solutions' David & Andy Duong convicted by federal jury Dec 22, 2026 for bribery tied to municipal recycling and housing contracts.",
            "entity_id": "ent-thao-duong",
            "case_ids": [],
            "corruption_ids": ["CA-CORR-09"],
        },
        {
            "id": "ng-cc-williamson",
            "label": "Dana Williamson / Sacramento",
            "short_label": "Dana Williamson",
            "group": "corruption_case",
            "sector": "Campaign Fund Theft",
            "amount_display": "$225K stolen + $1.72M tax fraud (2 yrs)",
            "weight": 8,
            "summary": "Former Chief of Staff to Gov. Newsom (D) sentenced Dec 10, 2026 to 2 years federal prison + $729.5K restitution alongside Sean McCluskie & Greg Campbell for stealing $225K from dormant campaign funds.",
            "entity_id": "ent-williamson",
            "case_ids": [],
            "corruption_ids": ["CA-CORR-10"],
        },
        {
            "id": "ng-cc-la-cityhall",
            "label": "LA City Hall Ring (Huizar / Chan / MRT)",
            "short_label": "LA City Hall Ring",
            "group": "corruption_case",
            "sector": "Municipal RICO / Bribery",
            "amount_display": ">$1.5M bribes + $6.7M fines (13 & 12 yrs)",
            "weight": 8,
            "summary": "Federal RICO & bribery convictions of former LA Councilmember José Huizar (13 yrs), Deputy Mayor Raymond Chan (12 yrs), Mitchell Englander (14 mos), and Mark Ridley-Thomas (3.5 yrs).",
            "entity_id": "ent-huizar-chan",
            "case_ids": [],
            "corruption_ids": ["CA-CORR-02", "CA-CORR-03", "CA-CORR-04"],
        },
        {
            "id": "ng-cc-sf-dpw",
            "label": "SF DPW / Recology / SFPUC (Nuru / Kelly)",
            "short_label": "SF DPW / Recology",
            "group": "corruption_case",
            "sector": "Municipal Rate-Rigging",
            "amount_display": "$138M Recology penalties/refunds (7 yrs)",
            "weight": 8,
            "summary": "Federal bribery convictions of former SF DPW Director Mohammed Nuru (7 yrs), SFPUC GM Harlan Kelly Jr. (4 yrs), and guilty pleas by 3 Recology SF subsidiaries ($36M fine + $95M ratepayer refunds).",
            "entity_id": "ent-recology-nuru",
            "case_ids": [],
            "corruption_ids": ["CA-CORR-05", "CA-CORR-06", "CA-CORR-07"],
        },
        {
            "id": "ng-cc-la-homeless",
            "label": "LA Homelessness Fraud Task Force",
            "short_label": "LA Homeless Fraud",
            "group": "corruption_case",
            "sector": "Homelessness Grant Fraud",
            "amount_display": "$23M Soofer plea; $25.9M Holmes pending",
            "weight": 8,
            "summary": "USAO-CDCA task force secured Sept 2026 guilty plea from Alexander Soofer (Abundant Blessings, $23M LAHSA/SSG contracts) and indicted Cody Holmes (Shangri-La, $25.9M Homekey — presumed innocent).",
            "entity_id": "ent-soofer-holmes",
            "case_ids": ["la-lahsa-oversight-breakdown", "ca-homelessness-24b-state-audit"],
            "corruption_ids": ["CA-CORR-11", "CA-CORR-12"],
        },
    ]

    edges = [
        # --- A. Public Contracts & Budget Flows (19 edges) ---
        {
            "id": "ne-01",
            "source": "ng-ag-edd",
            "target": "ng-vn-deloitte",
            "edge_type": "public_contract",
            "label": "EDD UI Online & COVID IT",
            "amount_display": "$270M+ EDD contracts",
            "note": "Deloitte built UI Online ($152M) and received $118M in COVID contracts incl. $55M no-bid call center.",
            "case_ids": ["edd-pandemic-ui-fraud", "ca-eddnext-modernization"],
            "corruption_ids": [],
        },
        {
            "id": "ne-02",
            "source": "ng-ag-fiscal-dmv",
            "target": "ng-vn-deloitte",
            "edge_type": "public_contract",
            "label": "DMV DXP Phase 2 & CCMS",
            "amount_display": "$767M DXP / $500M CCMS",
            "note": "Deloitte serves as Phase 2 systems integrator on DMV DXP and was primary developer on scrapped CCMS.",
            "case_ids": ["ca-dmv-dxp-overruns", "ca-ccms-scrapped-court-it", "ca-state-it-oversight-cdt-portfolio"],
            "corruption_ids": [],
        },
        {
            "id": "ne-03",
            "source": "ng-ag-lametro-sandag",
            "target": "ng-vn-deloitte",
            "edge_type": "public_contract",
            "label": "SANDAG SR-125 Toll Replacement",
            "amount_display": "$28.7M sole-source",
            "note": "SANDAG awarded Deloitte/A-to-Be a $28.7M sole-source contract ($33.5M total) replacing failed ETAN toll back office.",
            "case_ids": ["sandag-transnet-toll-road-audit"],
            "corruption_ids": [],
        },
        {
            "id": "ne-04",
            "source": "ng-ag-fiscal-dmv",
            "target": "ng-vn-accenture",
            "edge_type": "public_contract",
            "label": "FI$Cal Primary Systems Integrator",
            "amount_display": "$1.06B–$1.2B+ FI$Cal",
            "note": "Accenture is primary SI on California's 20-year FI$Cal accounting rollout plus $432M CalSAWS contract.",
            "case_ids": ["ca-fiscal-accounting-overruns", "ca-state-it-oversight-cdt-portfolio"],
            "corruption_ids": [],
        },
        {
            "id": "ne-05",
            "source": "ng-ag-edd",
            "target": "ng-vn-accenture",
            "edge_type": "public_contract",
            "label": "EDD Anti-Fraud & CalSAWS Support",
            "amount_display": "$432M CalSAWS + EDD support",
            "note": "Accenture provided pandemic anti-fraud support to EDD and operates CalSAWS county benefits platform.",
            "case_ids": ["edd-pandemic-ui-fraud"],
            "corruption_ids": [],
        },
        {
            "id": "ne-06",
            "source": "ng-ag-fiscal-dmv",
            "target": "ng-vn-cgi-sap",
            "edge_type": "public_contract",
            "label": "CSPS Payroll ($1.24B) & MyCalPAYS",
            "amount_display": "$1.24B CSPS / $254M MyCalPAYS",
            "note": "CGI won the $1.241B CSPS payroll replacement in March 2025 after SCO scrapped SAP's $254M MyCalPAYS.",
            "case_ids": ["ca-mycalpays-scrapped-and-csps", "ca-state-it-oversight-cdt-portfolio"],
            "corruption_ids": [],
        },
        {
            "id": "ne-07",
            "source": "ng-ag-sf-city",
            "target": "ng-vn-cgi-sap",
            "edge_type": "public_contract",
            "label": "SFUSD EMPowerSF (Infosys / SAP)",
            "amount_display": "$34M–$35M scrapped rollout",
            "note": "SFUSD hired Infosys on an SAP foundation for EMPowerSF ($13.7M initial → $34M–$35M before scrapping July 2025).",
            "case_ids": ["sfusd-empowersf-payroll-failure"],
            "corruption_ids": [],
        },
        {
            "id": "ne-08",
            "source": "ng-ag-chsra",
            "target": "ng-vn-tutor-perini",
            "edge_type": "public_contract",
            "label": "HSR Construction Package 1 (CP1)",
            "amount_display": "$1.0B → $3.6B+ (651+ COs)",
            "note": "Tutor Perini / Zachry / Parsons JV holds the 32-mile Madera–Fresno CP1 design-build contract.",
            "case_ids": ["ca-high-speed-rail-cost-overruns"],
            "corruption_ids": [],
        },
        {
            "id": "ne-09",
            "source": "ng-ag-lametro-sandag",
            "target": "ng-vn-tutor-perini",
            "edge_type": "public_contract",
            "label": "LA Metro D Line Section 2",
            "amount_display": "$2.44B → $2.87B LOP",
            "note": "Tutor Perini / O&G JV builds LA Metro's Beverly Hills–Century City subway segment (proposed +$296M Nov 2026).",
            "case_ids": ["la-measure-a-metro-capital-overruns"],
            "corruption_ids": [],
        },
        {
            "id": "ne-10",
            "source": "ng-ag-chsra",
            "target": "ng-vn-dragados",
            "edge_type": "public_contract",
            "label": "HSR Construction Package 2-3",
            "amount_display": "$1.23B → $3.4B–$4.5B",
            "note": "Dragados / Flatiron JV holds 65-mile Central Valley CP2-3 (578–597 change orders + $537.3M Feb 2026 settlement).",
            "case_ids": ["ca-high-speed-rail-cost-overruns"],
            "corruption_ids": [],
        },
        {
            "id": "ne-11",
            "source": "ng-ag-chsra",
            "target": "ng-vn-wsp",
            "edge_type": "public_contract",
            "label": "HSR Rail Delivery Partner",
            "amount_display": "$1.0B+ cumulative fees",
            "note": "WSP USA (formerly Parsons Brinckerhoff) served as CHSRA's lead program management consultant for ~25 years.",
            "case_ids": ["ca-high-speed-rail-cost-overruns", "ca-hsr-oig-governance-waste-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ne-12",
            "source": "ng-ag-lametro-sandag",
            "target": "ng-vn-wsp",
            "edge_type": "public_contract",
            "label": "SANDAG SR-125 & Transit Advisory",
            "amount_display": "SR-125 oversight & LA Metro eng.",
            "note": "HNTB served as SR-125 toll oversight consultant at SANDAG; WSP USA also holds major LA Metro engineering contracts.",
            "case_ids": ["sandag-transnet-toll-road-audit", "la-measure-a-metro-capital-overruns"],
            "corruption_ids": [],
        },
        {
            "id": "ne-13",
            "source": "ng-ag-cpuc-dwr",
            "target": "ng-vn-mckinsey",
            "edge_type": "public_contract",
            "label": "No-Bid COVID Pandemic Consulting",
            "amount_display": "$19M+ (CDPH & GovOps)",
            "note": "McKinsey received $6M (July 2020) and $13M (2-month Feb 2021 vaccine contract) within California's $3.7B+ emergency no-bid wave.",
            "case_ids": ["ca-pandemic-nobid-procurement"],
            "corruption_ids": [],
        },
        {
            "id": "ne-14",
            "source": "ng-ag-dhcs",
            "target": "ng-vn-centene",
            "edge_type": "public_contract",
            "label": "Medi-Cal Capitated Managed Care",
            "amount_display": "~2M Medi-Cal enrollees",
            "note": "Centene / Health Net administers multi-billion-dollar annual Medi-Cal managed care contracts across CA counties.",
            "case_ids": ["medical-perm-improper-payments"],
            "corruption_ids": [],
        },
        {
            "id": "ne-15",
            "source": "ng-ag-dhcs",
            "target": "ng-vn-kaiser",
            "edge_type": "public_contract",
            "label": "Direct No-Bid Medi-Cal Contract",
            "amount_display": "~1.1M enrollees (32 counties)",
            "note": "DHCS awarded Kaiser Permanente a direct statewide no-bid Medi-Cal contract effective Jan 2024 (+25% membership).",
            "case_ids": ["medical-perm-improper-payments"],
            "corruption_ids": [],
        },
        {
            "id": "ne-16",
            "source": "ng-ag-dhcs",
            "target": "ng-vn-molina",
            "edge_type": "public_contract",
            "label": "2024 Medi-Cal Managed Care RFP",
            "amount_display": "~$3.9B/yr (~1.2M members)",
            "note": "Molina doubled its Medi-Cal footprint across 5 counties under 2024 DHCS contracts (subcontracting 50% of LA to Health Net).",
            "case_ids": ["medical-perm-improper-payments"],
            "corruption_ids": [],
        },
        {
            "id": "ne-17",
            "source": "ng-ag-calich",
            "target": "ng-ag-lahsa",
            "edge_type": "public_contract",
            "label": "HHAP & State Pass-Through Grants",
            "amount_display": "$24B state → local CoCs",
            "note": "State HHAP and Homekey homelessness allocations flowed to 44 local Continuums of Care including LAHSA and SF HSH.",
            "case_ids": ["ca-homelessness-24b-state-audit", "la-lahsa-oversight-breakdown"],
            "corruption_ids": [],
        },
        {
            "id": "ne-18",
            "source": "ng-ag-calich",
            "target": "ng-ag-sf-city",
            "edge_type": "public_contract",
            "label": "State HHAP Pass-Through to SF HSH",
            "amount_display": "$650M–$846M/yr SF HSH pool",
            "note": "San Francisco HSH combines local Prop C / General Fund with state HHAP/Homekey grants across 159 no-bid nonprofit contracts.",
            "case_ids": ["ca-homelessness-24b-state-audit", "sf-homelessness-nonprofit-contract-oversight"],
            "corruption_ids": [],
        },
        {
            "id": "ne-19",
            "source": "ng-ag-cpuc-dwr",
            "target": "ng-ig-ious",
            "edge_type": "public_contract",
            "label": "CPUC Rate-Setting & $21B Wildfire Fund",
            "amount_display": "$21B AB 1054 fund + rates",
            "note": "CPUC authorizes tens of billions/yr in IOU ratepayer revenue requirements (incl. $456M interim PG&E hike Nov 2026) alongside the $21B Wildfire Fund.",
            "case_ids": ["ca-cpuc-pge-wildfire-oversight"],
            "corruption_ids": [],
        },
        # --- B. Audit Findings, Overruns & Civil Settlements (15 edges) ---
        {
            "id": "ne-20",
            "source": "ng-vn-deloitte",
            "target": "ng-ag-edd",
            "edge_type": "audit_finding",
            "label": "UI Online Backlog & $55M Call Center",
            "amount_display": "$55M no-bid / millions unanswered",
            "note": "Auditors & CapRadio/CalMatters documented pandemic portal breakdowns and $55M call-center escalation; Deloitte cited legacy EDD constraints.",
            "case_ids": ["edd-pandemic-ui-fraud", "ca-eddnext-modernization"],
            "corruption_ids": [],
        },
        {
            "id": "ne-21",
            "source": "ng-vn-deloitte",
            "target": "ng-ag-fiscal-dmv",
            "edge_type": "audit_finding",
            "label": "DMV DXP +97% Overrun & $500M CCMS",
            "amount_display": "$388.9M → $767.1M (+3 yrs)",
            "note": "DMV DXP nearly doubled and slipped to 2029; Judicial Council scrapped Deloitte-built CCMS in 2012 after ~$500M spend (CSA 2010-102).",
            "case_ids": ["ca-dmv-dxp-overruns", "ca-ccms-scrapped-court-it"],
            "corruption_ids": [],
        },
        {
            "id": "ne-22",
            "source": "ng-vn-deloitte",
            "target": "ng-ag-lametro-sandag",
            "edge_type": "audit_finding",
            "label": "OIPA Audit: Undefined Accounting Specs",
            "amount_display": "$28.7M sole-source delays",
            "note": "SANDAG OIPA Oct 2024 audit found SANDAG rushed the $28.7M Deloitte/A-to-Be sole-source deal without upfront financial accounting requirements.",
            "case_ids": ["sandag-transnet-toll-road-audit"],
            "corruption_ids": [],
        },
        {
            "id": "ne-23",
            "source": "ng-vn-accenture",
            "target": "ng-ag-fiscal-dmv",
            "edge_type": "audit_finding",
            "label": "FI$Cal 20-Yr Rollout & Late ACFRs",
            "amount_display": "$617M → $1.06B–$1.2B+ (SPR 8)",
            "note": "CSA Reports 2025-602 & 2026-039 confirmed FI$Cal still is not complete Book of Record, contributing to chronic late state ACFRs (High-Risk 2020–26).",
            "case_ids": ["ca-fiscal-accounting-overruns"],
            "corruption_ids": [],
        },
        {
            "id": "ne-24",
            "source": "ng-vn-cgi-sap",
            "target": "ng-ag-fiscal-dmv",
            "edge_type": "audit_finding",
            "label": "MyCalPAYS Scrapped ($59M SAP Settlement)",
            "amount_display": "$254M sunk ($195M net loss)",
            "note": "SCO fired SAP in Feb 2013 after $254M spend on failed MyCalPAYS payroll rollout, recovering $59M in June 2016 settlement.",
            "case_ids": ["ca-mycalpays-scrapped-and-csps"],
            "corruption_ids": [],
        },
        {
            "id": "ne-25",
            "source": "ng-vn-cgi-sap",
            "target": "ng-ag-sf-city",
            "edge_type": "audit_finding",
            "label": "SFUSD EMPowerSF Scrapped (3,000+ Staff)",
            "amount_display": "$34M–$35M scrapped + $20M replace",
            "note": "Contract omitted Infosys data-migration & defect-fix duties; 3,000+ SFUSD staff hit by payroll errors before July 2025 replacement.",
            "case_ids": ["sfusd-empowersf-payroll-failure"],
            "corruption_ids": [],
        },
        {
            "id": "ne-26",
            "source": "ng-vn-tutor-perini",
            "target": "ng-ag-chsra",
            "edge_type": "audit_finding",
            "label": "HSR CP1 +$2.75B Change-Order Growth",
            "amount_display": "651+ change orders (+260%)",
            "note": "CP1 more than tripled from ~$1.0B to $3.6B+ due to delayed state right-of-way, utility relocations, and design changes.",
            "case_ids": ["ca-high-speed-rail-cost-overruns"],
            "corruption_ids": [],
        },
        {
            "id": "ne-27",
            "source": "ng-vn-dragados",
            "target": "ng-ag-chsra",
            "edge_type": "audit_finding",
            "label": "HSR CP2-3 Settlement & 597 Changes",
            "amount_display": "+$537.3M Feb 2026 settlement",
            "note": "CP2-3 tripled from $1.23B to $3.4B–$4.5B across 578–597 design changes including a closed-session $537.3M settlement (Feb 2026).",
            "case_ids": ["ca-high-speed-rail-cost-overruns"],
            "corruption_ids": [],
        },
        {
            "id": "ne-28",
            "source": "ng-vn-wsp",
            "target": "ng-ag-chsra",
            "edge_type": "audit_finding",
            "label": "CHSRA OIG Travel & Governance Audits",
            "amount_display": "$680.5K unallowable travel + $2.2M",
            "note": "2026 OIG investigations exposed unallowable consultant travel and legal-adviser contracting abuses leading to CEO Ian Choudri's Oct 2026 resignation.",
            "case_ids": ["ca-hsr-oig-governance-waste-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ne-29",
            "source": "ng-vn-centene",
            "target": "ng-ag-dhcs",
            "edge_type": "audit_finding",
            "label": "Centene $215M Medi-Cal Civil Settlement",
            "amount_display": "$215M CA DOJ settlement (2023)",
            "note": "Resolved CA DOJ allegations of inflated Medi-Cal pharmacy costs (2017–18) without admission of wrongdoing; DHCS also fined Health Net ~$1.1M for MPL misses.",
            "case_ids": ["medical-perm-improper-payments"],
            "corruption_ids": [],
        },
        {
            "id": "ne-30",
            "source": "ng-vn-kaiser",
            "target": "ng-ag-dhcs",
            "edge_type": "audit_finding",
            "label": "Kaiser $556M FCA & $200M DMHC Settlements",
            "amount_display": "$556M DOJ FCA + $200M DMHC",
            "note": "Civil Medicare Advantage risk-adjustment FCA settlement (Jan 2026, no admission of wrongdoing) and DMHC $50M fine + $150M mental-health investment (Oct 2023).",
            "case_ids": ["medical-perm-improper-payments"],
            "corruption_ids": [],
        },
        {
            "id": "ne-31",
            "source": "ng-ig-ious",
            "target": "ng-ag-cpuc-dwr",
            "edge_type": "audit_finding",
            "label": "AB 1167 Prohibited Political Rate Charges",
            "amount_display": "$13M+ barred from PG&E rates",
            "note": "CPUC & Energy & Policy Institute documented $13M+ in prohibited political/promotional costs barred from PG&E ratepayer recovery; CSA 2025-114 audited 2025 wildfires.",
            "case_ids": ["ca-cpuc-pge-wildfire-oversight"],
            "corruption_ids": [],
        },
        {
            "id": "ne-32",
            "source": "ng-ag-cdcr",
            "target": "ng-ag-edd",
            "edge_type": "audit_finding",
            "label": "Missing Inmate Cross-Match (2020)",
            "amount_display": "$400M–$810M subset (2020)",
            "note": "Lack of pre-2021 CDCR-to-EDD inmate data cross-match enabled ~$400M–$810M in fraudulent prison UI claims (strict subset of EDD $20B–$32.6B range).",
            "case_ids": ["edd-prison-inmate-claims", "edd-pandemic-ui-fraud"],
            "corruption_ids": [],
        },
        {
            "id": "ne-33",
            "source": "ng-ag-lahsa",
            "target": "ng-ag-calich",
            "edge_type": "audit_finding",
            "label": "Fiscal Controls Collapse & HUD Severance",
            "amount_display": "$50.8M unrecovered advances",
            "note": "Alvarez & Marsal (Mar 2025) found missing bed/invoice verification across $2.3B–$2.4B LA spend, triggering LA County exit & Nov 2026 permanent HUD CoC removal.",
            "case_ids": ["la-lahsa-oversight-breakdown", "ca-homelessness-24b-state-audit"],
            "corruption_ids": [],
        },
        {
            "id": "ne-34",
            "source": "ng-vn-tutor-perini",
            "target": "ng-ag-lametro-sandag",
            "edge_type": "audit_finding",
            "label": "D Line Sec. 2 Delay Claims (+$296M)",
            "amount_display": "+$296M Nov 2026 ($151M claim)",
            "note": "LA Metro Board Report 2026-0591 sought $296M LOP increase incl. $151M delay-claim settlement as Section 2 slipped to Fall 2027.",
            "case_ids": ["la-measure-a-metro-capital-overruns"],
            "corruption_ids": [],
        },
        # --- C. Legal Political Spend — Strictly Not Fraud (23 edges) ---
        {
            "id": "ne-35",
            "source": "ng-ig-wspa-chevron",
            "target": "ng-pa-lobbying",
            "edge_type": "legal_political",
            "label": "#1 Oil & Gas Lobbying Bloc (Legal)",
            "amount_display": "$56.8M+ (2023–24); WSPA $24.2M",
            "note": "Legal lobbying targeting Legislature, CARB & CEC on refinery caps and climate rules. No illegality.",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ne-36",
            "source": "ng-ig-wspa-chevron",
            "target": "ng-pa-gov2026",
            "edge_type": "legal_political",
            "label": "Chevron / CRC Pro-Becerra 2026 IE (Legal)",
            "amount_display": "$1.0M+ ($500K Chevron + $500K CRC)",
            "note": "Lawful IE contributions to Working Families for Healthy Communities supporting Xavier Becerra + $450K AD-47 IE.",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ne-37",
            "source": "ng-ig-ious",
            "target": "ng-pa-lobbying",
            "edge_type": "legal_political",
            "label": "Record Big-3 IOU Lobbying (Legal)",
            "amount_display": "$60.8M (2019–26); $16.7M 2025–26",
            "note": "Shareholder-funded legal lobbying by PG&E, SCE & Sempra ($16.7M all-time high in 2025–26 Q1–Q6). Not fraud.",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ne-38",
            "source": "ng-ig-ious",
            "target": "ng-pa-gov2026",
            "edge_type": "legal_political",
            "label": "PG&E Co-Funded Anti-Steyer IE (Legal)",
            "amount_display": "Part of $32.3M anti-Steyer IE",
            "note": "PG&E & IBEW Local 1245 co-funded lawful opposition IE against Tom Steyer after Steyer pledged to challenge PG&E's monopoly.",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ne-39",
            "source": "ng-ig-ious",
            "target": "ng-pa-parties",
            "edge_type": "legal_political",
            "label": "Utility Party & Committee Giving (Legal)",
            "amount_display": "$66.8M committees (84% party/ballot)",
            "note": "Nearly 84% ($56M) of Big-3 IOU political giving 2019–26 flowed legally to party central committees, leadership PACs, and ballot measures.",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ne-40",
            "source": "ng-ig-seiu",
            "target": "ng-pa-ballot",
            "edge_type": "legal_political",
            "label": "SEIU-UHW Prop 40 & Prop 29 Campaigns (Legal)",
            "amount_display": "$31.9M (2025–26) + $22.4M (2022)",
            "note": "SEIU-UHW legally sponsored 2026 Prop 40 (defeated billionaire wealth tax) and 2022 Prop 29 dialysis initiative.",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ne-41",
            "source": "ng-ig-seiu",
            "target": "ng-pa-lobbying",
            "edge_type": "legal_political",
            "label": "#2 All-Time CA Lobbying Union (Legal)",
            "amount_display": ">$80M since 2005 ($7.35M 2023–24)",
            "note": "Legal advocacy on Medi-Cal/IHSS caregiver wages, state employee payroll, and healthcare staffing (SB 525).",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ne-42",
            "source": "ng-ig-seiu",
            "target": "ng-pa-gov2026",
            "edge_type": "legal_political",
            "label": "2026 Governor Max Donations & IEs (Legal)",
            "amount_display": "$78.4K max Becerra + $1M Swalwell IE",
            "note": "SEIU CA & Local 2015 lawfully gave maximum direct donations to Becerra after backing Swalwell prior to his Apr 2026 withdrawal.",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ne-43",
            "source": "ng-ig-cta",
            "target": "ng-pa-ballot",
            "edge_type": "legal_political",
            "label": "CTA Issues PAC & Prop 3 Tax Extension (Legal)",
            "amount_display": "$80.3M (2025–26); $40M+ Prop 3",
            "note": "Lawful ballot campaign passing 2026 Prop 3 (~$15B/yr K–14 school tax extension) and protecting Prop 98 guarantees.",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ne-44",
            "source": "ng-ig-cta",
            "target": "ng-pa-lobbying",
            "edge_type": "legal_political",
            "label": "#4 All-Time CA Lobbying Union (Legal)",
            "amount_display": "$70M+ since 2005 ($3.1M+ 2024)",
            "note": "Legal Sacramento lobbying on K–12 funding formulas, charter school rules, and education budgets.",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ne-45",
            "source": "ng-ig-cha-cma",
            "target": "ng-pa-ballot",
            "edge_type": "legal_political",
            "label": "Prop 35 Medi-Cal MCO Tax Coalition (Legal)",
            "amount_display": "$55.0M unopposed (Passed 2024)",
            "note": "Lawful ballot measure permanently dedicating billions in Medi-Cal MCO tax revenues to hospital & physician rates.",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ne-46",
            "source": "ng-ig-cha-cma",
            "target": "ng-pa-parties",
            "edge_type": "legal_political",
            "label": "CHCI Bipartisan Party Transfers (Legal)",
            "amount_display": "$2.41M+ ($1.26M CDP / $150K CAGOP)",
            "note": "California Hospitals Committee on Issues lawfully transfers funds to both state parties and legislative caucuses.",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ne-47",
            "source": "ng-ig-realtors-caa",
            "target": "ng-pa-ballot",
            "edge_type": "legal_political",
            "label": "Props 33/34 (CAA) & Prop 37 (CAR) (Legal)",
            "amount_display": "$129M+ CAA (2024); $5M+ CAR (2026)",
            "note": "CAA spent $129M+ defeating Prop 33 rent control and passing Prop 34; CAR backed 2026 Prop 37 homebuyer loans (legal).",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ne-48",
            "source": "ng-ig-realtors-caa",
            "target": "ng-pa-gov2026",
            "edge_type": "legal_political",
            "label": "CAR Anti-Steyer IE & Becerra Max (Legal)",
            "amount_display": "Part of $32.3M IE + $78.4K max",
            "note": "California Association of Realtors co-funded anti-Steyer IE and made legal max contribution to Xavier Becerra.",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ne-49",
            "source": "ng-ig-tech-vc",
            "target": "ng-pa-ballot",
            "edge_type": "legal_political",
            "label": "Building a Better CA PAC (Props 40–42)",
            "amount_display": "~$400M (2025–26 cycle)",
            "note": "Finance & tech donors lawfully spent ~$400M defeating Prop 40 ($149M+) and backing Props 41 & 42 ($200M+).",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ne-50",
            "source": "ng-ig-tech-vc",
            "target": "ng-pa-gov2026",
            "edge_type": "legal_political",
            "label": "Pro-Mahan IEs & Meta METAC (Legal)",
            "amount_display": "$29.5M Mahan IE + $999K Becerra",
            "note": "Silicon Valley investors funded $29.5M pro-Mahan IEs; Meta's $20M AI PAC spent $999K supporting Becerra (legal).",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ne-51",
            "source": "ng-ig-tech-vc",
            "target": "ng-pa-behested",
            "edge_type": "legal_political",
            "label": "2020 COVID Form 803 Behested Gifts (Legal)",
            "amount_display": "$37M+ ($27M Meta + $10M Google)",
            "note": "Lawful disclosed Form 803 philanthropic contributions during the 2020 COVID relief behested surge ($226M+ total).",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ne-52",
            "source": "ng-ig-ccpoa",
            "target": "ng-ag-cdcr",
            "edge_type": "public_contract",
            "label": "CDCR Bargaining Unit 6 Labor Contract",
            "amount_display": "~$1B 3-yr compensation deal",
            "note": "CCPOA represents ~26,000 CDCR officers inside California's $14.6B corrections budget ($521M–$589M/yr overtime).",
            "case_ids": ["ca-cdcr-prison-cost-surge"],
            "corruption_ids": [],
        },
        {
            "id": "ne-53",
            "source": "ng-ig-ccpoa",
            "target": "ng-pa-gov2026",
            "edge_type": "legal_political",
            "label": "Gubernatorial & Anti-Steyer Spend (Legal)",
            "amount_display": "$9.3M+ (2001–24) + 2026 IE",
            "note": "Lawful political spending incl. $2.9M to Newsom committees, Prop 1/36, and 2026 anti-Steyer IE coalition.",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ne-54",
            "source": "ng-vn-kaiser",
            "target": "ng-pa-behested",
            "edge_type": "legal_political",
            "label": "Top 2020 Behested Donor (Legal)",
            "amount_display": "$34.5M ($9.75M + $25M DAF)",
            "note": "Kaiser was top 2020 Form 803 donor on Gov. Newsom's behalf plus $1.2M–$2.24M/yr legal lobbying. No quid pro quo established.",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ne-55",
            "source": "ng-vn-mckinsey",
            "target": "ng-pa-behested",
            "edge_type": "legal_political",
            "label": "April 2020 Behested Pro Bono Gift (Legal)",
            "amount_display": "$250K Form 803 (CA Forward)",
            "note": "Disclosed legal behested payment 3 months before CDPH contract; McKinsey stated work was unrelated. No quid pro quo proven.",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ne-56",
            "source": "ng-vn-centene",
            "target": "ng-pa-gov2026",
            "edge_type": "legal_political",
            "label": "Centene 2026 Becerra & IE Giving (Legal)",
            "amount_display": "$178.4K ($78.4K max + $100K IE)",
            "note": "Lawful 2026 contributions on top of $5M+ 2018–23 CA political/lobbying footprint. No quid pro quo established.",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ne-57",
            "source": "ng-vn-deloitte",
            "target": "ng-pa-lobbying",
            "edge_type": "legal_political",
            "label": "Registered Sacramento IT Lobbying (Legal)",
            "amount_display": "CAL-ACCESS lobbying & PACs",
            "note": "Deloitte, Accenture, CGI, Molina, Tutor Perini & WSP maintain lawful Sacramento lobbying/PAC registrations. No quid pro quo established.",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ne-58",
            "source": "ng-pa-parties",
            "target": "ng-pa-gov2026",
            "edge_type": "legal_political",
            "label": "Direct Party Nominee Support (Legal)",
            "amount_display": "$995K CDP → Becerra; $1.34M CAGOP → Hilton",
            "note": "CDP ($69.8M total cycle spend) and CAGOP ($35.3M) lawfully transferred maximum party support to general-election nominees.",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ne-59",
            "source": "ng-ag-local-gov",
            "target": "ng-pa-lobbying",
            "edge_type": "legal_political",
            "label": "Local & Regional Govs Collective Lobbying (Legal)",
            "amount_display": "$55M+ (2023–24 collective)",
            "note": "Counties, cities, school districts, and regional authorities collectively spent $55M+ on lawful Sacramento advocacy (CAL-ACCESS).",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ne-60",
            "source": "ng-vn-wsp",
            "target": "ng-pa-ballot",
            "edge_type": "legal_political",
            "label": "2008 Prop 1A Bond Campaign Gift (Legal)",
            "amount_display": "$107K (within $837K eng. sector)",
            "note": "WSP USA (then Parsons Brinckerhoff) contributed $107K legally to the 2008 Prop 1A HSR bond measure. No illegality.",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ne-61",
            "source": "ng-ag-calich",
            "target": "ng-ag-local-gov",
            "edge_type": "public_contract",
            "label": "State Homelessness Grants to Counties & Cities",
            "amount_display": "58 counties / 482 cities",
            "note": "State HHAP & Homekey allocations flow through decentralized county, city, and CoC grantees (Sacramento, San Diego, OC, Alameda).",
            "case_ids": ["ca-homelessness-24b-state-audit"],
            "corruption_ids": [],
        },
        # --- D. Verified Criminal / Bribery Cases (7 edges) ---
        {
            "id": "ne-62",
            "source": "ng-cc-la-homeless",
            "target": "ng-ag-lahsa",
            "edge_type": "criminal_case",
            "label": "Abundant Blessings $23M Fraud Plea",
            "amount_display": "$23M contracts ($10M+ pocketed)",
            "note": "Alexander Soofer pleaded guilty Sept 2026 to stealing $10M+ of $23M in LAHSA/SSG homelessness contracts for luxury real estate.",
            "case_ids": ["la-lahsa-oversight-breakdown"],
            "corruption_ids": ["CA-CORR-11"],
        },
        {
            "id": "ne-63",
            "source": "ng-cc-la-homeless",
            "target": "ng-ag-calich",
            "edge_type": "criminal_case",
            "label": "Shangri-La $25.9M Homekey Indictment",
            "amount_display": "$25.9M HCD grant (Pending)",
            "note": "USAO-CDCA indicted Shangri-La CFO Cody Holmes (Oct 2025) over alleged falsified bank balances on HCD Homekey grant; presumed innocent pending trial.",
            "case_ids": ["ca-homelessness-24b-state-audit"],
            "corruption_ids": ["CA-CORR-12"],
        },
        {
            "id": "ne-64",
            "source": "ng-cc-sf-dpw",
            "target": "ng-ag-sf-city",
            "edge_type": "criminal_case",
            "label": "SF DPW / Recology / SFPUC Bribery Ring",
            "amount_display": "$138M Recology + 7 yr / 4 yr terms",
            "note": "Proven criminal bribery ring (Mohammed Nuru, Recology SF subsidiaries, Harlan Kelly Jr.) rigging SF garbage rates and municipal contracts.",
            "case_ids": [],
            "corruption_ids": ["CA-CORR-05", "CA-CORR-06", "CA-CORR-07"],
        },
        {
            "id": "ne-65",
            "source": "ng-cc-andrew-do",
            "target": "ng-ag-local-gov",
            "edge_type": "criminal_case",
            "label": "Orange County COVID Relief Bribery",
            "amount_display": ">$10M steered ($550K+ bribes)",
            "note": "Former OC Supervisor Andrew Do (R) sentenced June 2025 to 5 years federal prison for steering >$10M in federal COVID funds via bribery.",
            "case_ids": [],
            "corruption_ids": ["CA-CORR-01"],
        },
        {
            "id": "ne-66",
            "source": "ng-cc-thao-duong",
            "target": "ng-ag-local-gov",
            "edge_type": "criminal_case",
            "label": "Oakland Waste & Housing Bribery Verdict",
            "amount_display": "$170K proven bribes (Dec 22, 2026)",
            "note": "Federal jury convicted former Oakland Mayor Sheng Thao (D), Andre Jones, and Cal Waste Solutions' David & Andy Duong for municipal contract bribery.",
            "case_ids": [],
            "corruption_ids": ["CA-CORR-09"],
        },
        {
            "id": "ne-67",
            "source": "ng-cc-williamson",
            "target": "ng-pa-parties",
            "edge_type": "criminal_case",
            "label": "Dormant Campaign Account Theft",
            "amount_display": "$225K stolen + $1.72M tax fraud",
            "note": "Former Newsom Chief of Staff Dana Williamson sentenced Dec 10, 2026 to 2 years prison for siphoning $225K from dormant Becerra campaign accounts (Becerra not accused of wrongdoing).",
            "case_ids": [],
            "corruption_ids": ["CA-CORR-10"],
        },
        {
            "id": "ne-68",
            "source": "ng-cc-la-cityhall",
            "target": "ng-ag-local-gov",
            "edge_type": "criminal_case",
            "label": "LA City Hall RICO & County Contract Bribery",
            "amount_display": "Huizar 13 yrs; Chan 12 yrs; MRT 3.5 yrs",
            "note": "Federal convictions across LA City Hall zoning/PLUM (Huizar, Chan, Englander) and LA County Supervisor Mark Ridley-Thomas (USC contract bribery).",
            "case_ids": [],
            "corruption_ids": ["CA-CORR-02", "CA-CORR-03", "CA-CORR-04"],
        },
    ]

    return {
        "title": "California Public Spending & Political Influence Network (2018–2026)",
        "subtitle": "Interactive relationship explorer mapping public agencies, major contractors, legal political stakeholders, and adjudicated corruption cases",
        "disclaimer": (
            "Edges strictly distinguish four non-equivalent relationship types: Public Contract / Budget Flow, "
            "Audit Finding / Overrun, Legal Political Spend (Not Fraud), and Verified Criminal / Bribery Case. "
            "Legal political advocacy and public contracting do NOT imply corruption or quid pro quo."
        ),
        "groups": groups,
        "edge_types": edge_types,
        "nodes": nodes,
        "edges": edges,
    }


def build_entity_directory(
    w8_k12_data: dict[str, Any],
    w8_energy_data: dict[str, Any],
    w8_transit_data: dict[str, Any],
    w8_justice_data: dict[str, Any],
    w9_grants_data: dict[str, Any],
    w9_sd_data: dict[str, Any],
    w9_nonprofit_data: dict[str, Any],
    w9_proc_data: dict[str, Any],
    w10_healthcare_data: dict[str, Any],
    w10_payroll_data: dict[str, Any],
    w10_procurement_data: dict[str, Any],
    w10_nonprofit_data: dict[str, Any],
    w11_cms_data: dict[str, Any],
    w11_water_housing_data: dict[str, Any],
    w11_disaster_data: dict[str, Any],
    w12_doj_data: dict[str, Any],
    w12_csa_data: dict[str, Any],
    w12_oag_data: dict[str, Any],
    w12_fppc_data: dict[str, Any],
    w13_e00_data: dict[str, Any],
    w13_e10_data: dict[str, Any],
    w13_mt_data: dict[str, Any],
    w13_hb_data: dict[str, Any],
    w14_ngo_data: dict[str, Any],
    w14_agy_data: dict[str, Any],
    w14_off_data: dict[str, Any],
    w14_bnd_data: dict[str, Any],
    w15_ngo_data: dict[str, Any],
    w15_rev_data: dict[str, Any],
    w15_sd_data: dict[str, Any],
    w15_it_data: dict[str, Any],
    w15_exp_data: dict[str, Any],
    w15_pen_data: dict[str, Any],
    w16_entities_payload: dict[str, Any],
    w17_entities_payload: dict[str, Any],
    w18_entities_payload: dict[str, Any],
    w19_entities_payload: dict[str, Any],
    w20_entities_payload: dict[str, Any],
    w21_entities_payload: dict[str, Any],
    w22_entities_payload: dict[str, Any],
    w23_entities_payload: dict[str, Any],
    w24_entities_payload: dict[str, Any],
    w25_entities_payload: dict[str, Any],
    w26_entities_payload: dict[str, Any],
    w27_entities_payload: dict[str, Any],
) -> list[dict[str, Any]]:
    """Cross-audit index of recurring agencies, contractors, interest groups, and corruption defendants."""
    entities: list[dict[str, Any]] = [
        # --- Public Agencies & Intermediaries ---
        {
            "id": "ent-edd",
            "name": "Employment Development Department (EDD)",
            "type": "Public Agency",
            "role": "State administrator of Unemployment Insurance (UI), Disability Insurance & Paid Family Leave",
            "exposure_spend_note": "$20.0B–$32.6B pandemic UI fraud ($5.9B+ recovered), $1.5B CY 2023–24 improper payments, ~$21B federal UI loan debt ($643M FY25–26 GF interest), $1.26B EDDNext IT rebuild, plus $400M–$1.3B+ SDI doctor-impersonation fraud wave.",
            "political_activity_note": None,
            "case_ids": [
                "edd-pandemic-ui-fraud",
                "edd-prison-inmate-claims",
                "edd-post-pandemic-improper-payments",
                "ca-eddnext-modernization",
                "edd-sdi-doctor-impersonation-fraud-wave",
            ],
            "corruption_ids": ["CA-CORR-WELF-01"],
        },
        {
            "id": "ent-dhcs",
            "name": "Department of Health Care Services (DHCS / Medi-Cal)",
            "type": "Public Agency",
            "role": "Administrator of Medi-Cal (~$220B/yr All Funds covering 14M+ Californians)",
            "exposure_spend_note": "On State High-Risk list since 2007 (expanded Oct 2026 to provider payments): $2.0B identified overpayments (FY21–25), ~$16B/yr PERM exposure, >26,000 uninvestigated top-decile providers ($12B billings), $178.7M Randall Rx fraud, Drug Medi-Cal & ADHC/DME waves; funds ~91% of CalOptima Health.",
            "political_activity_note": "Regulates Medi-Cal managed care plans and hospitals that spent $55M+ to pass Prop 35 (2024) locking in ~$35B in MCO tax provider reimbursements.",
            "case_ids": [
                "medical-perm-improper-payments",
                "medical-pharmacy-fraud-randall",
                "medical-hospice-fraud-la",
                "medical-dmfea-ihss-enforcement",
                "oc-caloptima-state-audit",
                "ca-drug-medi-cal-rehab-riviera-fraud",
                "la-adhc-home-health-dme-fraud-wave",
                "ca-dds-regional-centers-behavioral-health-telehealth",
            ],
            "corruption_ids": [],
        },
        {
            "id": "ent-cdss",
            "name": "California Department of Social Services (CDSS)",
            "type": "Public Agency",
            "role": "Supervises county-administered CalFresh (SNAP), CalWORKs, IHSS, subsidized child care & foster care STRTPs",
            "exposure_spend_note": "$361M+ reimbursed EBT skimming theft (cut 83% via 2025 chip cards); newly added to High-Risk list Dec 2025 over 10.98% CalFresh PER exposing CA to ~$2.45B–$2.5B/yr federal OBBBA penalties; audited on subsidized child care improper payments and foster-care STRTP/DCFS oversight.",
            "political_activity_note": None,
            "case_ids": [
                "cdss-ebt-skimming-theft",
                "cdss-calfresh-payment-error-rate",
                "ca-homelessness-24b-state-audit",
                "ca-dca-breeze-and-child-welfare-it-overruns",
                "ca-subsidized-child-care-fraud-oversight",
                "ca-foster-care-strtp-dcfs-contracting-audits",
            ],
            "corruption_ids": ["CA-CORR-WELF-02"],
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
            "exposure_spend_note": "$2.3B–$2.4B audited City LA spend; $50.8M unrecovered Measure H advances; LA County pulled ~$350M/yr (July 2026) and HUD severed ~$150M+ federal funding (Nov 2026) as Measure A (~$1.1B/yr) shifted funding to County HSH & LACAHSA.",
            "political_activity_note": "Subcontracted CBO ecosystem backed LA County Measure A (~$1B/yr permanent sales tax) and statewide housing bonds; weak pass-through controls exploited in Abundant Blessings ($23M) fraud.",
            "case_ids": ["la-lahsa-oversight-breakdown", "ca-homelessness-24b-state-audit", "la-measure-a-metro-capital-overruns"],
            "corruption_ids": ["CA-CORR-11"],
        },
        {
            "id": "ent-cdcr",
            "name": "Dept. of Corrections & Rehabilitation (CDCR)",
            "type": "Public Agency",
            "role": "Operates California's 30+ state prisons, correctional health care (CCHCS) and parole system",
            "exposure_spend_note": "$14.6B FY 2026–27 budget; per-inmate cost surged +190% to $142,000/yr; ~15,000 empty beds; $2.5B deferred maintenance; $521M–$589M/yr custody overtime; lacked pre-2021 EDD inmate cross-match; CCHCS/DSH registry staffing escalations.",
            "political_activity_note": "Correctional officers' union CCPOA contributed $9.3M+ over 20 years ($2.9M to Newsom, $300K Prop 36) and secured a ~$1B 3-year labor contract.",
            "case_ids": [
                "ca-cdcr-prison-cost-surge",
                "edd-prison-inmate-claims",
                "ca-dsh-cchcs-registry-staffing-ist-waitlist",
            ],
            "corruption_ids": [],
        },
        {
            "id": "ent-fiscal-sco",
            "name": "Department of FISCal & State Controller's Office (SCO)",
            "type": "Public Agency",
            "role": "Statewide financial accounting system (FI$Cal), disbursement, payroll, RDA clawback reviews & ACFR compilation",
            "exposure_spend_note": "$1.06B–$1.2B+ FI$Cal development + $113M+/yr O&M; chronically late ACFR on High-Risk list since 2020; $254M scrapped MyCalPAYS + $1.24B CSPS payroll successor; ordered hundreds of millions in unallowable post-2011 RDA asset transfers returned (incl. $170.8M Cerritos & $170.0M Oakland).",
            "political_activity_note": None,
            "case_ids": ["ca-fiscal-accounting-overruns", "ca-mycalpays-scrapped-and-csps", "ca-rda-dissolution-asset-clawbacks"],
            "corruption_ids": [],
        },
        {
            "id": "ent-cdt-dmv",
            "name": "CA Dept. of Technology (CDT) & Dept. of Motor Vehicles (DMV)",
            "type": "Public Agency",
            "role": "Statewide IT project approval/oversight (> $5M projects), Middle-Mile Broadband & motor vehicle / CDL licensing",
            "exposure_spend_note": "CDT on High-Risk list since 2015 ($3.7B portfolio, zero troubled projects halted since 2016); DMV DXP nearly doubled (+97%) from $388.9M to $767.1M and slipped to 2029; Middle-Mile Broadband scaled from $3.25B to $4.3B+; federal CDL bribery convictions across Salinas, Sacramento & Bakersfield DMV offices.",
            "political_activity_note": None,
            "case_ids": [
                "ca-state-it-oversight-cdt-portfolio",
                "ca-dmv-dxp-overruns",
                "ca-oracle-nobid-software-scandal-2001",
                "ca-dca-breeze-and-child-welfare-it-overruns",
                "ca-middle-mile-broadband-cost-escalation",
                "ca-dmv-cdl-bribery-and-oversight-failures",
            ],
            "corruption_ids": ["CA-CORR-DMV-01", "CA-CORR-DMV-02"],
        },
        {
            "id": "ent-dwr-caloes",
            "name": "Dept. of Water Resources (DWR) & Cal OES",
            "type": "Public Agency",
            "role": "State water infrastructure, dam safety, flood levees, drought forecasting & emergency procurement/disaster response",
            "exposure_spend_note": "Water High-Risk since 2013: 2017 Oroville Dam spillway failure ($1.1B rebuild, 188K evacuated), 57 poor/unsatisfactory dams ($28B repair backlog), $20.12B Delta Tunnel (+25%), 2001 $42.6B emergency energy contracts, CSA 2022-106 drought-forecast gaps; Cal OES led $3.7B+ emergency no-bid COVID contracts & audited in CSA 2025-114 on 2025 wildfire alerts.",
            "political_activity_note": None,
            "case_ids": [
                "ca-water-dams-levees-and-delta-conveyance",
                "ca-oroville-dam-spillway-failure-2017",
                "ca-energy-crisis-2000-2001",
                "ca-pandemic-nobid-procurement",
                "ca-cpuc-pge-wildfire-oversight",
                "swrcb-safer-drinking-water-dwr-drought-grants",
                "cal-fire-wildfire-prevention-fuel-break-overstatement",
            ],
            "corruption_ids": [],
        },
        {
            "id": "ent-calich-hcd",
            "name": "Cal ICH & Dept. of Housing and Community Development (HCD)",
            "type": "Public Agency",
            "role": "Statewide homelessness policy coordination, Homekey / HHAP grants, multifamily housing & former Enterprise Zone oversight",
            "exposure_spend_note": "Oversaw/coordinated $24B FY 2018–23 homelessness allocation (3 of 5 audited programs lacked outcome data); HCD's $25.9M Thousand Oaks Homekey grant targeted in pending Shangri-La indictment; administers $1.2B/yr of California's $2.92B/yr subsidized housing pipeline where LIHTC units average $632K–$661K+; historically oversaw $4.8B Enterprise Zone tax-credit program abolished in 2013.",
            "political_activity_note": "Elevated in FY 2026–27 into standalone California Housing & Homelessness Agency ($2.24B state funds) following BCSH split.",
            "case_ids": [
                "ca-homelessness-24b-state-audit",
                "ca-lihtc-affordable-housing-cost-escalation",
                "ca-enterprise-zones-tax-credit-waste-abolition",
            ],
            "corruption_ids": ["CA-CORR-12"],
        },
        {
            "id": "ent-caloptima",
            "name": "CalOptima Health (Orange County Health Authority)",
            "type": "Public Agency",
            "role": "Orange County's sole public Medi-Cal managed care plan (~$4.0B–$4.2B/yr serving ~938,000 members)",
            "exposure_spend_note": "CSA Report 2022-112 (May 2023) found $675M unspent Medi-Cal surplus above $570M prudent reserve and $90M unused IGT funds; subsequently committed $526.2M to provider rate augmentations through Dec 2026.",
            "political_activity_note": None,
            "case_ids": ["oc-caloptima-state-audit", "medical-perm-improper-payments"],
            "corruption_ids": [],
        },
        {
            "id": "ent-la-metro",
            "name": "Los Angeles County Metropolitan Transportation Authority (LA Metro)",
            "type": "Public Agency",
            "role": "Regional transit builder & operator funded by Measure R, Measure M, Prop A and FTA grants",
            "exposure_spend_note": "D (Purple) Line Extension escalated from $4.2B (2008) / ~$8.2B baselines to $9.7B–$10.0B+ LOP (incl. proposed +$296M Nov 2026 on Sec. 2); Sepulveda heavy-rail LPA carries $24.2B prelim estimate vs. $10B Measure M.",
            "political_activity_note": None,
            "case_ids": ["la-measure-a-metro-capital-overruns"],
            "corruption_ids": [],
        },
        {
            "id": "ent-sandag",
            "name": "San Diego Association of Governments (SANDAG)",
            "type": "Public Agency",
            "role": "San Diego regional transportation planning, TransNet sales-tax administrator & SR-125 toll operator",
            "exposure_spend_note": "OIPA 2024 audits exposed 15+ months of concealed ETAN SR-125 toll billing breakdowns (~$2M direct loss), a rushed $33.5M Deloitte/A-to-Be replacement, and 229 internal OIPA recommendations (112 open Aug 2026).",
            "political_activity_note": None,
            "case_ids": ["sandag-transnet-toll-road-audit"],
            "corruption_ids": [],
        },
        {
            "id": "ent-sf-hrc",
            "name": "San Francisco Human Rights Commission (HRC), HSH & SFUSD",
            "type": "Public Agency",
            "role": "San Francisco municipal equity/grant agency (Dream Keeper), homelessness dept (HSH) & school district (SFUSD)",
            "exposure_spend_note": "$4.6M of $6.3M HRC noncontract spending audited as ineligible (Mar 2026 felony conflict charges against former chief Sheryl Davis — presumed innocent); 159 no-bid HSH contracts; $34M–$35M scrapped SFUSD EMPowerSF payroll.",
            "political_activity_note": None,
            "case_ids": ["sf-dream-keeper-initiative-audit", "sfusd-empowersf-payroll-failure", "sf-homelessness-nonprofit-contract-oversight"],
            "corruption_ids": [],
        },
        # --- Private Contractors & Vendors (18) ---
        {
            "id": "ent-deloitte",
            "name": "Deloitte Consulting LLP",
            "type": "Private Contractor",
            "role": "Major California IT systems integrator across EDD, DMV, Judicial Council, SANDAG & state agencies",
            "exposure_spend_note": "$270M+ in EDD contracts ($152M UI Online/PUA + $118M COVID incl. $55M no-bid call center); Phase 2 SI for $767M DMV DXP; primary developer on $500M scrapped CCMS; $28.7M sole-source SANDAG SR-125 toll replacement.",
            "political_activity_note": "Maintains registered Sacramento lobbying operations and lawful bipartisan state/federal PAC contributions (CAL-ACCESS / Digital Democracy; legal activity, no quid pro quo).",
            "case_ids": ["edd-pandemic-ui-fraud", "ca-eddnext-modernization", "ca-dmv-dxp-overruns", "ca-ccms-scrapped-court-it", "ca-state-it-oversight-cdt-portfolio", "sandag-transnet-toll-road-audit"],
            "corruption_ids": [],
        },
        {
            "id": "ent-accenture",
            "name": "Accenture LLP",
            "type": "Private Contractor",
            "role": "Primary ERP systems integrator for FI$Cal, CalSAWS welfare platform, DCA BreEZe & EDD anti-fraud support",
            "exposure_spend_note": "Primary SI on $1.06B+ FI$Cal (20-year rollout); DCA BreEZe licensing IT escalated from $28M to $96M+ (Phase 3 dropped); $432M CalSAWS maintenance/enhancement base contract (2025–2032); partnered with Workday in losing 2025 CSPS bid protest.",
            "political_activity_note": "Registered Sacramento lobbying presence within multi-billion-dollar California public-benefits IT ecosystem (legal activity).",
            "case_ids": ["ca-fiscal-accounting-overruns", "ca-dca-breeze-and-child-welfare-it-overruns", "edd-pandemic-ui-fraud", "ca-mycalpays-scrapped-and-csps", "ca-state-it-oversight-cdt-portfolio"],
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
            "role": "Heavy civil design-build contractor for High-Speed Rail CP 1 & LA Metro D Line Section 2",
            "exposure_spend_note": "HSR CP1 escalated from ~$1.0B (2013) to $3.6B+ across 651+ change orders; Tutor Perini / O&G JV on LA Metro D Line Sec. 2 ($2.44B → $2.87B proposed Nov 2026 incl. $151M delay-claim settlement).",
            "political_activity_note": "Made lawful state political contributions including $25K to Gov. Newsom's 2021 anti-recall committee and 2018 gubernatorial contributions (legal activity).",
            "case_ids": ["ca-high-speed-rail-cost-overruns", "la-measure-a-metro-capital-overruns"],
            "corruption_ids": [],
        },
        {
            "id": "ent-sap",
            "name": "SAP Public Services",
            "type": "Private Contractor",
            "role": "Fired system integrator on California's scrapped MyCalPAYS payroll project & software base for SFUSD EMPowerSF",
            "exposure_spend_note": "Terminated Feb 2013 after $254M MyCalPAYS spend ($59M settlement June 2016; ~$195M net sunk cost); SAP foundation also used in SFUSD's scrapped $34M–$35M EMPowerSF rollout.",
            "political_activity_note": None,
            "case_ids": ["ca-mycalpays-scrapped-and-csps", "ca-state-it-oversight-cdt-portfolio", "sfusd-empowersf-payroll-failure"],
            "corruption_ids": [],
        },
        {
            "id": "ent-cgi",
            "name": "CGI Technologies and Solutions Inc.",
            "type": "Private Contractor",
            "role": "Primary Solution Integrator awarded California State Payroll System (CSPS) contract in March 2025 & FTB EDR",
            "exposure_spend_note": "Lead vendor for $1.241B 6-year CSPS implementation replacing legacy payroll across 158 departments; previously delivered $399M FTB EDR tax system ($2.6B+ collected).",
            "political_activity_note": "Registered California lobbyist employer (CA SOS Lobbying Directory) and lawful PAC contributor (Transparency USA / CAL-ACCESS).",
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
            "role": "Rail/transit program management engineers (WSP/HNTB) & financial/performance auditors (KPMG)",
            "exposure_spend_note": "WSP won $700M+ HSR Rail Delivery Partner contract ($1B+ cumulative); HNTB advised SANDAG on SR-125 toll oversight; KPMG audited late ACFR (2025-602) and refunded $126K in HSR rate-cap overbilling.",
            "political_activity_note": "WSP (formerly Parsons Brinckerhoff) contributed $107K legally to the 2008 Prop 1A bond campaign and maintains registered Sacramento lobbying (legal activity).",
            "case_ids": ["ca-high-speed-rail-cost-overruns", "ca-hsr-oig-governance-waste-2026", "ca-fiscal-accounting-overruns", "sandag-transnet-toll-road-audit", "city-of-industry-no-bid-contracting-audit"],
            "corruption_ids": [],
        },
        {
            "id": "ent-mckinsey",
            "name": "McKinsey & Company",
            "type": "Private Contractor",
            "role": "Management & emergency operations consultancy retained on no-bid COVID-19 contracts",
            "exposure_spend_note": "$19M+ verified COVID-19 no-bid state contracts ($6M July 2020 CDPH + $13M two-month Feb 2021 GovOps vaccine distribution); separately paid $573M nationwide opioid settlement (Feb 2021).",
            "political_activity_note": "Made a legal, disclosed $250,000 Form 803 behested payment (pro bono consulting to CA Forward) in April 2020 at Gov. Newsom's behest (no quid pro quo proven).",
            "case_ids": ["ca-pandemic-nobid-procurement"],
            "corruption_ids": [],
        },
        {
            "id": "ent-infosys",
            "name": "Infosys Limited",
            "type": "Private Contractor",
            "role": "Systems integrator contracted to build SFUSD's custom EMPowerSF payroll/HR platform",
            "exposure_spend_note": "Built $13.7M initial EMPowerSF system on SAP software (escalating to $34M–$35M with emergency stabilization before SFUSD scrapped it in July 2025 after pay errors hit 3,000+ staff).",
            "political_activity_note": None,
            "case_ids": ["sfusd-empowersf-payroll-failure"],
            "corruption_ids": [],
        },
        {
            "id": "ent-ibm",
            "name": "IBM Corporation",
            "type": "Private Contractor",
            "role": "State mainframe infrastructure, CA-MMIS Medicaid claims consortium & enterprise IT vendor",
            "exposure_spend_note": "$400M+ CA-MMIS 10-year consortium share + CDT/FTB mainframe Enterprise Licensing Agreements (FTB ELA rising from $2.40M/yr to $4.31M/yr).",
            "political_activity_note": "Registered California lobbyist employer; SEC proxy filing documented $1,083,050 in California lobbying from 2010–2023 (legal activity).",
            "case_ids": ["ca-state-it-oversight-cdt-portfolio"],
            "corruption_ids": [],
        },
        {
            "id": "ent-centene",
            "name": "Centene Corporation / Health Net of California",
            "type": "Private Contractor",
            "role": "Major Medi-Cal managed care insurer covering ~2 million California enrollees",
            "exposure_spend_note": "Paid $215M civil settlement to California DOJ (Feb 2023) resolving alleged Medi-Cal pharmacy overbilling without admission of wrongdoing; fined ~$1.1M by DHCS for MPL quality misses.",
            "political_activity_note": "Spent $5M+ on legal California lobbying and political contributions (2018–2023) plus $78.4K max to Xavier Becerra and $100K to a pro-Becerra IE in 2026 (no quid pro quo).",
            "case_ids": ["medical-perm-improper-payments"],
            "corruption_ids": [],
        },
        {
            "id": "ent-kaiser",
            "name": "Kaiser Permanente (Kaiser Foundation Health Plan, Inc.)",
            "type": "Private Contractor",
            "role": "Integrated healthcare system holding direct no-bid Medi-Cal contract (~1.1M members) & top CalPERS plan",
            "exposure_spend_note": "Paid $556M DOJ Medicare Advantage risk-adjustment FCA settlement (Jan 2026, no admission of wrongdoing) and $200M CA DMHC behavioral-health settlement ($50M fine + $150M investment, Oct 2023).",
            "political_activity_note": "Top 2020 Form 803 behested-payment donor on Gov. Newsom's behalf ($34.5M: $9.75M direct + $25M DAF) alongside $1.2M–$2.24M/yr legal Sacramento lobbying (no quid pro quo).",
            "case_ids": ["medical-perm-improper-payments"],
            "corruption_ids": [],
        },
        {
            "id": "ent-molina",
            "name": "Molina Healthcare of California",
            "type": "Private Contractor",
            "role": "Medi-Cal managed care insurer (~$3.9B/yr projected revenue across 5 major counties starting 2024)",
            "exposure_spend_note": "Expanded to ~1.2M Medi-Cal enrollees under DHCS 2024 contracts (subcontracting 50% of LA County membership to Health Net after competitor protests); monitored under DMHC Plan Reports.",
            "political_activity_note": "Registered Sacramento lobbying and industry advocacy via California Association of Health Plans PAC ($1.79M cumulative; legal activity).",
            "case_ids": ["medical-perm-improper-payments"],
            "corruption_ids": [],
        },
        # --- Interest Groups, Unions & Corporations (11) ---
        {
            "id": "ent-wspa",
            "name": "Western States Petroleum Association (WSPA)",
            "type": "Interest Group & Utility",
            "role": "Oil & gas industry trade association — #1 California lobbying spender in 2024",
            "exposure_spend_note": "$24.24M+ spent on legal state lobbying in 2023–2024 ($6.94M in 2023; $17.3M+ in 2024; $56.8M+ wider oil/gas sector).",
            "political_activity_note": "Lobbies Legislature, CARB & CEC on refinery margin caps (SBX1-2), fuel taxes & Cap-and-Invest; achieved desired outcome on 2/3 of 18 public-position bills in 2023–24 (legal).",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ent-chevron",
            "name": "Chevron U.S.A., Inc.",
            "type": "Interest Group & Utility",
            "role": "Oil & gas corporation — top-3 California lobbying spender in every session since 2011",
            "exposure_spend_note": "$11.20M in 2023 (#1 spender) + $3.0M in Q1 2024 ($77.6M+ cumulative legal lobbying since 2005) + $500K to pro-Becerra 2026 IE.",
            "political_activity_note": "Lobbies CEC, CARB, CPUC & Legislature on Low Carbon Fuel Standard, refinery rules, climate disclosure & fuel taxes (legal).",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ent-pge-ious",
            "name": "PG&E, Southern California Edison & Sempra (Big-3 IOUs)",
            "type": "Interest Group & Utility",
            "role": "CPUC-regulated monopoly electric & gas utilities backed by $21B AB 1054 Wildfire Fund",
            "exposure_spend_note": "2000–01 Energy Crisis ($40B–$45B cost, PG&E 2001 bankruptcy); $456M interim PG&E rate hike (Nov 2026); $13M+ prohibited political costs stripped from PG&E rates under AB 1167; $2B+ 2025 SCE cost recovery; CSA 2022-115 flagged ~$2.5B duplicative cost-recovery risk across IOU rate cases.",
            "political_activity_note": "$127.6M total legal California political spend 2019–2026 ($66.8M committees + $60.8M lobbying; all-time record $16.7M lobbying in 2025–26 Q1–Q6; PG&E co-funded $32.3M anti-Steyer 2026 IE).",
            "case_ids": ["ca-cpuc-pge-wildfire-oversight", "ca-energy-crisis-2000-2001", "cpuc-ratepayer-solar-sgip-rate-oversight"],
            "corruption_ids": [],
        },
        {
            "id": "ent-seiu",
            "name": "SEIU California (State Council & SEIU-UHW)",
            "type": "Interest Group & Utility",
            "role": "Public & healthcare labor union representing 700,000+ CA workers (180,000+ state employees, IHSS)",
            "exposure_spend_note": "$31.94M SEIU-UHW 2025–26 PACs + $7.35M legal lobbying 2023–24 (>$80M since 2005 — #2 all-time spender); backed defeated 2026 Prop 40 billionaire tax.",
            "political_activity_note": "Lobbies Governor, Legislature & CalPERS on state payroll, Medi-Cal/IHSS funding & Prop 35; max 2026 direct donor to Xavier Becerra (legal).",
            "case_ids": ["medical-dmfea-ihss-enforcement"],
            "corruption_ids": [],
        },
        {
            "id": "ent-cta",
            "name": "California Teachers Association (CTA)",
            "type": "Interest Group & Utility",
            "role": "Public education union — #4 all-time California lobbying spender & top Prop 98 stakeholder",
            "exposure_spend_note": "$80.32M across CTA Issues/IE/ABC PACs in 2025–26 ($117.92M Issues PAC 2017–26) + $70M+ lobbying since 2005; led $40M+ campaign passing 2026 Prop 3.",
            "political_activity_note": "Protects Prop 98 constitutional school funding guarantee (~40% of GF); achieved ~70% bill success rate in 2023–24 (legal).",
            "case_ids": ["a3-education-charter-fraud"],
            "corruption_ids": [],
        },
        {
            "id": "ent-calchamber",
            "name": "California Chamber of Commerce (CalChamber)",
            "type": "Interest Group & Utility",
            "role": "Broad employer & business trade association — #6 all-time lobbying spender",
            "exposure_spend_note": "$14.03M JobsPAC expenditures (2021–24) + $61M+ cumulative legal lobbying since 2005 + $7M+ joint 2026 anti-Steyer IE push.",
            "political_activity_note": "Lobbies on 150+ bills/yr plus Cal/OSHA, CPUC & Water Board on corporate taxes, PAGA/labor law & climate disclosure (legal).",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ent-cha",
            "name": "California Hospital Association (CHA)",
            "type": "Interest Group & Utility",
            "role": "Trade association representing 400+ California hospitals — #7 all-time lobbying spender",
            "exposure_spend_note": "$4.57M in 2023 & Q1 2024 ($58M+ cumulative legal lobbying since 2005); co-led $55M+ unopposed Prop 35 campaign (2024) + $2.41M+ CHCI bipartisan party transfers.",
            "political_activity_note": "Represents hospitals receiving tens of billions annually in Medi-Cal reimbursements & Hospital Quality Assurance Fees; backed Prop 1 & Prop 35 (legal).",
            "case_ids": ["medical-perm-improper-payments"],
            "corruption_ids": [],
        },
        {
            "id": "ent-google-meta",
            "name": "Google / Alphabet (incl. Waymo) & Meta Platforms",
            "type": "Interest Group & Utility",
            "role": "Big Tech & AI platforms driving California's 2024–2026 political spending surge",
            "exposure_spend_note": "Google/Waymo $10.84M lobbying (2023–24); Meta $20M AI PAC (METAC, incl. $999K pro-Becerra IE) + ~$14M California Leads (Meta/Google) + $37M+ 2020 COVID behested gifts.",
            "political_activity_note": "Lobbied on AI regulation (SB 1047 vetoed), autonomous trucks & legislative counterforce PACs; tech/finance investors also funded ~$400M Building a Better CA PAC (legal).",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ent-caa",
            "name": "California Apartment Association (CAA)",
            "type": "Interest Group & Utility",
            "role": "Multifamily real estate & landlord trade association operating CAA Issues Committee & PAC",
            "exposure_spend_note": "$129M+ spent in 2024 ballot campaigns ($68M+ defeating Prop 33 rent control; ~$61M funding 99% of Prop 34) plus $10.16M Advance California & $4.45M CAA PAC/Issues.",
            "political_activity_note": "Preserves Costa-Hawkins rent control limits, restricted AIDS Healthcare Foundation spending via Prop 34, and backs moderate legislative candidates (legal).",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ent-car",
            "name": "California Association of Realtors (CAR)",
            "type": "Interest Group & Utility",
            "role": "Residential & commercial real estate association operating CREPAC & Issues Mobilization PAC",
            "exposure_spend_note": "$25.84M spent in 2025–2026 ($9.88M CREPAC + $15.96M IMPAC, incl. $5.0M Yes on Prop 37 & anti-Steyer IE) + $12.73M in 2023–2024 ($38.57M combined).",
            "political_activity_note": "Protects Prop 13 property-tax limits, opposes commercial split-roll taxes, co-funded 2026 anti-Steyer IE, and gave max $78.4K direct donation to Xavier Becerra (legal).",
            "case_ids": [],
            "corruption_ids": [],
        },
        {
            "id": "ent-ccpoa",
            "name": "California Correctional Peace Officers Association (CCPOA)",
            "type": "Interest Group & Utility",
            "role": "State correctional officers' labor union representing ~26,000 CDCR officers",
            "exposure_spend_note": "$9.3M+ direct political contributions (2001–24, incl. $2.9M to Gov. Newsom) + $790K behested payments + 2026 anti-Steyer IE participation inside a $14.6B CDCR budget.",
            "political_activity_note": "Negotiated ~$1B 3-year compensation package in 2023 despite LAO salary-study critique; opposes prison closures and backed Prop 1 & Prop 36 (legal).",
            "case_ids": ["ca-cdcr-prison-cost-surge"],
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
        # --- Historical Recurring Actors (2000–2017 Phase 4 Additions: 8) ---
        {
            "id": "ent-calpers",
            "name": "California Public Employees' Retirement System (CalPERS)",
            "type": "Public Agency",
            "role": "Nation's largest public pension fund (>$500B AUM) managing retirement and health benefits for state & local agencies",
            "exposure_spend_note": "Placement-agent bribery scandal (2004–2008): former CEO Fred Buenrostro admitted accepting $250K+ in bribes from Alfred Villalobos (ARVCO), who collected $47M–$50M+ in fees on ~$3B Apollo investments.",
            "political_activity_note": "Enacted AB 1743 (2010) classifying placement agents as lobbyists subject to FPPC registration and contingency-fee bans.",
            "case_ids": [],
            "corruption_ids": ["CA-CORR-HIST-01"],
        },
        {
            "id": "ent-caltrans-bata",
            "name": "Caltrans & Bay Area Toll Authority (BATA)",
            "type": "Public Agency",
            "role": "State highway agency and regional toll-bridge financing authority overseeing highways, broadband rights-of-way & bridge megaprojects",
            "exposure_spend_note": "San Francisco–Oakland Bay Bridge Eastern Span ($1.1B–$2.6B → $6.5B); Transbay Transit Center ($1.19B → $2.26B+); Districts 4 & 1 bid-rigging bribery ring ($12.4M contracts, federal convictions); SR-710 surplus-homes mismanagement; Middle-Mile Broadband highway fiber build ($3.25B → $4.3B+).",
            "political_activity_note": "Funded via state gas taxes (SB 1), federal highway grants, and voter-approved Regional Measure 1/2/3 Bay Area bridge tolls.",
            "case_ids": [
                "ca-bay-bridge-eastern-span-overrun",
                "sf-transbay-salesforce-transit-center-overruns",
                "caltrans-federal-bid-rigging-bribery-conspiracy",
                "ca-middle-mile-broadband-cost-escalation",
                "caltrans-sr710-surplus-homes-mismanagement",
                "polb-gerald-desmond-bridge-overrun",
            ],
            "corruption_ids": ["CA-CORR-16"],
        },
        {
            "id": "ent-ucop",
            "name": "University of California Office of the President (UCOP)",
            "type": "Public Agency",
            "role": "Systemwide administrative headquarters overseeing 10 UC campuses and 5 academic medical centers",
            "exposure_spend_note": "CSA Report 2016-130 (Apr 2017) exposed $175M in undisclosed reserve funds, unbudgeted campus assessments, and executive compensation/benefit practices while tuition rose; CSA Report 2019-113 (Sept 2020) documented 64 improper admissions favoritism cases across UC Berkeley, UCLA, UCSD & UCSB alongside the federal Varsity Blues prosecutions.",
            "political_activity_note": "Maintains state & federal government relations offices advocating for General Fund higher-education appropriations (legal activity).",
            "case_ids": [
                "ca-ucop-175m-undisclosed-reserves-2017",
                "uc-admissions-favoritism-audit-varsity-blues",
            ],
            "corruption_ids": ["CA-CORR-EDU-04"],
        },
        {
            "id": "ent-lausd",
            "name": "Los Angeles Unified School District (LAUSD)",
            "type": "Public Agency",
            "role": "California's largest K–12 school district (~500K+ students) managing multi-billion-dollar school construction bonds & charter authorizations",
            "exposure_spend_note": "$1.3B iPad / Pearson curriculum rollout (2013–2015) halted after procurement-integrity findings ($6.4M recovered); LAUSD OIG flagged Celerity Educational Group charter misspending before federal fraud convictions.",
            "political_activity_note": "School bond measures (Measures Q, RR, US) and board elections are major arenas for lawful union and charter-school independent expenditures.",
            "case_ids": ["la-lausd-1-3b-ipad-rollout-procurement-probe", "celerity-educational-group-charter-fraud"],
            "corruption_ids": [],
        },
        {
            "id": "ent-oracle",
            "name": "Oracle Corporation",
            "type": "Private Contractor",
            "role": "Enterprise database and cloud software vendor to California state agencies",
            "exposure_spend_note": "2001 no-bid $95M Enterprise Licensing Agreement (ELA) audited by BSA Report 2001-128 as costing taxpayers $41M more than needed; contract rescinded July 2002 and triggered statewide IT procurement reforms.",
            "political_activity_note": "Major technology sector employer with registered Sacramento lobbying; 2001 ELA controversy prompted stricter DGS sole-source & campaign-contribution ethics rules.",
            "case_ids": ["ca-oracle-nobid-software-scandal-2001"],
            "corruption_ids": [],
        },
        {
            "id": "ent-enron-energy-suppliers",
            "name": "Enron & Wholesale Energy Suppliers (2000–01 Crisis)",
            "type": "Private Contractor",
            "role": "Out-of-state wholesale electricity marketers and generators operating in California's deregulated 2000–2001 power market",
            "exposure_spend_note": "$40B–$45B total California Energy Crisis cost (incl. $42.6B DWR emergency long-term power contracts); Enron traders convicted of federal wire-fraud/market-manipulation; ~$6B+ in FERC/AG settlements returned to ratepayers.",
            "political_activity_note": "Wholesale power deregulation (AB 1890, 1996) and crisis-era lobbying reshaped CPUC/CAISO market-monitoring rules.",
            "case_ids": ["ca-energy-crisis-2000-2001"],
            "corruption_ids": [],
        },
        {
            "id": "ent-city-of-bell",
            "name": "City of Bell Municipal Ring (Robert Rizzo & Angela Spaccia)",
            "type": "Corruption / Fraud Defendant",
            "role": "Former Bell City Manager, Assistant City Manager & 6 councilmembers in working-class Southeast LA municipality",
            "exposure_spend_note": "$5.5M+ in misappropriated public funds, $787K–$1.5M/yr hidden executive compensation, illegal city loans & bond-proceeds diversion; Rizzo sentenced to 12 yrs state + 33 mos federal prison ($8.8M restitution).",
            "political_activity_note": "Exploited low-turnout charter-city elections (2005 charter measure) to evade statutory council salary caps (criminal fraud, NOT legal politics).",
            "case_ids": ["city-of-bell-compensation-bond-fraud"],
            "corruption_ids": ["CA-CORR-HIST-05"],
        },
        {
            "id": "ent-city-of-beaumont",
            "name": "City of Beaumont & Urban Logic Consultants (Alan Kapanicas)",
            "type": "Corruption / Fraud Defendant",
            "role": "Former Beaumont City Manager & outsourced private consulting principals controlling city finance/planning for 20 years",
            "exposure_spend_note": "$43M+ municipal embezzlement & Mello-Roos bond disclosure fraud; 7 officials/consultants pleaded guilty (Dec 2017), ordered to pay $43M restitution, plus SEC securities-fraud injunction.",
            "political_activity_note": "Outsourcing core municipal officer roles to private consultants without competitive bidding or independent oversight enabled two-decade self-dealing.",
            "case_ids": ["city-of-beaumont-municipal-embezzlement"],
            "corruption_ids": ["CA-CORR-HIST-06"],
        },
        # --- Phase 5 Hidden & Under-Reported Scandal Actors (10 Additions) ---
        {
            "id": "ent-ladwp",
            "name": "Los Angeles Department of Water and Power (LADWP)",
            "type": "Public Agency",
            "role": "Nation's largest municipal water and electric utility serving 4M+ Los Angeles residents",
            "exposure_spend_note": "2013 PwC billing-system rollout triggered $67.5M+ ratepayer overbilling, a collusive class-action scheme, and federal bribery convictions of former GM David Wright (6 yrs), CISO David Alexander (4 yrs), and outside/city counsel Paul Paradis & Thomas Peters ($30M no-bid contract).",
            "political_activity_note": "Municipal utility governed by mayoral-appointed Board of Water & Power Commissioners; separate from investor-owned utilities regulated by CPUC.",
            "case_ids": ["ladwp-billing-collusive-lawsuit-bribery"],
            "corruption_ids": ["CA-CORR-13", "CA-CORR-14", "CA-CORR-15"],
        },
        {
            "id": "ent-westlands-water",
            "name": "Westlands Water District",
            "type": "Public Agency",
            "role": "Largest agricultural water special district in the United States (~600K acres in Fresno & Kings Counties)",
            "exposure_spend_note": "Charged by the SEC (Mar 2016) with misleading municipal bond investors on a $77.1M offering via 'little Enron accounting' to mask debt-service coverage ratios; paid $125K SEC penalty alongside $50K/$20K personal executive penalties.",
            "political_activity_note": "Active federal and state water-policy advocate representing San Joaquin Valley agricultural growers (legal lobbying; distinct from SEC bond-disclosure violation).",
            "case_ids": ["westlands-water-district-sec-enron-accounting-fraud"],
            "corruption_ids": [],
        },
        {
            "id": "ent-ocpa",
            "name": "Orange County Power Authority (OCPA)",
            "type": "Public Agency",
            "role": "Joint Powers Authority Community Choice Aggregator (CCA) procuring electricity for participating Orange County cities",
            "exposure_spend_note": "CSA Report 2022-116 (May 2023) found OCPA lacked competitive procurement controls across $590M+ in early energy contracts, missed statutory RA filings, and suffered board governance breakdowns prompting Huntington Beach's withdrawal.",
            "political_activity_note": "Joint Powers Authority overseen by member-city council appointees; illustrates oversight gaps across California's $90.5B–$92B special-district/JPA sector.",
            "case_ids": ["ocpa-cca-governance-procurement-audit"],
            "corruption_ids": [],
        },
        {
            "id": "ent-poway-cab-issuers",
            "name": "Poway USD & California School CAB Issuers",
            "type": "Public Agency",
            "role": "California K–14 school and community college districts issuing pre-AB 182 Capital Appreciation Bonds (CABs)",
            "exposure_spend_note": "Poway USD borrowed $105M in 2011 CABs with ~$981M–$1.0B total repayment (~9.34x–9.5x); across 8 verified districts, $146.6M principal ballooned to $1.405B repayment (9.59x weighted, +$818.7M above AB 182's 4:1 cap). Separate WCCUSD $1.6B bond program faced forensic audit.",
            "political_activity_note": "Prompted bipartisan AB 182 (2013) capping school CAB repayment at 4:1 and maturity at 25 years; municipal underwriters & bond advisors are regulated by MSRB/SEC.",
            "case_ids": ["ca-school-capital-appreciation-bonds-poway-cabs", "wccusd-1-6b-school-bond-forensic-audit"],
            "corruption_ids": [],
        },
        {
            "id": "ent-alum-rock-del-terra",
            "name": "Alum Rock UESD & Del Terra Real Estate Services",
            "type": "Public Agency",
            "role": "East San Jose K–8 school district and its sole-source bond program manager under Measure J/I school construction bonds",
            "exposure_spend_note": "FCMAT extraordinary audit (2017) found significant risk of fraud/misappropriation in Alum Rock's $16M+ sole-source Del Terra bond management contracts, triggering SEC bond-disclosure enforcement and board reforms.",
            "political_activity_note": "Local school-bond campaign consultants and program managers operated with weak conflict-of-interest separation prior to FCMAT and SEC intervention.",
            "case_ids": ["alum-rock-uesd-del-terra-bond-contracting"],
            "corruption_ids": [],
        },
        {
            "id": "ent-highlands-charter",
            "name": "Highlands Community Charter & Twin Rivers USD",
            "type": "Public Agency",
            "role": "Sacramento-based adult/workforce charter school network (50+ statewide sites) and its authorizing school district",
            "exposure_spend_note": "CSA Report 2024-110 (Apr 2025) found $180M+ in questionable state funding claims, improper enrollment/attendance practices, and weak authorizer oversight by Twin Rivers USD and CDE.",
            "political_activity_note": "Demonstrates recurring charter-authorizer oversight gaps alongside tiny rural authorizers overseeing thousands of out-of-district online charter pupils.",
            "case_ids": ["highlands-community-charter-180m-state-audit-2025", "ca-charter-authorizer-blindspot-tvlc-oxford-prep"],
            "corruption_ids": [],
        },
        {
            "id": "ent-celerity-charters",
            "name": "Celerity Educational Group (Vielka McFarlane)",
            "type": "Corruption / Fraud Defendant",
            "role": "Los Angeles charter school management organization & founder convicted of federal public-funds misappropriation",
            "exposure_spend_note": "Founder Vielka McFarlane pleaded guilty to conspiracy to misappropriate ~$2.5M+ in public education funds via affiliated entities & luxury travel/credit-card spending (sentenced to federal prison & restitution; schools reorganized as ISANA Academies).",
            "political_activity_note": None,
            "case_ids": ["celerity-educational-group-charter-fraud"],
            "corruption_ids": ["CA-CORR-EDU-01"],
        },
        {
            "id": "ent-done-global-dds",
            "name": "Done Global & DDS Behavioral Health Fraud Rings",
            "type": "Corruption / Fraud Defendant",
            "role": "Telehealth ADHD startup executives (Done Global) and behavioral-health / DDS regional-center billing defendants",
            "exposure_spend_note": "Done Global founder Ruthia He & clinical president David Brody convicted (Nov 2025) in $100M+ Adderall telehealth fraud; companion CA DOJ DMFEA / federal cases uncovered multi-million-dollar DDS regional-center & autism-therapy billing schemes.",
            "political_activity_note": None,
            "case_ids": ["ca-dds-regional-centers-behavioral-health-telehealth"],
            "corruption_ids": [],
        },
        {
            "id": "ent-heidary-uwaydah-wc",
            "name": "Peyman Heidary & Munir Uwaydah Workers' Comp Rings",
            "type": "Corruption / Fraud Defendant",
            "role": "Southern California medical-legal lien mills and workers' compensation kickback enterprises prosecuted by LA & Riverside DAs",
            "exposure_spend_note": "$150M+ Frontline Medical (Uwaydah; 14+ convictions, Uwaydah fugitive) and $98M+ Riverside lien-mill ring (Heidary, convicted 2021) drove passage of SB 1160 / AB 1244, which stayed 465,000+ fraudulent liens (~$2.8B face value). Primarily private/employer-insured workers' comp, explicitly separated from state General Fund totals.",
            "political_activity_note": None,
            "case_ids": ["la-uwaydah-frontline-workers-comp-fraud", "riverside-heidary-workers-comp-lien-mill-fraud"],
            "corruption_ids": [],
        },
        {
            "id": "ent-tricare-compounding",
            "name": "California Compounding Pharmacy & TRICARE Kickback Rings",
            "type": "Corruption / Fraud Defendant",
            "role": "Southern California compounding pharmacies and marketers convicted of federal TRICARE & healthcare kickback fraud",
            "exposure_spend_note": "$100M+–$200M+ in federal TRICARE & Medicare kickback schemes across San Diego, Orange, and LA counties (e.g., Choice Compounding, Fusion Rx, military-base recruiter rings) resulting in multi-year federal prison sentences and forfeitures.",
            "political_activity_note": None,
            "case_ids": ["ca-compounding-pharmacy-tricare-kickback-rings"],
            "corruption_ids": [],
        },
        # --- Phase 6 Climate, Wildfire, Transit, Housing & Local Corruption Actors (10 Additions) ---
        {
            "id": "ent-cal-fire",
            "name": "California Department of Forestry and Fire Protection (CAL FIRE)",
            "type": "Public Agency",
            "role": "State wildfire suppression, forest resilience, fuel-break grants & wildland-urban interface prevention agency",
            "exposure_spend_note": "$1.5B (FY21–22) + $1.2B (FY22–24) wildfire & forest resilience packages; CapRadio/NPR found 11,399 actual treated acres vs. 90,000 publicly claimed on 35 priority projects (690% overstatement); CSA 2025-114 (Dec 2026) & 2025-121 flagged ongoing preparedness and alert gaps.",
            "political_activity_note": None,
            "case_ids": ["cal-fire-wildfire-prevention-fuel-break-overstatement"],
            "corruption_ids": [],
        },
        {
            "id": "ent-carb",
            "name": "California Air Resources Board (CARB)",
            "type": "Public Agency",
            "role": "State air-quality regulator administering Cap-and-Invest (GGRF) auctions and clean-transportation ZEV incentives",
            "exposure_spend_note": "CSA Report 2020-114 audited $2.0B+ in GGRF transportation incentives (incl. $940M+ CVRP), finding CARB overstated GHG reductions by assuming 100% additionality without isolating mandatory ZEV rules or free-riders, and conducted zero HVIP desk reviews from 2014–2020.",
            "political_activity_note": "Cap-and-Invest extended through 2045 under AB 1207 / SB 840 (Sept 2025) with new statutory evaluation mandates (LAO 5097).",
            "case_ids": ["carb-ggrf-zev-emissions-overstatement-audit"],
            "corruption_ids": [],
        },
        {
            "id": "ent-cpuc",
            "name": "California Public Utilities Commission (CPUC)",
            "type": "Public Agency",
            "role": "State regulator of investor-owned electric/gas utilities (PG&E, SCE, SDG&E, SoCalGas), ratepayer solar/SGIP subsidies & intrastate telecom",
            "exposure_spend_note": "CSA 2022-115 flagged ~$2.5B in future utility cost-recovery duplication risk amid 16%–23% electricity rate spikes; CSA 2014-124 & LAO 4950 documented CSI/SGIP & NEM 1.0/2.0 non-solar cost shifts ($200–$400+/yr); D.21-08-037 capped county jail phone rates at $0.07/min.",
            "political_activity_note": "Regulates California's Big-3 IOUs, which spent $127.6M in legal political & lobbying activity (2019–2026); AB 1167 barred ratepayer recovery of utility political spending.",
            "case_ids": [
                "ca-cpuc-pge-wildfire-oversight",
                "cpuc-ratepayer-solar-sgip-rate-oversight",
                "ca-county-sheriff-inmate-welfare-fund-telecom-audits",
            ],
            "corruption_ids": [],
        },
        {
            "id": "ent-swrcb-csd",
            "name": "State Water Board (SWRCB) & Dept. of Community Services and Development (CSD)",
            "type": "Public Agency",
            "role": "Administrators of SAFER drinking-water grants ($1.7B+ audited) and federal ARRA/LIHEAP low-income weatherization funds ($275M+)",
            "exposure_spend_note": "CSA 2021-118 found SWRCB drinking-water grant award delays nearly doubled (17 → 33 months) while >370 systems failed and a $9M+ outreach contract duplicated existing assistance; CSA 2009-119.2 & 2011-503.2 flagged CSD ARRA weatherization stalls ($93M milestone-at-risk).",
            "political_activity_note": None,
            "case_ids": ["swrcb-safer-drinking-water-dwr-drought-grants", "ca-csd-weatherization-recovery-grant-stalls"],
            "corruption_ids": [],
        },
        {
            "id": "ent-vta-bart",
            "name": "Santa Clara VTA & Bay Area Rapid Transit (BART / BART OIG)",
            "type": "Public Agency",
            "role": "Bay Area heavy-rail operators & builders overseeing BART Silicon Valley Phase II (BSVII) and regional transit operations",
            "exposure_spend_note": "VTA BSVII 6-mile single-bore tunnel escalated from ~$4.7B to $12.75B (FTA July 2024) and $15.7B (VTA Dec 2026, +234%, ~$2.62B/mile); BART OIG faced documented obstruction (first IG resigned Mar 2023) and audited $117.8M open workers' comp claims, $96M overtime, and conflict-of-interest contracts.",
            "political_activity_note": "Funded by Measure B sales taxes, Regional Measure 3 bridge tolls, and proposed $6.3B federal FTA CIG grants; Gov. Newsom vetoed SB 1488 (Sept 2022) over union interview-representation rules.",
            "case_ids": ["vta-bart-silicon-valley-phase2-and-oig"],
            "corruption_ids": [],
        },
        {
            "id": "ent-ca-rdas",
            "name": "California Redevelopment Agencies (RDAs) & Successor Agencies",
            "type": "Public Agency",
            "role": "~400 dissolved local redevelopment agencies historically diverting $5.0B+/yr in property tax increment prior to AB 1x 26 (2011)",
            "exposure_spend_note": "AB 1x 26 abolition triggered SCO § 34167.5 clawback orders for hundreds of millions in post-Jan 2011 asset transfers (incl. $170.84M Cerritos & $170.00M Oakland) and $742M+ redirected in LA County alone; LAO 4193 (2020) found ~$170M/yr Excess ERAF school-funding shifts across 5 counties.",
            "political_activity_note": "More than 153 municipal lawsuits challenged SCO/DOF clawback orders following California Redevelopment Association v. Matosantos (2011).",
            "case_ids": ["ca-rda-dissolution-asset-clawbacks"],
            "corruption_ids": [],
        },
        {
            "id": "ent-hacla-sfha",
            "name": "Housing Authority of the City of Los Angeles (HACLA) & SF Housing Authority (SFHA)",
            "type": "Public Agency",
            "role": "Public housing authorities administering federal HUD Section 8 vouchers and public housing modernization across LA and San Francisco",
            "exposure_spend_note": "HUD OIG audits documented unsupported disbursements, procurement weaknesses, and SFHA's 2019 HUD 'troubled' default takeover; federal prosecutors convicted HACLA procurement official Diego Taracena and co-conspirators in a $526.7K+ bid-rigging kickback scheme.",
            "political_activity_note": None,
            "case_ids": ["ca-local-housing-authority-hud-oig-audits-fraud", "ca-lihtc-affordable-housing-cost-escalation"],
            "corruption_ids": ["CA-CORR-LOC-04"],
        },
        {
            "id": "ent-county-sheriffs-iwf",
            "name": "California County Sheriffs (Inmate Welfare Funds & Jail Telecom)",
            "type": "Public Agency",
            "role": "Elected county sheriffs administering Penal Code § 4025 Inmate Welfare Funds across California's 58 county jail systems",
            "exposure_spend_note": "County audits & grand juries exposed $26M–$60M+ in IWF commissary/phone-commission funds diverted to jail maintenance (49% annually in LA County), staff salaries, vehicles, and facility costs (up to 90%+ in Sacramento), driving CPUC's $0.07/min cap and SB 1008.",
            "political_activity_note": "California State Sheriffs' Association lobbied to preserve Penal Code § 4025 local discretion over IWF jail-maintenance spending (legal advocacy).",
            "case_ids": ["ca-county-sheriff-inmate-welfare-fund-telecom-audits"],
            "corruption_ids": [],
        },
        {
            "id": "ent-se-la-gateway-bribery",
            "name": "Southeast LA Gateway Cities Bribery Rings (South Gate, Lynwood & Cudahy)",
            "type": "Corruption / Fraud Defendant",
            "role": "Former municipal officials convicted in DOJ/FBI bribery & extortion schemes across South Gate, Lynwood, and Cudahy (2000–2013)",
            "exposure_spend_note": "$37.5M–$55.0M+ municipal losses & rigged contracts: Albert Robles (South Gate, $35M+ losses, 10 yrs prison), Paul H. Richards II (Lynwood, $2.5M–$7.0M losses, 16 yrs/188 mos), and Cudahy FBI dispensary sting (David Silva, Osvaldo Conde, Angel Perales; 9+ total federal convictions).",
            "political_activity_note": None,
            "case_ids": ["southeast-la-municipal-bribery-south-gate-cudahy-lynwood"],
            "corruption_ids": ["CA-CORR-LOC-01", "CA-CORR-LOC-02", "CA-CORR-LOC-03"],
        },
        {
            "id": "ent-cannabis-bribery-ring",
            "name": "Local Cannabis Licensing Bribery Ring (Adelanto, Baldwin Park, Compton & Commerce)",
            "type": "Corruption / Fraud Defendant",
            "role": "Former Southern California mayors, councilmembers, city manager & city attorney convicted in DOJ USAO-CDCA cannabis-permit bribery wave",
            "exposure_spend_note": "$419.8K direct bribes/forfeitures ($1.31M+ incl. restitution & tax evasion; $4.4M police contract tainted): Adelanto's Rich Kerr (14 mos) & Jermaine Wright (5 yrs), Baldwin Park's Ricardo Pacheco (18 mos, $219.8K forfeited incl. $62.9K buried cash), Compton's Isaac Galvan (18 mos, $323.6K restitution), plus Tafoya, Cisneros & Chavez.",
            "political_activity_note": None,
            "case_ids": ["ca-local-cannabis-licensing-bribery-wave"],
            "corruption_ids": ["CA-CORR-CAN-01", "CA-CORR-CAN-02", "CA-CORR-CAN-03"],
        },
        # --- Phase 7 Ports, Transit, Higher Ed, Bar, Veterans, Hospitals & Municipal Actors (10 Additions) ---
        {
            "id": "ent-boe-cdtfa",
            "name": "Board of Equalization (BOE) & Dept. of Tax and Fee Administration (CDTFA)",
            "type": "Public Agency",
            "role": "Elected tax board stripped of sales/use-tax administration in 2017 (AB 102) and successor executive tax agency CDTFA",
            "exposure_spend_note": "DOF & State Controller audits exposed $47.8M–$300M+ in misallocated sales-tax revenues, unauthorized employee diversions to board-member events, and governance breakdowns that triggered AB 102 breakup creating CDTFA and OTA.",
            "political_activity_note": "Elected 4-member BOE historically received campaign contributions from tax-regulated industries prior to AB 102 stripping its core tax-collection and appeals powers.",
            "case_ids": ["ca-boe-sales-tax-misallocation-collapse"],
            "corruption_ids": [],
        },
        {
            "id": "ent-lawa-polb-ports",
            "name": "LAWA (LAX), Port of Long Beach, Port of LA & Port of Oakland",
            "type": "Public Agency",
            "role": "Enterprise airport and seaport authorities administering multi-billion-dollar California trade & aviation capital megaprojects",
            "exposure_spend_note": "LAX Automated People Mover escalated from $1.95B to $3.34B+ with multi-year delays; Port of Long Beach Gerald Desmond Bridge replacement rose from $950M to $1.57B (+65%); Port of LA Police Chief convicted in federal bribery/fraud scheme alongside Port of Oakland executive expense abuses.",
            "political_activity_note": "Self-funded via passenger facility charges, airport/seaport enterprise revenues, and federal/state trade-corridor grants rather than State General Fund.",
            "case_ids": [
                "lax-automated-people-mover-overruns",
                "polb-gerald-desmond-bridge-overrun",
                "ca-seaport-executive-corruption-and-oversight",
            ],
            "corruption_ids": ["CA-CORR-PORT-01"],
        },
        {
            "id": "ent-caltrain-mtc",
            "name": "Peninsula Corridor Joint Powers Board (Caltrain) & MTC",
            "type": "Public Agency",
            "role": "Tri-county commuter rail authority (SF, San Mateo, Santa Clara) and Bay Area Metropolitan Transportation Commission",
            "exposure_spend_note": "Caltrain Peninsula Corridor Electrification Project (PCEP) rose from $1.98B FFGA baseline to $2.44B+ (+23%, +$462M) amid Balfour Beatty signal/design disputes and COVID/utility delays before launching electric service in Sept 2024.",
            "political_activity_note": "Funded by Measure RR (2020 tri-county sales tax), High-Speed Rail Prop 1A matching funds ($713M), and FTA Core Capacity federal grants.",
            "case_ids": ["caltrain-electrification-pcep-overruns"],
            "corruption_ids": [],
        },
        {
            "id": "ent-csu-system",
            "name": "California State University (CSU) System & Office of the Chancellor",
            "type": "Public Agency",
            "role": "23-campus public university system (~460,000 students) governed by the CSU Board of Trustees",
            "exposure_spend_note": "CSA Report 2018-127 (June 2019) uncovered $1.5B in undisclosed discretionary reserves accumulated while tuition rose; CSA Report 2022-109 (July 2023) documented systemic Title IX oversight failures across campuses.",
            "political_activity_note": "Advocates annually for General Fund higher-education appropriations and multi-year tuition-compact funding (legal advocacy).",
            "case_ids": ["csu-1-5b-undisclosed-reserves-and-oversight-audits"],
            "corruption_ids": [],
        },
        {
            "id": "ent-state-bar-girardi",
            "name": "State Bar of California & Girardi Keese Oversight Failure",
            "type": "Public Agency",
            "role": "State attorney-licensing and discipline regulator audited over two-decade failure to stop Tom Girardi's client-trust thefts",
            "exposure_spend_note": "CSA Report 2021-030 & May 2023 May Report documented 205+ closed/dismissed complaints against Tom Girardi over 40 years amid insider staff conflicts; Girardi convicted (Aug 2024, sentenced 87 mos) of embezzling $15M+ in client settlements (total bankruptcy claims >$100M+).",
            "political_activity_note": "Girardi was a major bipartisan California political donor and former Judicial Council member before disbarment and federal conviction.",
            "case_ids": ["state-bar-ca-girardi-regulatory-failure"],
            "corruption_ids": ["CA-CORR-BAR-01"],
        },
        {
            "id": "ent-calvet-va",
            "name": "CA Dept. of Veterans Affairs (CalVet) & West LA VA Campus",
            "type": "Public Agency",
            "role": "State veterans homes operator (8 facilities) and federal West Los Angeles VA Medical Center campus (federal nexus)",
            "exposure_spend_note": "CSA audits documented $76M+ in CalVet Redding/Fresno construction/operating challenges and Yountville/home staffing gaps; federal court rulings (Powers v. McDonough) exposed unlawful commercial land-use leases on the 388-acre West LA VA campus instead of veteran housing.",
            "political_activity_note": None,
            "case_ids": ["calvet-veterans-homes-and-west-la-va-land-use"],
            "corruption_ids": [],
        },
        {
            "id": "ent-dsh-cchcs",
            "name": "CA Dept. of State Hospitals (DSH) & Correctional Health Care Services (CCHCS)",
            "type": "Public Agency",
            "role": "Operators of California's 5 state psychiatric hospitals and prison healthcare system managing IST waitlists and clinical registry staffing",
            "exposure_spend_note": "Audits & LAO reviews flagged hundreds of millions in high-markup clinical registry staffing contracts alongside chronic Incompetent to Stand Trial (IST) felony waitlists triggering $100M+ in county growth-cap penalties and federal court oversight.",
            "political_activity_note": None,
            "case_ids": ["ca-dsh-cchcs-registry-staffing-ist-waitlist"],
            "corruption_ids": [],
        },
        {
            "id": "ent-sf-dbi",
            "name": "San Francisco Dept. of Building Inspection (DBI) & BIC",
            "type": "Public Agency",
            "role": "Municipal building-permit approval and inspection department in San Francisco implicated in federal permit-expediting bribery ring",
            "exposure_spend_note": "Federal & SF Controller/DA investigations convicted BIC President Rodrigo Santos (30 mos), Senior Inspector Bernie Curran (12 mos), and DBI plan checkers Rudy Pada & Cyril Yu in cash/loan bribery and permit-expediting fraud tied to the broader Mohammed Nuru corruption probe.",
            "political_activity_note": None,
            "case_ids": ["sf-dbi-permit-bribery-ring"],
            "corruption_ids": ["CA-CORR-MUNI-01"],
        },
        {
            "id": "ent-santa-clara-sheriff",
            "name": "Santa Clara County Sheriff's Office (Laurie Smith CCW Ring)",
            "type": "Public Agency",
            "role": "County law-enforcement agency whose former Sheriff, Undersheriff & Captain were convicted in CCW gun-permit pay-to-play scheme",
            "exposure_spend_note": "Civil grand jury & Santa Clara DA prosecutions resulted in Sheriff Laurie Smith's civil corruption conviction and removal (Nov 2022), plus felony bribery convictions of Undersheriff Rick Sung and Capt. James Jensen over $90K+ in luxury suite/IE donations traded for concealed-carry permits.",
            "political_activity_note": "Pay-to-play donations routed through independent expenditure committees (criminal/civil corruption, NOT protected political advocacy).",
            "case_ids": ["santa-clara-sheriff-ccw-bribery"],
            "corruption_ids": ["CA-CORR-MUNI-02"],
        },
        {
            "id": "ent-chapter9-cities",
            "name": "California Chapter 9 Bankrupt Cities (Stockton, San Bernardino & Vallejo)",
            "type": "Public Agency",
            "role": "Three California municipalities that filed federal Chapter 9 bankruptcy between 2008 and 2012 amid pension, retiree-health & debt insolvency",
            "exposure_spend_note": "Combined $1.5B+ in restructured municipal debt, bond defaults, and retiree-healthcare OPEB liabilities across Vallejo (2008), Stockton (2012), and San Bernardino (2012), reshaping California municipal bankruptcy law (AB 506) and CalPERS termination-liability rules.",
            "political_activity_note": None,
            "case_ids": ["ca-municipal-bankruptcies-stockton-sb-vallejo"],
            "corruption_ids": [],
        },
    ]

    seen_ent_ids = {e["id"] for e in entities}
    seen_ent_names = {normalize_text_key(e["name"]) for e in entities}
    for payload in (
        w8_k12_data,
        w8_energy_data,
        w8_transit_data,
        w8_justice_data,
        w9_grants_data,
        w9_sd_data,
        w9_nonprofit_data,
        w9_proc_data,
        w10_healthcare_data,
        w10_payroll_data,
        w10_procurement_data,
        w10_nonprofit_data,
        w11_cms_data,
        w11_water_housing_data,
        w11_disaster_data,
        w12_doj_data,
        w12_csa_data,
        w12_oag_data,
        w12_fppc_data,
        w13_e00_data,
        w13_e10_data,
        w13_mt_data,
        w13_hb_data,
        w14_ngo_data,
        w14_agy_data,
        w14_off_data,
        w14_bnd_data,
        w15_ngo_data,
        w15_rev_data,
        w15_sd_data,
        w15_it_data,
        w15_exp_data,
        w15_pen_data,
        w16_entities_payload,
        w17_entities_payload,
        w18_entities_payload,
        w19_entities_payload,
        w20_entities_payload,
        w21_entities_payload,
        w22_entities_payload,
        w23_entities_payload,
        w24_entities_payload,
        w25_entities_payload,
        w26_entities_payload,
        w27_entities_payload,
    ):
        for raw in payload.get("new_entities", []):
            eid = raw["id"].strip()
            ename = raw["name"].strip()
            nkey = normalize_text_key(ename)
            if eid in seen_ent_ids or nkey in seen_ent_names:
                for existing in entities:
                    if existing["id"] == eid or normalize_text_key(existing["name"]) == nkey:
                        for cid in raw.get("case_ids", []):
                            cid_s = cid.strip()
                            if cid_s and cid_s not in existing["case_ids"]:
                                existing["case_ids"].append(cid_s)
                        for corid in raw.get("corruption_ids", []):
                            corid_s = corid.strip()
                            if corid_s and corid_s not in existing["corruption_ids"]:
                                existing["corruption_ids"].append(corid_s)
                        break
                continue
            seen_ent_ids.add(eid)
            seen_ent_names.add(nkey)
            entities.append(
                {
                    "id": eid,
                    "name": ename,
                    "type": raw["type"].strip(),
                    "role": raw["role"].strip(),
                    "exposure_spend_note": raw["exposure_spend_note"].strip(),
                    "political_activity_note": raw.get("political_activity_note"),
                    "case_ids": [cid.strip() for cid in raw.get("case_ids", [])],
                    "corruption_ids": [cid.strip() for cid in raw.get("corruption_ids", [])],
                }
            )

    return entities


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


INLINE_SOURCE_METADATA: dict[str, dict[str, str]] = {
    "https://www.nextgov.com/digital-government/2006/10/accenture-wins-199m-calpers-pact/213989": {
        "title": "Accenture Wins $199M CalPERS Pension System Modernization Pact",
        "publisher": "Nextgov/FCW",
        "date": "2006-10-20",
    },
    "https://prd.cdn.sos.ca.gov/Lobbying_Directory.pdf": {
        "title": "California Secretary of State Lobbying Directory (Registered Employers & Firms)",
        "publisher": "California Secretary of State",
        "date": "2025-01-01",
    },
    "https://www.transparencyusa.org/ca/contribution/2921463-A-0-1?cycle=2024-election-cycle": {
        "title": "CGI Technologies and Solutions Inc. PAC — California Campaign Contribution Filing",
        "publisher": "Transparency USA",
        "date": "2024-11-05",
    },
    "https://www.ftb.ca.gov/about-ftb/meetings/board-meetings/2023/march-2023/5.1_budget_change_proposal_cover_sheet.pdf": {
        "title": "Franchise Tax Board FY 2023–24 Budget Change Proposal: IBM Mainframe Enterprise Licensing Agreement Escalation",
        "publisher": "California Franchise Tax Board (FTB)",
        "date": "2023-03-01",
    },
    "https://calmatters.org/newsletters/whatmatters/2021/03/california-school-reopening-spacing-requirements": {
        "title": "WhatMatters: McKinsey $13M No-Bid Vaccine Consulting Contract & State Pandemic Spending",
        "publisher": "CalMatters",
        "date": "2021-03-22",
    },
    "https://californiahealthline.org/news/article/californias-resolve-questioned-after-it-grants-medi-cal-contract-concessions": {
        "title": "California's Resolve Questioned After It Grants Medi-Cal Contract Concessions to Centene / Health Net",
        "publisher": "California Healthline",
        "date": "2023-01-11",
    },
    "https://kffhealthnews.org/health-industry/medicaid-kaiser-permanente-contract-newsom": {
        "title": "Newsom Administration's Direct No-Bid Medi-Cal Contract With Kaiser Permanente",
        "publisher": "KFF Health News",
        "date": "2022-02-03",
    },
    "https://www.latimes.com/california/story/2021-04-30/charity-contributions-california-lawmakers-hidden-donor-advised-funds-nonprofit": {
        "title": "Behested Payments Through Donor-Advised Funds (Kaiser Permanente $25M Homelessness Housing Gift)",
        "publisher": "Los Angeles Times",
        "date": "2021-04-30",
    },
    "https://www.dmhc.ca.gov/Resources/DMHCReports/PublicReports.aspx": {
        "title": "California Department of Managed Health Care (DMHC) Public Plan Reports & Corrective Action Plans",
        "publisher": "California Department of Managed Health Care (DMHC)",
        "date": "2026-01-01",
    },
    "https://www.transparencyusa.org/ca/committee/california-association-of-health-plans-pac-950541-rcp?cycle=2017-to-now&filer=john-yi-for-assembly-2024-1459080-ctl": {
        "title": "California Association of Health Plans PAC (#950541) — Multi-Cycle Summary",
        "publisher": "Transparency USA",
        "date": "2026-11-23",
    },
    "https://offsite.aphex.co/p/the-california-high-speed-rail-megaproject": {
        "title": "The California High-Speed Rail Megaproject: CP1, CP2-3 & CP4 Change-Order Analysis",
        "publisher": "Aphex Megaprojects Analysis",
        "date": "2025-06-01",
    },
    "https://www.latimes.com/projects/la-pol-ca-california-governor-2018-money-primary": {
        "title": "California Governor's Race Campaign Contributions Tracker (incl. Tutor Perini)",
        "publisher": "Los Angeles Times",
        "date": "2018-06-01",
    },
    "https://hsr.ca.gov/about/board-of-directors/board-resolutions": {
        "title": "CHSRA Board of Directors Resolutions (incl. #HSR 26-02 / 26-06 $537.3M CP2-3 Settlement)",
        "publisher": "California High-Speed Rail Authority (CHSRA)",
        "date": "2026-02-01",
    },
    "https://www.latimes.com/california/story/2020-04-21/california-bullet-train-officials-reveal-ethics-probe-while-oking-la-union-station-plan": {
        "title": "California Bullet Train Officials Reveal Ethics Probe & WSP USA Consultant Oversight",
        "publisher": "Los Angeles Times",
        "date": "2020-04-21",
    },
}


def fallback_title_from_url(url: str) -> str:
    parsed = urlparse(url)
    slug = (parsed.path or "").strip("/").split("/")[-1]
    slug = re.sub(r"\.(html?|aspx|pdf)$", "", slug, flags=re.IGNORECASE)
    slug = re.sub(r"[-_%20]+", " ", slug).strip()
    if len(slug) >= 4:
        return slug[:120].title()
    return parsed.netloc.replace("www.", "")


def _sanitize_sources_list(sources: list[dict[str, Any]]) -> list[dict[str, str]]:
    out = []
    for raw in sources:
        norm = normalize_source(raw)
        if not norm["title"]:
            if norm["report_id"]:
                norm["title"] = f"{norm['publisher']} Report {norm['report_id']}"
            else:
                norm["title"] = fallback_title_from_url(norm["url"])
        out.append(norm)
    return dedup_sources(out)


def _sanitize_urls_deep(obj: Any) -> Any:
    if isinstance(obj, str) and (obj.startswith("https://") or obj.startswith("http://")):
        return sanitize_url(obj)
    if isinstance(obj, list):
        return [_sanitize_urls_deep(v) for v in obj]
    if isinstance(obj, dict):
        return {k: _sanitize_urls_deep(v) for k, v in obj.items()}
    return obj


def build_forensic_lab(
    f990_data: dict[str, Any],
    fot_it_data: dict[str, Any],
    fnexus_data: dict[str, Any],
    f12_data: dict[str, Any],
    f16_data: dict[str, Any],
    wave8_data: dict[str, Any],
    wave9_data: dict[str, Any],
    wave10_data: dict[str, Any],
    wave11_data: dict[str, Any],
    wave12_data: dict[str, Any],
    wave13_data: dict[str, Any],
    wave14_data: dict[str, Any],
    wave15_data: dict[str, Any],
    wave16_data: dict[str, Any],
    wave17_data: dict[str, Any],
    wave18_data: dict[str, Any],
    wave19_data: dict[str, Any],
    wave20_data: dict[str, Any],
    wave21_data: dict[str, Any],
    wave22_data: dict[str, Any],
    wave23_data: dict[str, Any],
    wave24_data: dict[str, Any],
    wave25_data: dict[str, Any],
    wave26_data: dict[str, Any],
    wave27_data: dict[str, Any],
) -> dict[str, Any]:
    """Normalize and assemble Phase 3–15 Original Forensic Data Discoveries Lab (13 modules, 90 discoveries)."""
    # --- 1. Nonprofit 990 & Single Audit Forensics (07) ---
    orgs_990 = []
    for raw_org in f990_data["organizations"]:
        org = copy.deepcopy(raw_org)
        if org.get("propublica_url"):
            org["propublica_url"] = sanitize_url(org["propublica_url"])
        org["sources"] = _sanitize_sources_list(org.get("sources", []))
        orgs_990.append(org)

    nonprofit_990 = {
        "metadata": copy.deepcopy(f990_data["metadata"]),
        "headline_metrics": copy.deepcopy(f990_data["headline_metrics"]),
        "headline_discoveries": copy.deepcopy(f990_data["headline_discoveries"]),
        "fraud_vs_legitimate_forensic_matrix": copy.deepcopy(
            f990_data["fraud_vs_legitimate_forensic_matrix"]
        ),
        "rankings": copy.deepcopy(f990_data["rankings"]),
        "organizations": orgs_990,
        "methodology_and_ethics_disclaimer": copy.deepcopy(
            f990_data["methodology_and_ethics_disclaimer"]
        ),
    }

    # --- 2. Payroll Overtime, IT Overruns & Audit Backlog Forensics (08) ---
    overtime_outliers = []
    for raw_ot in fot_it_data["overtime_outliers"]:
        ot = copy.deepcopy(raw_ot)
        ot["source_url"] = sanitize_url(ot["source_url"])
        overtime_outliers.append(ot)

    agency_ot_benchmarks = []
    for raw_ab in fot_it_data["agency_overtime_benchmarks"]:
        ab = copy.deepcopy(raw_ab)
        ab["source_url"] = sanitize_url(ab["source_url"])
        agency_ot_benchmarks.append(ab)

    it_portfolio = []
    for raw_it in fot_it_data["it_overrun_portfolio"]:
        it = copy.deepcopy(raw_it)
        it["sources"] = _sanitize_sources_list(it.get("sources", []))
        it_portfolio.append(it)

    unimpl = _sanitize_urls_deep(copy.deepcopy(fot_it_data["unimplemented_audits"]))
    if "state_high_risk_program_2025_2026" in unimpl and "sources" in unimpl["state_high_risk_program_2025_2026"]:
        unimpl["state_high_risk_program_2025_2026"]["sources"] = _sanitize_sources_list(
            unimpl["state_high_risk_program_2025_2026"]["sources"]
        )

    payroll_and_it = {
        "metadata": copy.deepcopy(fot_it_data["metadata"]),
        "headline_discoveries": copy.deepcopy(fot_it_data["headline_discoveries"]),
        "overtime_summary_stats": copy.deepcopy(fot_it_data["overtime_summary_stats"]),
        "overtime_outliers": overtime_outliers,
        "agency_overtime_benchmarks": agency_ot_benchmarks,
        "it_portfolio_summary_stats": copy.deepcopy(fot_it_data["it_portfolio_summary_stats"]),
        "it_overrun_portfolio": it_portfolio,
        "vendor_concentration_summary": copy.deepcopy(fot_it_data["vendor_concentration_summary"]),
        "unimplemented_audits": unimpl,
        "methodology_and_ethics_disclaimer": copy.deepcopy(
            fot_it_data["methodology_and_ethics_disclaimer"]
        ),
    }

    # --- 3. Political Nexus, Scale Leverage & Form 803 Forensics (09) ---
    scale_comparisons = []
    for raw_sc in fnexus_data["scale_leverage_comparisons"]:
        sc = copy.deepcopy(raw_sc)
        sc["sources"] = _sanitize_sources_list(sc.get("sources", []))
        scale_comparisons.append(sc)

    behested = _sanitize_urls_deep(copy.deepcopy(fnexus_data["behested_overlaps"]))
    for rec in behested.get("records", []):
        rec["sources"] = _sanitize_sources_list(rec.get("sources", []))

    multi_domain_summary = copy.deepcopy(fnexus_data["multi_domain_actors"]["matrix_summary"])
    multi_domain_actors = []
    for raw_act in fnexus_data["multi_domain_actors"]["actors"]:
        act = copy.deepcopy(raw_act)
        act["additional_sources"] = [sanitize_url(u) for u in act.get("additional_sources", [])]
        multi_domain_actors.append(act)

    political_nexus = {
        "metadata": copy.deepcopy(fnexus_data["metadata"]),
        "headline_discoveries": copy.deepcopy(fnexus_data["headline_discoveries"]),
        "scale_leverage_comparisons": scale_comparisons,
        "behested_overlaps": behested,
        "multi_domain_summary": multi_domain_summary,
        "multi_domain_actors": multi_domain_actors,
        "methodology_and_ethics_disclaimer": copy.deepcopy(
            fnexus_data["methodology_and_ethics_disclaimer"]
        ),
    }

    # --- 4. 26-Year Longitudinal Budget, Failure Playbooks & Local High-Risk Forensics (12) ---
    watchlist_cross_links: dict[str, tuple[str | None, str | None]] = {
        "lhr-central-basin-mwd": ("central-basin-mwd-governance-audit", None),
        "lhr-sweetwater-uhsd": ("ca-school-bond-pay-to-play-sweetwater-centinela", "CA-CORR-HIST-08"),
        "lhr-beaumont": ("city-of-beaumont-municipal-embezzlement", "CA-CORR-HIST-06"),
    }
    watchlist_copy = _sanitize_urls_deep(copy.deepcopy(f12_data["local_high_risk_watchlist"]))
    for ent in watchlist_copy.get("entities", []):
        lcase, lcorr = watchlist_cross_links.get(ent["id"], (None, None))
        ent["linked_case_id"] = lcase
        ent["linked_corruption_id"] = lcorr

    longitudinal_26yr = {
        "metadata": copy.deepcopy(f12_data["metadata"]),
        "headline_discoveries": copy.deepcopy(f12_data["headline_discoveries"]),
        "historical_budget_2000_2026": copy.deepcopy(f12_data["historical_budget_2000_2026"]),
        "failure_playbooks": copy.deepcopy(f12_data["failure_playbooks"]),
        "local_high_risk_watchlist": watchlist_copy,
        "methodology_and_ethics_disclaimer": {
            "methodology": (
                "All 27 fiscal years (FY 2000-01 through FY 2026-27) are compiled deterministically in "
                "`scripts/forensic_longitudinal_2000_2026.py` from California Department of Finance (DOF) "
                "Chart A/B historical actuals (FY 2000-01 to FY 2018-19) bridged seamlessly to enacted/revised "
                "FY 2019-20 to FY 2026-27 figures in `data/budget_context.json` (8/8 exact overlap match). "
                "Growth percentages, 26-year CAGRs, and YoY General Fund sample standard deviation (11.46%) "
                "are computed directly from the series. Failure playbooks classify 58 documented state and local "
                "audits across 6 recurring structural archetypes without summing incompatible dollar buckets."
            ),
            "non_additive_and_cross_reference_note": (
                "Three local high-risk watchlist entries (`lhr-central-basin-mwd`, `lhr-sweetwater-uhsd`, "
                "`lhr-beaumont`) cross-reference full audit cases in `cases[]` (`central-basin-mwd-governance-audit`, "
                "`ca-school-bond-pay-to-play-sweetwater-centinela`, `city-of-beaumont-municipal-embezzlement`) "
                "and are NOT double-counted in `cases[]` totals."
            ),
            "ethics_and_non_partisan_notice": (
                "A California State Auditor Local High-Risk designation identifies fiscal distress, weak internal "
                "controls, or governance vulnerabilities — NOT criminal fraud or corruption unless separately "
                "established by court conviction or SEC/DOJ enforcement. Six of ten designated cities achieved "
                "removal through remediation. This 26-year longitudinal analysis spans both Democratic (Davis, "
                "Brown, Newsom) and Republican (Schwarzenegger) administrations and nonpartisan local districts."
            ),
        },
    }

    # --- 5. Curated Top 10 Cross-Module Featured Discoveries ---
    featured_discoveries = [
        {
            "id": "fd-990-smoking-gun",
            "module": "nonprofit_990",
            "kicker": "IRS Schedule I Cross-Match • Criminal Fraud Comparator",
            "stat_display": "$3.91M Gap / $22.5M Black Hole",
            "title": "SSG Schedule I vs. Abundant Blessings 990 Exposes $3.91M Single-Year Mismatch",
            "summary": (
                "Special Service for Groups reported paying $4,366,619 to Abundant Blessings on its 2022 IRS Schedule I, "
                "yet Abundant Blessings reported only $452,602 total revenue ($3.91M single-year gap). Across both DOJ-verified "
                "fraud comparators (Abundant Blessings & Viet America Society), $22.51M+ in public awards went unreported on "
                "Form 990s with zero Federal Single Audits filed."
            ),
            "ethics_tag": "Confirmed Fraud Comparator (DOJ Criminal Cases)",
            "source_url": sanitize_url(
                "https://www.justice.gov/usao-cdca/pr/executive-director-south-la-based-charity-arrested-federal-complaint-alleging-23-million"
            ),
            "source_label": "DOJ USAO-CDCA & IRS Form 990 Schedule I Cross-Match",
        },
        {
            "id": "fd-990-fraud-fingerprint",
            "module": "nonprofit_990",
            "kicker": "Form 990 Structural Forensics • 16 CA Nonprofits",
            "stat_display": "96.3% 'Program %' vs. 4.1% Payroll",
            "title": "Why Self-Reported 'Program %' Fails — And 4 Form 990 Ratios That Catch Shells",
            "summary": (
                "Convicted fraud shell Viet America Society self-reported 96.27% program spending — higher than every legitimate "
                "California homelessness nonprofit. Four objective ratios cleanly separated fraud shells from real providers: "
                "non-exec staff payroll share (29.7%–57.2% vs. 4.1%–5.5%), independent board (87.5%–100% vs. 0%), "
                "liabilities-to-assets (14.1%–71.8% vs. 0%), and Federal Single Audits (14/14 vs. 0/2)."
            ),
            "ethics_tag": "Forensic Detection Fingerprint (Fraud Shells vs. Lawful Providers)",
            "source_url": sanitize_url(
                "https://projects.propublica.org/nonprofits/organizations/851492798"
            ),
            "source_label": "ProPublica Nonprofit Explorer / IRS Form 990 XML Cohort",
        },
        {
            "id": "fd-990-single-audit-gap",
            "module": "nonprofit_990",
            "kicker": "FAC Single Audits • $1.34B/yr Nonprofit Sector",
            "stat_display": "5 of 14 Flagged • 0 Reviewed by SCO",
            "title": "5 of 14 Major Homelessness Nonprofits Had FAC Audit Flags While State Review Fell Through the Cracks",
            "summary": (
                "Five major providers (Father Joe's Villages 6 yrs, Weingart Center 4 yrs/22 findings, ECS SF 3 yrs, HomeRise, "
                "LifeMoves) logged recent Federal Single Audit control weaknesses as the 14-org cohort reached $1.34B/yr "
                "($1.61B w/ affiliates; 83%–88% government-funded). LAist revealed CA HCD assumed the State Controller reviews "
                "nonprofit Single Audits — while SCO confirmed it receives zero."
            ),
            "ethics_tag": "Internal-Control & Oversight Gap (Not Criminal Fraud)",
            "source_url": sanitize_url(
                "https://laist.com/news/housing-homelessness/la-homelessness-nonprofit-got-over-100-million-from-taxpayers-despite-failing-audit-requirements"
            ),
            "source_label": "FAC Single Audits & LAist Oversight Investigation (Nov 2025)",
        },
        {
            "id": "fd-it-overruns-concentration",
            "module": "payroll_it",
            "kicker": "State & Local IT Portfolio • 12 Major Projects",
            "stat_display": "+$3.63B (+86.8%) • 79.5% Big-2 Share",
            "title": "12 California IT Projects Overran +$3.63B & 55 Years; Deloitte & Accenture Hold 79.5% of Overruns",
            "summary": (
                "Across 12 verified California IT projects, baselines of $4.19B escalated to $7.82B (103.7% median overrun) "
                "with 4 projects completely scrapped after $801.4M direct sunk spend — yet CDT suspended zero troubled IT "
                "projects since 2016. Deloitte (56.9% of overruns) and Accenture (22.6%) account for 63.5% of tracked IT spend "
                "and 79.5% of total dollar overruns."
            ),
            "ethics_tag": "Cost Overruns & Vendor Concentration (Not Criminal Fraud)",
            "source_url": sanitize_url("https://lao.ca.gov/Publications/Report/5006"),
            "source_label": "LAO, CDT Project Tracker & State Auditor IT Reports",
        },
        {
            "id": "fd-overtime-vacancy-trap",
            "module": "payroll_it",
            "kicker": "Public Payroll Forensics • 14 Verified Outliers",
            "stat_display": "$653K Peak OT • 1.76x Benefit Wedge",
            "title": "1.76x Benefit Add-Ons Create a 'Vacancy-Overtime Trap' Driving $400K–$653K Individual OT",
            "summary": (
                "Across 14 verified 2024–2025 public payroll outliers, overtime averaged 2.2x base pay (peaking at $653,485 at "
                "LAFD and 2.8x base at SF Sheriff), while LA City hit $1.1B and CDCR hit ~$589M in annual overtime. Per LAO "
                "Report 4920, 76% benefit add-ons make non-pensionable 1.50x overtime cheaper in current-year budgets than "
                "hiring — driving acute fatigue hazards."
            ),
            "ethics_tag": "Lawful Payroll Earnings & Structural Budget Incentive (Not Fraud)",
            "source_url": sanitize_url("https://lao.ca.gov/Publications/Report/4920"),
            "source_label": "LAO Report 4920 & Transparent California 2024–2025 Payroll",
        },
        {
            "id": "fd-audit-backlog-roi",
            "module": "payroll_it",
            "kicker": "CSA Backlog & Oversight ROI • Aug–Oct 2026",
            "stat_display": "148 Open Recs • $8.60:$1 Fraud ROI",
            "title": "148 Audit Recs Sit Unimplemented >1 Year While Medi-Cal Fraud Investigator Density Fell 57%",
            "summary": (
                "CSA's August 2026 statutory report tracks 148 unimplemented recommendations >1 year old across 38 entities while "
                "DHCS and CDT sit on the High-Risk list for 19 consecutive years. DHCS Audits & Investigations saves $8.60 per "
                "$1 spent ($835M/yr), yet investigators per $1B of Medi-Cal dropped 57% (0.73/$1B), leaving 26,000 top-risk "
                "providers ($12B billing) unexamined."
            ),
            "ethics_tag": "Oversight Staffing & Implementation Gap",
            "source_url": sanitize_url("https://www.auditor.ca.gov/reports/2025-605/"),
            "source_label": "CA State Auditor Report 2025-605 & Aug 2026 Backlog Report",
        },
        {
            "id": "fd-fppc-form803-gap",
            "module": "political_nexus",
            "kicker": "FPPC Form 803 Audit • 2,029 State Filings",
            "stat_display": "0.89% Disclosed vs. 100% State Nexus",
            "title": "Only 0.89% of State Form 803 Filings Disclosed an Active Proceeding — Yet 14/14 Top Donors Held State Nexus",
            "summary": (
                "FPPC's Nov 2024 audit of 2,029 state Form 803 reports ($62.52M) found only 18 filings (0.89%) disclosed an "
                "active agency proceeding. Cross-matching 14 top verified corporate/union Form 803 donors ($107.78M) reveals "
                "14/14 held active state contracts, Medi-Cal/CPUC jurisdiction, or Sacramento lobbying — a bipartisan practice "
                "spanning Gov. Schwarzenegger ($13.4M+), Asm. Flora ($1.16M), and Gov. Newsom (>$300M)."
            ),
            "ethics_tag": "Legal Form 803 Activity & Statutory Disclosure Gap (Not Bribery)",
            "source_url": sanitize_url(
                "https://www.fppc.ca.gov/siteassets/documents/agendadocuments/general-items/2024/november/21-bp-staff-memo.pdf"
            ),
            "source_label": "FPPC Nov 8, 2024 Staff Memo & CAL-ACCESS Cross-Match",
        },
        {
            "id": "fd-scale-leverage-actors",
            "module": "political_nexus",
            "kicker": "Scale Leverage & Repeat-Actor Matrix • 16 Actors",
            "stat_display": "636:1 Median Stakes Ratio • 7 Four-Domain Actors",
            "title": "Public Stakes Outscale Lawful Political Spend 636:1; 7 Organizations Span All 4 Audit Dimensions",
            "summary": (
                "Across 9 major California policy arenas, budget or ratepayer stakes dwarf lawful political spend by a median "
                "636.4:1 (ranging from 244:1 on Prop 40 to 1,840:1 on SEIU vs. IHSS/civil-service payroll; 884:1 for $1.025B "
                "lobbying vs. $905.8B two-year budget). Joining audit cases, entities, and 14 Form 803 donors identifies "
                "7 actors across all 4 factual dimensions (only Recology SF involves a criminal DPA)."
            ),
            "ethics_tag": "Legal First Amendment Activity & Factual Overlap (Not Quid Pro Quo)",
            "source_url": sanitize_url("https://lao.ca.gov/Publications/Report/4992"),
            "source_label": "LAO, CPUC, CAL-ACCESS & Multi-Domain Audit Join",
        },
        {
            "id": "fd-26yr-budget-boom-lag",
            "module": "longitudinal_26yr",
            "kicker": "26-Year Budget Forensics • FY 2000-01 to FY 2026-27",
            "stat_display": "+222% GF ($78B → $252B) • 1–3 Yr Audit Lag",
            "title": "California's Budget Tripled Over 26 Years — And Every Windfall Triggered a 1–3 Year Oversight Lag",
            "summary": (
                "Across 27 fiscal years, General Fund spending grew +222.0% ($78.1B to $251.5B, 4.6% CAGR) and State Funds "
                "+264.8% ($96.4B to $351.7B) with 11.46% YoY volatility. Every major capital-gains boom or crisis surge "
                "(2000–01 Dot-Com/Energy, 2006–08 Housing, 2020–22 COVID/Tech) was followed 1–3 years later by wave-scale "
                "audit failures across both Democratic and Republican administrations."
            ),
            "ethics_tag": "26-Year Fiscal Volatility & Oversight Lag (Bipartisan Longitudinal Finding)",
            "source_url": sanitize_url("https://ebudget.ca.gov/reference/res/Chart-B.pdf"),
            "source_label": "CA DOF Historical Budget Charts (FY 2000–27) & CSA Audits",
        },
        {
            "id": "fd-26yr-playbooks-local-risk",
            "module": "longitudinal_26yr",
            "kicker": "Repeat Failure Playbooks & Local High-Risk • 58 Audits",
            "stat_display": "6 Playbooks • 60% Local High-Risk Exit Rate",
            "title": "Six Repeat Failure Playbooks Explain 26 Years of Audits — While 60% of Local High-Risk Cities Remediated",
            "summary": (
                "Classifying 58 major California audits (2000–2026) reveals just 6 recurring structural playbooks — led by "
                "weak pre-payment verification (25.9%) and municipal/bond self-dealing (20.7%). In CSA's Local High-Risk "
                "program, 6 of 10 cities achieved removal via structured oversight, while 4 (Compton, Lindsay, Montebello, "
                "West Covina) remain trapped and tiny industrial enclaves (Vernon, Industry) show acute capture risk."
            ),
            "ethics_tag": "Structural Governance Archetypes & Local Remediation Scorecard",
            "source_url": sanitize_url("https://www.auditor.ca.gov/high-risk/local-high-risk/"),
            "source_label": "CA State Auditor Local High-Risk Dashboard & 26-Yr Playbook Synthesis",
        },
        {
            "id": "fd-cab-school-bond-multiples",
            "module": "hidden_blindspots",
            "kicker": "School Bond CAB Forensics • 8 Verified CA Districts",
            "stat_display": "9.59x Weighted • +$818.7M Above 4:1 Cap",
            "title": "Pre-AB 182 School Capital Appreciation Bonds Locked Taxpayers Into 9.59x Repayment Multiples",
            "summary": (
                "Across 8 verified pre-AB 182 California school districts (led by Poway USD $105M → $981M and San Mateo-Foster City "
                "$15M → $228.7M at 15.25x), $146.56M in principal ballooned to $1.405B in total repayment (89.6% interest, "
                "9.85x median, +$818.69M above AB 182's 4:1 statutory cap) — alongside tiny rural districts (145–1,080 pupils) "
                "authorizing 7,100–14,000+ out-of-district online charter students."
            ),
            "ethics_tag": "Structural Debt & Authorizer Oversight Blind Spot (Lawful Pre-AB 182 Debt)",
            "source_url": sanitize_url("https://www.treasurer.ca.gov/cdiac/"),
            "source_label": "CDIAC / CA State Treasurer, LA Times CAB Database & CSA 2016-141",
        },
        {
            "id": "fd-special-districts-92b-gap",
            "module": "hidden_blindspots",
            "kicker": "Special Districts & JPA Oversight Gap • 4,800+ SCO Entities",
            "stat_display": "$90.5B–$92.0B Sector • <0.5% Annual Audit Rate",
            "title": "California's $92B Special District & JPA Sector Operates Under <0.5% Annual State Audit Coverage",
            "summary": (
                "SCO ByTheNumbers filings show 4,800+ California special districts and JPAs collected $90.47B in FY22 revenues "
                "(40.6% JPAs, 32.0% independent districts) and spent $92.03B in FY23 (+9.73% YoY), yet CSA audits <0.5% of "
                "districts annually — leaving municipal utilities, water districts, and CCAs (LADWP, Westlands Water, OCPA) "
                "vulnerable to insider collusion, bond-disclosure violations, and non-competitive contracting."
            ),
            "ethics_tag": "Structural Oversight Blind Spot (Not All Special Districts Are Mismanaged)",
            "source_url": sanitize_url("https://districts.bythenumbers.sco.ca.gov/#!/year/2022/revenue/0/district_type"),
            "source_label": "CA State Controller ByTheNumbers (FY22–23) & Little Hoover Commission #239",
        },
    ]

    # --- 5. Hidden Blind Spots Forensics (16: School CABs, 5 Healthcare Waves, $90.5B Special Districts) ---
    hidden_blindspots = {
        "metadata": copy.deepcopy(f16_data["metadata"]),
        "headline_discoveries": copy.deepcopy(f16_data["headline_discoveries"]),
        "cab_bond_multiples": _sanitize_urls_deep(copy.deepcopy(f16_data["cab_bond_multiples"])),
        "healthcare_fraud_waves": _sanitize_urls_deep(copy.deepcopy(f16_data["healthcare_fraud_waves"])),
        "special_district_oversight_gap": _sanitize_urls_deep(
            copy.deepcopy(f16_data["special_district_oversight_gap"])
        ),
        "methodology_and_ethics_disclaimer": {
            "methodology": (
                "All metrics in this module are deterministically computed in `scripts/forensic_deep_blindspots.py` "
                "from primary public records: CDIAC / CA State Treasurer & San Diego County Grand Jury school CAB "
                "schedules (8 districts), CSA Reports 2006-110, 2013-119, 2016-141, 2022-116, 2024-110, and 2025-605, "
                "DIR/DWC SB 1160/AB 1244 lien-stay tallies, DOJ/SEC enforcement filings, and California State Controller "
                "(SCO) ByTheNumbers FY 2022–2023 special-district & JPA financial reports."
            ),
            "non_additive_and_scope_note": (
                "School CAB repayment totals ($1.405B) represent multi-decade debt-service obligations authorized by "
                "voters prior to AB 182 (2013) — NOT stolen public funds. Workers' compensation lien-mill fraud "
                "(Uwaydah/Frontline, Heidary, SB 1160's 465,000 stayed liens) primarily affected private/employer-funded "
                "workers' compensation insurers and is strictly separated from California state General Fund losses."
            ),
            "ethics_and_non_partisan_notice": f16_data["metadata"].get(
                "ethics_disclaimer",
                (
                    "Non-partisan primary-source forensic analysis. Public-program funds are strictly separated from "
                    "private-insurer losses. Pending criminal charges and civil complaints are allegations only; "
                    "defendants are presumed innocent until proven guilty in court."
                ),
            ),
        },
    }

    # --- 6. Wave 8 Cross-Sector Discoveries (K–12, Energy/CPUC, Urban Rail, Housing Bonds & Municipal Justice) ---
    wave8_cross_sector = _sanitize_urls_deep(copy.deepcopy(wave8_data))
    seen_fd_ids = {fd["id"] for fd in featured_discoveries}
    seen_fd_titles = {normalize_text_key(fd["title"]) for fd in featured_discoveries}
    for fd in wave8_cross_sector.get("headline_discoveries", []):
        fd_id = fd["id"].strip()
        fd_tkey = normalize_text_key(fd["title"])
        if fd_id in seen_fd_ids or fd_tkey in seen_fd_titles:
            continue
        seen_fd_ids.add(fd_id)
        seen_fd_titles.add(fd_tkey)
        featured_discoveries.append(
            {
                "id": fd_id,
                "module": fd["module"].strip(),
                "kicker": fd["kicker"].strip(),
                "stat_display": fd["stat_display"].strip(),
                "title": fd["title"].strip(),
                "summary": fd["summary"].strip(),
                "ethics_tag": fd["ethics_tag"].strip(),
                "source_url": sanitize_url(fd["source_url"]),
                "source_label": fd["source_label"].strip(),
            }
        )

    # --- 7. Wave 9 Original Cross-Database Discoveries (Grants/Healthcare, Special Districts, 114-Nonprofit 990×USASpending, DGS NCB/FCA/DVBE) ---
    wave9_original_crossmatch = _sanitize_urls_deep(copy.deepcopy(wave9_data))
    module_alias_map = {
        "wave9_grants_healthcare": "hidden_blindspots",
    }
    for fd in wave9_original_crossmatch.get("headline_discoveries", []):
        fd_id = fd["id"].strip()
        fd_tkey = normalize_text_key(fd["title"])
        raw_mod = fd["module"].strip()
        norm_mod = module_alias_map.get(raw_mod, raw_mod)
        fd["module"] = norm_mod
        if fd_id in seen_fd_ids or fd_tkey in seen_fd_titles:
            continue
        seen_fd_ids.add(fd_id)
        seen_fd_titles.add(fd_tkey)
        featured_discoveries.append(
            {
                "id": fd_id,
                "module": norm_mod,
                "kicker": fd["kicker"].strip(),
                "stat_display": fd["stat_display"].strip(),
                "title": fd["title"].strip(),
                "summary": fd["summary"].strip(),
                "ethics_tag": fd["ethics_tag"].strip(),
                "source_url": sanitize_url(fd["source_url"]),
                "source_label": fd["source_label"].strip(),
            }
        )

    # --- 8. Wave 10 Breakthrough Unreported Discoveries (CMS/HHS-OIG, SCO FY25 483-City Inversion, SCPRS/CDIAC & IRS/USASpending Conduits) ---
    wave10_breakthrough_discoveries = _sanitize_urls_deep(copy.deepcopy(wave10_data))
    w10_module_alias_map = {
        "wave10_healthcare_billing": "hidden_blindspots",
        "overtime_payroll": "payroll_it",
        "nonprofit_shells_and_revocations": "nonprofit_990",
    }
    wave10_featured: list[dict[str, Any]] = []
    for fd in wave10_breakthrough_discoveries.get("headline_discoveries", []):
        fd_id = fd["id"].strip()
        fd_tkey = normalize_text_key(fd["title"])
        raw_mod = fd["module"].strip()
        norm_mod = w10_module_alias_map.get(raw_mod, raw_mod)
        fd["module"] = norm_mod
        if fd_id in seen_fd_ids or fd_tkey in seen_fd_titles:
            continue
        seen_fd_ids.add(fd_id)
        seen_fd_titles.add(fd_tkey)
        wave10_featured.append(
            {
                "id": fd_id,
                "module": norm_mod,
                "kicker": fd["kicker"].strip(),
                "stat_display": fd["stat_display"].strip(),
                "title": fd["title"].strip(),
                "summary": fd["summary"].strip(),
                "ethics_tag": fd["ethics_tag"].strip(),
                "source_url": sanitize_url(fd["source_url"]),
                "source_label": fd["source_label"].strip(),
            }
        )
    featured_discoveries = wave10_featured + featured_discoveries

    # --- 9. Wave 11 Unreported Forensic Breakthroughs (CMS Q4xxx/Labs/DMEPOS, CTCAC $1M+/Unit LIHTC, SWRCB SAFER & OpenFEMA/USASpending Disaster Bottlenecks) ---
    wave11_unreported_breakthroughs = _sanitize_urls_deep(copy.deepcopy(wave11_data))
    w11_module_alias_map = {
        "wave11_cms_dme_labs": "hidden_blindspots",
        "housing_water": "hidden_blindspots",
    }
    wave11_featured: list[dict[str, Any]] = []
    for fd in wave11_unreported_breakthroughs.get("headline_discoveries", []):
        fd_id = fd["id"].strip()
        fd_tkey = normalize_text_key(fd["title"])
        raw_mod = fd["module"].strip()
        norm_mod = w11_module_alias_map.get(raw_mod, raw_mod)
        fd["module"] = norm_mod
        if fd_id in seen_fd_ids or fd_tkey in seen_fd_titles:
            continue
        seen_fd_ids.add(fd_id)
        seen_fd_titles.add(fd_tkey)
        wave11_featured.append(
            {
                "id": fd_id,
                "module": norm_mod,
                "kicker": fd["kicker"].strip(),
                "stat_display": fd["stat_display"].strip(),
                "title": fd["title"].strip(),
                "summary": fd["summary"].strip(),
                "ethics_tag": fd["ethics_tag"].strip(),
                "source_url": sanitize_url(fd["source_url"]),
                "source_label": fd["source_label"].strip(),
            }
        )
    featured_discoveries = wave11_featured + featured_discoveries

    # --- 10. Wave 12 Proven Criminal Convictions, CSA Whistleblower Attrition & FPPC Inverse Deterrence ---
    wave12_proven_fraud = _sanitize_urls_deep(copy.deepcopy(wave12_data))
    wave12_featured: list[dict[str, Any]] = []
    for fd in wave12_proven_fraud.get("headline_discoveries", []):
        fd_id = fd["id"].strip()
        fd_tkey = normalize_text_key(fd["title"])
        norm_mod = fd["module"].strip()
        if fd_id in seen_fd_ids or fd_tkey in seen_fd_titles:
            continue
        seen_fd_ids.add(fd_id)
        seen_fd_titles.add(fd_tkey)
        wave12_featured.append(
            {
                "id": fd_id,
                "module": norm_mod,
                "kicker": fd["kicker"].strip(),
                "stat_display": fd["stat_display"].strip(),
                "title": fd["title"].strip(),
                "summary": fd["summary"].strip(),
                "ethics_tag": fd["ethics_tag"].strip(),
                "source_url": sanitize_url(fd["source_url"]),
                "source_label": fd["source_label"].strip(),
            }
        )
    featured_discoveries = wave12_featured + featured_discoveries

    # --- 11. Wave 13 Complete 26-Year Coverage (2000–2026) ---
    wave13_complete_coverage = _sanitize_urls_deep(copy.deepcopy(wave13_data))
    wave13_featured: list[dict[str, Any]] = []
    for fd in wave13_complete_coverage.get("headline_discoveries", []):
        fd_id = fd["id"].strip()
        fd_tkey = normalize_text_key(fd["title"])
        norm_mod = fd["module"].strip()
        if fd_id in seen_fd_ids or fd_tkey in seen_fd_titles:
            continue
        seen_fd_ids.add(fd_id)
        seen_fd_titles.add(fd_tkey)
        wave13_featured.append(
            {
                "id": fd_id,
                "module": norm_mod,
                "kicker": fd["kicker"].strip(),
                "stat_display": fd["stat_display"].strip(),
                "title": fd["title"].strip(),
                "summary": fd["summary"].strip(),
                "ethics_tag": fd["ethics_tag"].strip(),
                "source_url": sanitize_url(fd["source_url"]),
                "source_label": fd["source_label"].strip(),
            }
        )
    featured_discoveries = wave13_featured + featured_discoveries

    # --- 12. Wave 14 Public-Statement vs. Primary-Record Cross-Checks (39 Checks, 4 Discoveries) ---
    wave14_statement_crosschecks = _sanitize_urls_deep(copy.deepcopy(wave14_data))
    wave14_featured: list[dict[str, Any]] = []
    for fd in wave14_statement_crosschecks.get("headline_discoveries", []):
        fd_id = fd["id"].strip()
        fd_tkey = normalize_text_key(fd["title"])
        norm_mod = fd["module"].strip()
        if fd_id in seen_fd_ids or fd_tkey in seen_fd_titles:
            continue
        seen_fd_ids.add(fd_id)
        seen_fd_titles.add(fd_tkey)
        wave14_featured.append(
            {
                "id": fd_id,
                "module": norm_mod,
                "kicker": fd["kicker"].strip(),
                "stat_display": fd["stat_display"].strip(),
                "title": fd["title"].strip(),
                "summary": fd["summary"].strip(),
                "ethics_tag": fd["ethics_tag"].strip(),
                "source_url": sanitize_url(fd["source_url"]),
                "source_label": fd["source_label"].strip(),
            }
        )
    featured_discoveries = wave14_featured + featured_discoveries

    # --- 13. Wave 15 Six-Track Deep Forensic Audit (39 New Checks -> 78 Total, 6 Discoveries) ---
    wave15_six_track_audit = _sanitize_urls_deep(copy.deepcopy(wave15_data))
    wave15_featured: list[dict[str, Any]] = []
    for fd in wave15_six_track_audit.get("headline_discoveries", []):
        fd_id = fd["id"].strip()
        fd_tkey = normalize_text_key(fd["title"])
        norm_mod = fd["module"].strip()
        if fd_id in seen_fd_ids or fd_tkey in seen_fd_titles:
            continue
        seen_fd_ids.add(fd_id)
        seen_fd_titles.add(fd_tkey)
        wave15_featured.append(
            {
                "id": fd_id,
                "module": norm_mod,
                "kicker": fd["kicker"].strip(),
                "stat_display": fd["stat_display"].strip(),
                "title": fd["title"].strip(),
                "summary": fd["summary"].strip(),
                "ethics_tag": fd["ethics_tag"].strip(),
                "source_url": sanitize_url(fd["source_url"]),
                "source_label": fd["source_label"].strip(),
            }
        )
    featured_discoveries = wave15_featured + featured_discoveries

    # --- 14. Wave 16 Original Unreported Breakthroughs (4 Discoveries, 12 Cases) ---
    wave16_original_breakthrough = _sanitize_urls_deep(copy.deepcopy(wave16_data))
    wave16_featured: list[dict[str, Any]] = []
    for fd in wave16_original_breakthrough.get("headline_discoveries", []):
        fd_id = fd["id"].strip()
        fd_tkey = normalize_text_key(fd["title"])
        norm_mod = fd["module"].strip()
        if fd_id in seen_fd_ids or fd_tkey in seen_fd_titles:
            continue
        seen_fd_ids.add(fd_id)
        seen_fd_titles.add(fd_tkey)
        wave16_featured.append(
            {
                "id": fd_id,
                "module": norm_mod,
                "kicker": fd["kicker"].strip(),
                "stat_display": fd["stat_display"].strip(),
                "title": fd["title"].strip(),
                "summary": fd["summary"].strip(),
                "ethics_tag": fd["ethics_tag"].strip(),
                "source_url": sanitize_url(fd["source_url"]),
                "source_label": fd["source_label"].strip(),
            }
        )
    featured_discoveries = wave16_featured + featured_discoveries

    # --- 15. Wave 17 Skeptic-Verified Deep Breakthroughs (4 Discoveries, 12 Cases) ---
    wave17_deep_breakthroughs = _sanitize_urls_deep(copy.deepcopy(wave17_data))
    wave17_featured: list[dict[str, Any]] = []
    for fd in wave17_deep_breakthroughs.get("headline_discoveries", []):
        fd_id = fd["id"].strip()
        fd_tkey = normalize_text_key(fd["title"])
        norm_mod = fd["module"].strip()
        if fd_id in seen_fd_ids or fd_tkey in seen_fd_titles:
            continue
        seen_fd_ids.add(fd_id)
        seen_fd_titles.add(fd_tkey)
        wave17_featured.append(
            {
                "id": fd_id,
                "module": norm_mod,
                "kicker": fd["kicker"].strip(),
                "stat_display": fd["stat_display"].strip(),
                "title": fd["title"].strip(),
                "summary": fd["summary"].strip(),
                "ethics_tag": fd["ethics_tag"].strip(),
                "source_url": sanitize_url(fd["source_url"]),
                "source_label": fd["source_label"].strip(),
            }
        )
    featured_discoveries = wave17_featured + featured_discoveries

    # --- 16. Wave 18 Skeptic-Verified Original Unreported Breakthroughs (4 Discoveries, 12 Cases) ---
    wave18_breakthroughs = _sanitize_urls_deep(copy.deepcopy(wave18_data))
    wave18_featured: list[dict[str, Any]] = []
    for fd in wave18_breakthroughs.get("headline_discoveries", []):
        fd_id = fd["id"].strip()
        fd_tkey = normalize_text_key(fd["title"])
        norm_mod = fd["module"].strip()
        if fd_id in seen_fd_ids or fd_tkey in seen_fd_titles:
            continue
        seen_fd_ids.add(fd_id)
        seen_fd_titles.add(fd_tkey)
        wave18_featured.append(
            {
                "id": fd_id,
                "module": norm_mod,
                "kicker": fd["kicker"].strip(),
                "stat_display": fd["stat_display"].strip(),
                "title": fd["title"].strip(),
                "summary": fd["summary"].strip(),
                "ethics_tag": fd["ethics_tag"].strip(),
                "source_url": sanitize_url(fd["source_url"]),
                "source_label": fd["source_label"].strip(),
            }
        )
    featured_discoveries = wave18_featured + featured_discoveries

    # --- 17. Wave 19 Skeptic-Verified Original Unreported Breakthroughs (4 Discoveries, 12 Cases) ---
    wave19_breakthroughs = _sanitize_urls_deep(copy.deepcopy(wave19_data))
    wave19_featured: list[dict[str, Any]] = []
    for fd in wave19_breakthroughs.get("headline_discoveries", []):
        fd_id = fd["id"].strip()
        fd_tkey = normalize_text_key(fd["title"])
        norm_mod = fd["module"].strip()
        if fd_id in seen_fd_ids or fd_tkey in seen_fd_titles:
            continue
        seen_fd_ids.add(fd_id)
        seen_fd_titles.add(fd_tkey)
        wave19_featured.append(
            {
                "id": fd_id,
                "module": norm_mod,
                "kicker": fd["kicker"].strip(),
                "stat_display": fd["stat_display"].strip(),
                "title": fd["title"].strip(),
                "summary": fd["summary"].strip(),
                "ethics_tag": fd["ethics_tag"].strip(),
                "source_url": sanitize_url(fd["source_url"]),
                "source_label": fd["source_label"].strip(),
            }
        )
    featured_discoveries = wave19_featured + featured_discoveries

    # --- 18. Wave 20 Skeptic-Verified Original Unreported Breakthroughs (4 Discoveries, 12 Cases) ---
    wave20_breakthroughs = _sanitize_urls_deep(copy.deepcopy(wave20_data))
    wave20_featured: list[dict[str, Any]] = []
    for fd in wave20_breakthroughs.get("headline_discoveries", []):
        fd_id = fd["id"].strip()
        fd_tkey = normalize_text_key(fd["title"])
        norm_mod = fd["module"].strip()
        if fd_id in seen_fd_ids or fd_tkey in seen_fd_titles:
            continue
        seen_fd_ids.add(fd_id)
        seen_fd_titles.add(fd_tkey)
        wave20_featured.append(
            {
                "id": fd_id,
                "module": norm_mod,
                "kicker": fd["kicker"].strip(),
                "stat_display": fd["stat_display"].strip(),
                "title": fd["title"].strip(),
                "summary": fd["summary"].strip(),
                "ethics_tag": fd["ethics_tag"].strip(),
                "source_url": sanitize_url(fd["source_url"]),
                "source_label": fd["source_label"].strip(),
            }
        )
    featured_discoveries = wave20_featured + featured_discoveries

    # --- 19. Wave 21 Skeptic-Approved Original Unreported Breakthroughs (4 Discoveries, 12 Cases) ---
    wave21_breakthroughs = _sanitize_urls_deep(copy.deepcopy(wave21_data))
    wave21_featured: list[dict[str, Any]] = []
    for fd in wave21_breakthroughs.get("headline_discoveries", []):
        fd_id = fd["id"].strip()
        fd_tkey = normalize_text_key(fd["title"])
        norm_mod = fd["module"].strip()
        if fd_id in seen_fd_ids or fd_tkey in seen_fd_titles:
            continue
        seen_fd_ids.add(fd_id)
        seen_fd_titles.add(fd_tkey)
        wave21_featured.append(
            {
                "id": fd_id,
                "module": norm_mod,
                "kicker": fd["kicker"].strip(),
                "stat_display": fd["stat_display"].strip(),
                "title": fd["title"].strip(),
                "summary": fd["summary"].strip(),
                "ethics_tag": fd["ethics_tag"].strip(),
                "source_url": sanitize_url(fd["source_url"]),
                "source_label": fd["source_label"].strip(),
            }
        )
    featured_discoveries = wave21_featured + featured_discoveries

    # --- 20. Wave 22 Skeptic-Approved Original Unreported Breakthroughs (4 Discoveries, 12 Cases) ---
    wave22_breakthroughs = _sanitize_urls_deep(copy.deepcopy(wave22_data))
    wave22_featured: list[dict[str, Any]] = []
    for fd in wave22_breakthroughs.get("headline_discoveries", []):
        fd_id = fd["id"].strip()
        fd_tkey = normalize_text_key(fd["title"])
        norm_mod = fd["module"].strip()
        if fd_id in seen_fd_ids or fd_tkey in seen_fd_titles:
            continue
        seen_fd_ids.add(fd_id)
        seen_fd_titles.add(fd_tkey)
        wave22_featured.append(
            {
                "id": fd_id,
                "module": norm_mod,
                "kicker": fd["kicker"].strip(),
                "stat_display": fd["stat_display"].strip(),
                "title": fd["title"].strip(),
                "summary": fd["summary"].strip(),
                "ethics_tag": fd["ethics_tag"].strip(),
                "source_url": sanitize_url(fd["source_url"]),
                "source_label": fd["source_label"].strip(),
            }
        )
    featured_discoveries = wave22_featured + featured_discoveries

    # --- 21. Wave 23 Skeptic-Approved Original Unreported Breakthroughs (4 Discoveries, 12 Cases) ---
    wave23_breakthroughs = _sanitize_urls_deep(copy.deepcopy(wave23_data))
    wave23_featured: list[dict[str, Any]] = []
    for fd in wave23_breakthroughs.get("headline_discoveries", []):
        fd_id = fd["id"].strip()
        fd_tkey = normalize_text_key(fd["title"])
        norm_mod = fd["module"].strip()
        if fd_id in seen_fd_ids or fd_tkey in seen_fd_titles:
            continue
        seen_fd_ids.add(fd_id)
        seen_fd_titles.add(fd_tkey)
        wave23_featured.append(
            {
                "id": fd_id,
                "module": norm_mod,
                "kicker": fd["kicker"].strip(),
                "stat_display": fd["stat_display"].strip(),
                "title": fd["title"].strip(),
                "summary": fd["summary"].strip(),
                "ethics_tag": fd["ethics_tag"].strip(),
                "source_url": sanitize_url(fd["source_url"]),
                "source_label": fd["source_label"].strip(),
            }
        )
    featured_discoveries = wave23_featured + featured_discoveries

    # --- 22. Wave 24 Skeptic-Approved Original Unreported Breakthroughs (4 Discoveries, 12 Cases) ---
    wave24_breakthroughs = _sanitize_urls_deep(copy.deepcopy(wave24_data))
    wave24_featured: list[dict[str, Any]] = []
    for fd in wave24_breakthroughs.get("headline_discoveries", []):
        fd_id = fd["id"].strip()
        fd_tkey = normalize_text_key(fd["title"])
        norm_mod = fd["module"].strip()
        if fd_id in seen_fd_ids or fd_tkey in seen_fd_titles:
            continue
        seen_fd_ids.add(fd_id)
        seen_fd_titles.add(fd_tkey)
        wave24_featured.append(
            {
                "id": fd_id,
                "module": norm_mod,
                "kicker": fd["kicker"].strip(),
                "stat_display": fd["stat_display"].strip(),
                "title": fd["title"].strip(),
                "summary": fd["summary"].strip(),
                "ethics_tag": fd["ethics_tag"].strip(),
                "source_url": sanitize_url(fd["source_url"]),
                "source_label": fd["source_label"].strip(),
            }
        )
    featured_discoveries = wave24_featured + featured_discoveries

    # --- 23. Wave 25 Skeptic-Approved Original Unreported Breakthroughs (4 Discoveries, 12 Cases) ---
    wave25_breakthroughs = _sanitize_urls_deep(copy.deepcopy(wave25_data))
    wave25_featured: list[dict[str, Any]] = []
    for fd in wave25_breakthroughs.get("headline_discoveries", []):
        fd_id = fd["id"].strip()
        fd_tkey = normalize_text_key(fd["title"])
        norm_mod = fd["module"].strip()
        if fd_id in seen_fd_ids or fd_tkey in seen_fd_titles:
            continue
        seen_fd_ids.add(fd_id)
        seen_fd_titles.add(fd_tkey)
        wave25_featured.append(
            {
                "id": fd_id,
                "module": norm_mod,
                "kicker": fd["kicker"].strip(),
                "stat_display": fd["stat_display"].strip(),
                "title": fd["title"].strip(),
                "summary": fd["summary"].strip(),
                "ethics_tag": fd["ethics_tag"].strip(),
                "source_url": sanitize_url(fd["source_url"]),
                "source_label": fd["source_label"].strip(),
            }
        )
    featured_discoveries = wave25_featured + featured_discoveries

    # --- 24. Wave 26 Skeptic-Approved Original Unreported Breakthroughs (4 Discoveries, 12 Cases) ---
    wave26_breakthroughs = _sanitize_urls_deep(copy.deepcopy(wave26_data))
    wave26_featured: list[dict[str, Any]] = []
    for fd in wave26_breakthroughs.get("headline_discoveries", []):
        fd_id = fd["id"].strip()
        fd_tkey = normalize_text_key(fd["title"])
        norm_mod = fd["module"].strip()
        if fd_id in seen_fd_ids or fd_tkey in seen_fd_titles:
            continue
        seen_fd_ids.add(fd_id)
        seen_fd_titles.add(fd_tkey)
        wave26_featured.append(
            {
                "id": fd_id,
                "module": norm_mod,
                "kicker": fd["kicker"].strip(),
                "stat_display": fd["stat_display"].strip(),
                "title": fd["title"].strip(),
                "summary": fd["summary"].strip(),
                "ethics_tag": fd["ethics_tag"].strip(),
                "source_url": sanitize_url(fd["source_url"]),
                "source_label": fd["source_label"].strip(),
            }
        )
    featured_discoveries = wave26_featured + featured_discoveries

    # --- 25. Wave 27 Skeptic-Approved Original Unreported Breakthroughs (4 Discoveries, 12 Cases) ---
    wave27_breakthroughs = _sanitize_urls_deep(copy.deepcopy(wave27_data))
    wave27_featured: list[dict[str, Any]] = []
    for fd in wave27_breakthroughs.get("headline_discoveries", []):
        fd_id = fd["id"].strip()
        fd_tkey = normalize_text_key(fd["title"])
        norm_mod = fd["module"].strip()
        if fd_id in seen_fd_ids or fd_tkey in seen_fd_titles:
            continue
        seen_fd_ids.add(fd_id)
        seen_fd_titles.add(fd_tkey)
        wave27_featured.append(
            {
                "id": fd_id,
                "module": norm_mod,
                "kicker": fd["kicker"].strip(),
                "stat_display": fd["stat_display"].strip(),
                "title": fd["title"].strip(),
                "summary": fd["summary"].strip(),
                "ethics_tag": fd["ethics_tag"].strip(),
                "source_url": sanitize_url(fd["source_url"]),
                "source_label": fd["source_label"].strip(),
            }
        )
    featured_discoveries = wave27_featured + featured_discoveries

    return {
        "summary": {
            "title": "Original Forensic Data Discoveries Lab",
            "subtitle": (
                "Twenty-five reproducible Python analyses across 26-year longitudinal budgets & local high-risk cities (2000–2026), "
                "IRS Form 990s & Single Audits, public payroll & state IT portfolios, FPPC Form 803 filings, "
                "hidden structural blind spots (school CAB multiples, 5-wave healthcare fraud migration, $92B–$114.7B special districts), "
                "Wave 8–11 cross-database breakthroughs (CA $1.00B Q4xxx skin-substitute surge, CTCAC 29 $1M+/unit LIHTC awards, SWRCB SAFER cliff, $8.80B FEMA PA backlog), "
                "Wave 12–13 proven criminal convictions & 26-year coverage (2000–2017 era shifts, $578.4M municipal/tax convictions & $170.0M healthcare asset seizures), "
                "Wave 14 public-statement cross-checks (39 verbatim claims across NGOs, agencies, 4D/4R/2NP officials, ballots/bonds/contractors), "
                "Wave 15 six-track deep forensic audits (IRS 990 Schedule L/R insider flows, revolving-door lobbying, conduit JPAs, no-bid IT change-order multipliers, pension spiking, and 39 additional statement cross-checks -> 78 total), "
                "Wave 16 skeptic-verified original unreported breakthroughs (live FAC Single Audits, 15 IRS 990 XML batches, IRS/CA-OAG revoked-delinquent grantees, LAPL GSD Open-Order clustering, and CDIAC/SCO municipal bond anomalies), "
                "Wave 17 deep breakthroughs (16 2025 IRS TEOS XML batches, GSA FAC collusion/COI/questioned-cost full-text scan, SF OpenBook Prop Q & Charter § 9.118(b) cliffs + Checkbook L.A. sanctioned payees, and CY2024 CMS Medicare Q4xxx surge & <11-beneficiary suppression blindspot), "
                "Wave 18 breakthroughs (CMS DMEPOS & Part D CY22–24 outliers across 16 NPIs, Sacramento 31.6:1 sub-$250K & San Diego sub-$25K checkbook cliffs + $9.69M Open FI$Cal sanctioned grantees, 12 2024 IRS TEOS XML batches, and 2026 GSA FAC school/county/city Single Audits), "
                "Wave 19 breakthroughs (CMS Hospice & HHA clusters across 17 CCNs, 12 2023 IRS TEOS XML batches, Pasadena dual PO cliffs / Marin LCW / Riverside OAG-delinquent checkbooks, and GSA FAC housing/veterans/transit post-audit grants), "
                "Wave 20 breakthroughs (CMS Part B clinical lab clusters across 16 NPIs & 3 repeat-CMP SNF chains, untouched 2022 IRS TEOS XML archive, Sacramento multi-tier PO cliffs / San Diego Uptown CPD / AB 132 CA Grants Portal sanctioned grantees, and GSA FAC transit/school/irrigation/tribal-health Single Audits), "
                "Wave 21 breakthroughs (CMS Open Payments × Medicare Part D/B concentration & Vortex/Infusion4Health outliers, untapped 2021–2022 IRS TEOS XML archives, USAspending × IRS/CA OAG federal-state screening gap, Checkbook L.A. IRS-revoked & OAG-listed payees, and FY2025 GSA FAC Single Audits), "
                "Wave 22 breakthroughs (CMS Part B CY24 Q4xxx wound-graft & #1 CA RPM outliers across 6 NPIs, untapped 2024–2025 IRS TEOS XML cyber-incident victimhood & Schedule L disclosures, CA Open FI$Cal & Grants Portal × IRS/CA OAG screening gaps, and FY2024–FY2025 GSA FAC Single Audits), "
                "Wave 23 breakthroughs (CMS Part B CY24 ambulance, cross-specialty EMG & pain ASC outliers across 4 approved NPIs, untapped 2024 & 2026 IRS TEOS XML Schedule L & Part-X-verified officer loans, CA Open FI$Cal & Grants Portal × IRS/CA OAG screening gaps incl. Our Global Humanity $1.00M HCAI, and FY2024–FY2025 GSA FAC Single Audits incl. Esperanza FFA, Merced & Richmond), "
                "Wave 24 breakthroughs (CMS Part B CY24 psychotherapy, timed PT/OT with 8-min Medicare floors, podiatry & retina outliers across 6 NPIs, 9 untapped 2023/2025/2026 IRS TEOS XML archives, CA Open FI$Cal / Grants Portal / SF Controller × IRS & CA OAG, and FY2024–FY2025 GSA FAC Single Audits), "
                "Wave 25 breakthroughs (CMS Part D prescribers incl. Tan #1 U.S. Austedo XR, Aguiluz DAB CR6964 Dec. 2024 revocation & Honzel #1 U.S. Serostim + Part B twin vascular IDTFs & First Choice Mobile Radiology, 8 untapped 2020 IRS TEOS XML archives across 475,354 returns, CA Open FI$Cal & LA City Checkbook × IRS/CA OAG, and FY2024–FY2025 GSA FAC Single Audits), "
                "Wave 26 breakthroughs (CMS Part B Allergy/Sleep/HBOT & Part D Podiatry/Optometry/Acthar outliers across 6 uncharged NPIs, 8 untapped 2019 IRS TEOS XML archives across 410,387 returns, CA Open FI$Cal / Grants Portal / SF & LA Checkbooks × IRS/CA OAG, and FY2024–FY2025 GSA FAC Single Audits incl. Coachella Valley USD, Santa Clara Univ, Lone Pine USD, WERC, Tule River & Enterprise Rancheria), "
                "and Wave 27 breakthroughs (CMS Part B Nerve Block/Home-SNF/Chiro/Podiatry & Part D Dental Arestin/Dermatology outliers across 6 uncharged hits, 9 untapped 2018–2020 IRS TEOS XML archives across 570,280 returns, CA Arts Council post-revocation & OAG-revoked charter/ADHC/ELAP nuances, and FY2024–FY2026 GSA FAC Single Audits incl. San Joaquin, Nation's Finest, Tulare, Chapman Univ, Shasta & Anderson Valley USD)."
            ),
            "scripts": [
                "scripts/forensic_990_audit.py",
                "scripts/forensic_contracts_payroll.py",
                "scripts/forensic_political_nexus.py",
                "scripts/forensic_longitudinal_2000_2026.py",
                "scripts/forensic_deep_blindspots.py",
                "scripts/forensic_wave8_discoveries.py",
                "scripts/forensic_wave9_original.py",
                "scripts/forensic_wave10_breakthroughs.py",
                "scripts/forensic_wave11_unreported.py",
                "scripts/forensic_wave12_proven_fraud.py",
                "scripts/forensic_wave13_complete_coverage.py",
                "scripts/forensic_wave14_statement_crosschecks.py",
                "scripts/forensic_wave15_six_track_audit.py",
                "scripts/forensic_wave16_original_breakthrough.py",
                "scripts/forensic_wave17_deep_breakthroughs.py",
                "scripts/forensic_wave18_breakthroughs.py",
                "scripts/forensic_wave19_breakthroughs.py",
                "scripts/forensic_wave20_breakthroughs.py",
                "scripts/forensic_wave21_breakthroughs.py",
                "scripts/forensic_wave22_breakthroughs.py",
                "scripts/forensic_wave23_breakthroughs.py",
                "scripts/forensic_wave24_breakthroughs.py",
                "scripts/forensic_wave25_breakthroughs.py",
                "scripts/forensic_wave26_breakthroughs.py",
                "scripts/forensic_wave27_breakthroughs.py",
            ],
            "ethics_notice": (
                "Strict evidentiary separation applies across all 25 forensic modules: court-proven criminal convictions "
                "(DOJ/OIG, CA OAG/County DA, Wave 12–13 & Wave 15 tax/municipal/healthcare/district rings) are distinguished from civil SEC/FCA/CPUC "
                "settlements without criminal admission (Tenet/Redding, Clearlake Oaks, municipal bond & CMAS/GSA settlements), excluded commercial-insurer "
                "losses (CRLA $44M), substantiated CSA administrative waste findings, civil FPPC Political Reform Act & § 87406 stipulations, "
                "lawful IRS 990 Schedule L/R and Form 625 disclosures, Wave 14–15 statement cross-check verdict tiers, Wave 16–27 skeptic-verified "
                "audit/XML/registry/procurement/debt anomalies (classified strictly as improper_payments or unverified_spending), and non-criminal CMS statistical outliers."
            ),
        },
        "featured_discoveries": featured_discoveries,
        "nonprofit_990": nonprofit_990,
        "payroll_and_it": payroll_and_it,
        "political_nexus": political_nexus,
        "longitudinal_26yr": longitudinal_26yr,
        "hidden_blindspots": hidden_blindspots,
        "wave8_cross_sector": wave8_cross_sector,
        "wave9_original_crossmatch": wave9_original_crossmatch,
        "wave10_breakthrough_discoveries": wave10_breakthrough_discoveries,
        "wave11_unreported_breakthroughs": wave11_unreported_breakthroughs,
        "wave12_proven_fraud": wave12_proven_fraud,
        "wave13_complete_coverage": wave13_complete_coverage,
        "wave14_statement_crosschecks": wave14_statement_crosschecks,
        "wave15_six_track_audit": wave15_six_track_audit,
        "wave16_original_breakthrough": wave16_original_breakthrough,
        "wave17_deep_breakthroughs": wave17_deep_breakthroughs,
        "wave18_breakthroughs": wave18_breakthroughs,
        "wave19_breakthroughs": wave19_breakthroughs,
        "wave20_breakthroughs": wave20_breakthroughs,
        "wave21_breakthroughs": wave21_breakthroughs,
        "wave22_breakthroughs": wave22_breakthroughs,
        "wave23_breakthroughs": wave23_breakthroughs,
        "wave24_breakthroughs": wave24_breakthroughs,
        "wave25_breakthroughs": wave25_breakthroughs,
        "wave26_breakthroughs": wave26_breakthroughs,
        "wave27_breakthroughs": wave27_breakthroughs,
    }


def build_all_sources(
    cases: list[dict[str, Any]],
    regions: list[dict[str, Any]],
    politics: dict[str, Any],
    timeline_events: list[dict[str, Any]],
    budget_data: dict[str, Any],
    campaigns_data: dict[str, Any],
    forensic_lab: dict[str, Any],
    hist_fraud_data: dict[str, Any],
    hist_waste_data: dict[str, Any],
    f12_data: dict[str, Any],
    p5_edu_data: dict[str, Any],
    p5_health_data: dict[str, Any],
    p5_infra_data: dict[str, Any],
    f16_data: dict[str, Any],
    p6_climate_data: dict[str, Any],
    p6_local_data: dict[str, Any],
    p7_ports_data: dict[str, Any],
    p7_uni_data: dict[str, Any],
    p7_welf_data: dict[str, Any],
    p7_muni_data: dict[str, Any],
    statement_checks: list[dict[str, Any]],
) -> list[dict[str, str]]:
    by_url: dict[str, dict[str, Any]] = {}

    def register(raw_src: dict[str, Any], category: str) -> None:
        norm = normalize_source(raw_src)
        if not norm["title"]:
            norm["title"] = fallback_title_from_url(norm["url"])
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

    # 1. All cases (Phase 1–Wave 14)
    for c in cases:
        if c["source_dossier"] in (
            "01_verified_fraud",
            "10_historical_2000_2017_fraud_corruption",
            "14_hidden_healthcare_workerscomp_fraud",
        ):
            cat = "Fraud & Improper Payments"
        elif c["source_dossier"] == "04_county_regional_audits":
            cat = "Regional & County Audits"
        elif c["source_dossier"] in (
            "13_school_bonds_charters_hidden",
            "15_caltrans_ladwp_districts_hidden",
            "17_climate_wildfire_cannabis_hidden",
            "18_courts_housing_ports_hidden",
            "19_ports_airports_transit_tax_hidden",
            "20_uc_csu_calvet_parks_hidden",
            "21_foster_childcare_cps_ag_hidden",
            "22_cities_counties_courts_hidden",
            "k12_charter_discoveries",
            "energy_climate_discoveries",
            "transit_ports_discoveries",
            "local_justice_discoveries",
            "wave9_grants_healthcare",
            "wave9_special_districts",
            "wave9_nonprofit_crossmatch",
            "wave9_procurement_fppc",
            "wave10_healthcare_billing",
            "wave10_payroll_pensions",
            "wave10_procurement_anomalies",
            "wave10_nonprofit_shells",
            "wave11_cms_dme_labs",
            "wave11_water_housing_tax",
            "wave11_disaster_federal",
            "wave12_doj_oig_convictions",
            "wave12_csa_whistleblower",
            "wave12_oag_da_convictions",
            "wave12_fppc_enforcement",
            "wave13_era_2000_2009",
            "wave13_era_2010_2017",
            "wave13_muni_tax_fraud",
            "wave13_health_benefit_fraud",
            "wave14_ngo_claims",
            "wave14_agency_claims",
            "wave14_official_claims",
            "wave14_contractor_bond_claims",
            "wave15_ngo_insider_990",
            "wave15_revolving_door",
            "wave15_special_districts_jpas",
            "wave15_nobid_it_change_orders",
            "wave15_statement_expansion",
            "wave15_pension_spiking",
            "wave16_original_breakthrough",
            "wave17_deep_breakthroughs",
            "wave18_breakthroughs",
            "wave19_breakthroughs",
            "wave20_breakthroughs",
            "wave21_breakthroughs",
            "wave22_breakthroughs",
            "wave23_breakthroughs",
            "wave24_breakthroughs",
            "wave25_breakthroughs",
            "wave26_breakthroughs",
            "wave27_breakthroughs",
        ):
            cat = "Fraud & Improper Payments" if c["taxonomy_id"] in ("confirmed_fraud", "estimated_fraud", "improper_payments") else "Waste & Cost Overruns"
        else:
            cat = "Waste & Cost Overruns"
        for s in c["sources"]:
            register(s, cat)

    # 1b. Wave 14 statement cross-check primary sources (claim + contradiction)
    for sc in statement_checks:
        register(
            {
                "title": sc["claim_source_title"],
                "publisher": infer_publisher_from_source({"url": sc["claim_source_url"]}),
                "date": sc["claim_date"][:10] if len(sc["claim_date"]) >= 4 else "",
                "url": sc["claim_source_url"],
            },
            "Forensic Lab",
        )
        register(
            {
                "title": sc["contradiction_source_title"],
                "publisher": infer_publisher_from_source({"url": sc["contradiction_source_url"]}),
                "date": "",
                "url": sc["contradiction_source_url"],
            },
            "Forensic Lab",
        )

    # 2. All 8 regions from 04_county_regional_audits.json
    for reg in regions:
        for s in reg["sources"]:
            register(s, "Regional & County Audits")

    # 3. Existing Phase 1 politics sources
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

    # 4. Curated top-level sources from 05_campaigns_vendors_network.json
    for s in campaigns_data.get("sources", []):
        register(s, "Politics & Corruption")

    # 5. Inline sources from Phase 2 timeline_events, top_pacs_ies, election_2026_money, vendor_political_matrix
    for ev in timeline_events:
        cat = (
            "Fraud & Improper Payments"
            if ev["track"] == "fraud"
            else "Waste & Cost Overruns"
            if ev["track"] == "waste"
            else "Budget & Oversight"
            if ev["track"] == "reforms"
            else "Politics & Corruption"
        )
        register(
            {
                "title": f"{ev['source_label']} — {ev['title']}",
                "date": ev["date"],
                "url": ev["source_url"],
            },
            cat,
        )

    for pac in politics["top_pacs_ies"]:
        register(
            {
                "title": f"{pac['source_label']} ({pac['name']})",
                "date": "2026-11-23",
                "url": pac["source_url"],
            },
            "Politics & Corruption",
        )

    for party_row in politics["election_2026_money"].get("statewide_and_party_spending", {}).get("party_comparison_2025_2026", []):
        if party_row.get("source_url"):
            register(
                {
                    "title": f"{party_row['party_committee']} — 2025–2026 Campaign Finance Summary",
                    "date": "2026-11-23",
                    "url": party_row["source_url"],
                },
                "Politics & Corruption",
            )

    for vend in politics["vendor_political_matrix"]:
        for raw_u in vend.get("sources", []):
            clean_u = sanitize_url(raw_u)
            key = clean_u.rstrip("/")
            meta_hint = INLINE_SOURCE_METADATA.get(key)
            if meta_hint:
                register({**meta_hint, "url": clean_u}, "Politics & Corruption")
            else:
                register(
                    {
                        "title": f"{vend['vendor_name']} — {fallback_title_from_url(clean_u)}",
                        "date": "",
                        "url": clean_u,
                    },
                    "Politics & Corruption",
                )

    # 6. Budget & oversight sources
    for s in budget_data.get("sources", []):
        register(s, "Budget & Oversight")

    # 7. Phase 3 Forensic Lab structured sources (07, 08, 09)
    for org in forensic_lab["nonprofit_990"]["organizations"]:
        if org.get("propublica_url"):
            register(
                {
                    "title": f"ProPublica Nonprofit Explorer: {org['name']} (EIN {org['ein']})",
                    "date": org.get("latest_filing_date") or "",
                    "url": org["propublica_url"],
                },
                "Forensic Lab",
            )
        for s in org.get("sources", []):
            register(s, "Forensic Lab")

    for ot in forensic_lab["payroll_and_it"]["overtime_outliers"]:
        register(
            {
                "title": f"{ot['source_label']} ({ot['agency']}, {ot['year']})",
                "publisher": infer_publisher_from_source({"url": ot["source_url"]}),
                "date": f"{ot['year']}-12-31",
                "url": ot["source_url"],
            },
            "Forensic Lab",
        )

    for ab in forensic_lab["payroll_and_it"]["agency_overtime_benchmarks"]:
        register(
            {
                "title": f"Public Overtime Benchmark: {ab['agency']}",
                "publisher": infer_publisher_from_source({"url": ab["source_url"]}),
                "date": "",
                "url": ab["source_url"],
            },
            "Forensic Lab",
        )

    for it_proj in forensic_lab["payroll_and_it"]["it_overrun_portfolio"]:
        for s in it_proj.get("sources", []):
            register(s, "Forensic Lab")

    unimpl = forensic_lab["payroll_and_it"]["unimplemented_audits"]
    csa_u = unimpl.get("csa_unimplemented_after_one_year_aug_2026", {})
    if csa_u.get("source_url"):
        register(
            {
                "title": f"CA State Auditor: {csa_u.get('report_title', 'Unimplemented Recommendations')}",
                "publisher": "California State Auditor",
                "date": csa_u.get("published_date", ""),
                "url": csa_u["source_url"],
            },
            "Forensic Lab",
        )
    for s in unimpl.get("state_high_risk_program_2025_2026", {}).get("sources", []):
        register(s, "Forensic Lab")
    for roi_key, roi_obj in unimpl.get("oversight_staffing_and_roi", {}).items():
        if isinstance(roi_obj, dict) and roi_obj.get("source_url"):
            register(
                {
                    "title": f"Oversight Capacity & ROI ({roi_key.replace('_', ' ').title()})",
                    "publisher": infer_publisher_from_source({"url": roi_obj["source_url"]}),
                    "date": "",
                    "url": roi_obj["source_url"],
                },
                "Forensic Lab",
            )

    for sc in forensic_lab["political_nexus"]["scale_leverage_comparisons"]:
        for s in sc.get("sources", []):
            register(s, "Forensic Lab")

    beh = forensic_lab["political_nexus"]["behested_overlaps"]
    fppc_memo = beh.get("fppc_systemic_disclosure_audit", {})
    if fppc_memo.get("source_url"):
        register(
            {
                "title": fppc_memo.get("report_title", "FPPC Form 803 Staff Memo"),
                "publisher": "Fair Political Practices Commission (FPPC)",
                "date": "2024-11-08",
                "url": fppc_memo["source_url"],
            },
            "Forensic Lab",
        )
    bipart = beh.get("bipartisan_and_additional_verified_context", {})
    for b_list_key in ("republican_and_bipartisan_benchmarks", "additional_utility_and_democratic_benchmarks"):
        for row in bipart.get(b_list_key, []):
            if row.get("source_url"):
                register(
                    {
                        "title": f"Form 803 Bipartisan Context ({row['official']})",
                        "publisher": infer_publisher_from_source({"url": row["source_url"]}),
                        "date": "",
                        "url": row["source_url"],
                    },
                    "Forensic Lab",
                )
    for rec in beh.get("records", []):
        for s in rec.get("sources", []):
            register(s, "Forensic Lab")

    for act in forensic_lab["political_nexus"]["multi_domain_actors"]:
        for raw_u in act.get("additional_sources", []):
            clean_u = sanitize_url(raw_u)
            key = clean_u.rstrip("/")
            meta_hint = INLINE_SOURCE_METADATA.get(key)
            if meta_hint:
                register({**meta_hint, "url": clean_u}, "Forensic Lab")
            else:
                register(
                    {
                        "title": f"{act['organization']} ({fallback_title_from_url(clean_u)})",
                        "publisher": infer_publisher_from_source({"url": clean_u}),
                        "date": "",
                        "url": clean_u,
                    },
                    "Forensic Lab",
                )

    # 7b. Phase 4 historical & 26-year longitudinal structured sources (10, 11, 12)
    for s in hist_fraud_data.get("sources", []):
        register(s, "Fraud & Improper Payments")
    for s in hist_waste_data.get("sources", []):
        register(s, "Waste & Cost Overruns")
    for s in f12_data.get("sources", []):
        register(s, "Forensic Lab")
    for ent in forensic_lab["longitudinal_26yr"]["local_high_risk_watchlist"].get("entities", []):
        for url_key, label_suffix in (
            ("primary_source_url", "Primary Audit / Report"),
            ("secondary_source_url", "Secondary Follow-Up / Reference"),
        ):
            u = ent.get(url_key)
            if u:
                clean_u = sanitize_url(u)
                if clean_u.rstrip("/") not in by_url:
                    register(
                        {
                            "title": f"{ent['entity']} ({ent.get('csa_or_agency_report_id', '')}) — {label_suffix}",
                            "publisher": infer_publisher_from_source({"url": clean_u}),
                            "date": ent.get("audit_date") or "",
                            "report_id": ent.get("csa_or_agency_report_id") or "",
                            "url": clean_u,
                        },
                        "Forensic Lab",
                    )

    for fd in forensic_lab["featured_discoveries"]:
        key = sanitize_url(fd["source_url"]).rstrip("/")
        if key not in by_url:
            register(
                {
                    "title": f"{fd['source_label']}: {fd['title']}",
                    "publisher": infer_publisher_from_source({"url": fd["source_url"]}),
                    "date": "",
                    "url": fd["source_url"],
                },
                "Forensic Lab",
            )

    # 7b. Phase 5 top-level sources from 13, 14, 15, 16
    for s in p5_edu_data.get("sources", []):
        register(s, "Waste & Cost Overruns")
    for s in p5_health_data.get("sources", []):
        register(s, "Fraud & Improper Payments")
    for s in p5_infra_data.get("sources", []):
        register(s, "Waste & Cost Overruns")
    for s in f16_data.get("sources", []):
        if isinstance(s, dict) and s.get("url"):
            register({"title": s.get("label") or s.get("title") or "", "url": s["url"]}, "Forensic Lab")

    # 7c. Phase 6 top-level sources from 17 and 18
    for s in p6_climate_data.get("sources", []):
        register(s, "Waste & Cost Overruns")
    for s in p6_local_data.get("sources", []):
        register(s, "Waste & Cost Overruns")

    # 7d. Phase 7 top-level sources from 19, 20, 21, and 22
    for s in p7_ports_data.get("sources", []):
        register(s, "Waste & Cost Overruns")
    for s in p7_uni_data.get("sources", []):
        register(s, "Fraud & Improper Payments")
    for s in p7_welf_data.get("sources", []):
        register(s, "Fraud & Improper Payments")
    for s in p7_muni_data.get("sources", []):
        register(s, "Politics & Corruption")

    # 8. Final safety-net recursive harvest over every string URL across all collections (caveat #1)
    def harvest_recursive(obj: Any, default_category: str) -> None:
        if isinstance(obj, str) and (obj.startswith("https://") or obj.startswith("http://")):
            clean_u = sanitize_url(obj)
            key = clean_u.rstrip("/")
            if key not in by_url:
                meta_hint = INLINE_SOURCE_METADATA.get(key)
                if meta_hint:
                    register({**meta_hint, "url": clean_u}, default_category)
                else:
                    register({"title": fallback_title_from_url(clean_u), "url": clean_u}, default_category)
        elif isinstance(obj, dict):
            for val in obj.values():
                harvest_recursive(val, default_category)
        elif isinstance(obj, list):
            for val in obj:
                harvest_recursive(val, default_category)

    harvest_recursive(cases, "Waste & Cost Overruns")
    harvest_recursive(regions, "Regional & County Audits")
    harvest_recursive(politics, "Politics & Corruption")
    harvest_recursive(timeline_events, "Politics & Corruption")
    harvest_recursive(budget_data, "Budget & Oversight")
    harvest_recursive(forensic_lab, "Forensic Lab")
    harvest_recursive(hist_fraud_data, "Fraud & Improper Payments")
    harvest_recursive(hist_waste_data, "Waste & Cost Overruns")
    harvest_recursive(f12_data, "Forensic Lab")
    harvest_recursive(p5_edu_data, "Waste & Cost Overruns")
    harvest_recursive(p5_health_data, "Fraud & Improper Payments")
    harvest_recursive(p5_infra_data, "Waste & Cost Overruns")
    harvest_recursive(f16_data, "Forensic Lab")
    harvest_recursive(p6_climate_data, "Waste & Cost Overruns")
    harvest_recursive(p6_local_data, "Waste & Cost Overruns")
    harvest_recursive(p7_ports_data, "Waste & Cost Overruns")
    harvest_recursive(p7_uni_data, "Fraud & Improper Payments")
    harvest_recursive(p7_welf_data, "Fraud & Improper Payments")
    harvest_recursive(p7_muni_data, "Politics & Corruption")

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
    """Strict integrity assertions: schema keys, URLs, finite numbers, cross-references, Sankey flow conservation, and Phase 2+3 checks."""
    required_top = [
        "meta",
        "taxonomy",
        "headline_metrics",
        "budget_context",
        "cases",
        "regions",
        "sankey_views",
        "politics",
        "timeline_events",
        "network_graph",
        "entity_directory",
        "oversight_and_reforms",
        "forensic_lab",
        "all_sources",
    ]
    for k in required_top:
        assert k in dataset, f"Missing top-level key: {k}"

    # 1. Check no NaN / Infinity anywhere, validate every URL & verify 0 unencoded apostrophes/spaces
    url_count = 0
    seen_dataset_urls: set[str] = set()

    def walk(obj: Any, path: str = "$") -> None:
        nonlocal url_count
        if isinstance(obj, float):
            assert math.isfinite(obj), f"Non-finite float at {path}: {obj}"
        elif isinstance(obj, str):
            assert "file://" not in obj.lower(), f"Forbidden file:// URI at {path}: {obj!r}"
            if obj.startswith("https://") or obj.startswith("http://"):
                assert "'" not in obj and " " not in obj, f"Unencoded char in URL at {path}: {obj!r}"
                url_count += 1
                seen_dataset_urls.add(obj.rstrip("/"))
        elif isinstance(obj, dict):
            for url_key in ("url", "source_url", "propublica_url"):
                if url_key in obj and obj[url_key] is not None:
                    u = obj[url_key]
                    assert isinstance(u, str) and (u.startswith("https://") or u.startswith("http://")), (
                        f"Invalid URL at {path}.{url_key}: {u!r}"
                    )
            for key, val in obj.items():
                walk(val, f"{path}.{key}")
        elif isinstance(obj, list):
            for idx, val in enumerate(obj):
                walk(val, f"{path}[{idx}]")

    walk(dataset)
    assert url_count > 250, f"Expected >250 verified URL occurrences, found {url_count}"

    # Verify 100% recursive URL coverage in all_sources
    all_source_urls = {s["url"].rstrip("/") for s in dataset["all_sources"]}
    assert len(all_source_urls) == len(dataset["all_sources"]), "Duplicate URL in all_sources"
    missing_from_all_sources = seen_dataset_urls - all_source_urls
    assert not missing_from_all_sources, f"URLs missing from all_sources: {sorted(missing_from_all_sources)[:5]}"

    # 2. Validate taxonomy & headline metrics
    assert len(dataset["taxonomy"]) == 6
    tax_ids = {t["id"] for t in dataset["taxonomy"]}
    assert tax_ids == VALID_TAXONOMY_IDS
    assert len(dataset["headline_metrics"]) == 6
    for kpi in dataset["headline_metrics"]:
        assert kpi["taxonomy_id"] in VALID_TAXONOMY_IDS

    # 3. Validate cases (exact 426 deduplicated cases, all 28 standard keys incl. era)
    assert len(dataset["cases"]) == 426, f"Expected 426 cases, found {len(dataset['cases'])}"
    case_ids = set()
    case_titles = set()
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
        "era",
        "region",
        "is_subset",
        "subset_of",
        "private_insurer_excluded",
        "private_insurer_excluded_note",
        "overlap_note",
        "source_dossier",
        "summary",
        "where_money_went",
        "oversight_findings",
        "agency_response",
        "reforms_status",
        "sources",
    ]
    assert len(req_case_keys) == 28
    for c in dataset["cases"]:
        assert set(c.keys()) == set(req_case_keys), f"Case {c.get('id')} key mismatch: {set(c.keys()) ^ set(req_case_keys)}"
        assert c["id"] not in case_ids, f"Duplicate case id: {c['id']}"
        title_norm = c["title"].strip().lower()
        assert title_norm not in case_titles, f"Duplicate case title: {c['title']}"
        case_ids.add(c["id"])
        case_titles.add(title_norm)
        assert c["domain"] in VALID_DOMAINS, f"Invalid domain {c['domain']} on {c['id']}"
        assert c["taxonomy_id"] in VALID_TAXONOMY_IDS, f"Invalid taxonomy {c['taxonomy_id']} on {c['id']}"
        assert c["era"] in VALID_ERAS, f"Invalid era {c['era']} on {c['id']}"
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

    # 3b. Validate budget_context (8-yr backward-compatible + 27-yr Phase 4 series)
    bc = dataset["budget_context"]
    assert len(bc["historical_budgets"]) == 8
    assert "historical_budget_2000_2026" in bc
    assert len(bc["historical_budget_2000_2026"]["series"]) == 27
    latest = bc["historical_budgets"][-1]
    official = bc["enacted_2026_27_dof"]
    assert latest["fiscal_year"] == official["fiscal_year"]
    for field, value in (
        ("general_fund_billions", official["fund_totals_millions"]["general"]),
        ("special_funds_billions", official["fund_totals_millions"]["special"]),
        ("bond_funds_billions", official["fund_totals_millions"]["bond"]),
        ("federal_funds_billions", official["fund_totals_millions"]["federal"]),
        ("total_state_funds_billions", official["state_total_millions"]),
        ("total_all_funds_billions", official["all_funds_total_millions"]),
    ):
        assert latest[field] == round(value / 1000, 1), f"DOF Chart B mismatch: {field}"
        assert bc["historical_budget_2000_2026"]["series"][-1][field] == latest[field], f"Longitudinal mismatch: {field}"

    assert dataset["sankey_views"]["overview"] == build_sankey_views(bc)["overview"], "Overview does not match DOF fund/character data"
    assert dataset["headline_metrics"][-1] == build_headline_metrics(bc)[-1], "Budget KPI does not match DOF"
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

        in_sum = {nid: Decimal(0) for nid in node_map}
        out_sum = {nid: Decimal(0) for nid in node_map}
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
            out_sum[lk["source"]] += Decimal(str(lk["value_m"]))
            in_sum[lk["target"]] += Decimal(str(lk["value_m"]))

        for nid, n in node_map.items():
            if n["col"] == 0:
                assert out_sum[nid] == Decimal(str(n["value_m"])), f"{vid} col0 {nid}: out={out_sum[nid]} != val={n['value_m']}"
            elif n["col"] == 1:
                assert in_sum[nid] == Decimal(str(n["value_m"])), f"{vid} col1 {nid}: in={in_sum[nid]} != val={n['value_m']}"
                assert out_sum[nid] == Decimal(str(n["value_m"])), f"{vid} col1 {nid}: out={out_sum[nid]} != val={n['value_m']}"
            elif n["col"] == 2:
                assert in_sum[nid] == Decimal(str(n["value_m"])), f"{vid} col2 {nid}: in={in_sum[nid]} != val={n['value_m']}"

    # 5. Validate politics & corruption (Phase 1–7)
    pol = dataset["politics"]
    corr_ids = set()
    assert len(pol["corruption_cases"]) == 135, f"Expected 135 corruption_cases, found {len(pol['corruption_cases'])}"
    for cc in pol["corruption_cases"]:
        assert cc["status_bucket"] in VALID_CORRUPTION_STATUS_BUCKETS
        assert cc["era"] in VALID_ERAS, f"Invalid era {cc.get('era')} on {cc['id']}"
        assert cc["id"] not in corr_ids
        corr_ids.add(cc["id"])
        assert isinstance(cc["amount_usd"], (int, float))
        if cc["id"] in PHASE5_CORRUPTION_PARTY_MAP or cc["id"].startswith(("CA-CORR-CAN-", "CA-CORR-LOC-")):
            assert "Democrat" not in cc["party"] and "Republican" not in cc["party"], (
                f"Phase 5/6 nonpartisan corruption case {cc['id']} has party label that misclassifies filter: {cc['party']!r}"
            )
    assert len(pol["recipient_ecosystems"]) == 6
    assert len(pol["ballot_measure_spending"]) == 11
    assert "election_2026_money" in pol
    assert len(pol["election_2026_money"]["governor_race"]["candidates"]) == 8
    assert len(pol["election_2026_money"]["governor_race"]["top_gubernatorial_ie_committees"]) == 7
    assert len(pol["top_pacs_ies"]) == 12
    assert len(pol["vendor_political_matrix"]) == 12

    # 6. Validate entity directory cross-references
    ent_ids = set()
    for ent in dataset["entity_directory"]:
        assert ent["id"] not in ent_ids
        ent_ids.add(ent["id"])
        for cid in ent["case_ids"]:
            assert cid in case_ids, f"Entity {ent['id']} references unknown case_id {cid}"
        for corid in ent["corruption_ids"]:
            assert corid in corr_ids, f"Entity {ent['id']} references unknown corruption_id {corid}"

    # Verify Phase 2 entity links on top_pacs_ies & vendor_political_matrix + caveat #4 links
    for pac in pol["top_pacs_ies"]:
        if pac.get("linked_entity_id") is not None:
            assert pac["linked_entity_id"] in ent_ids, f"PAC {pac['id']} bad linked_entity_id {pac['linked_entity_id']}"
    vend_map = {}
    for vend in pol["vendor_political_matrix"]:
        vend_map[vend["id"]] = vend
        if vend.get("linked_entity_id") is not None:
            assert vend["linked_entity_id"] in ent_ids, f"Vendor {vend['id']} bad linked_entity_id {vend['linked_entity_id']}"
        for cid in vend["linked_case_ids"]:
            assert cid in case_ids, f"Vendor {vend['id']} bad linked_case_id {cid}"
    assert "sandag-transnet-toll-road-audit" in vend_map["vend-deloitte"]["linked_case_ids"]
    assert "la-measure-a-metro-capital-overruns" in vend_map["vend-tutor-perini"]["linked_case_ids"]

    # 7. Validate regions[] (exact 8 California regions)
    assert len(dataset["regions"]) == 8, f"Expected 8 regions, found {len(dataset['regions'])}"
    reg_ids = set()
    for reg in dataset["regions"]:
        assert reg["id"] not in reg_ids
        reg_ids.add(reg["id"])
        assert reg["top_taxonomy_id"] in VALID_TAXONOMY_IDS
        assert reg["case_count"] == len(reg["linked_case_ids"])
        assert reg["corruption_count"] == len(reg["linked_corruption_ids"])
        for cid in reg["linked_case_ids"]:
            assert cid in case_ids, f"Region {reg['id']} references unknown case_id {cid}"
        for corid in reg["linked_corruption_ids"]:
            assert corid in corr_ids, f"Region {reg['id']} references unknown corruption_id {corid}"
        assert len(reg["sources"]) >= 1

    # 8. Validate timeline_events[] (357 chronologically sorted events, 1999–2026, date <= 2026-12-27)
    assert len(dataset["timeline_events"]) == 357, f"Expected 357 timeline_events, found {len(dataset['timeline_events'])}"
    prev_date = ""
    tl_ids = set()
    tl_by_id = {}
    for ev in dataset["timeline_events"]:
        assert ev["id"] not in tl_ids
        tl_ids.add(ev["id"])
        tl_by_id[ev["id"]] = ev
        assert ev["track"] in VALID_TIMELINE_TRACKS, f"Invalid timeline track {ev['track']}"
        assert re.match(r"^\d{4}-\d{2}-\d{2}$", ev["date"]), f"Bad date format {ev['date']}"
        assert ev["date"] <= "2026-12-27", f"Future event date in timeline: {ev['date']}"
        assert ev["date"] >= prev_date, f"Timeline out of chronological order: {ev['date']} < {prev_date}"
        prev_date = ev["date"]
        for cid in ev["linked_case_ids"]:
            assert cid in case_ids, f"Timeline {ev['id']} references unknown case_id {cid}"
        for corid in ev["linked_corruption_ids"]:
            assert corid in corr_ids, f"Timeline {ev['id']} references unknown corruption_id {corid}"

    # Verify all 9 hist-verifier (#65) backfills landed cleanly
    for ev_id, bf in TIMELINE_BACKFILLS.items():
        ev = tl_by_id[ev_id]
        for cid in bf["cases"]:
            assert cid in ev["linked_case_ids"], f"Missing backfill case {cid} on {ev_id}"
        for corid in bf["corruption"]:
            assert corid in ev["linked_corruption_ids"], f"Missing backfill corruption {corid} on {ev_id}"

    # 9. Validate network_graph (34..42 nodes, 55..70 edges, strict referential integrity & no orphans)
    ng = dataset["network_graph"]
    assert 34 <= len(ng["nodes"]) <= 42, f"Expected 34..42 network nodes, got {len(ng['nodes'])}"
    assert 55 <= len(ng["edges"]) <= 70, f"Expected 55..70 network edges, got {len(ng['edges'])}"
    assert {g["id"] for g in ng["groups"]} == VALID_NETWORK_GROUPS
    assert {et["id"] for et in ng["edge_types"]} == VALID_NETWORK_EDGE_TYPES
    ng_nodes = {}
    degree = {}
    for n in ng["nodes"]:
        assert n["id"] not in ng_nodes, f"Duplicate network node {n['id']}"
        assert n["group"] in VALID_NETWORK_GROUPS
        if n["entity_id"] is not None:
            assert n["entity_id"] in ent_ids, f"Network node {n['id']} unknown entity_id {n['entity_id']}"
        for cid in n["case_ids"]:
            assert cid in case_ids, f"Network node {n['id']} unknown case_id {cid}"
        for corid in n["corruption_ids"]:
            assert corid in corr_ids, f"Network node {n['id']} unknown corruption_id {corid}"
        ng_nodes[n["id"]] = n
        degree[n["id"]] = 0

    ng_edge_ids = set()
    ng_edge_triples = set()
    for e in ng["edges"]:
        assert e["id"] not in ng_edge_ids, f"Duplicate network edge {e['id']}"
        ng_edge_ids.add(e["id"])
        assert e["source"] in ng_nodes, f"Network edge {e['id']} unknown source {e['source']}"
        assert e["target"] in ng_nodes, f"Network edge {e['id']} unknown target {e['target']}"
        assert e["source"] != e["target"], f"Self-loop on network edge {e['id']}"
        assert e["edge_type"] in VALID_NETWORK_EDGE_TYPES, f"Invalid edge_type {e['edge_type']}"
        triple = (e["source"], e["target"], e["edge_type"])
        assert triple not in ng_edge_triples, f"Duplicate edge triple {triple}"
        ng_edge_triples.add(triple)
        for cid in e["case_ids"]:
            assert cid in case_ids, f"Network edge {e['id']} unknown case_id {cid}"
        for corid in e["corruption_ids"]:
            assert corid in corr_ids, f"Network edge {e['id']} unknown corruption_id {corid}"
        degree[e["source"]] += 1
        degree[e["target"]] += 1

    orphans = [nid for nid, deg in degree.items() if deg == 0]
    assert not orphans, f"Orphan nodes in network_graph: {orphans}"

    # 10. Validate High-Risk cross-references
    for hr in dataset["oversight_and_reforms"]["high_risk_list"]["items"]:
        for cid in hr["related_case_ids"]:
            assert cid in case_ids, f"High-Risk item {hr['id']} references unknown case_id {cid}"

    # 11. Validate Phase 3–13 forensic_lab
    fl = dataset["forensic_lab"]
    assert set(fl.keys()) == {
        "summary",
        "featured_discoveries",
        "nonprofit_990",
        "payroll_and_it",
        "political_nexus",
        "longitudinal_26yr",
        "hidden_blindspots",
        "wave8_cross_sector",
        "wave9_original_crossmatch",
        "wave10_breakthrough_discoveries",
        "wave11_unreported_breakthroughs",
        "wave12_proven_fraud",
        "wave13_complete_coverage",
        "wave14_statement_crosschecks",
        "wave15_six_track_audit",
        "wave16_original_breakthrough",
        "wave17_deep_breakthroughs",
        "wave18_breakthroughs",
        "wave19_breakthroughs",
        "wave20_breakthroughs",
        "wave21_breakthroughs",
        "wave22_breakthroughs",
        "wave23_breakthroughs",
        "wave24_breakthroughs",
        "wave25_breakthroughs",
        "wave26_breakthroughs",
        "wave27_breakthroughs",
    }
    assert len(fl["summary"]["scripts"]) == 25
    assert "scripts/forensic_deep_blindspots.py" in fl["summary"]["scripts"]
    assert "scripts/forensic_wave8_discoveries.py" in fl["summary"]["scripts"]
    assert "scripts/forensic_wave9_original.py" in fl["summary"]["scripts"]
    assert "scripts/forensic_wave10_breakthroughs.py" in fl["summary"]["scripts"]
    assert "scripts/forensic_wave11_unreported.py" in fl["summary"]["scripts"]
    assert "scripts/forensic_wave12_proven_fraud.py" in fl["summary"]["scripts"]
    assert "scripts/forensic_wave13_complete_coverage.py" in fl["summary"]["scripts"]
    assert "scripts/forensic_wave14_statement_crosschecks.py" in fl["summary"]["scripts"]
    assert "scripts/forensic_wave15_six_track_audit.py" in fl["summary"]["scripts"]
    assert "scripts/forensic_wave16_original_breakthrough.py" in fl["summary"]["scripts"]
    assert "scripts/forensic_wave17_deep_breakthroughs.py" in fl["summary"]["scripts"]
    assert "scripts/forensic_wave18_breakthroughs.py" in fl["summary"]["scripts"]
    assert "scripts/forensic_wave19_breakthroughs.py" in fl["summary"]["scripts"]
    assert "scripts/forensic_wave20_breakthroughs.py" in fl["summary"]["scripts"]
    assert "scripts/forensic_wave21_breakthroughs.py" in fl["summary"]["scripts"]
    assert "scripts/forensic_wave22_breakthroughs.py" in fl["summary"]["scripts"]
    assert "scripts/forensic_wave23_breakthroughs.py" in fl["summary"]["scripts"]
    assert "scripts/forensic_wave24_breakthroughs.py" in fl["summary"]["scripts"]
    assert "scripts/forensic_wave25_breakthroughs.py" in fl["summary"]["scripts"]
    assert "scripts/forensic_wave26_breakthroughs.py" in fl["summary"]["scripts"]
    assert "scripts/forensic_wave27_breakthroughs.py" in fl["summary"]["scripts"]
    assert len(fl["featured_discoveries"]) == 123
    valid_fl_modules = {"nonprofit_990", "payroll_it", "political_nexus", "longitudinal_26yr", "hidden_blindspots"}
    fd_ids = set()
    for fd in fl["featured_discoveries"]:
        assert fd["id"] not in fd_ids
        fd_ids.add(fd["id"])
        assert fd["module"] in valid_fl_modules, f"Bad featured_discovery module: {fd['module']}"
        for fk in ("id", "module", "kicker", "stat_display", "title", "summary", "ethics_tag", "source_url", "source_label"):
            assert fk in fd and fd[fk], f"Missing {fk} in featured_discovery {fd.get('id')}"

    f990 = fl["nonprofit_990"]
    assert len(f990["headline_discoveries"]) == 6
    assert len(f990["organizations"]) == 16
    org_ids = set()
    org_eins = set()
    for o in f990["organizations"]:
        assert o["id"] not in org_ids
        assert o["ein"] not in org_eins
        org_ids.add(o["id"])
        org_eins.add(o["ein"])
        assert o["cohort"] in {"major_provider", "fraud_comparator"}
        assert len(o["sources"]) >= 1

    fpit = fl["payroll_and_it"]
    assert len(fpit["headline_discoveries"]) == 5
    assert len(fpit["overtime_outliers"]) == 14
    assert len(fpit["agency_overtime_benchmarks"]) == 7
    assert len(fpit["it_overrun_portfolio"]) == 12
    assert len(fpit["vendor_concentration_summary"]) == 7
    assert fpit["unimplemented_audits"]["csa_unimplemented_after_one_year_aug_2026"]["total_unimplemented_over_1yr"] == 148

    fnex = fl["political_nexus"]
    assert len(fnex["headline_discoveries"]) == 5
    assert len(fnex["scale_leverage_comparisons"]) == 10
    assert len(fnex["behested_overlaps"]["records"]) == 14
    assert len(fnex["multi_domain_actors"]) == 16
    for rec in fnex["behested_overlaps"]["records"]:
        if rec.get("linked_entity_id") is not None:
            assert rec["linked_entity_id"] in ent_ids, f"Form 803 {rec['id']} bad linked_entity_id {rec['linked_entity_id']}"
    for act in fnex["multi_domain_actors"]:
        if act.get("linked_entity_id") is not None:
            assert act["linked_entity_id"] in ent_ids, f"Multi-domain actor {act['organization']} bad linked_entity_id"
        for cid in act.get("linked_case_ids", []):
            assert cid in case_ids, f"Multi-domain actor {act['organization']} bad linked_case_id {cid}"
        for corid in act.get("linked_corruption_ids", []):
            assert corid in corr_ids, f"Multi-domain actor {act['organization']} bad linked_corruption_id {corid}"

    flong = fl["longitudinal_26yr"]
    assert len(flong["headline_discoveries"]) == 6
    assert len(flong["historical_budget_2000_2026"]["series"]) == 27
    assert len(flong["failure_playbooks"]["archetypes"]) == 6
    assert len(flong["local_high_risk_watchlist"]["entities"]) == 12
    assert "methodology_and_ethics_disclaimer" in flong
    for went in flong["local_high_risk_watchlist"]["entities"]:
        if went.get("linked_case_id") is not None:
            assert went["linked_case_id"] in case_ids, f"Watchlist {went['id']} bad linked_case_id"
        if went.get("linked_corruption_id") is not None:
            assert went["linked_corruption_id"] in corr_ids, f"Watchlist {went['id']} bad linked_corruption_id"

    fhb = fl["hidden_blindspots"]
    assert len(fhb["headline_discoveries"]) == 5
    assert len(fhb["cab_bond_multiples"]["districts"]) == 8
    assert len(fhb["healthcare_fraud_waves"]["waves"]) == 5
    assert "structural_scale" in fhb["special_district_oversight_gap"]
    assert "documented_collusion_and_oversight_cases" in fhb["special_district_oversight_gap"]
    assert "methodology_and_ethics_disclaimer" in fhb

    fw8 = fl["wave8_cross_sector"]
    assert len(fw8["headline_discoveries"]) == 8
    assert "methodology_and_ethics_disclaimer" in fw8

    fw9 = fl["wave9_original_crossmatch"]
    assert len(fw9["headline_discoveries"]) == 12
    assert "methodology_and_ethics_disclaimer" in fw9

    fw10 = fl["wave10_breakthrough_discoveries"]
    assert len(fw10["headline_discoveries"]) == 13
    assert "methodology_and_ethics_disclaimer" in fw10

    fw11 = fl["wave11_unreported_breakthroughs"]
    assert len(fw11["headline_discoveries"]) == 10
    assert "methodology_and_ethics_disclaimer" in fw11

    fw12 = fl["wave12_proven_fraud"]
    assert len(fw12["headline_discoveries"]) == 6
    assert "methodology_and_ethics_disclaimer" in fw12

    fw13 = fl["wave13_complete_coverage"]
    assert len(fw13["headline_discoveries"]) == 4
    assert "methodology_and_ethics_disclaimer" in fw13

    fw14 = fl["wave14_statement_crosschecks"]
    assert len(fw14["headline_discoveries"]) == 4
    assert "methodology_and_ethics_disclaimer" in fw14

    fw15 = fl["wave15_six_track_audit"]
    assert len(fw15["headline_discoveries"]) == 6
    assert fw15["metadata"]["aggregation_policy"] == "non_additive"
    assert "methodology_and_ethics_disclaimer" in fw15

    fw16 = fl["wave16_original_breakthrough"]
    assert len(fw16["headline_discoveries"]) == 4
    assert fw16["metadata"]["aggregation_policy"] == "non_additive"
    assert "methodology_and_ethics_disclaimer" in fw16

    fw17 = fl["wave17_deep_breakthroughs"]
    assert len(fw17["headline_discoveries"]) == 4
    assert fw17["metadata"]["aggregation_policy"] == "non_additive"
    assert "methodology_and_ethics_disclaimer" in fw17

    fw18 = fl["wave18_breakthroughs"]
    assert len(fw18["headline_discoveries"]) == 4
    assert fw18["metadata"]["aggregation_policy"] == "non_additive"
    assert "methodology_and_ethics_disclaimer" in fw18

    fw19 = fl["wave19_breakthroughs"]
    assert len(fw19["headline_discoveries"]) == 4
    assert fw19["metadata"]["aggregation_policy"] == "non_additive"
    assert "methodology_and_ethics_disclaimer" in fw19

    fw20 = fl["wave20_breakthroughs"]
    assert len(fw20["headline_discoveries"]) == 4
    assert fw20["metadata"]["aggregation_policy"] == "non_additive"
    assert "methodology_and_ethics_disclaimer" in fw20

    fw21 = fl["wave21_breakthroughs"]
    assert len(fw21["headline_discoveries"]) == 4
    assert fw21["metadata"]["aggregation_policy"] == "non_additive"
    assert "methodology_and_ethics_disclaimer" in fw21

    fw22 = fl["wave22_breakthroughs"]
    assert len(fw22["headline_discoveries"]) == 4
    assert fw22["metadata"]["aggregation_policy"] == "non_additive"
    assert "methodology_and_ethics_disclaimer" in fw22

    fw23 = fl["wave23_breakthroughs"]
    assert len(fw23["headline_discoveries"]) == 4
    assert fw23["metadata"]["aggregation_policy"] == "non_additive"
    assert "methodology_and_ethics_disclaimer" in fw23

    fw24 = fl["wave24_breakthroughs"]
    assert len(fw24["headline_discoveries"]) == 4
    assert fw24["metadata"]["aggregation_policy"] == "non_additive"
    assert "methodology_and_ethics_disclaimer" in fw24

    fw25 = fl["wave25_breakthroughs"]
    assert len(fw25["headline_discoveries"]) == 4
    assert fw25["metadata"]["aggregation_policy"] == "non_additive"
    assert "methodology_and_ethics_disclaimer" in fw25

    fw26 = fl["wave26_breakthroughs"]
    assert len(fw26["headline_discoveries"]) == 4
    assert fw26["metadata"]["aggregation_policy"] == "non_additive"
    assert "methodology_and_ethics_disclaimer" in fw26

    fw27 = fl["wave27_breakthroughs"]
    assert len(fw27["headline_discoveries"]) == 4
    assert fw27["metadata"]["aggregation_policy"] == "non_additive"
    assert "methodology_and_ethics_disclaimer" in fw27

    # 11b. Validate top-level statement_checks (Wave 14 + Wave 15 = 78)
    sc_list = dataset.get("statement_checks", [])
    assert len(sc_list) == 78, f"Expected 78 statement_checks, got {len(sc_list)}"
    expected_sc_keys = {
        "id",
        "category",
        "speaker_or_org",
        "role_or_affiliation",
        "party_or_sector",
        "claim_date",
        "verbatim_claim",
        "claim_context",
        "claim_source_url",
        "claim_source_title",
        "contradiction_summary",
        "primary_record_evidence",
        "contradiction_source_url",
        "contradiction_source_title",
        "verdict_tier",
        "dollar_impact_or_gap",
        "previously_unreported",
        "linked_case_id",
        "linked_corruption_id",
    }
    sc_ids = set()
    for sc in sc_list:
        assert set(sc.keys()) == expected_sc_keys, f"Schema drift on statement_check {sc.get('id')}"
        assert sc["id"] not in sc_ids, f"Duplicate statement_check id {sc['id']}"
        sc_ids.add(sc["id"])
        assert sc["category"] in VALID_STATEMENT_CATEGORIES
        assert sc["verdict_tier"] in VALID_VERDICT_TIERS
        assert isinstance(sc["previously_unreported"], bool)
        if sc["linked_case_id"] is not None:
            assert sc["linked_case_id"] in case_ids, (
                f"Dangling statement_check linked_case_id on {sc['id']}: {sc['linked_case_id']}"
            )
        if sc["linked_corruption_id"] is not None:
            assert sc["linked_corruption_id"] in corr_ids, (
                f"Dangling statement_check linked_corruption_id on {sc['id']}: {sc['linked_corruption_id']}"
            )

    # 12. Validate meta.stats consistency
    st = dataset["meta"]["stats"]
    assert st["total_cases"] == len(dataset["cases"]) == 426
    assert st["regions"] == len(dataset["regions"]) == 8
    assert st["timeline_events"] == len(dataset["timeline_events"]) == 357
    assert st["corruption_cases"] == len(pol["corruption_cases"]) == 135
    assert st["statement_checks"] == len(dataset["statement_checks"]) == 78
    assert st["fiscal_years_tracked"] == len(bc["historical_budget_2000_2026"]["series"]) == 27
    assert st["failure_playbooks"] == len(flong["failure_playbooks"]["archetypes"]) == 6
    assert st["local_high_risk_entities"] == len(flong["local_high_risk_watchlist"]["entities"]) == 12
    assert st["pacs_ies"] == len(pol["top_pacs_ies"]) == 12
    assert st["vendor_matrix"] == len(pol["vendor_political_matrix"]) == 12
    assert st["network_nodes"] == len(ng["nodes"])
    assert st["network_edges"] == len(ng["edges"])
    assert st["forensic_discoveries"] == (
        len(f990["headline_discoveries"])
        + len(fpit["headline_discoveries"])
        + len(fnex["headline_discoveries"])
        + len(flong["headline_discoveries"])
        + len(fhb["headline_discoveries"])
        + len(fw8["headline_discoveries"])
        + len(fw9["headline_discoveries"])
        + len(fw10["headline_discoveries"])
        + len(fw11["headline_discoveries"])
        + len(fw12["headline_discoveries"])
        + len(fw13["headline_discoveries"])
        + len(fw14["headline_discoveries"])
        + len(fw15["headline_discoveries"])
        + len(fw16["headline_discoveries"])
        + len(fw17["headline_discoveries"])
        + len(fw18["headline_discoveries"])
        + len(fw19["headline_discoveries"])
        + len(fw20["headline_discoveries"])
        + len(fw21["headline_discoveries"])
        + len(fw22["headline_discoveries"])
        + len(fw23["headline_discoveries"])
        + len(fw24["headline_discoveries"])
        + len(fw25["headline_discoveries"])
        + len(fw26["headline_discoveries"])
        + len(fw27["headline_discoveries"])
    ) == 138
    assert st["cab_districts_analyzed"] == len(fhb["cab_bond_multiples"]["districts"]) == 8
    assert st["healthcare_fraud_waves"] == len(fhb["healthcare_fraud_waves"]["waves"]) == 5
    assert st["nonprofit_990_orgs"] == len(f990["organizations"]) == 16
    assert st["it_projects_analyzed"] == len(fpit["it_overrun_portfolio"]) == 12
    assert st["overtime_outliers"] == len(fpit["overtime_outliers"]) == 14
    assert st["behested_overlaps"] == len(fnex["behested_overlaps"]["records"]) == 14
    assert st["multi_domain_actors"] == len(fnex["multi_domain_actors"]) == 16
    assert st["unique_sources"] == len(dataset["all_sources"])

    # 13. Validate JSON round-trip with strict allow_nan=False
    serialized = json.dumps(dataset, allow_nan=False)
    parsed = json.loads(serialized)
    assert len(parsed["cases"]) == len(dataset["cases"]) == 426
    assert len(parsed["statement_checks"]) == 78
    assert len(parsed["forensic_lab"]["nonprofit_990"]["organizations"]) == 16
    assert len(parsed["forensic_lab"]["longitudinal_26yr"]["local_high_risk_watchlist"]["entities"]) == 12
    assert len(parsed["forensic_lab"]["hidden_blindspots"]["cab_bond_multiples"]["districts"]) == 8


def generate_schema_md(dataset: dict[str, Any]) -> str:
    stats = dataset["meta"]["stats"]
    domain_counts: dict[str, int] = {}
    tax_counts: dict[str, int] = {}
    era_counts: dict[str, int] = {}
    for c in dataset["cases"]:
        domain_counts[c["domain"]] = domain_counts.get(c["domain"], 0) + 1
        tax_counts[c["taxonomy_id"]] = tax_counts.get(c["taxonomy_id"], 0) + 1
        era_counts[c["era"]] = era_counts.get(c["era"], 0) + 1

    corr_buckets: dict[str, int] = {}
    corr_era_counts: dict[str, int] = {}
    for cc in dataset["politics"]["corruption_cases"]:
        corr_buckets[cc["status_bucket"]] = corr_buckets.get(cc["status_bucket"], 0) + 1
        corr_era_counts[cc["era"]] = corr_era_counts.get(cc["era"], 0) + 1

    ent_types: dict[str, int] = {}
    for e in dataset["entity_directory"]:
        ent_types[e["type"]] = ent_types.get(e["type"], 0) + 1

    tl_tracks: dict[str, int] = {}
    for ev in dataset["timeline_events"]:
        tl_tracks[ev["track"]] = tl_tracks.get(ev["track"], 0) + 1

    ng = dataset["network_graph"]
    ng_group_counts: dict[str, int] = {}
    for n in ng["nodes"]:
        ng_group_counts[n["group"]] = ng_group_counts.get(n["group"], 0) + 1
    ng_edge_counts: dict[str, int] = {}
    for e in ng["edges"]:
        ng_edge_counts[e["edge_type"]] = ng_edge_counts.get(e["edge_type"], 0) + 1

    source_cat_counts: dict[str, int] = {}
    for s in dataset["all_sources"]:
        source_cat_counts[s["category"]] = source_cat_counts.get(s["category"], 0) + 1

    fl = dataset["forensic_lab"]
    sample_case = dataset["cases"][0]
    sample_region = dataset["regions"][0]
    sample_corr = dataset["politics"]["corruption_cases"][0]
    sample_pac = dataset["politics"]["top_pacs_ies"][0]
    sample_vendor = dataset["politics"]["vendor_political_matrix"][0]
    sample_timeline = dataset["timeline_events"][0]
    sample_entity = next(e for e in dataset["entity_directory"] if e["id"] == "ent-deloitte")
    sample_sankey_node = dataset["sankey_views"]["fraud"]["nodes"][0]
    sample_sankey_link = dataset["sankey_views"]["fraud"]["links"][0]
    sample_ng_node = ng["nodes"][0]
    sample_ng_edge = ng["edges"][0]

    sample_fd = fl["featured_discoveries"][0]
    sample_990_org = fl["nonprofit_990"]["organizations"][0]
    sample_it_proj = fl["payroll_and_it"]["it_overrun_portfolio"][0]
    sample_ot_out = fl["payroll_and_it"]["overtime_outliers"][0]
    sample_scale = fl["political_nexus"]["scale_leverage_comparisons"][0]
    sample_behested_rec = fl["political_nexus"]["behested_overlaps"]["records"][0]
    sample_actor = fl["political_nexus"]["multi_domain_actors"][0]
    sample_playbook = fl["longitudinal_26yr"]["failure_playbooks"]["archetypes"][0]
    sample_watchlist = fl["longitudinal_26yr"]["local_high_risk_watchlist"]["entities"][0]
    sample_cab_district = fl["hidden_blindspots"]["cab_bond_multiples"]["districts"][0]
    sample_hc_wave = fl["hidden_blindspots"]["healthcare_fraud_waves"]["waves"][0]

    tl_first_date = dataset["timeline_events"][0]["date"]
    tl_last_date = dataset["timeline_events"][-1]["date"]

    lines = [
        "# California Public Spending Audit — Dataset Schema Reference (Phase 7: 2000–2026)",
        "",
        f"**File:** `src/data/audit-dataset.json`  ",
        f"**Generated by:** `scripts/build_dataset.py`  ",
        f"**Coverage Span:** {dataset['meta']['coverage_span']}  ",
        f"**As-of Date:** {dataset['meta']['as_of_date']}",
        "",
        "## Live Record Counts",
        "",
        "| Collection | Count | Notes |",
        "| --- | ---: | --- |",
        f"| `taxonomy` | {len(dataset['taxonomy'])} | Strictly separated classification buckets |",
        f"| `headline_metrics` | {len(dataset['headline_metrics'])} | Non-overlapping editorial KPI cards |",
        f"| `budget_context.historical_budget_2000_2026` | {stats['fiscal_years_tracked']} | 27 fiscal years (`FY 2000-01` → `FY 2026-27`) + 8-yr detailed `historical_budgets` |",
        f"| `cases` | {stats['total_cases']} | Deduplicated audit cases (31 Phase 1 + 6 Phase 2 local + 17 Phase 4 historical + 18 Phase 5 + 12 Phase 6 + 22 Phase 7; every case carries `era`) |",
        f"| `regions` | {stats['regions']} | California county & regional audit profiles with computed `case_count` & `corruption_count` |",
        f"| `sankey_views` | {len(dataset['sankey_views'])} | Flow-conserved 3-column diagrams (`overview`, `fraud`, `waste`, `politics`) |",
        f"| `politics.corruption_cases` | {stats['corruption_cases']} | Bipartisan & nonpartisan convictions, guilty pleas, pending indictments & FPPC fines (13 Phase 1 + 8 Phase 4 + 7 Phase 5 + 7 Phase 6 + 13 Phase 7; every case carries `era`) |",
        f"| `politics.top_lobbying_spenders` | {len(dataset['politics']['top_lobbying_spenders'])} | 1 statewide aggregate (`is_aggregate: true`) + {stats['lobbying_entities']} entities/groups |",
        f"| `politics.ballot_measure_spending` | {stats['ballot_measures']} | Major California propositions (2020–2026) |",
        f"| `politics.recipient_ecosystems` | {len(dataset['politics']['recipient_ecosystems'])} | Public-contract & legal political feedback ecosystems |",
        f"| `politics.election_2026_money` | 8 / 7 | 8 gubernatorial candidates, 7 major gubernatorial IE committees, CDP vs. CAGOP, $1B+ ballot spend |",
        f"| `politics.top_pacs_ies` | {stats['pacs_ies']} | Top California PACs & Independent Expenditure coalitions (`legal_political`) |",
        f"| `politics.vendor_political_matrix` | {stats['vendor_matrix']} | Major state contractors cross-referenced with contracts, audits & legal political footprint |",
        f"| `timeline_events` | {stats['timeline_events']} | Chronological audit/politics/reform milestones (`{tl_first_date}` → `{tl_last_date}`) |",
        f"| `network_graph` | {stats['network_nodes']} / {stats['network_edges']} | Verified relationship explorer graph ({stats['network_nodes']} nodes across 5 groups, {stats['network_edges']} edges across 4 types) |",
        f"| `forensic_lab.featured_discoveries` | {len(fl['featured_discoveries'])} | Curated cross-module top discoveries (`nonprofit_990`, `payroll_it`, `political_nexus`, `longitudinal_26yr`, `hidden_blindspots`) |",
        f"| `forensic_lab` (all module discoveries) | {stats['forensic_discoveries']} | 6 Nonprofit 990 + 5 Payroll/IT/Backlog + 5 Political Nexus + 6 Longitudinal 26-Yr + 5 Hidden Blind Spots headline discoveries |",
        f"| `forensic_lab.nonprofit_990.organizations` | {stats['nonprofit_990_orgs']} | 14 major CA homelessness nonprofits + 2 DOJ-verified criminal fraud comparators |",
        f"| `forensic_lab.payroll_and_it.it_overrun_portfolio` | {stats['it_projects_analyzed']} | 12 major CA IT projects (+$3.63B overruns, 55 yrs slip) + 7 vendor-concentration rows |",
        f"| `forensic_lab.payroll_and_it.overtime_outliers` | {stats['overtime_outliers']} | 14 verified 2024–2025 public payroll OT outliers + 7 agency benchmarks + 148 CSA open recs |",
        f"| `forensic_lab.political_nexus.scale_leverage_comparisons` | {len(fl['political_nexus']['scale_leverage_comparisons'])} | 10 legal political-spend vs. public-budget/ratepayer scale arenas |",
        f"| `forensic_lab.political_nexus.behested_overlaps.records` | {stats['behested_overlaps']} | 14 verified Form 803 donors ($107.78M) + FPPC Nov 2024 0.89% audit + bipartisan benchmarks |",
        f"| `forensic_lab.political_nexus.multi_domain_actors` | {stats['multi_domain_actors']} | 16 cross-joined organizations across 3–4 objective accountability dimensions |",
        f"| `forensic_lab.longitudinal_26yr.failure_playbooks` | {stats['failure_playbooks']} | 6 recurring 26-year failure archetypes classifying 58 audited state & local cases |",
        f"| `forensic_lab.longitudinal_26yr.local_high_risk_watchlist` | {stats['local_high_risk_entities']} | 12 under-reported CSA Local High-Risk cities, enclaves & special districts (3 cross-linked to `cases[]`) |",
        f"| `forensic_lab.hidden_blindspots.cab_bond_multiples.districts` | {stats['cab_districts_analyzed']} | 8 pre-AB 182 CA school CAB districts ($146.56M → $1.405B; 9.59x weighted multiple) + charter authorizer outliers |",
        f"| `forensic_lab.hidden_blindspots.healthcare_fraud_waves.waves` | {stats['healthcare_fraud_waves']} | 5 chronological CA healthcare fraud migration waves (2006–2026) + DHCS -57% staffing dilution |",
        f"| `entity_directory` | {len(dataset['entity_directory'])} | Cross-linked agencies, contractors, interest groups & defendants (incl. 8 Phase 4 + 10 Phase 5 + 10 Phase 6 + 10 Phase 7 actors) |",
        f"| `oversight_and_reforms.high_risk_list.items` | {stats['high_risk_areas']} | Active CA State Auditor High-Risk designations (Dec 2025–Oct 2026) |",
        f"| `oversight_and_reforms.oversight_bodies` | {len(dataset['oversight_and_reforms']['oversight_bodies'])} | State & federal oversight institutions |",
        f"| `oversight_and_reforms.reforms_tracker` | {stats['reforms']} | Enacted, in-progress & proposed accountability reforms |",
        f"| `statement_checks` | {stats['statement_checks']} | Wave 14 + Wave 15 verbatim public claims vs. primary audit/court/IRS-990/SEC/FPPC records (NGOs, agencies, public officials, transit, bonds, utilities & contractors) |",
        f"| `all_sources` | {stats['unique_sources']} | Recursively harvested, deduplicated source URLs (`https://`) |",
        "",
        "---",
        "",
        "## Top-Level Structure",
        "",
        "```ts",
        "interface AuditDataset {",
        "  meta: Meta;                           // Includes coverage_span: '2000–2026 (26-Year Audit)'",
        "  taxonomy: TaxonomyItem[];             // 6 items",
        "  headline_metrics: HeadlineMetric[];   // 6 non-overlapping KPI cards",
        "  budget_context: BudgetContext;        // 8-yr detailed historical_budgets + 27-yr historical_budget_2000_2026",
        f"  cases: AuditCase[];                   // {stats['total_cases']} deduplicated cases (28 keys incl. era)",
        f"  regions: RegionProfile[];             // {stats['regions']} California regions",
        "  sankey_views: Record<'overview' | 'fraud' | 'waste' | 'politics', SankeyView>;",
        f"  politics: PoliticsSection;            // {stats['corruption_cases']} corruption cases (incl. era) + lobbying/ballots/2026/PACs/vendors",
        f"  timeline_events: TimelineEvent[];     // {stats['timeline_events']} chronological milestones ({tl_first_date}..{tl_last_date})",
        f"  network_graph: NetworkGraph;          // {stats['network_nodes']} nodes, {stats['network_edges']} typed edges",
        f"  entity_directory: EntityRecord[];     // {len(dataset['entity_directory'])} cross-linked entities",
        "  oversight_and_reforms: OversightAndReforms;",
        f"  forensic_lab: ForensicLab;            // 25 forensic modules ({stats['forensic_discoveries']} module findings, {len(fl['featured_discoveries'])} featured)",
        f"  statement_checks: StatementCheck[];   // {stats['statement_checks']} verbatim claim vs. primary-record cross-checks",
        f"  all_sources: SourceRecord[];          // {stats['unique_sources']} unique source URLs",
        "}",
        "```",
        "",
        "---",
        "",
        "## 1. `meta`",
        "",
        f"- `title`, `subtitle`, `coverage_span` (`\"2000–2026 (26-Year Audit)\"`), `as_of_date` (`\"{dataset['meta']['as_of_date']}\"`)",
        "- `methodology_note`: Strict evidentiary separation policy",
        "- `non_additive_warning`: Explicit warning against summing incompatible buckets",
        "- `stats`: `{ total_cases, regions, timeline_events, corruption_cases, statement_checks, fiscal_years_tracked, failure_playbooks, local_high_risk_entities, lobbying_entities, ballot_measures, pacs_ies, vendor_matrix, network_nodes, network_edges, high_risk_areas, reforms, forensic_discoveries, cab_districts_analyzed, healthcare_fraud_waves, nonprofit_990_orgs, it_projects_analyzed, overtime_outliers, behested_overlaps, multi_domain_actors, unique_sources }`",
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
        "6. `kpi-budget-baseline` — `$351.7B / $538.9B` (`legal_political`)",
        "",
        "---",
        "",
        "## 4. `budget_context`",
        "",
        "- `enacted_2026_27_dof`: exact July 2026 Chart B/F amounts in $M, with fund totals, character matrix, and source URLs",
        "- `macro_context`: GDP (`$4.10T` 2024 / `$4.50T` 2025, rank #4), population (`39,234,686` July 2026), governance fragmentation (58 counties, 482 cities, 44 CoCs), per-capita & scale benchmarks",
        "- `historical_budgets`: 8 fiscal years (`2019-20` through `2026-27`, preserved for full backward compatibility) with `general_fund_billions`, `special_funds_billions`, `bond_funds_billions`, `total_state_funds_billions`, `federal_funds_billions`, `total_all_funds_billions`, `ending_bsa_reserve_billions`, `surplus_or_deficit_billions`",
        "- `historical_budget_2000_2026` (**NEW Phase 4**): 27 fiscal years (`FY 2000-01` through `FY 2026-27`) with `fiscal_years_count`, `span`, `summary_metrics` (GF `+222.0%` / `4.6%` CAGR, State Funds `+264.8%` / `5.1%` CAGR, All Funds `+291.4%`, YoY GF SD `11.46%`), `boom_bust_cycles[3]`, and `series[27]` (8/8 exact bridge match to `historical_budgets`)",
        "- `spending_by_category_5area_general_fund`: 8 fiscal years broken into K–12, HHS, Higher Ed, CDCR, Other",
        "- `spending_by_agency_detailed_gf`: 15 agency categories comparing FY 2024–25 vs FY 2025–26 GF millions & share %",
        "- `outyear_fiscal_outlook`: LAO Nov 2026 Report 5214 (`-$2.0B` FY 27–28; `$15.0B+` structural deficits FY 28–29+)",
        "- `revenue_structure`: PIT / Corp / Sales / Other shares (`2024-25` to `2026-27`) + `volatility_drivers`",
        "",
        "---",
        "",
        f"## 5. `cases` ({stats['total_cases']} Deduplicated Audit Cases)",
        "",
        "Includes 31 Phase 1 cases, 6 Phase 2 regional/local cases (`04_county_regional_audits.json`), 17 Phase 4 historical 2000–2017 cases (`10` & `11`), 18 Phase 5 hidden scandals (`13`, `14`, `15`), 12 Phase 6 climate/wildfire/cannabis & local/housing/transit scandals (`17` & `18`), and 22 Phase 7 ports/airports/transit/tax, UC/CSU/State Bar/CalVet, foster/childcare/DSH/WIC-SNAP, and municipal/sheriff/Chapter 9 bankruptcy dossiers (`19`–`22`). Every case carries all **28 standard keys**, including the normalized `era` field (`\"2000–2009\"` | `\"2010–2017\"` | `\"2018–2026\"`).",
        "",
        "### Historical Era Distribution (`era`)",
        "",
        "| `era` | `cases[]` | `politics.corruption_cases[]` |",
        "| --- | ---: | ---: |",
        f"| `2000–2009` | {era_counts.get('2000–2009', 0)} | {corr_era_counts.get('2000–2009', 0)} |",
        f"| `2010–2017` | {era_counts.get('2010–2017', 0)} | {corr_era_counts.get('2010–2017', 0)} |",
        f"| `2018–2026` | {era_counts.get('2018–2026', 0)} | {corr_era_counts.get('2018–2026', 0)} |",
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
        "- `era`: normalized string (`\"2000–2009\"` | `\"2010–2017\"` | `\"2018–2026\"`) on every case and corruption case.",
        "- `is_subset: true` & `subset_of: \"edd-pandemic-ui-fraud\"` on `edd-prison-inmate-claims` (exclude when summing fraud totals).",
        "- `private_insurer_excluded: true` & `private_insurer_excluded_note` on `la-healthcare-takedown-2026` ($1.6B EKRA private-insurer portion excluded from public-program totals).",
        "- `overlap_note`: string or `null` warning when local/portfolio cases partially overlap statewide allocations.",
        "- CSA 2025-601 / 2025-605 overlap from `02_waste_and_overruns.json` (`ca-high-risk-oversight-2025-2026`) cleanly merged into `cdss-calfresh-payment-error-rate` and `medical-perm-improper-payments`.",
        "",
        "### Exact Case Schema & Sample Item (28 Keys)",
        "",
        "```json",
        json.dumps(
            {
                **sample_case,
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
        f"## 6. `regions` ({stats['regions']} California County & Regional Audit Profiles)",
        "",
        "| `id` | `short_name` | `top_taxonomy_id` | `case_count` | `corruption_count` |",
        "| --- | --- | --- | ---: | ---: |",
    ]
    for reg in dataset["regions"]:
        lines.append(
            f"| `{reg['id']}` | {reg['short_name']} | `{reg['top_taxonomy_id']}` | {reg['case_count']} | {reg['corruption_count']} |"
        )

    lines += [
        "",
        "### Sample Region Record",
        "",
        "```json",
        json.dumps(
            {
                **sample_region,
                "exposure_summary": sample_region["exposure_summary"][:180] + "...",
                "sources": sample_region["sources"][:1],
            },
            indent=2,
            ensure_ascii=False,
        ),
        "```",
        "",
        "---",
        "",
        "## 7. `sankey_views` (`overview` | `fraud` | `waste` | `politics`)",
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
        "## 8. `politics` (Phase 1 + Phase 2 Additions)",
        "",
        f"- `corruption_cases` ({len(dataset['politics']['corruption_cases'])} items): status buckets — "
        + ", ".join(f"`{k}`: {v}" for k, v in sorted(corr_buckets.items())),
        f"- `top_lobbying_spenders` ({len(dataset['politics']['top_lobbying_spenders'])} items): **NOTE:** Filter `!item.is_aggregate` before plotting individual spender bars (`is_aggregate: true` marks the `$1.025B` statewide total; `is_collective: true` marks Local & Regional Governments' `$55M+` collective figure).",
        f"- `ballot_measure_spending` ({len(dataset['politics']['ballot_measure_spending'])} items): sorted descending by `total_spent_usd`; includes `outcome_bucket` (`\"Passed\"` | `\"Defeated\"`).",
        "- `behested_payments`: `{ category, taxonomy_id, overview, verified_totals, notable_examples, watchdog_critique, official_defense, sources }`",
        f"- `recipient_ecosystems` ({len(dataset['politics']['recipient_ecosystems'])} items): `{{ id, sector, category, taxonomy_id, key_entities, public_budget_scale, legal_political_footprint, feedback_loop_mechanism, sources }}`",
        "- `election_2026_money`: `{ taxonomy_id, classification_label, non_fraud_disclaimer, cycle_headline_metrics, governor_race: { primary_date, general_election_date, certification_date, inauguration_date, primary_candidate_count, incumbent_status, outcome_summary, general_election_certified_results[2], historical_ad_spend_comparison[4], candidates[8], top_gubernatorial_ie_committees[7] }, statewide_and_party_spending: { party_comparison_2025_2026[2], legislative_and_ballot_highlights_2026[5] } }`",
        f"- `top_pacs_ies` ({stats['pacs_ies']} items): Top California PACs & IE committees strictly tagged `legal_political` / `Legal Political Activity (Not Fraud)` with `verified_spend_usd`, `policy_priorities`, `public_budget_nexus`, `linked_entity_id`, and `source_url`.",
        f"- `vendor_political_matrix` ({stats['vendor_matrix']} items): Major state & local contractors cross-linked to `entity_directory` and `cases[]` (incl. `vend-deloitte → sandag-transnet-toll-road-audit` and `vend-tutor-perini → la-measure-a-metro-capital-overruns`), separating `public_contract_funding`, `audited_overruns_or_findings`, and `legal_political_footprint` (with explicit `quid_pro_quo_note`).",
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
        "### Sample `politics.election_2026_money` Candidate & IE Summary",
        "",
        "```json",
        json.dumps(
            {
                "cycle_headline_metrics": dataset["politics"]["election_2026_money"]["cycle_headline_metrics"],
                "sample_candidate": dataset["politics"]["election_2026_money"]["governor_race"]["candidates"][0],
                "sample_ie": dataset["politics"]["election_2026_money"]["governor_race"]["top_gubernatorial_ie_committees"][0],
            },
            indent=2,
            ensure_ascii=False,
        ),
        "```",
        "",
        "### Sample `politics.top_pacs_ies` Item",
        "",
        "```json",
        json.dumps(sample_pac, indent=2, ensure_ascii=False),
        "```",
        "",
        "### Sample `politics.vendor_political_matrix` Item",
        "",
        "```json",
        json.dumps(sample_vendor, indent=2, ensure_ascii=False),
        "```",
        "",
        "---",
        "",
        f"## 9. `timeline_events` ({stats['timeline_events']} Chronological Milestones)",
        "",
        f"Strictly sorted chronologically (`{tl_first_date}` → `{tl_last_date}`). Tracks: "
        + ", ".join(f"`{k}` ({v})" for k, v in sorted(tl_tracks.items()))
        + ".",
        "",
        "```json",
        json.dumps(sample_timeline, indent=2, ensure_ascii=False),
        "```",
        "",
        "---",
        "",
        f"## 10. `network_graph` ({stats['network_nodes']} Nodes, {stats['network_edges']} Edges)",
        "",
        "Powers the interactive **Follow the Money** Relationship Network Explorer. Strictly separates 4 non-equivalent edge types (`public_contract`, `audit_finding`, `legal_political`, `criminal_case`). Every `source` and `target` exists in `nodes[]`, with 0 self-loops and 0 orphan nodes.",
        "",
        "- **Node Groups (`groups[]`):** " + ", ".join(f"`{k}` ({v})" for k, v in sorted(ng_group_counts.items())),
        "- **Edge Types (`edge_types[]`):** " + ", ".join(f"`{k}` ({v})" for k, v in sorted(ng_edge_counts.items())),
        "",
        "### Sample Network Node & Edge",
        "",
        "```json",
        json.dumps({"node": sample_ng_node, "edge": sample_ng_edge}, indent=2, ensure_ascii=False),
        "```",
        "",
        "---",
        "",
        f"## 11. `forensic_lab` (25 Reproducible Python Forensic Modules, {stats['forensic_discoveries']} Discoveries)",
        "",
        "Merges twenty-five reproducible Python forensic analyses (`scripts/forensic_990_audit.py`, `scripts/forensic_contracts_payroll.py`, `scripts/forensic_political_nexus.py`, `scripts/forensic_longitudinal_2000_2026.py`, `scripts/forensic_deep_blindspots.py`, `scripts/forensic_wave8_discoveries.py`, `scripts/forensic_wave9_original.py`, `scripts/forensic_wave10_breakthroughs.py`, `scripts/forensic_wave11_unreported.py`, `scripts/forensic_wave12_proven_fraud.py`, `scripts/forensic_wave13_complete_coverage.py`, `scripts/forensic_wave14_statement_crosschecks.py`, `scripts/forensic_wave15_six_track_audit.py`, `scripts/forensic_wave16_original_breakthrough.py`, `scripts/forensic_wave17_deep_breakthroughs.py`, `scripts/forensic_wave18_breakthroughs.py`, `scripts/forensic_wave19_breakthroughs.py`, `scripts/forensic_wave20_breakthroughs.py`, `scripts/forensic_wave21_breakthroughs.py`, `scripts/forensic_wave22_breakthroughs.py`, `scripts/forensic_wave23_breakthroughs.py`, `scripts/forensic_wave24_breakthroughs.py`, `scripts/forensic_wave25_breakthroughs.py`, `scripts/forensic_wave26_breakthroughs.py`, `scripts/forensic_wave27_breakthroughs.py`) into one unified top-level section with strict non-criminal/fraud separation.",
        "",
        "### Top-Level `forensic_lab` Shape",
        "",
        "- `summary`: `{ title, subtitle, scripts[25], ethics_notice }`",
        f"- `featured_discoveries` ({len(fl['featured_discoveries'])} curated items): `{{ id, module ('nonprofit_990'|'payroll_it'|'political_nexus'|'longitudinal_26yr'|'hidden_blindspots'), kicker, stat_display, title, summary, ethics_tag, source_url, source_label }}`",
        f"- `nonprofit_990`: `{{ metadata, headline_metrics, headline_discoveries[6], fraud_vs_legitimate_forensic_matrix, rankings, organizations[{stats['nonprofit_990_orgs']}], methodology_and_ethics_disclaimer }}`",
        f"- `payroll_and_it`: `{{ metadata, headline_discoveries[5], overtime_summary_stats, overtime_outliers[{stats['overtime_outliers']}], agency_overtime_benchmarks[7], it_portfolio_summary_stats, it_overrun_portfolio[{stats['it_projects_analyzed']}], vendor_concentration_summary[7], unimplemented_audits, methodology_and_ethics_disclaimer }}`",
        f"- `political_nexus`: `{{ metadata, headline_discoveries[5], scale_leverage_comparisons[10], behested_overlaps (summary_metrics + fppc_systemic_disclosure_audit + bipartisan_and_additional_verified_context + records[{stats['behested_overlaps']}]), multi_domain_summary, multi_domain_actors[{stats['multi_domain_actors']}], methodology_and_ethics_disclaimer }}`",
        f"- `longitudinal_26yr`: `{{ metadata, headline_discoveries[6], historical_budget_2000_2026 ({stats['fiscal_years_tracked']} FYs + summary_metrics + boom_bust_cycles), failure_playbooks ({stats['failure_playbooks']} archetypes / 58 classified cases), local_high_risk_watchlist ({stats['local_high_risk_entities']} entities, 3 cross-linked to cases[]), methodology_and_ethics_disclaimer }}`",
        f"- `hidden_blindspots`: `{{ metadata, headline_discoveries[5], cab_bond_multiples ({stats['cab_districts_analyzed']} districts + portfolio_summary + charter_authorizer_blind_spot), healthcare_fraud_waves ({stats['healthcare_fraud_waves']} waves + dhcs_oversight_dilution_metrics), special_district_oversight_gap (structural_scale + documented_collusion_and_oversight_cases), methodology_and_ethics_disclaimer }}`",
        f"- `wave8_cross_sector`: `{{ metadata, headline_discoveries[{len(fl['wave8_cross_sector']['headline_discoveries'])}], methodology_and_ethics_disclaimer }}`",
        f"- `wave9_original_crossmatch`: `{{ metadata, headline_discoveries[{len(fl['wave9_original_crossmatch']['headline_discoveries'])}], methodology_and_ethics_disclaimer }}`",
        f"- `wave10_breakthrough_discoveries`: `{{ metadata, headline_discoveries[{len(fl['wave10_breakthrough_discoveries']['headline_discoveries'])}], methodology_and_ethics_disclaimer }}`",
        f"- `wave11_unreported_breakthroughs`: `{{ metadata, headline_discoveries[{len(fl['wave11_unreported_breakthroughs']['headline_discoveries'])}], methodology_and_ethics_disclaimer }}`",
        f"- `wave12_proven_fraud`: `{{ metadata, headline_discoveries[{len(fl['wave12_proven_fraud']['headline_discoveries'])}], methodology_and_ethics_disclaimer }}`",
        f"- `wave13_complete_coverage`: `{{ metadata, headline_discoveries[{len(fl['wave13_complete_coverage']['headline_discoveries'])}], methodology_and_ethics_disclaimer }}`",
        f"- `wave14_statement_crosschecks`: `{{ metadata, headline_discoveries[{len(fl['wave14_statement_crosschecks']['headline_discoveries'])}], statement_checks_summary, ngo_statement_vs_990_analytics, agency_compliance_credibility_gap, official_statement_comparisons, ballot_bond_contractor_divergence, methodology_and_ethics_disclaimer }}`",
        f"- `wave15_six_track_audit`: `{{ metadata, headline_discoveries[{len(fl['wave15_six_track_audit']['headline_discoveries'])}], statement_checks_summary, ngo_insider_990_scan, revolving_door_lobbying_asymmetry, special_district_jpa_governance, nobid_it_change_order_multipliers, four_sector_statement_expansion, pension_spiking_retired_annuitants, methodology_and_ethics_disclaimer }}`",
        f"- `wave16_original_breakthrough`: `{{ metadata, headline_discoveries[{len(fl['wave16_original_breakthrough']['headline_discoveries'])}], fac_unreported_single_audits, irs_xml_diversions_and_insider_loans, revoked_delinquent_grantees, lapl_sub100k_and_muni_bond_anomalies, methodology_and_ethics_disclaimer }}`",
        f"- `wave17_deep_breakthroughs`: `{{ metadata, headline_discoveries[{len(fl['wave17_deep_breakthroughs']['headline_discoveries'])}], irs_2025_xml_diversions_and_loans, fac_collusion_coi_and_questioned_costs, sf_la_checkbook_splitting_and_sanctions, cms_q4xxx_surge_and_suppression_blindspot, methodology_and_ethics_disclaimer }}`",
        f"- `wave18_breakthroughs`: `{{ metadata, headline_discoveries[{len(fl['wave18_breakthroughs']['headline_discoveries'])}], cms_dmepos_partd_outliers, ca_fiscal_sacramento_sandiego_checkbooks, irs_2024_xml_diversions_and_insider_defaults, fac_2026_school_county_city_audits, methodology_and_ethics_disclaimer }}`",
        f"- `wave19_breakthroughs`: `{{ metadata, headline_discoveries[{len(fl['wave19_breakthroughs']['headline_discoveries'])}], cms_hospice_hha_clusters, irs_2023_xml_diversions_and_insider_loans, ca_pasadena_marin_riverside_checkbooks, fac_housing_transit_post_audit_grants, methodology_and_ethics_disclaimer }}`",
        f"- `wave20_breakthroughs`: `{{ metadata, headline_discoveries[{len(fl['wave20_breakthroughs']['headline_discoveries'])}], cms_lab_clusters_and_snf_cmps, irs_2022_xml_unauthorized_loans_and_lawsuit, ca_grants_portal_and_sacramento_po_cliffs, fac_caltrans_sanction_and_special_districts, methodology_and_ethics_disclaimer }}`",
        f"- `wave21_breakthroughs`: `{{ metadata, headline_discoveries[{len(fl['wave21_breakthroughs']['headline_discoveries'])}], cms_open_payments_and_biologic_outliers, irs_2021_2022_xml_diversions_and_self_dealing, usaspending_revocation_and_oag_screening_gap, la_checkbook_and_fac_fy25_audits, methodology_and_ethics_disclaimer }}`",
        f"- `wave22_breakthroughs`: `{{ metadata, headline_discoveries[{len(fl['wave22_breakthroughs']['headline_discoveries'])}], cms_partb_q4_wound_and_rpm_outliers, irs_2024_2025_xml_cyber_and_related_party, ca_portals_revoked_and_oag_delinquent_grantees, fac_fy24_fy25_single_audits, methodology_and_ethics_disclaimer }}`",
        f"- `wave23_breakthroughs`: `{{ metadata, headline_discoveries[{len(fl['wave23_breakthroughs']['headline_discoveries'])}], cms_partb_ambulance_emg_and_pain_asc_outliers, irs_2024_2026_xml_schedule_l_and_officer_loans, ca_fiscal_grants_revoked_and_oag_delinquent, fac_fy24_fy25_single_audits, methodology_and_ethics_disclaimer }}`",
        f"- `wave24_breakthroughs`: `{{ metadata, headline_discoveries[{len(fl['wave24_breakthroughs']['headline_discoveries'])}], cms_partb_psych_pt_podiatry_retina_outliers, irs_2023_2026_xml_unwritten_loans_and_self_dealing, ca_fiscal_grants_sf_revoked_and_oag_delinquent, fac_fy24_fy25_single_audits, methodology_and_ethics_disclaimer }}`",
        f"- `wave25_breakthroughs`: `{{ metadata, headline_discoveries[{len(fl['wave25_breakthroughs']['headline_discoveries'])}], cms_partd_prescribers_and_partb_imaging_clusters, irs_2020_xml_insider_loans_self_dealing_and_diversion, ca_fiscal_and_la_city_oag_and_bmf_gaps, fac_fy24_fy25_single_audits, methodology_and_ethics_disclaimer }}`",
        f"- `wave26_breakthroughs`: `{{ metadata, headline_discoveries[{len(fl['wave26_breakthroughs']['headline_discoveries'])}], cms_partb_allergy_sleep_hbot_and_partd_outliers, irs_2019_xml_diversion_partx_line5_and_self_dealing, ca_fiscal_grants_and_local_oag_and_bmf_gaps, fac_fy24_fy25_single_audits, methodology_and_ethics_disclaimer }}`",
        f"- `wave27_breakthroughs`: `{{ metadata, headline_discoveries[{len(fl['wave27_breakthroughs']['headline_discoveries'])}], cms_partb_nerve_home_chiro_podiatry_and_partd_outliers, irs_2018_2020_xml_diversions_partx_line5_and_self_dealing, ca_fiscal_grants_and_local_oag_and_bmf_gaps, fac_fy24_fy26_single_audits, methodology_and_ethics_disclaimer }}`",
        f"- Top-level `statement_checks[]` ({stats['statement_checks']} records): `{{ id, category ('ngo'|'government_agency'|'public_official'|'ballot_bond_contractor'), speaker_or_org, role_or_affiliation, party_or_sector, claim_date, verbatim_claim, claim_context, claim_source_url, claim_source_title, contradiction_summary, primary_record_evidence, contradiction_source_url, contradiction_source_title, verdict_tier ('court_or_enforcement_verified'|'audit_contradicted'|'primary_data_discrepancy'|'contextual_comparison'), dollar_impact_or_gap, previously_unreported, linked_case_id, linked_corruption_id }}`",
        "",
        "### Sample `forensic_lab.featured_discoveries[]` Item",
        "",
        "```json",
        json.dumps(sample_fd, indent=2, ensure_ascii=False),
        "```",
        "",
        "### 11a. `forensic_lab.nonprofit_990.organizations[]` (16 Orgs: 14 `major_provider` + 2 `fraud_comparator`)",
        "",
        "Exact fields on each org: `id`, `name`, `ein`, `city`, `region`, `cohort`, `accountability_tier`, `operating_model`, `tax_status`, `fiscal_year_end`, `latest_fy`, `latest_filing_date`, `employees_w2_latest`, `board_voting_total`, `board_voting_independent`, `schedule_r_related_entities`, `schedule_r_group_revenue_usd`, `multi_year_series[]` (`{ tax_year, total_revenue_usd, total_expenses_usd, gov_grants_usd, net_assets_usd }`), `exact_series_note`, `total_assets_latest_usd`, `total_liabilities_latest_usd`, `cash_and_savings_latest_usd`, `months_cash_on_hand`, `contributions_latest_usd`, `program_service_revenue_latest_usd`, `program_expenses_latest_usd`, `mgmt_general_expenses_latest_usd`, `fundraising_expenses_latest_usd`, `exec_comp_part9_line5_usd`, `other_salaries_wages_line7_usd`, `grants_paid_part9_lines1_2_usd`, `prior_period_adjustment_part11_line8_usd`, `top_exec_name`, `top_exec_title`, `top_exec_reportable_usd`, `top_exec_related_usd`, `top_exec_other_usd`, `top_exec_comp_usd`, `top_exec_baseline_fy`, `top_exec_baseline_reportable_usd`, `has_fac_control_flags_2019_2025`, `has_municipal_or_doj_flag`, `fac_single_audit_status`, `audit_risk_flags[]`, `context_note`, `propublica_url`, `sources[]`, `earliest_fy`, `earliest_revenue_usd`, `latest_revenue_usd`, `latest_expenses_usd`, `net_income_latest_usd`, `cumulative_reported_revenue_usd`, `rev_growth_pct`, `rev_multiple`, `gov_grant_share_pct`, `contributions_share_pct`, `net_assets_earliest_usd`, `net_assets_latest_usd`, `net_assets_change_usd`, `net_assets_growth_pct`, `net_assets_multiple`, `program_pct`, `mgmt_pct`, `fundraising_pct`, `combined_overhead_pct`, `exec_comp_pct_expenses`, `non_exec_wages_pct_expenses`, `liabilities_pct_assets`, `board_independence_pct`.",
        "",
        "```json",
        json.dumps(
            {
                **sample_990_org,
                "multi_year_series": sample_990_org["multi_year_series"][-2:],
                "audit_risk_flags": sample_990_org["audit_risk_flags"][:2],
                "sources": sample_990_org["sources"][:1],
            },
            indent=2,
            ensure_ascii=False,
        ),
        "```",
        "",
        "### 11b. `forensic_lab.payroll_and_it.it_overrun_portfolio[]` (12 Projects) & `vendor_concentration_summary[]` (7 Vendors)",
        "",
        "- `it_portfolio_summary_stats`: `{ project_count, total_original_baseline_usd_m, total_current_or_final_cost_usd_m, total_cost_overrun_usd_m, weighted_overrun_pct, mean_overrun_pct, median_overrun_pct, total_schedule_slip_years, mean_schedule_slip_years, median_schedule_slip_years, scrapped_projects_count, scrapped_direct_sunk_spend_usd_m, big2_deloitte_accenture_spend_usd_m, big2_deloitte_accenture_spend_share_pct, big2_deloitte_accenture_overrun_usd_m, big2_deloitte_accenture_overrun_share_pct, cdt_projects_suspended_or_terminated_since_2016 }`",
        "- `vendor_concentration_summary[]`: `{ vendor, project_count, projects[], total_baseline_usd_m, total_current_or_final_usd_m, total_overrun_usd_m, total_schedule_slip_years, portfolio_spend_share_pct, portfolio_overrun_share_pct, weighted_overrun_pct }`",
        "- `unimplemented_audits`: `{ csa_unimplemented_after_one_year_aug_2026 (148 open recs; 21 state + 17 nonstate backlogs), state_high_risk_program_2025_2026 (8 active designations, 19-yr max tenure), oversight_staffing_and_roi (dhcs_audits_and_investigations, california_state_auditor_org_8855, local_implementation_gap_sandag_oipa) }`",
        "",
        "```json",
        json.dumps(
            {
                **sample_it_proj,
                "sources": sample_it_proj["sources"][:1],
            },
            indent=2,
            ensure_ascii=False,
        ),
        "```",
        "",
        "### 11c. `forensic_lab.payroll_and_it.overtime_outliers[]` (14 Outliers) & `agency_overtime_benchmarks[]` (7 Agencies)",
        "",
        "- `overtime_summary_stats`: `{ verified_outlier_count, mean_overtime_to_base_multiple_all_14, median_overtime_to_base_multiple_all_14, median_overtime_to_base_multiple_13_safety_utility, max_overtime_usd, max_overtime_employee, max_overtime_multiple, max_overtime_multiple_employee, statewide_benchmarks }`",
        "- `agency_overtime_benchmarks[]`: `{ agency, jurisdiction, annual_overtime_usd_m, payroll_or_budget_context, key_metric, source_url }`",
        "",
        "```json",
        json.dumps(sample_ot_out, indent=2, ensure_ascii=False),
        "```",
        "",
        "### 11d. `forensic_lab.political_nexus.scale_leverage_comparisons[]` (10 Legal Scale Arenas)",
        "",
        "```json",
        json.dumps(
            {
                **sample_scale,
                "sources": sample_scale["sources"][:1],
            },
            indent=2,
            ensure_ascii=False,
        ),
        "```",
        "",
        "### 11e. `forensic_lab.political_nexus.behested_overlaps` (FPPC Audit + Bipartisan Benchmarks + 14 `records[]`)",
        "",
        "- Top-level keys: `summary_metrics`, `fppc_systemic_disclosure_audit` (`2,029` filings, `18` active-proceeding disclosures = `0.89%`), `bipartisan_and_additional_verified_context` (`republican_and_bipartisan_benchmarks[4]`, `additional_utility_and_democratic_benchmarks[3]`), `records[14]`.",
        "",
        "```json",
        json.dumps(
            {
                "summary_metrics": fl["political_nexus"]["behested_overlaps"]["summary_metrics"],
                "sample_record": {
                    **sample_behested_rec,
                    "sources": sample_behested_rec["sources"][:1],
                },
            },
            indent=2,
            ensure_ascii=False,
        ),
        "```",
        "",
        "### 11f. `forensic_lab.political_nexus.multi_domain_actors[]` (16 Repeat Actors) & `multi_domain_summary`",
        "",
        "- `multi_domain_summary`: `{ total_cross_joined_actors (16), actors_across_all_4_dimensions (7), actors_across_3_dimensions (9), four_dimension_organizations[7], highest_linked_audit_case_count_actor, universe_joined, no_corruption_score_note }`",
        "",
        "```json",
        json.dumps(sample_actor, indent=2, ensure_ascii=False),
        "```",
        "",
        f"### 11g. `forensic_lab.longitudinal_26yr` — NEW (27-FY Budget, {stats['failure_playbooks']} Failure Playbooks & {stats['local_high_risk_entities']} Local High-Risk Entities)",
        "",
        "- `headline_discoveries` (6 items): `{ id, title, metric_display, finding, source_short }`",
        "- `historical_budget_2000_2026`: 27-FY series (`FY 2000-01` → `FY 2026-27`), `summary_metrics` (`+222.0%` GF, `4.6%` GF CAGR, `+264.8%` State Funds, `11.46%` YoY GF SD), and 3 `boom_bust_cycles`",
        "- `failure_playbooks`: 6 archetypes classifying 58 documented audits across `2000-2009` (9), `2010-2017` (11), and `2018-2026` (38)",
        "- `local_high_risk_watchlist`: 12 entities (`4` retained / `4` removed / `4` enforcement-or-reorganized); `lhr-central-basin-mwd`, `lhr-sweetwater-uhsd`, and `lhr-beaumont` carry `linked_case_id` (and `linked_corruption_id` where applicable) pointing to their full records in `cases[]` without double-counting",
        "",
        "```json",
        json.dumps(
            {
                "sample_playbook": {
                    **sample_playbook,
                    "cases_by_era": {k: v[:2] for k, v in sample_playbook["cases_by_era"].items()},
                },
                "sample_watchlist_entity": sample_watchlist,
            },
            indent=2,
            ensure_ascii=False,
        ),
        "```",
        "",
        f"### 11h. `forensic_lab.hidden_blindspots` — NEW Phase 5 ({stats['cab_districts_analyzed']} CAB Districts, {stats['healthcare_fraud_waves']} Healthcare Waves & $90.5B–$92B Special-District Gap)",
        "",
        "- `headline_discoveries` (5 items): `{ id, title, metric_display, finding, source_short }`",
        "- `cab_bond_multiples`: 8 pre-AB 182 California school districts (`$146.56M → $1.405B`, `9.59x` weighted / `9.85x` median multiple, `+$818.69M` above AB 182's 4:1 cap) + `charter_authorizer_blind_spot` (tiny rural authorizers overseeing thousands of out-of-district online charter pupils)",
        "- `healthcare_fraud_waves`: 5 chronological migration waves (ADHC → Drug Medi-Cal → Workers' Comp Liens → LA Hospice → NEMT/Rx) + `dhcs_oversight_dilution_metrics` (`137 → 141` investigators, `-57%` per `$1B`, `92.9%` of top-decile providers uninvestigated)",
        "- `special_district_oversight_gap`: SCO FY22 `$90.47B` revenues (`40.6%` JPA / `32.0%` independent / `26.4%` dependent / `1.0%` nonprofit) & FY23 `$92.03B` expenditures vs. `<0.5%` annual CSA audit rate + `documented_collusion_and_oversight_cases`",
        "- `methodology_and_ethics_disclaimer`: `{ methodology, non_additive_and_scope_note, ethics_and_non_partisan_notice }`",
        "",
        "```json",
        json.dumps(
            {
                "sample_cab_district": sample_cab_district,
                "sample_healthcare_wave": sample_hc_wave,
            },
            indent=2,
            ensure_ascii=False,
        ),
        "```",
        "",
        "---",
        "",
        f"## 12. `entity_directory` ({len(dataset['entity_directory'])} Cross-Audit Entities)",
        "",
        "Entity types: " + ", ".join(f"`{k}` ({v})" for k, v in sorted(ent_types.items())),
        "",
        "```json",
        json.dumps(sample_entity, indent=2, ensure_ascii=False),
        "```",
        "",
        "---",
        "",
        "## 13. `oversight_and_reforms`",
        "",
        f"- `high_risk_list`: `{len(dataset['oversight_and_reforms']['high_risk_list']['items'])}` active High-Risk designations (with `years_on_list` & `related_case_ids`) + `other_area_monitored_not_yet_designated` (Cal ICH)",
        f"- `oversight_bodies`: `{len(dataset['oversight_and_reforms']['oversight_bodies'])}` agencies (CSA, LAO, SCO, LHC, FPPC, CDCR/HSR OIGs, Federal OIGs)",
        f"- `structural_root_causes`: `{len(dataset['oversight_and_reforms']['structural_root_causes'])}` systemic drivers",
        f"- `reforms_tracker`: `{len(dataset['oversight_and_reforms']['reforms_tracker'])}` reforms with `status_bucket` (`\"Enacted\"` | `\"Implemented\"` | `\"In Progress\"` | `\"Proposed\"`)",
        "",
        "---",
        "",
        f"## 14. `all_sources` ({stats['unique_sources']} Deduplicated Primary Sources)",
        "",
        "Fields: `{ id, title, publisher, date, report_id, url, category }`",
        "Category distribution: " + ", ".join(f"`{k}` ({v})" for k, v in sorted(source_cat_counts.items())) + ".",
        "Recursively harvested from all Phase 1–7 dossiers (including inline URLs); every URL is validated (`https://` or `http://`) with clean RFC 3986 encoding (zero unencoded apostrophes or spaces, zero `file://`).",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    fraud_data = load_json(FRAUD_PATH)
    waste_data = load_json(WASTE_PATH)
    pol_data = load_json(POLITICS_PATH)
    county_data = load_json(COUNTY_PATH)
    campaigns_data = load_json(CAMPAIGNS_PATH)
    f990_data = load_json(FORENSIC_990_PATH)
    fot_it_data = load_json(FORENSIC_OT_IT_PATH)
    fnexus_data = load_json(FORENSIC_NEXUS_PATH)
    hist_fraud_data = load_json(HIST_FRAUD_PATH)
    hist_waste_data = load_json(HIST_WASTE_PATH)
    f12_data = load_json(FORENSIC_LONG_PATH)
    p5_edu_data = load_json(PHASE5_EDU_PATH)
    p5_health_data = load_json(PHASE5_HEALTH_PATH)
    p5_infra_data = load_json(PHASE5_INFRA_PATH)
    f16_data = load_json(FORENSIC_BLINDSPOTS_PATH)
    p6_climate_data = load_json(PHASE6_CLIMATE_PATH)
    p6_local_data = load_json(PHASE6_LOCAL_PATH)
    p7_ports_data = load_json(PHASE7_PORTS_PATH)
    p7_uni_data = load_json(PHASE7_UNI_PATH)
    p7_welf_data = load_json(PHASE7_WELF_PATH)
    p7_muni_data = load_json(PHASE7_MUNI_PATH)
    w8_k12_data = load_json(WAVE8_K12_PATH)
    w8_energy_data = load_json(WAVE8_ENERGY_PATH)
    w8_transit_data = load_json(WAVE8_TRANSIT_PATH)
    w8_justice_data = load_json(WAVE8_JUSTICE_PATH)
    wave8_forensics = build_wave8_forensics()
    w9_grants_data = load_json(WAVE9_GRANTS_PATH)
    w9_sd_data = load_json(WAVE9_SD_PATH)
    w9_nonprofit_data = load_json(WAVE9_NONPROFIT_PATH)
    w9_proc_data = load_json(WAVE9_PROC_PATH)
    wave9_forensics = build_wave9_forensics()
    w10_healthcare_data = load_json(WAVE10_HEALTHCARE_PATH)
    w10_payroll_data = load_json(WAVE10_PAYROLL_PATH)
    w10_procurement_data = load_json(WAVE10_PROCUREMENT_PATH)
    w10_nonprofit_data = load_json(WAVE10_NONPROFIT_PATH)
    wave10_forensics = build_wave10_forensics()
    w11_cms_data = load_json(WAVE11_CMS_PATH)
    w11_water_housing_data = load_json(WAVE11_WATER_HOUSING_PATH)
    w11_disaster_data = load_json(WAVE11_DISASTER_PATH)
    wave11_forensics = build_wave11_forensics()
    w12_doj_data = _remap_wave12_corruption_ids(load_json(WAVE12_DOJ_OIG_PATH), "DOJ")
    w12_csa_data = _remap_wave12_corruption_ids(load_json(WAVE12_CSA_WB_PATH), "CSA")
    w12_oag_data = _remap_wave12_corruption_ids(load_json(WAVE12_OAG_DA_PATH), "OAG")
    w12_fppc_data = load_json(WAVE12_FPPC_PATH)
    wave12_forensics = build_wave12_forensics()
    w13_e00_data = _remap_wave13_corruption_ids(load_json(WAVE13_ERA_2000_PATH), "E00")
    w13_e10_data = _remap_wave13_corruption_ids(load_json(WAVE13_ERA_2010_PATH), "E10")
    w13_mt_data = _remap_wave13_corruption_ids(load_json(WAVE13_MUNI_TAX_PATH), "MUNI")
    w13_hb_data = _remap_wave13_corruption_ids(load_json(WAVE13_HEALTH_BENEFIT_PATH), "HB")
    wave13_forensics = build_wave13_forensics()
    w14_ngo_data = load_json(WAVE14_NGO_PATH)
    w14_agy_data = load_json(WAVE14_AGENCY_PATH)
    w14_off_data = load_json(WAVE14_OFFICIAL_PATH)
    w14_bnd_data = load_json(WAVE14_BOND_PATH)
    wave14_forensics = build_wave14_forensics()
    w15_ngo_data = load_json(WAVE15_NGO_PATH)
    w15_rev_data = load_json(WAVE15_REV_PATH)
    w15_sd_data = load_json(WAVE15_SD_PATH)
    w15_it_data = load_json(WAVE15_IT_PATH)
    w15_exp_data = load_json(WAVE15_EXP_PATH)
    w15_pen_data = load_json(WAVE15_PEN_PATH)
    wave15_forensics = build_wave15_forensics()
    wave16_forensics = build_wave16_forensics()
    w16_cases_payload = {"new_cases": build_wave16_cases()}
    w16_entities_payload = {"new_entities": build_wave16_entities()}
    w16_timeline_payload = {"new_timeline_events": build_wave16_timeline_events()}
    wave17_forensics = build_wave17_forensics()
    w17_cases_payload = {"new_cases": build_wave17_cases()}
    w17_entities_payload = {"new_entities": build_wave17_entities()}
    w17_timeline_payload = {"new_timeline_events": build_wave17_timeline_events()}
    wave18_forensics = build_wave18_forensics()
    w18_cases_payload = {"new_cases": build_wave18_cases()}
    w18_entities_payload = {"new_entities": build_wave18_entities()}
    w18_timeline_payload = {"new_timeline_events": build_wave18_timeline_events()}
    wave19_forensics = build_wave19_forensics()
    w19_cases_payload = {"new_cases": build_wave19_cases()}
    w19_entities_payload = {"new_entities": build_wave19_entities()}
    w19_timeline_payload = {"new_timeline_events": build_wave19_timeline_events()}
    wave20_forensics = build_wave20_forensics()
    w20_cases_payload = {"new_cases": build_wave20_cases()}
    w20_entities_payload = {"new_entities": build_wave20_entities()}
    w20_timeline_payload = {"new_timeline_events": build_wave20_timeline_events()}
    wave21_forensics = build_wave21_forensics()
    w21_cases_payload = {"new_cases": build_wave21_cases()}
    w21_entities_payload = {"new_entities": build_wave21_entities()}
    w21_timeline_payload = {"new_timeline_events": build_wave21_timeline_events()}
    wave22_forensics = build_wave22_forensics()
    w22_cases_payload = {"new_cases": build_wave22_cases()}
    w22_entities_payload = {"new_entities": build_wave22_entities()}
    w22_timeline_payload = {"new_timeline_events": build_wave22_timeline_events()}
    wave23_forensics = build_wave23_forensics()
    w23_cases_payload = {"new_cases": build_wave23_cases()}
    w23_entities_payload = {"new_entities": build_wave23_entities()}
    w23_timeline_payload = {"new_timeline_events": build_wave23_timeline_events()}
    wave24_forensics = build_wave24_forensics()
    w24_cases_payload = {"new_cases": build_wave24_cases()}
    w24_entities_payload = {"new_entities": build_wave24_entities()}
    w24_timeline_payload = {"new_timeline_events": build_wave24_timeline_events()}
    wave25_forensics = build_wave25_forensics()
    w25_cases_payload = {"new_cases": build_wave25_cases()}
    w25_entities_payload = {"new_entities": build_wave25_entities()}
    w25_timeline_payload = {"new_timeline_events": build_wave25_timeline_events()}
    wave26_forensics = build_wave26_forensics()
    w26_cases_payload = {"new_cases": build_wave26_cases()}
    w26_entities_payload = {"new_entities": build_wave26_entities()}
    w26_timeline_payload = {"new_timeline_events": build_wave26_timeline_events()}
    wave27_forensics = build_wave27_forensics()
    w27_cases_payload = {"new_cases": build_wave27_cases()}
    w27_entities_payload = {"new_entities": build_wave27_entities()}
    w27_timeline_payload = {"new_timeline_events": build_wave27_timeline_events()}
    statement_checks = _sanitize_urls_deep(normalize_statement_checks() + normalize_wave15_statement_checks())
    budget_data = load_json(BUDGET_PATH)

    taxonomy = build_taxonomy()
    headline_metrics = build_headline_metrics(budget_data)
    cases = build_cases(
        fraud_data,
        waste_data,
        county_data,
        hist_fraud_data,
        hist_waste_data,
        p5_edu_data,
        p5_health_data,
        p5_infra_data,
        p6_climate_data,
        p6_local_data,
        p7_ports_data,
        p7_uni_data,
        p7_welf_data,
        p7_muni_data,
        w8_k12_data,
        w8_energy_data,
        w8_transit_data,
        w8_justice_data,
        w9_grants_data,
        w9_sd_data,
        w9_nonprofit_data,
        w9_proc_data,
        w10_healthcare_data,
        w10_payroll_data,
        w10_procurement_data,
        w10_nonprofit_data,
        w11_cms_data,
        w11_water_housing_data,
        w11_disaster_data,
        w12_doj_data,
        w12_csa_data,
        w12_oag_data,
        w12_fppc_data,
        w13_e00_data,
        w13_e10_data,
        w13_mt_data,
        w13_hb_data,
        w14_ngo_data,
        w14_agy_data,
        w14_off_data,
        w14_bnd_data,
        w15_ngo_data,
        w15_rev_data,
        w15_sd_data,
        w15_it_data,
        w15_exp_data,
        w15_pen_data,
        w16_cases_payload,
        w17_cases_payload,
        w18_cases_payload,
        w19_cases_payload,
        w20_cases_payload,
        w21_cases_payload,
        w22_cases_payload,
        w23_cases_payload,
        w24_cases_payload,
        w25_cases_payload,
        w26_cases_payload,
        w27_cases_payload,
    )
    regions = build_regions(county_data)
    sankey_views = build_sankey_views(budget_data)
    politics = build_politics(
        pol_data,
        campaigns_data,
        hist_fraud_data,
        p5_edu_data,
        p5_infra_data,
        p6_climate_data,
        p6_local_data,
        p7_ports_data,
        p7_uni_data,
        p7_welf_data,
        p7_muni_data,
        w8_k12_data,
        w8_energy_data,
        w8_transit_data,
        w8_justice_data,
        w9_grants_data,
        w9_sd_data,
        w9_nonprofit_data,
        w9_proc_data,
        w12_doj_data,
        w12_csa_data,
        w12_oag_data,
        w12_fppc_data,
        w13_e00_data,
        w13_e10_data,
        w13_mt_data,
        w13_hb_data,
        w14_off_data,
        w14_bnd_data,
        w15_rev_data,
        w15_sd_data,
        w15_it_data,
        w15_pen_data,
    )
    timeline_events = build_timeline_events(
        campaigns_data,
        f12_data,
        f16_data,
        w8_k12_data,
        w8_energy_data,
        w8_transit_data,
        w8_justice_data,
        w9_grants_data,
        w9_sd_data,
        w9_nonprofit_data,
        w9_proc_data,
        w10_healthcare_data,
        w10_payroll_data,
        w10_procurement_data,
        w10_nonprofit_data,
        w11_cms_data,
        w11_water_housing_data,
        w11_disaster_data,
        w12_doj_data,
        w12_csa_data,
        w12_oag_data,
        w12_fppc_data,
        w13_e00_data,
        w13_e10_data,
        w13_mt_data,
        w13_hb_data,
        w15_ngo_data,
        w15_rev_data,
        w15_sd_data,
        w15_it_data,
        w15_pen_data,
        w16_timeline_payload,
        w17_timeline_payload,
        w18_timeline_payload,
        w19_timeline_payload,
        w20_timeline_payload,
        w21_timeline_payload,
        w22_timeline_payload,
        w23_timeline_payload,
        w24_timeline_payload,
        w25_timeline_payload,
        w26_timeline_payload,
        w27_timeline_payload,
    )
    network_graph = build_network_graph()
    entity_directory = build_entity_directory(
        w8_k12_data,
        w8_energy_data,
        w8_transit_data,
        w8_justice_data,
        w9_grants_data,
        w9_sd_data,
        w9_nonprofit_data,
        w9_proc_data,
        w10_healthcare_data,
        w10_payroll_data,
        w10_procurement_data,
        w10_nonprofit_data,
        w11_cms_data,
        w11_water_housing_data,
        w11_disaster_data,
        w12_doj_data,
        w12_csa_data,
        w12_oag_data,
        w12_fppc_data,
        w13_e00_data,
        w13_e10_data,
        w13_mt_data,
        w13_hb_data,
        w14_ngo_data,
        w14_agy_data,
        w14_off_data,
        w14_bnd_data,
        w15_ngo_data,
        w15_rev_data,
        w15_sd_data,
        w15_it_data,
        w15_exp_data,
        w15_pen_data,
        w16_entities_payload,
        w17_entities_payload,
        w18_entities_payload,
        w19_entities_payload,
        w20_entities_payload,
        w21_entities_payload,
        w22_entities_payload,
        w23_entities_payload,
        w24_entities_payload,
        w25_entities_payload,
        w26_entities_payload,
        w27_entities_payload,
    )
    oversight_and_reforms = build_oversight_and_reforms(budget_data)
    forensic_lab = build_forensic_lab(
        f990_data,
        fot_it_data,
        fnexus_data,
        f12_data,
        f16_data,
        wave8_forensics,
        wave9_forensics,
        wave10_forensics,
        wave11_forensics,
        wave12_forensics,
        wave13_forensics,
        wave14_forensics,
        wave15_forensics,
        wave16_forensics,
        wave17_forensics,
        wave18_forensics,
        wave19_forensics,
        wave20_forensics,
        wave21_forensics,
        wave22_forensics,
        wave23_forensics,
        wave24_forensics,
        wave25_forensics,
        wave26_forensics,
        wave27_forensics,
    )
    all_sources = build_all_sources(
        cases,
        regions,
        politics,
        timeline_events,
        budget_data,
        campaigns_data,
        forensic_lab,
        hist_fraud_data,
        hist_waste_data,
        f12_data,
        p5_edu_data,
        p5_health_data,
        p5_infra_data,
        f16_data,
        p6_climate_data,
        p6_local_data,
        p7_ports_data,
        p7_uni_data,
        p7_welf_data,
        p7_muni_data,
        statement_checks,
    )

    budget_context = {
        "metadata": budget_data["metadata"],
        "enacted_2026_27_dof": budget_data["enacted_2026_27_dof"],
        "macro_context": budget_data["macro_context"],
        "historical_budgets": budget_data["historical_budgets"],
        "historical_budget_2000_2026": copy.deepcopy(f12_data["historical_budget_2000_2026"]),
        "spending_by_category_5area_general_fund": budget_data["spending_by_category_5area_general_fund"],
        "spending_by_agency_detailed_gf": budget_data["spending_by_agency_detailed_gf"],
        "outyear_fiscal_outlook": budget_data["outyear_fiscal_outlook"],
        "revenue_structure": budget_data["revenue_structure"],
    }

    lobbying_entity_count = sum(1 for x in politics["top_lobbying_spenders"] if not x["is_aggregate"])
    forensic_discoveries_count = (
        len(forensic_lab["nonprofit_990"]["headline_discoveries"])
        + len(forensic_lab["payroll_and_it"]["headline_discoveries"])
        + len(forensic_lab["political_nexus"]["headline_discoveries"])
        + len(forensic_lab["longitudinal_26yr"]["headline_discoveries"])
        + len(forensic_lab["hidden_blindspots"]["headline_discoveries"])
        + len(forensic_lab["wave8_cross_sector"]["headline_discoveries"])
        + len(forensic_lab["wave9_original_crossmatch"]["headline_discoveries"])
        + len(forensic_lab["wave10_breakthrough_discoveries"]["headline_discoveries"])
        + len(forensic_lab["wave11_unreported_breakthroughs"]["headline_discoveries"])
        + len(forensic_lab["wave12_proven_fraud"]["headline_discoveries"])
        + len(forensic_lab["wave13_complete_coverage"]["headline_discoveries"])
        + len(forensic_lab["wave14_statement_crosschecks"]["headline_discoveries"])
        + len(forensic_lab["wave15_six_track_audit"]["headline_discoveries"])
        + len(forensic_lab["wave16_original_breakthrough"]["headline_discoveries"])
        + len(forensic_lab["wave17_deep_breakthroughs"]["headline_discoveries"])
        + len(forensic_lab["wave18_breakthroughs"]["headline_discoveries"])
        + len(forensic_lab["wave19_breakthroughs"]["headline_discoveries"])
        + len(forensic_lab["wave20_breakthroughs"]["headline_discoveries"])
        + len(forensic_lab["wave21_breakthroughs"]["headline_discoveries"])
        + len(forensic_lab["wave22_breakthroughs"]["headline_discoveries"])
        + len(forensic_lab["wave23_breakthroughs"]["headline_discoveries"])
        + len(forensic_lab["wave24_breakthroughs"]["headline_discoveries"])
        + len(forensic_lab["wave25_breakthroughs"]["headline_discoveries"])
        + len(forensic_lab["wave26_breakthroughs"]["headline_discoveries"])
        + len(forensic_lab["wave27_breakthroughs"]["headline_discoveries"])
    )

    meta = {
        "title": "California Public Spending Audit (2000–2026)",
        "subtitle": "An Independent, Source-Verified 26-Year Accounting of Fraud, Unaccounted Outcomes, Cost Overruns, Regional Audits, Political Money Flows, and Original Forensic Data Discoveries (2000–2026)",
        "coverage_span": "2000–2026 (26-Year Audit)",
        "as_of_date": "December 27, 2026",
        "methodology_note": (
            "Strictly separates six non-interchangeable categories across 26 years (2000–2026) and four governors: "
            "(1) Confirmed Criminal Fraud (convictions, guilty pleas, final restitution judgments, and state-reimbursed "
            "electronic benefit thefts), (2) Estimated / Suspected Fraud (agency estimates, State Auditor risk flags, "
            "and active criminal indictments where defendants are presumed innocent), (3) Improper Payments & Error Exposure "
            "(compliance-measured overpayments, underpayments, and documentation gaps under CMS PERM, USDA SNAP PER, and "
            "DOL PIIA — NOT solely criminal fraud), (4) Unverified / Unaccounted Outcomes (allocations lacking consistent "
            "outcome verification), (5) Cost Overruns & Scrapped Projects, and (6) Legal Political & Lobbying Flows "
            "(constitutionally protected advocacy strictly separated from criminal bribery)."
        ),
        "non_additive_warning": (
            "DO NOT sum dollar figures across categories, eras, regions, or cases into a single headline total. Specifically: "
            "(1) EDD prison-inmate claims ($400M–$810M) are a subset of EDD pandemic UI fraud ($20.0B–$32.6B); "
            "(2) Private-insurer fraud schemes (e.g., $1.6B EKRA portion of the Oct 2026 LA healthcare takedown; private/employer-insured workers' comp lien rings) are explicitly separated from California public-program totals; "
            "(3) High-Speed Rail ($126.1B–$231.3B), Delta Conveyance ($20.1B), and pre-AB 182 school CAB repayment schedules ($1.405B) are multi-decade capital/debt figures rather than single-year stolen funds; "
            "(4) Regional & local audits (LAHSA, SF HSH, CalOptima, Sacramento/San Diego homelessness) include state/federal pass-through grants counted in statewide portfolios; "
            "(5) Improper payment rates (CMS PERM, CalFresh PER) and unverified outcomes are not equivalent to proven criminal theft; and "
            "(6) Historical 2000–2017 cases are reported in nominal dollars of their respective eras alongside 2018–2026 audits."
        ),
        "stats": {
            "total_cases": len(cases),
            "regions": len(regions),
            "timeline_events": len(timeline_events),
            "corruption_cases": len(politics["corruption_cases"]),
            "statement_checks": len(statement_checks),
            "fiscal_years_tracked": len(budget_context["historical_budget_2000_2026"]["series"]),
            "failure_playbooks": len(forensic_lab["longitudinal_26yr"]["failure_playbooks"]["archetypes"]),
            "local_high_risk_entities": len(forensic_lab["longitudinal_26yr"]["local_high_risk_watchlist"]["entities"]),
            "lobbying_entities": lobbying_entity_count,
            "ballot_measures": len(politics["ballot_measure_spending"]),
            "pacs_ies": len(politics["top_pacs_ies"]),
            "vendor_matrix": len(politics["vendor_political_matrix"]),
            "network_nodes": len(network_graph["nodes"]),
            "network_edges": len(network_graph["edges"]),
            "high_risk_areas": len(oversight_and_reforms["high_risk_list"]["items"]),
            "reforms": len(oversight_and_reforms["reforms_tracker"]),
            "forensic_discoveries": forensic_discoveries_count,
            "cab_districts_analyzed": len(forensic_lab["hidden_blindspots"]["cab_bond_multiples"]["districts"]),
            "healthcare_fraud_waves": len(forensic_lab["hidden_blindspots"]["healthcare_fraud_waves"]["waves"]),
            "nonprofit_990_orgs": len(forensic_lab["nonprofit_990"]["organizations"]),
            "it_projects_analyzed": len(forensic_lab["payroll_and_it"]["it_overrun_portfolio"]),
            "overtime_outliers": len(forensic_lab["payroll_and_it"]["overtime_outliers"]),
            "behested_overlaps": len(forensic_lab["political_nexus"]["behested_overlaps"]["records"]),
            "multi_domain_actors": len(forensic_lab["political_nexus"]["multi_domain_actors"]),
            "unique_sources": len(all_sources),
        },
    }

    dataset = {
        "meta": meta,
        "taxonomy": taxonomy,
        "headline_metrics": headline_metrics,
        "budget_context": budget_context,
        "cases": cases,
        "regions": regions,
        "sankey_views": sankey_views,
        "politics": politics,
        "timeline_events": timeline_events,
        "network_graph": network_graph,
        "entity_directory": entity_directory,
        "oversight_and_reforms": oversight_and_reforms,
        "forensic_lab": forensic_lab,
        "statement_checks": statement_checks,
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

    print("SUCCESS: Built and validated California Public Spending Audit dataset (Phase 7: 2000–2026).")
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


