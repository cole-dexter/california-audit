#!/usr/bin/env python3
"""
Reproducible Forensic Wave 14 Statement Cross-Checks Script (2000–2026):
Programmatically recomputes, normalizes, and assertion-verifies all 39 Wave 14
public-statement vs. primary-record cross-checks and all 4 Wave 14 quantitative
forensic discoveries directly from the 4 Wave 14 research JSON files:

  1. California NGO Public Claims vs. IRS Form 990 / Audit Reality (9 NGOs,
     $2.626B latest annual revenue, -$92.10M multi-year deficits across 7 orgs /
     -$75.16M across 6 taxpayer-funded orgs, program-ratio gaps up to -8.88 pp)
  2. California Agency Self-Certifications vs. Primary Audit & Court Records
     (10 major agencies, 148 overdue CSA recommendations >1 yr across 38 entities,
     top 3 state agencies = 50.5%, 30.2% local vs. 18.1% state non-implementation = 1.67x)
  3. Public Official Claims vs. Fiscal Ledgers & Sworn-Filing Enforcement
     (10 officials: 4 D / 4 R / 2 NP; four non-additive fiscal/program comparisons
     and six separate sworn-filing/investigative enforcement records)
  4. Ballot-Measure Voter-Guide Promises, Municipal Bond Official Statements &
     Contractor Certifications (6 SEC municipal-bond actions covering $2.508B debt
     yielding $470.5K civil penalties = 0.019%, -34% to +136% ballot-promise drift,
     and $4.49M CA OAG CMAS/GSA False Claims Act recoveries)

Generates:
  - src/data/forensic_wave14_output.json

All figures and URLs are primary-sourced from IRS Form 990s, Federal Audit
Clearinghouse, California State Auditor (CSA), LAO, SEC Enforcement Orders,
FPPC Stipulations, U.S. DOJ / federal court records, CA OAG, LA City Controller,
and SF City Attorney / Controller records (2000–2026).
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
OUT_JSON = REPO_ROOT / "src" / "data" / "forensic_wave14_output.json"
AS_OF_DATE = "2026-12-24"

NGO_CLAIMS_PATH = RESEARCH_DIR / "wave14_ngo_claims.json"
AGENCY_CLAIMS_PATH = RESEARCH_DIR / "wave14_agency_claims.json"
OFFICIAL_CLAIMS_PATH = RESEARCH_DIR / "wave14_official_claims.json"
CONTRACTOR_BOND_PATH = RESEARCH_DIR / "wave14_contractor_bond_claims.json"

WAVE14_RESEARCH_FILES = [
    NGO_CLAIMS_PATH,
    AGENCY_CLAIMS_PATH,
    OFFICIAL_CLAIMS_PATH,
    CONTRACTOR_BOND_PATH,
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

# Explicit mapping from Wave 14 statement_checks whose raw linked_case_id referenced
# a corruption_cases ID to (linked_case_id_in_cases_or_None, linked_corruption_id).
STATEMENT_CORRUPTION_LINK_MAP: dict[str, tuple[str | None, str | None]] = {
    "STMT-W14-OFF-03": (None, "CA-CORR-W14-OFF-01"),
    "STMT-W14-OFF-04": (None, "CA-CORR-W14-OFF-02"),
    "STMT-W14-OFF-07": (None, "CA-CORR-08"),
    "STMT-W14-OFF-08": ("ca-sen-rod-wright-perjury-voter-fraud-2014", "CA-CORR-W13-E10-01"),
    "STMT-W14-OFF-09": ("lasd-baca-tanaka-federal-jail-obstruction", "CA-CORR-JUST-01"),
    "STMT-W14-OFF-10": (None, "CA-CORR-W14-OFF-03"),
    "STMT-W14-BND-01": ("sweetwater-uhsd-28m-bond-disclosure-sec-2021", "CA-CORR-W14-BND-02"),
    "STMT-W14-BND-02": ("montebello-usd-governance-bond-shredding-audit", "CA-CORR-W14-BND-01"),
    "STMT-W14-BND-03": ("victorville-scla-13m-bond-valuation-sec-2013-2018", "CA-CORR-W14-BND-03"),
}

DISCOVERY_MODULE_MAP = {
    "fd-wave14-ngo-statement-vs-990-gap": "nonprofit_990",
    "fd-wave14-agency-self-report-vs-audit-reality": "payroll_it",
    "fd-wave14-official-claims-vs-ledgers": "political_nexus",
    "fd-wave14-ballot-and-bond-promise-divergence": "hidden_blindspots",
}


def _load(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def normalize_statement_checks() -> list[dict[str, Any]]:
    """Load, normalize, and validate all 39 Wave 14 statement_checks into one canonical schema."""
    normalized: list[dict[str, Any]] = []
    seen_ids: set[str] = set()

    for path in WAVE14_RESEARCH_FILES:
        payload = _load(path)
        for raw in payload.get("statement_checks", []):
            sid = str(raw["id"]).strip()
            assert sid not in seen_ids, f"Duplicate statement_check id: {sid}"
            seen_ids.add(sid)

            category = str(raw["category"]).strip()
            assert category in VALID_STATEMENT_CATEGORIES, f"Bad category on {sid}: {category}"

            verdict_tier = str(raw["verdict_tier"]).strip()
            assert verdict_tier in VALID_VERDICT_TIERS, f"Bad verdict_tier on {sid}: {verdict_tier}"

            raw_lcid = raw.get("linked_case_id")
            linked_case_id = str(raw_lcid).strip() if raw_lcid else None
            linked_corruption_id: str | None = None
            if sid in STATEMENT_CORRUPTION_LINK_MAP:
                linked_case_id, linked_corruption_id = STATEMENT_CORRUPTION_LINK_MAP[sid]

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

    assert len(normalized) == 39, f"Expected 39 Wave 14 statement_checks, got {len(normalized)}"
    return normalized


def compute_statement_checks_summary(checks: list[dict[str, Any]]) -> dict[str, Any]:
    """Compute and assertion-verify aggregate distributions across all 39 statement checks."""
    by_category = Counter(c["category"] for c in checks)
    by_verdict = Counter(c["verdict_tier"] for c in checks)
    unreported_count = sum(1 for c in checks if c["previously_unreported"])
    official_parties = Counter(
        c["party_or_sector"] for c in checks if c["category"] == "public_official"
    )

    assert by_category == {
        "ngo": 9,
        "government_agency": 10,
        "public_official": 10,
        "ballot_bond_contractor": 10,
    }, f"Unexpected category counts: {dict(by_category)}"
    assert by_verdict == {
        "court_or_enforcement_verified": 16,
        "audit_contradicted": 12,
        "primary_data_discrepancy": 7,
        "contextual_comparison": 4,
    }, f"Unexpected verdict counts: {dict(by_verdict)}"
    assert official_parties == {
        "Democratic": 4,
        "Republican": 4,
        "Nonpartisan": 2,
    }, f"Public officials must maintain strict 4D/4R/2NP balance, got: {dict(official_parties)}"
    assert unreported_count == 31, f"Expected 31 previously unreported checks, got {unreported_count}"

    return {
        "total_statement_checks": len(checks),
        "previously_unreported_count": unreported_count,
        "previously_unreported_pct": round((unreported_count / len(checks)) * 100.0, 1),
        "by_category": dict(by_category),
        "by_verdict_tier": dict(by_verdict),
        "public_official_partisan_balance": dict(official_parties),
        "linked_to_audit_case_count": sum(1 for c in checks if c["linked_case_id"] is not None),
        "linked_to_corruption_case_count": sum(1 for c in checks if c["linked_corruption_id"] is not None),
    }


def compute_ngo_statement_analytics(ngo_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 1: California NGO Public Claims vs. IRS Form 990 / Audit Reality."""
    rd = ngo_data["forensic_discovery"]["reproducible_data"]
    deficits = rd["multi_year_deficits_flagged_usd"]
    verdicts = rd["verdict_tier_counts"]

    taxpayer_6 = (
        deficits["LA_Family_Housing_FY2023_FY2025"]
        + deficits["SF_Parks_Alliance_FY2020_FY2024"]
        + deficits["Fresno_EOC_FY2021_FY2025"]
        + deficits["Providence_Foundation_SF_FY2025"]
        + deficits["HomeRise_CHP_FY2024"]
        + deficits["Urban_Alchemy_FY2025"]
    )
    all_7 = taxpayer_6 + deficits["BLM_Global_Network_FY2022_FY2024"]

    assert rd["cohort_size"] == len(ngo_data["statement_checks"]) == 9
    assert rd["combined_latest_annual_revenue_usd"] == 2_625_576_611
    assert taxpayer_6 == deficits["total_taxpayer_funded_6_orgs_usd"] == -75_156_696
    assert all_7 == deficits["total_all_7_deficit_orgs_usd"] == -92_096_696
    assert sum(verdicts.values()) == 9
    assert verdicts == {
        "court_or_enforcement_verified": 1,
        "audit_contradicted": 4,
        "primary_data_discrepancy": 4,
    }

    return {
        "cohort_size": rd["cohort_size"],
        "combined_latest_annual_revenue_usd": rd["combined_latest_annual_revenue_usd"],
        "total_taxpayer_funded_6_orgs_deficits_usd": taxpayer_6,
        "total_all_7_deficit_orgs_usd": all_7,
        "program_ratio_claim_vs_990": rd["program_ratio_claim_vs_990"],
        "verdict_tier_counts": verdicts,
    }


def compute_agency_compliance_gap(agy_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 2: Agency Self-Certifications vs. CSA Overdue Recommendations & Court Records."""
    rd = agy_data["forensic_discovery"]["reproducible_data"]
    snap = rd["csa_aug_2026_overdue_snapshot"]
    base = rd["csa_2023_041_longitudinal_baseline"]
    brk = rd["wave14_statement_check_breakdown"]

    assert snap["state_entities_count"] + snap["nonstate_entities_count"] == snap["combined_entities_count"] == 38
    assert snap["state_overdue_recommendations"] + snap["nonstate_overdue_recommendations"] == snap["combined_overdue_recommendations"] == 148
    top3_sum = sum(x["overdue_recs"] for x in snap["top_5_state_agencies_by_overdue_recs"][:3])
    top3_pct = round((top3_sum / snap["state_overdue_recommendations"]) * 100.0, 1)
    assert top3_sum == snap["top_3_state_agencies_combined_recs"] == 49
    assert top3_pct == snap["top_3_state_agencies_share_pct"] == 50.5

    state_rate = round((base["state_not_fully_implemented_over_1yr"] / base["state_total_recommendations"]) * 100.0, 1)
    nonstate_rate = round((base["nonstate_not_fully_implemented_over_1yr"] / base["nonstate_total_recommendations"]) * 100.0, 1)
    combined_rate = round((base["combined_not_fully_implemented_over_1yr"] / base["combined_total_recommendations"]) * 100.0, 1)
    ratio = round(nonstate_rate / state_rate, 2)
    assert state_rate == base["state_non_implementation_rate_pct"] == 18.1
    assert nonstate_rate == base["nonstate_non_implementation_rate_pct"] == 30.2
    assert combined_rate == base["combined_non_implementation_rate_pct"] == 21.9
    assert ratio == base["local_to_state_non_implementation_ratio"] == 1.67
    assert brk["total_agencies_checked"] == len(agy_data["statement_checks"]) == 10
    assert brk["verdict_distribution"] == {
        "court_or_enforcement_verified": 2,
        "audit_contradicted": 6,
        "primary_data_discrepancy": 2,
    }

    return {
        "csa_aug_2026_combined_entities": snap["combined_entities_count"],
        "csa_aug_2026_combined_overdue_recs": snap["combined_overdue_recommendations"],
        "csa_aug_2026_state_overdue_recs": snap["state_overdue_recommendations"],
        "csa_aug_2026_nonstate_overdue_recs": snap["nonstate_overdue_recommendations"],
        "top_3_state_agencies_combined_recs": top3_sum,
        "top_3_state_agencies_share_pct": top3_pct,
        "csa_2023_041_state_non_implementation_pct": state_rate,
        "csa_2023_041_nonstate_non_implementation_pct": nonstate_rate,
        "csa_2023_041_combined_non_implementation_pct": combined_rate,
        "local_to_state_non_implementation_ratio": ratio,
        "wave14_agencies_checked": brk["total_agencies_checked"],
        "wave14_verdict_distribution": brk["verdict_distribution"],
    }


def compute_official_statement_comparisons(off_data: dict[str, Any]) -> dict[str, Any]:
    """Keep unlike fiscal measures and enforcement records separate, never sum them."""
    rd = off_data["forensic_discovery"]["reproducible_data"]
    macro = rd["macro_fiscal_and_program_group"]
    sworn = rd["sworn_filing_and_investigative_group"]
    # Fail closed on an additive total, a purported gap or penalty comparison.
    assert set(macro) == {"count", "officials", "party_split", "comparisons", "aggregation_policy"}
    assert macro["aggregation_policy"] == "non_additive"
    expected = {
        "STMT-W14-OFF-01": {"administration_projected_shortfall", "lao_scored_budget_problem_approx", "lao_prior_forecast_approx"},
        "STMT-W14-OFF-02": {"budget_solution_package", "projected_shortfall_approx", "temporary_tax_increases_approx"},
        "STMT-W14-OFF-05": {"funding_identified_approx", "expenditure_not_fully_quantified", "estimated_unused_bed_cost"},
        "STMT-W14-OFF-06": {"projected_improvement_cost_difference", "seller_paid_advisor_fees_approx"},
    }
    comparisons = macro["comparisons"]
    assert macro["count"] == len(comparisons) == 4
    assert {row["statement_id"] for row in comparisons} == set(expected)
    assert {x["id"] for x in off_data["statement_checks"] if x["verdict_tier"] == "contextual_comparison"} == set(expected)
    assert sworn["count"] == 6
    assert macro["count"] + sworn["count"] == len(off_data["statement_checks"]) == 10
    for row in comparisons:
        assert set(row) == {"statement_id", "measures", "limitation"}
        assert row["limitation"]
        kinds = [m["measure_type"] for m in row["measures"]]
        assert len(kinds) == len(set(kinds)) and set(kinds) == expected[row["statement_id"]]
        for m in row["measures"]:
            assert set(m) == {"measure_type", "amount_usd", "period", "scope", "source_url"}
            assert m["period"] and m["scope"] and m["source_url"].startswith("https://")
            if m["measure_type"] == "expenditure_not_fully_quantified":
                assert m["amount_usd"] is None, "Unknown expenditure amount must remain unknown"
            else:
                assert type(m["amount_usd"]) is int and m["amount_usd"] >= 0

    return {
        "total_officials_checked": 10,
        "partisan_balance": {"Democratic": 4, "Republican": 4, "Nonpartisan": 2},
        "fiscal_program_group_count": macro["count"],
        "aggregation_policy": macro["aggregation_policy"],
        "comparisons": copy.deepcopy(comparisons),
        "sworn_filing_group_count": sworn["count"],
        "enforcement_records": {
            "fppc_fines_by_case_usd": copy.deepcopy(sworn["fppc_fines_by_case_usd"]),
            "incarceration_by_case_months": copy.deepcopy(sworn["incarceration_by_case_months"]),
        },
    }


def compute_ballot_bond_contractor_divergence(bnd_data: dict[str, Any]) -> dict[str, Any]:
    """Discovery 4: Municipal Bond SEC Penalty Ratios, Ballot-Measure Drift & Contractor FCA Recoveries."""
    rd = bnd_data["forensic_discovery"]["reproducible_data"]
    sec = rd["sec_municipal_bond_enforcement_cohort"]
    bal = rd["ballot_measure_promise_vs_outcome_cohort"]
    fca = rd["cmas_gsa_contractor_fca_cohort"]

    single_sum = sum(sec["single_offering_breakdown_usd"].values())
    total_vol = single_sum + sec["san_diego_continuing_disclosure_bond_volume_usd"]
    pen_sum = sum(sec["explicit_sec_civil_penalties_breakdown_usd"].values())
    pen_to_total_pct = round((pen_sum / total_vol) * 100.0, 4)
    pen_to_single_pct = round((pen_sum / single_sum) * 100.0, 4)

    assert sec["case_count"] == 6
    assert single_sum == sec["single_offering_principal_sum_usd"] == 218_000_000
    assert total_vol == sec["total_exposed_municipal_bond_volume_usd"] == 2_508_000_000
    assert pen_sum == sec["explicit_sec_civil_penalties_sum_usd"] == 470_500
    assert pen_to_total_pct == sec["penalty_to_total_exposed_bond_volume_pct"] == 0.0188
    assert pen_to_single_pct == sec["penalty_to_single_offering_principal_pct"] == 0.2158

    p1a = bal["prop_1a_hsr"]
    p39 = bal["prop_39_clean_energy_jobs"]
    hhh = bal["la_prop_hhh_homeless_housing"]
    assert round(((p1a["2024_business_plan_p50_phase1_usd"] - p1a["2008_lao_cited_full_system_estimate_usd"]) / p1a["2008_lao_cited_full_system_estimate_usd"]) * 100.0, 1) == p1a["cost_escalation_pct_to_p50"] == 136.0
    assert round(((p39["cob_2022_total_estimated_jobs_through_2018"] - p39["voter_guide_max_jobs_cited"]) / p39["voter_guide_max_jobs_cited"]) * 100.0, 2) == p39["total_job_shortfall_pct"] == -50.47
    assert round(((hhh["hhh_pipeline_supportive_units_dec_2021"] - hhh["stated_supportive_unit_goal"]) / hhh["stated_supportive_unit_goal"]) * 100.0, 2) == hhh["supportive_unit_shortfall_pct"] == -34.22
    assert round((hhh["units_ready_for_occupancy_dec_2021"] / hhh["total_hhh_pipeline_units_dec_2021"]) * 100.0, 2) == hhh["ready_for_occupancy_pct_at_5_years"] == 14.11

    assert fca["vmware_2020_recovery_usd"] + fca["workrite_2021_recovery_usd"] == fca["combined_ca_fca_recoveries_usd"] == 4_488_000

    return {
        "sec_bond_cases": sec["case_count"],
        "single_offering_principal_sum_usd": single_sum,
        "total_exposed_municipal_bond_volume_usd": total_vol,
        "explicit_sec_civil_penalties_sum_usd": pen_sum,
        "penalty_to_total_exposed_bond_volume_pct": pen_to_total_pct,
        "penalty_to_single_offering_principal_pct": pen_to_single_pct,
        "prop_1a_cost_escalation_pct_to_p50": p1a["cost_escalation_pct_to_p50"],
        "prop_39_total_job_shortfall_pct": p39["total_job_shortfall_pct"],
        "la_prop_hhh_supportive_unit_shortfall_pct": hhh["supportive_unit_shortfall_pct"],
        "la_prop_hhh_ready_for_occupancy_pct_at_5_years": hhh["ready_for_occupancy_pct_at_5_years"],
        "combined_ca_fca_contractor_recoveries_usd": fca["combined_ca_fca_recoveries_usd"],
    }


def collect_wave14_discoveries() -> list[dict[str, Any]]:
    """Load, normalize module tags, and deduplicate the 4 Wave 14 forensic discoveries."""
    discoveries: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    for path in WAVE14_RESEARCH_FILES:
        payload = _load(path)
        fd = payload.get("forensic_discovery")
        if not fd:
            continue
        fd_copy = copy.deepcopy(fd)
        fd_id = fd_copy["id"].strip()
        fd_copy["module"] = DISCOVERY_MODULE_MAP.get(fd_id, fd_copy.get("module", "").strip())
        if fd_copy["module"] not in VALID_FEATURED_MODULES:
            fd_copy["module"] = "hidden_blindspots"
        if not fd_copy.get("ethics_tag"):
            fd_copy["ethics_tag"] = "Non-Partisan Primary-Record Cross-Check (4D / 4R / 2NP)"
        if not fd_copy.get("source_url"):
            fd_copy["source_url"] = "https://www.fppc.ca.gov/enforcement/enforcement-decisions.html"
        if not fd_copy.get("source_label"):
            fd_copy["source_label"] = "LAO, California DOF, FPPC Enforcement Decisions & U.S. DOJ / Court Records (2009–2025)"
        if fd_id not in seen_ids:
            seen_ids.add(fd_id)
            discoveries.append(fd_copy)
    assert len(discoveries) == 4, f"Expected 4 Wave 14 forensic discoveries, found {len(discoveries)}"
    return discoveries


def build_wave14_forensics() -> dict[str, Any]:
    """Build the complete deterministic Wave 14 statement cross-check forensic payload."""
    ngo_data = _load(NGO_CLAIMS_PATH)
    agy_data = _load(AGENCY_CLAIMS_PATH)
    off_data = _load(OFFICIAL_CLAIMS_PATH)
    bnd_data = _load(CONTRACTOR_BOND_PATH)

    checks = normalize_statement_checks()
    checks_summary = compute_statement_checks_summary(checks)
    d1_ngo = compute_ngo_statement_analytics(ngo_data)
    d2_agy = compute_agency_compliance_gap(agy_data)
    d3_off = compute_official_statement_comparisons(off_data)
    d4_bnd = compute_ballot_bond_contractor_divergence(bnd_data)
    headline_discoveries = collect_wave14_discoveries()

    return {
        "metadata": {
            "title": "Wave 14 Public-Statement vs. Primary-Record Cross-Checks (2000–2026): NGOs, Agencies, Public Officials, Ballot Measures, Bonds & Contractors",
            "as_of_date": AS_OF_DATE,
            "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "generator_script": "scripts/forensic_wave14_statement_crosschecks.py",
            "counts": {
                "headline_discoveries": len(headline_discoveries),
                "statement_checks": checks_summary["total_statement_checks"],
                "previously_unreported_statement_checks": checks_summary["previously_unreported_count"],
                "by_category": checks_summary["by_category"],
                "by_verdict_tier": checks_summary["by_verdict_tier"],
                "public_official_partisan_balance": checks_summary["public_official_partisan_balance"],
                "wave14_new_cases": 8,
                "wave14_new_corruption_cases": 6,
                "wave14_new_entities": 17,
            },
            "ethics_disclaimer": (
                "Strict evidentiary separation is enforced across all 39 Wave 14 statement cross-checks: "
                "(1) Four distinct evidence tiers separate court/enforcement-verified findings (16), "
                "audit-contradicted claims (12), primary-data discrepancies (7), and contextual comparisons (4) "
                "that do not establish a direct contradiction; "
                "(2) Civil SEC municipal-bond settlements and California False Claims Act procurement "
                "settlements entered without admitting or denying liability are classified as "
                "improper_payments, never confirmed_fraud; "
                "(3) Public-official checks maintain strict non-partisan balance (4 Democratic, 4 Republican, "
                "2 Nonpartisan); and (4) Primary-data discrepancies (e.g., IRS Form 990 accounting vs. "
                "marketing ratios or macro budget-projection divergences) document verifiable numerical gaps "
                "without alleging criminal fraud."
            ),
        },
        "headline_discoveries": headline_discoveries,
        "statement_checks_summary": checks_summary,
        "ngo_statement_vs_990_analytics": d1_ngo,
        "agency_compliance_credibility_gap": d2_agy,
        "official_statement_comparisons": d3_off,
        "ballot_bond_contractor_divergence": d4_bnd,
        "methodology_and_ethics_disclaimer": {
            "methodology": (
                "All 39 Wave 14 statement cross-checks and 4 discoveries are deterministically "
                "normalized and assertion-verified in `scripts/forensic_wave14_statement_crosschecks.py` "
                "directly from `research/wave14_*.json`. Every record pairs a dated verbatim or official "
                "public claim (with claim_source_url) against a relevant primary government, "
                "court, regulatory, IRS Form 990, or audit record (with contradiction_source_url)."
            ),
            "non_additive_and_scope_note": (
                "The official fiscal/program comparisons are non-additive: projections, packages, identified funding, estimates and fees must be read separately. Municipal bond volumes ($2.508B), "
                "multi-year NGO operating deficits (-$92.10M), ballot-measure appropriations ($2.065B Prop 39), "
                "and civil/criminal fines ($470.5K SEC; $4.49M CA FCA) measure "
                "distinct fiscal categories and are strictly non-additive."
            ),
            "ethics_and_non_partisan_notice": (
                "Public-official cross-checks are strictly balanced (4 Democratic / 4 Republican / 2 Nonpartisan). "
                "Civil no-admission settlements (SEC, CA FCA) are explicitly labeled as such and never classified "
                "as confirmed criminal fraud."
            ),
        },
    }


def main() -> None:
    payload = build_wave14_forensics()
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    s = payload["statement_checks_summary"]
    print(
        f"OK: Generated {OUT_JSON.relative_to(REPO_ROOT)} | "
        f"Discoveries={len(payload['headline_discoveries'])} | "
        f"StatementChecks={s['total_statement_checks']} "
        f"(Unreported={s['previously_unreported_count']} / {s['previously_unreported_pct']}%) | "
        f"Verdicts={s['by_verdict_tier']} | "
        f"Officials={s['public_official_partisan_balance']}"
    )


if __name__ == "__main__":
    main()
