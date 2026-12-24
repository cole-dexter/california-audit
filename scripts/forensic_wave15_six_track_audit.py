#!/usr/bin/env python3
"""
Reproducible Forensic Wave 15 Six-Track Audit Script (2000–2026):
Programmatically validates, normalizes, and assertion-verifies all 6 Wave 15
research tracks, all 39 new Wave 15 public-statement vs. primary-record
cross-checks (expanding the corpus from 39 to 78), and all 6 Wave 15
quantitative forensic discoveries directly from the 6 Wave 15 research JSON files:

  1. Programmatic IRS Form 990 XML Schedule L & Schedule R Insider Scan
     (59 newly scanned CA nonprofits, zero EIN overlap; $6.16M Schedule L Part IV
     insider deals; $603.65M Schedule R Part V related-party transfers — strictly
     non-additive across schedules)
  2. Revolving-Door & Sacramento Lobbying Pipeline Asymmetry
     ($631M+ lawful 2023–24 Form 625 receipts vs. $3K–$12K FPPC § 87406
     cooling-off fines and $192.6K Wave 15 FPPC stipulations — strictly non-additive)
  3. Special Districts & Joint Powers Authorities (JPAs) Shadow Sub-Governments
     ($3.12B of $3.75B = 83% impaired local housing municipal bond par in conduit
     JPAs; ~$125M retained issuer fees; 20x–100x muni default rate; local criminal
     embezzlement, FCA settlement, overbilling & Chapter 9 insolvency)
  4. No-Bid Procurement & IT Change-Order Multipliers
     (1.60x to 11.33x post-award ratchets across state, K-12 & county IT; 13%
     sunk-ERP settlement recovery in Marin County; CSA 2016-124 & 2019-112 audits)
  5. Four-Sector Statement Cross-Check Expansion
     (16 new verbatim checks across California transit, local education bonds,
     regulated/municipal utilities, and 5 major CA nonprofits screening $994.37M
     in live IRS Form 990 revenue / $325.61M government grants)
  6. Pension Spiking, Retired-Annuitant Loops & Overtime Outliers
     (CalPERS OAS 67-agency review: 27% bonus / 19% holiday pay error rates;
     5-year audit detection lag on Broadmoor PPD; Alameda/Serrano/Myres appellate
     precedents; 2024–2026 RAC payroll-correction backlogs)

Generates:
  - src/data/forensic_wave15_output.json

Strict non-additive rule: Dollar figures across tracks, schedules, and measure
types (lawful lobbying receipts, municipal bond par, civil fines, criminal
restitution, NGO affiliate transfers, IT contract ceilings, actuarial savings)
are NEVER summed into a single composite total.
"""

from __future__ import annotations

import copy
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
RESEARCH_DIR = REPO_ROOT / "research"
OUT_JSON = REPO_ROOT / "src" / "data" / "forensic_wave15_output.json"
AS_OF_DATE = "2026-12-24"

NGO_INSIDER_PATH = RESEARCH_DIR / "wave15_ngo_insider_990.json"
REVOLVING_DOOR_PATH = RESEARCH_DIR / "wave15_revolving_door.json"
SPECIAL_DISTRICTS_PATH = RESEARCH_DIR / "wave15_special_districts_jpas.json"
NOBID_IT_PATH = RESEARCH_DIR / "wave15_nobid_it_change_orders.json"
STATEMENT_EXPANSION_PATH = RESEARCH_DIR / "wave15_statement_expansion.json"
PENSION_SPIKING_PATH = RESEARCH_DIR / "wave15_pension_spiking.json"

WAVE15_RESEARCH_FILES = [
    NGO_INSIDER_PATH,
    REVOLVING_DOOR_PATH,
    SPECIAL_DISTRICTS_PATH,
    NOBID_IT_PATH,
    STATEMENT_EXPANSION_PATH,
    PENSION_SPIKING_PATH,
]

VALID_FEATURED_MODULES = {
    "nonprofit_990",
    "payroll_it",
    "political_nexus",
    "longitudinal_26yr",
    "hidden_blindspots",
}

VALID_STATEMENT_CATEGORIES = {
    "ngo",
    "government_agency",
    "public_official",
    "ballot_bond_contractor",
}

VALID_VERDICT_TIERS = {
    "court_or_enforcement_verified",
    "audit_contradicted",
    "primary_data_discrepancy",
    "contextual_comparison",
}

DISCOVERY_MODULE_MAP = {
    "fd-wave15-ngo-schedule-l-r-insider-scan": "nonprofit_990",
    "fd-wave15-revolving-door-lobbying-pipeline": "political_nexus",
    "fd-wave15-special-district-jpa-governance": "hidden_blindspots",
    "fd-wave15-nobid-it-change-order-multiplier": "payroll_it",
    "fd-wave15-four-sector-statement-expansion": "hidden_blindspots",
    "fd-wave15-pension-spiking-retired-annuitants": "payroll_it",
}

DEFAULT_ETHICS_TAGS = {
    "fd-wave15-revolving-door-lobbying-pipeline": (
        "Strictly Non-Additive: Lawful Form 625 Lobbying Receipts ($631M+) "
        "Separated from Civil FPPC § 87406 & Lobbying Stipulations (Bipartisan Scope)"
    ),
}


def _load(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def normalize_wave15_statement_checks() -> list[dict[str, Any]]:
    """Load, normalize, and validate all 39 Wave 15 statement_checks into the exact 19-key schema."""
    normalized: list[dict[str, Any]] = []
    seen_ids: set[str] = set()

    for path in WAVE15_RESEARCH_FILES:
        payload = _load(path)
        for raw in payload.get("statement_checks", []):
            sid = str(raw["id"]).strip()
            assert sid not in seen_ids, f"Duplicate Wave 15 statement_check id: {sid}"
            assert sid.startswith("STMT-W15-"), f"Expected STMT-W15-* id, got: {sid}"
            seen_ids.add(sid)

            category = str(raw["category"]).strip()
            assert category in VALID_STATEMENT_CATEGORIES, f"Bad category on {sid}: {category}"

            verdict_tier = str(raw["verdict_tier"]).strip()
            assert verdict_tier in VALID_VERDICT_TIERS, f"Bad verdict_tier on {sid}: {verdict_tier}"

            raw_lcid = raw.get("linked_case_id")
            linked_case_id = str(raw_lcid).strip() if raw_lcid else None
            raw_lcor = raw.get("linked_corruption_id")
            linked_corruption_id = str(raw_lcor).strip() if raw_lcor else None

            record = {
                "id": sid,
                "category": category,
                "speaker_or_org": str(raw["speaker_or_org"]).strip(),
                "role_or_affiliation": str(raw["role_or_affiliation"]).strip(),
                "party_or_sector": str(raw["party_or_sector"]).strip(),
                "claim_date": str(raw["claim_date"]).strip(),
                "verbatim_claim": str(raw["verbatim_claim"]).strip(),
                "claim_context": str(raw["claim_context"]).strip(),
                "claim_source_url": str(raw["claim_source_url"]).strip(),
                "claim_source_title": str(raw["claim_source_title"]).strip(),
                "contradiction_summary": str(raw["contradiction_summary"]).strip(),
                "primary_record_evidence": str(raw["primary_record_evidence"]).strip(),
                "contradiction_source_url": str(raw["contradiction_source_url"]).strip(),
                "contradiction_source_title": str(raw["contradiction_source_title"]).strip(),
                "verdict_tier": verdict_tier,
                "dollar_impact_or_gap": str(raw["dollar_impact_or_gap"]).strip(),
                "previously_unreported": bool(raw["previously_unreported"]),
                "linked_case_id": linked_case_id,
                "linked_corruption_id": linked_corruption_id,
            }
            for req_key in (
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
                "dollar_impact_or_gap",
            ):
                assert record[req_key], f"Empty required field {req_key} on {sid}"
            assert record["claim_source_url"].startswith(("http://", "https://")), (
                f"Invalid claim_source_url on {sid}"
            )
            assert record["contradiction_source_url"].startswith(("http://", "https://")), (
                f"Invalid contradiction_source_url on {sid}"
            )
            normalized.append(record)

    assert len(normalized) == 39, f"Expected 39 Wave 15 statement_checks, got {len(normalized)}"
    return normalized


def compute_wave15_statement_summary(checks: list[dict[str, Any]]) -> dict[str, Any]:
    """Compute and assertion-verify aggregate distributions across all 39 Wave 15 statement checks."""
    by_category = Counter(c["category"] for c in checks)
    by_verdict = Counter(c["verdict_tier"] for c in checks)
    unreported_count = sum(1 for c in checks if c["previously_unreported"])

    assert by_category == {
        "ngo": 11,
        "government_agency": 16,
        "ballot_bond_contractor": 8,
        "public_official": 4,
    }, f"Unexpected Wave 15 category counts: {dict(by_category)}"
    assert by_verdict == {
        "court_or_enforcement_verified": 8,
        "audit_contradicted": 14,
        "primary_data_discrepancy": 9,
        "contextual_comparison": 8,
    }, f"Unexpected Wave 15 verdict counts: {dict(by_verdict)}"
    assert unreported_count == 31, f"Expected 31 previously unreported Wave 15 checks, got {unreported_count}"

    return {
        "total_wave15_statement_checks": len(checks),
        "previously_unreported_count": unreported_count,
        "previously_unreported_pct": round((unreported_count / len(checks)) * 100.0, 1),
        "by_category": dict(by_category),
        "by_verdict_tier": dict(by_verdict),
        "linked_to_audit_case_count": sum(1 for c in checks if c["linked_case_id"] is not None),
        "linked_to_corruption_case_count": sum(1 for c in checks if c["linked_corruption_id"] is not None),
    }


def compute_track1_ngo_insider_990(data: dict[str, Any]) -> dict[str, Any]:
    """Track 1: Programmatic IRS 990 XML Schedule L & R insider scan (strictly non-additive)."""
    rd = data["forensic_discovery"]["reproducible_data"]
    scope = rd["scan_scope"]
    sched_l_records = rd["schedule_l_part_iv_records"]
    sched_r_records = rd["schedule_r_part_v_records"]
    part_vii = rd["part_vii_multi_affiliate_comp_outliers"]

    assert scope["total_xmls_parsed"] == 59
    assert scope["existing_dataset_eins_excluded"] == 39
    assert rd["schedule_l_part_iv_homogeneous_total_usd"] == 6_162_640
    assert rd["schedule_r_part_v_profiled_total_usd"] == 603_648_642
    assert len(sched_l_records) == 5
    assert len(sched_r_records) == 5
    assert len(part_vii) == 4
    assert "non-additive" in rd["aggregation_policy"].lower()

    return {
        "aggregation_policy": "non_additive",
        "aggregation_note": rd["aggregation_policy"],
        "scan_scope": copy.deepcopy(scope),
        "schedule_l_part_iv_homogeneous_total_usd": rd["schedule_l_part_iv_homogeneous_total_usd"],
        "schedule_l_part_iv_org_count": len(sched_l_records),
        "schedule_r_part_v_profiled_total_usd": rd["schedule_r_part_v_profiled_total_usd"],
        "schedule_r_part_v_org_count": len(sched_r_records),
        "part_vii_multi_affiliate_comp_outliers_count": len(part_vii),
        "schedule_l_part_iv_records": copy.deepcopy(sched_l_records),
        "schedule_r_part_v_records": copy.deepcopy(sched_r_records),
        "part_vii_multi_affiliate_comp_outliers": copy.deepcopy(part_vii),
    }


def compute_track2_revolving_door(data: dict[str, Any]) -> dict[str, Any]:
    """Track 2: Revolving-door & lobbying pipeline asymmetry (strictly non-additive)."""
    rd = data["forensic_discovery"]["reproducible_data"]
    f625 = rd["cal_access_form_625_top_firms_2023_2024"]
    fppc = rd["fppc_revolving_door_and_lobbying_stipulations"]
    milestones = rd["bipartisan_lawful_revolving_door_milestones"]

    assert "non-additive" in rd["non_additive_notice"].lower()
    assert f625["statewide_2023_2024_total_floor_usd"] == 631_000_000
    assert f625["eight_figure_firms_count"] == 13
    assert fppc["wave15_new_stipulations_count"] == len(fppc["cases"])
    assert sum(c["fine_usd"] for c in fppc["cases"]) == fppc["wave15_new_stipulations_fines_sum_usd"]
    assert len(milestones) == 4

    return {
        "aggregation_policy": "non_additive",
        "aggregation_note": rd["non_additive_notice"],
        "cal_access_form_625_top_firms_2023_2024": copy.deepcopy(f625),
        "fppc_revolving_door_and_lobbying_stipulations": copy.deepcopy(fppc),
        "bipartisan_lawful_revolving_door_milestones": copy.deepcopy(milestones),
    }


def compute_track3_special_districts_jpas(data: dict[str, Any]) -> dict[str, Any]:
    """Track 3: Special districts & conduit JPA governance audit (strictly non-additive)."""
    rd = data["forensic_discovery"]["reproducible_data"]
    jpa = rd["statewide_conduit_jpa_metrics"]
    tallies = rd["non_additive_sector_tally_by_dollar_type"]

    assert jpa["impaired_essential_housing_par_usd"] == 3_120_000_000
    assert jpa["total_impaired_local_housing_par_usd"] == 3_750_000_000
    computed_share = round((jpa["impaired_essential_housing_par_usd"] / jpa["total_impaired_local_housing_par_usd"]) * 100.0, 1)
    assert abs(computed_share - jpa["jpa_share_of_impaired_local_housing_par_pct"]) <= 0.5
    assert jpa["cscda_cmfa_combined_retained_issuer_fees_approx_usd"] == 125_000_000
    assert len(tallies) == 5

    return {
        "aggregation_policy": "non_additive",
        "methodology": rd["methodology"],
        "statewide_conduit_jpa_metrics": copy.deepcopy(jpa),
        "non_additive_sector_tally_by_dollar_type": copy.deepcopy(tallies),
    }


def compute_track4_nobid_it_change_orders(data: dict[str, Any]) -> dict[str, Any]:
    """Track 4: No-bid procurement & IT change-order multipliers (strictly non-additive)."""
    rd = data["forensic_discovery"]["reproducible_data"]
    benchmarks = rd["change_order_multiplier_benchmarks"]
    metrics = rd["termination_recovery_and_oversight_metrics"]

    assert "non-additive" in rd["methodology_note"].lower()
    assert len(benchmarks) == 6
    assert metrics["marin_county_sap_sunk_spend_usd"] == 30_000_000
    assert metrics["marin_county_deloitte_settlement_recovery_usd"] == 3_900_000
    assert round((metrics["marin_county_deloitte_settlement_recovery_usd"] / metrics["marin_county_sap_sunk_spend_usd"]) * 100.0, 1) == metrics["marin_county_recovery_rate_pct"] == 13.0

    return {
        "aggregation_policy": "non_additive",
        "methodology_note": rd["methodology_note"],
        "change_order_multiplier_benchmarks": copy.deepcopy(benchmarks),
        "termination_recovery_and_oversight_metrics": copy.deepcopy(metrics),
    }


def compute_track5_statement_expansion(data: dict[str, Any]) -> dict[str, Any]:
    """Track 5: Four-sector statement cross-check expansion (16 checks, strictly non-additive)."""
    rd = data["forensic_discovery"]["reproducible_data"]
    checks = data["statement_checks"]
    assert rd["checks_added"] == len(checks) == 16
    assert len(rd["sectors_covered"]) == 4
    actual_verdicts = Counter(c["verdict_tier"] for c in checks)
    assert dict(actual_verdicts) == rd["verdict_counts"]
    assert rd["ngo_990_revenue_screened_usd"] == 994_373_206
    assert rd["ngo_990_govt_grants_usd"] == 325_606_717

    return {
        "aggregation_policy": "non_additive",
        "checks_added": rd["checks_added"],
        "sectors_covered": copy.deepcopy(rd["sectors_covered"]),
        "verdict_counts": copy.deepcopy(rd["verdict_counts"]),
        "ngo_990_revenue_screened_usd": rd["ngo_990_revenue_screened_usd"],
        "ngo_990_govt_grants_usd": rd["ngo_990_govt_grants_usd"],
    }


def compute_track6_pension_spiking(data: dict[str, Any]) -> dict[str, Any]:
    """Track 6: Pension spiking, retired-annuitant loops & overtime outliers (strictly non-additive)."""
    rd = data["forensic_discovery"]["reproducible_data"]
    oas = rd["calpers_oas_67_agency_special_comp_findings"]
    benchmarks = rd["typed_case_benchmarks_non_additive"]
    backlogs = rd["calpers_rac_2024_2026_backlog_samples"]

    assert "never sum" in rd["non_additive_warning"].lower()
    assert oas["agencies_reviewed"] == 67
    assert len(benchmarks) == 8
    assert len(backlogs) == 4

    return {
        "aggregation_policy": "non_additive",
        "non_additive_warning": rd["non_additive_warning"],
        "calpers_oas_67_agency_special_comp_findings": copy.deepcopy(oas),
        "typed_case_benchmarks_non_additive": copy.deepcopy(benchmarks),
        "calpers_rac_2024_2026_backlog_samples": copy.deepcopy(backlogs),
    }


def collect_wave15_discoveries() -> list[dict[str, Any]]:
    """Load, normalize module tags & ethics tags, and deduplicate all 6 Wave 15 forensic discoveries."""
    discoveries: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    for path in WAVE15_RESEARCH_FILES:
        payload = _load(path)
        fd = payload.get("forensic_discovery")
        if not fd:
            continue
        fd_copy = copy.deepcopy(fd)
        fd_id = fd_copy["id"].strip()
        fd_copy["module"] = DISCOVERY_MODULE_MAP.get(fd_id, fd_copy.get("module", "").strip())
        assert fd_copy["module"] in VALID_FEATURED_MODULES, (
            f"Unmapped Wave 15 discovery module on {fd_id}: {fd_copy['module']}"
        )
        if not fd_copy.get("ethics_tag"):
            fd_copy["ethics_tag"] = DEFAULT_ETHICS_TAGS[fd_id]
        for req in ("id", "module", "kicker", "stat_display", "title", "summary", "ethics_tag", "source_url", "source_label"):
            assert fd_copy.get(req), f"Missing required discovery field {req} on {fd_id}"
        assert fd_copy["source_url"].startswith(("http://", "https://")), f"Bad source_url on {fd_id}"
        if fd_id not in seen_ids:
            seen_ids.add(fd_id)
            discoveries.append(fd_copy)

    assert len(discoveries) == 6, f"Expected 6 Wave 15 forensic discoveries, found {len(discoveries)}"
    return discoveries


def build_wave15_forensics() -> dict[str, Any]:
    """Build the complete deterministic Wave 15 six-track forensic audit payload."""
    ngo_data = _load(NGO_INSIDER_PATH)
    rev_data = _load(REVOLVING_DOOR_PATH)
    sd_data = _load(SPECIAL_DISTRICTS_PATH)
    it_data = _load(NOBID_IT_PATH)
    exp_data = _load(STATEMENT_EXPANSION_PATH)
    pen_data = _load(PENSION_SPIKING_PATH)

    checks = normalize_wave15_statement_checks()
    checks_summary = compute_wave15_statement_summary(checks)
    t1_ngo = compute_track1_ngo_insider_990(ngo_data)
    t2_rev = compute_track2_revolving_door(rev_data)
    t3_sd = compute_track3_special_districts_jpas(sd_data)
    t4_it = compute_track4_nobid_it_change_orders(it_data)
    t5_exp = compute_track5_statement_expansion(exp_data)
    t6_pen = compute_track6_pension_spiking(pen_data)
    headline_discoveries = collect_wave15_discoveries()

    return {
        "metadata": {
            "title": (
                "Wave 15 Six-Track Deep Forensic Audit (2000–2026): IRS 990 Schedule L/R Insider Flows, "
                "Revolving-Door Lobbying, Special Districts & Conduit JPAs, No-Bid IT Change Orders, "
                "Four-Sector Statement Expansion & Pension Spiking"
            ),
            "as_of_date": AS_OF_DATE,
            "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "generator_script": "scripts/forensic_wave15_six_track_audit.py",
            "aggregation_policy": "non_additive",
            "counts": {
                "headline_discoveries": len(headline_discoveries),
                "wave15_statement_checks": checks_summary["total_wave15_statement_checks"],
                "previously_unreported_wave15_statement_checks": checks_summary["previously_unreported_count"],
                "by_category": checks_summary["by_category"],
                "by_verdict_tier": checks_summary["by_verdict_tier"],
                "wave15_new_cases": sum(len(_load(p).get("new_cases", [])) for p in WAVE15_RESEARCH_FILES),
                "wave15_new_corruption_cases": sum(len(_load(p).get("new_corruption_cases", [])) for p in WAVE15_RESEARCH_FILES),
                "wave15_new_entities_raw": sum(len(_load(p).get("new_entities", [])) for p in WAVE15_RESEARCH_FILES),
                "wave15_new_timeline_events": sum(len(_load(p).get("new_timeline_events", [])) for p in WAVE15_RESEARCH_FILES),
            },
            "ethics_disclaimer": (
                "Strict evidentiary separation and non-additive typing are enforced across all 6 Wave 15 tracks "
                "and all 39 new statement cross-checks: (1) Lawful disclosures (IRS Form 990 Schedule L/R insider "
                "and affiliate transfers, Cal-Access Form 625 lobbying receipts) are never labeled criminal fraud; "
                "(2) Civil False Claims Act, CPUC, SEC, and FPPC administrative stipulations entered without "
                "criminal admission are classified as improper_payments or legal_political, never confirmed_fraud; "
                "(3) All six tracks report strictly typed, non-additive metrics that are never summed across tracks."
            ),
        },
        "headline_discoveries": headline_discoveries,
        "statement_checks_summary": checks_summary,
        "ngo_insider_990_scan": t1_ngo,
        "revolving_door_lobbying_asymmetry": t2_rev,
        "special_district_jpa_governance": t3_sd,
        "nobid_it_change_order_multipliers": t4_it,
        "four_sector_statement_expansion": t5_exp,
        "pension_spiking_retired_annuitants": t6_pen,
        "methodology_and_ethics_disclaimer": {
            "methodology": (
                "All 6 Wave 15 forensic discoveries and 39 new statement cross-checks are deterministically "
                "validated, normalized, and assertion-checked in `scripts/forensic_wave15_six_track_audit.py` "
                "directly from `research/wave15_*.json`. Every statement check pairs a dated verbatim public "
                "claim (claim_source_url) against a primary government, court, regulatory, IRS Form 990, or "
                "audit record (contradiction_source_url)."
            ),
            "non_additive_and_scope_note": (
                "aggregation_policy=non_additive: IRS 990 Schedule L ($6.16M) and Schedule R ($603.65M) flows, "
                "lawful Form 625 lobbying receipts ($631M+), impaired conduit JPA municipal bond par ($3.12B), "
                "IT contract ceilings/multipliers (1.60x–11.33x), NGO 990 revenue screened ($994.37M), "
                "civil/administrative fines, criminal restitution, and 30-year actuarial pension projections "
                "measure distinct fiscal categories and are strictly non-additive."
            ),
            "ethics_and_non_partisan_notice": (
                "Revolving-door and public-official checks span bipartisan administrations and legislative "
                "alumni. Civil no-admission settlements (FCA, CPUC, SEC, FPPC) are explicitly labeled as such "
                "and never classified as confirmed criminal fraud."
            ),
        },
    }


def main() -> None:
    payload = build_wave15_forensics()
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    s = payload["statement_checks_summary"]
    print(
        f"OK: Generated {OUT_JSON.relative_to(REPO_ROOT)} | "
        f"Discoveries={len(payload['headline_discoveries'])} | "
        f"Wave15StatementChecks={s['total_wave15_statement_checks']} "
        f"(Unreported={s['previously_unreported_count']} / {s['previously_unreported_pct']}%) | "
        f"Verdicts={s['by_verdict_tier']}"
    )


if __name__ == "__main__":
    main()
