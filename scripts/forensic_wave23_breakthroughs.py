#!/usr/bin/env python3
"""
Reproducible Forensic Wave 23 Original Unreported Breakthroughs Script (2000–2026):
Programmatically validates, applies all mandatory skeptic caveats, and assertion-verifies
all 22 skeptic-approved Wave 23 original unreported discoveries across four live
primary-record miners, strictly governed by research/wave23_skeptic_verdict.json:

  - 24 candidate hits audited by breakthrough-skeptic-23:
      * 4 CONFIRMED_UNREPORTED_BREAKTHROUGH (Our Global Humanity, Esperanza FFA,
        City of Merced, City of Richmond)
      * 18 CONFIRMED_WITH_CAVEAT
      * 2 REJECTED and STRICTLY EXCLUDED (already counted inside Wave 11 case
        ca-socal-independent-labs-87798-pcr-drug-stacking-2024; $9.58M double-count prevented):
          - w23-cms-02 (Second Bio Lab Clinical Laboratory, NPI 1194478867)
          - w23-cms-03 (Riverside Clinical Laboratory Inc, NPI 1033861935)
      * 22 approved for integration across 12 cases (0 confirmed_fraud)
      * 1 shared entity_id (`ent-w23-city-of-richmond`, EIN 94-6000403) linked to BOTH
        Track 3 (Zero Net Energy Alliance $250K sole-source contract) and Track 4 (FY25 FAC
        7th-year RHA Triple Disclaimer)
      * 0 HHS OIG LEIE exclusions and 0 DOJ/FCA charges across all 4 approved CMS providers

Mandatory Skeptic Caveats Enforced Programmatically (Board #372):
  1. STRICT EXCLUSION of rejected w23-cms-02 (Second Bio Lab Clinical Laboratory, NPI 1194478867)
     and w23-cms-03 (Riverside Clinical Laboratory Inc, NPI 1033861935) from all Wave 23 output,
     cases, entities, and timeline events.
  2. Shared Entity Hygiene: ONE shared `ent-w23-city-of-richmond` (EIN 94-6000403) linked to BOTH
     Track 3 and Track 4. Zero conflation of `ent-mission-merced` with `City of Merced` or
     `ent-montclair-palo-verde-cluster` with `Edward Azar, DPM`.
  3. CMS (w23-cms-01, 04, 05, 06): Strictly uncharged statistical anomalies (0 OIG LEIE, 0 DOJ/FCA);
     disclose `Riverside Medical Clinic Inc` (Edward Young, MD), `SCPMG` + Montclair-vs-Ontario
     address (`534 N Campus Ave, Ontario`) + `$1.23M` suppressed gap (Edward Azar, DPM), and
     15% YoY decline + 3-OR AAAHC ASC context (Norcal Anesthesia / Chico Surgical Affiliates).
  4. IRS XML (w23-irs-01..06): Formally disclosed on Schedule L (and board-approved where noted);
     frame as governance / Corp. Code § 5236 red flags, not proven fraud; distinguish CHCA's
     $6.02M Part X Line 22 loan TO charity from $185K Line 5 receivable, and Crestmont Loft's
     offsetting $30.3K Line 22 loan FROM officer.
  5. CA Open FI$Cal & Grants (6 approved): Never overstate statutory 501(c)(3) ineligibility —
     CEC EPIC/municipal contracts (Zero Net Energy Alliance), CAC vendor contracts (Studios4Students),
     and CDE NPS schools (EKO Multi Purpose Center, Ed. Code § 56366.1) allow taxable/for-profit
     operators; Our Global Humanity (83-2211129, $1.00M HCAI) is IRS-revoked + CA OAG Delinquent
     while still claiming 501(c)(3) status on its live website; Parent University is newly formed
     (May 2024 ruling; Dec. 2026 EO BMF shows $108,359 rev = 10.8x ratio vs. $65K TY24 = 18.0x,
     reimbursement-based grant); Root & Rebound has active IRS 501(c)(3) and OAG Delinquency is
     a curable state-filing defect.
  6. FAC Single Audits (6 approved): University of La Verne $9.87M is an 18-day excess-cash timing
     violation (disbursed to students, interest applied, Unmodified opinion), NOT missing/stolen
     funds; Scintillon Institute ~$900K is auditor-noted potential QC / unliquidated AP (Unmodified
     opinions), NOT formal Known QC; Loma Linda University management prepayment/timing caveat
     (Qualified ONLY on NTIA 11.028); City of Merced & City of Richmond $0 formal QC (Richmond
     disclaimer limited to RHA/BTA); Esperanza FFA $450K Adverse Title IV-E Known QC.

Generates:
  - src/data/forensic_wave23_output.json

Strict non-additive rule: Dollar figures across tracks and measure types (Medicare Part B
utilization, IRS Form 990 Schedule L disclosures/officer loans, Open FI$Cal cash, CA Grants Portal
commitments, SEFA expenditures, and FAC questioned costs) are NEVER summed into a single
composite total.
"""

from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
RESEARCH_DIR = REPO_ROOT / "research"
OUT_JSON = REPO_ROOT / "src" / "data" / "forensic_wave23_output.json"
AS_OF_DATE = "2026-12-26"

VERDICT_PATH = RESEARCH_DIR / "wave23_skeptic_verdict.json"
CMS_PATH = RESEARCH_DIR / "wave23_cms_amb_molpath_hits.json"
IRS_PATH = RESEARCH_DIR / "wave23_irs_xml_hits.json"
FISCAL_PATH = RESEARCH_DIR / "wave23_ca_fiscal_local_hits.json"
FAC_PATH = RESEARCH_DIR / "wave23_fac_hits.json"

REJECTED_IDS = frozenset({"w23-cms-02", "w23-cms-03"})


def _load(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _assert_hygiene_clean(obj: Any, label: str) -> None:
    """Guarantee zero shell artifacts, zero rejected Wave 23 entities, and zero forbidden overclaims."""
    serialized = json.dumps(obj, ensure_ascii=False)
    assert "/bin/bash" not in serialized, f"Shell artifact '/bin/bash' found in {label}"
    forbidden_patterns = (
        r"\(\,[0-9]{3}",
        r"\s\,[0-9]{3}",
        r"Second Bio Lab",
        r"1194478867",
        r"1285590687",
        r"Riverside Clinical Laboratory",
        r"1033861935",
        r"w23-cms-02",
        r"w23-cms-03",
        r"automatically\s+(?:rendered|disqualified)\s+[^.]{0,60}(?:ZNE|Zero Net Energy|Studios4Students|EKO)\s+[^.]{0,40}ineligible",
        r"missing\s+or\s+stolen\s+student\s+aid",
    )
    for pat in forbidden_patterns:
        assert not re.search(pat, serialized, re.IGNORECASE), (
            f"Forbidden/rejected/overclaiming pattern {pat!r} leaked into {label}"
        )


def compute_track1_cms_partb_outliers(
    cms_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 1: Live CMS Medicare Part B CY2024 Outliers (4 approved; 2 rejected strictly excluded)."""
    approved = [d for d in cms_data["discoveries"] if d["id"] not in REJECTED_IDS]
    assert len(approved) == 4
    by_id = {d["id"]: d for d in approved}

    for cid in ("w23-cms-01", "w23-cms-04", "w23-cms-05", "w23-cms-06"):
        assert cid in by_id
        assert verdicts_by_id[cid]["verdict"] == "CONFIRMED_WITH_CAVEAT"
    for rej in REJECTED_IDS:
        assert rej not in by_id
        assert verdicts_by_id[rej]["verdict"] == "REJECT"

    horizon = by_id["w23-cms-01"]
    young = by_id["w23-cms-04"]
    azar = by_id["w23-cms-05"]
    chico = by_id["w23-cms-06"]

    # Penny-exact verification against live CMS Part B CY2024/CY2023 Data APIs
    assert horizon["metrics"]["cy2024_total_part_b_paid_usd"] == 1_414_599.38
    assert horizon["metrics"]["cy2023_total_part_b_paid_usd"] == 455_588.07
    assert young["metrics"]["cy2024_total_part_b_paid_usd"] == 1_244_466.08
    assert young["metrics"]["cy2023_total_part_b_paid_usd"] == 445_208.87
    assert azar["metrics"]["cy2024_total_part_b_paid_usd"] == 2_027_308.50
    assert azar["metrics"]["cy2024_suppressed_lt11_bene_gap_usd"] == 1_231_415.71
    assert azar["metrics"]["cy2023_total_part_b_paid_usd"] == 731_874.16
    assert chico["metrics"]["cy2024_total_part_b_paid_usd"] == 4_411_945.37
    assert chico["metrics"]["cy2023_total_part_b_paid_usd"] == 5_187_887.75

    combined_part_b = round(sum(d["metrics"]["cy2024_total_part_b_paid_usd"] for d in approved), 2)
    assert combined_part_b == 9_098_319.33

    result = {
        "aggregation_policy": "non_additive",
        "approved_provider_count": 4,
        "rejected_and_excluded_count": 2,
        "oig_leie_exclusions_count": 0,
        "doj_or_fca_charges_count": 0,
        "combined_cy2024_part_b_approved4_usd": combined_part_b,
        "rejection_policy_note": (
            "Two independent-laboratory candidates ($9.58M combined CY2024 Part B) were rejected "
            "and strictly excluded from Wave 23 after adversarial overlap verification proved both "
            "were already counted by name, address, and exact dollar total inside existing Wave 11 "
            "case ca-socal-independent-labs-87798-pcr-drug-stacking-2024."
        ),
        "framing_caveat": (
            "All four approved providers document verifiable statistical billing outliers in official "
            "CMS Medicare Part B CY2022–CY2024 public datasets with full NPPES & CMS Revalidation "
            "group/clinic affiliation disclosure. All 4 have 0 HHS OIG LEIE exclusions and 0 DOJ/FCA "
            "criminal or civil charges; no allegation of fraud or unlawful conduct is made."
        ),
        "providers": [
            {
                "id": "w23-cms-01",
                "npi": "1548924574",
                "name": "HORIZON OC LLC",
                "city": "Orange",
                "address": "144 E Emerson Ave, Orange, CA 92865",
                "specialty": "Ambulance Service Provider",
                "nppes_entity_type": "NPI-2 Organization (enumerated 2021-10-26)",
                "cy2024_part_b_usd": 1_414_599.38,
                "cy2024_beneficiaries": 3106,
                "cy2024_services": 37080.3,
                "cy2023_part_b_usd": 455_588.07,
                "yoy_multiple": 3.10,
                "caveat_note": (
                    "Uncharged statistical Medicare Part B billing surge (0 OIG LEIE exclusions, "
                    "0 DOJ/FCA charges; one routine civil personal-injury tort suit unrelated to "
                    "Medicare billing). Rapid private-ambulance Part B growth can reflect legitimate "
                    "new hospital, SNF, or dialysis transport contracts."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w23-cms-04",
                "npi": "1447324850",
                "name": "Edward Young, MD",
                "city": "Tarzana",
                "address": "5204 Melvin Ave, Tarzana, CA 91356",
                "specialty": "Dermatology / Dermatopathology (207ND0900X)",
                "nppes_sole_proprietor": "YES",
                "group_affiliation": "Riverside Medical Clinic Inc (370 CMS Revalidation PAs)",
                "cy2024_part_b_usd": 1_244_466.08,
                "cy2024_beneficiaries": 593,
                "cy2024_services": 38721,
                "cy2023_part_b_usd": 445_208.87,
                "yoy_multiple": 2.80,
                "caveat_note": (
                    "Uncharged statistical cross-specialty electrodiagnostic billing anomaly (0 OIG "
                    "LEIE exclusions, 0 DOJ/FCA charges). Discloses CMS Medicare Revalidation group "
                    "reassignment to Riverside Medical Clinic Inc (370 PAs); cross-specialty EMG/NCS "
                    "billing under a Dermatology NPI may reflect multi-specialty group or supervisory "
                    "billing arrangements."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w23-cms-05",
                "npi": "1003291832",
                "org_npi": "1508310855",
                "name": "Edward Azar, DPM",
                "city": "Ontario (CY24 billing address: Montclair)",
                "cy2024_billing_address": "9675 Monte Vista Ave Ste D, Montclair, CA 91763",
                "current_nppes_address": "534 N Campus Ave, Ontario, CA 91764",
                "specialty": "Podiatrist — Foot & Ankle Surgery (213ES0103X)",
                "nppes_sole_proprietor": "YES",
                "group_affiliation": "Azar Foot & Ankle Specialist (1 PA) & Southern California Permanente Medical Group / SCPMG (5,604 PAs)",
                "cy2024_part_b_usd": 2_027_308.50,
                "cy2024_visible_lines_usd": 795_892.79,
                "cy2024_suppressed_lt11_gap_usd": 1_231_415.71,
                "cy2024_beneficiaries": 616,
                "cy2024_services": 10150,
                "cy2023_part_b_usd": 731_874.16,
                "yoy_multiple": 2.77,
                "caveat_note": (
                    "Uncharged statistical cross-specialty billing outlier (0 OIG LEIE exclusions, "
                    "0 DOJ/FCA charges). Notes both CMS CY2024 Montclair billing address (9675 Monte "
                    "Vista Ave Ste D — distinct from ent-montclair-palo-verde-cluster) and updated "
                    "live NPPES Ontario location (534 N Campus Ave, Ontario), discloses reassignments "
                    "to Azar Foot & Ankle Specialist and Southern California Permanente Medical Group "
                    "(SCPMG, 5,604 PAs), and discloses that $1,231,415.71 (60.7%) sits in CMS-suppressed "
                    "(<11 beneficiary) service lines."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w23-cms-06",
                "npi": "1306475645",
                "name": "Norcal Anesthesia and Pain Affiliates, Inc. (DBA Chico Surgical Affiliates)",
                "city": "Chico",
                "address": "615 W East Ave, Chico, CA 95926",
                "specialty": "Ambulatory Surgical Center — 3-OR AAAHC-Accredited Interventional Pain ASC",
                "nppes_entity_type": "NPI-2 Organization (enumerated 2020-04-08)",
                "cy2024_part_b_usd": 4_411_945.37,
                "cy2024_beneficiaries": 558,
                "cy2024_paid_per_beneficiary_usd": 7_906.71,
                "cy2024_services": 1944,
                "cy2023_part_b_usd": 5_187_887.75,
                "yoy_change_pct": -15.0,
                "caveat_note": (
                    "Uncharged statistical high-cost neurostimulator concentration outlier (0 OIG LEIE "
                    "exclusions, 0 DOJ/FCA charges). Total CY2024 Part B payments DECLINED 15.0% YoY "
                    "(from $5.19M in CY2023 to $4.41M in CY2024). Chico Surgical Affiliates is a "
                    "Medicare-certified, AAAHC-accredited 3-OR Ambulatory Surgical Center specializing "
                    "in interventional pain management, where high per-beneficiary ASC facility fees "
                    "for implantable neurostimulators are structurally expected."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
        ],
    }
    _assert_hygiene_clean(result, "track1_cms_partb_outliers")
    return result


def compute_track2_irs_xml(
    irs_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 2: Untapped 2024 & 2026 IRS TEOS Form 990 XML Archives (6 approved; 0 direction inversions)."""
    by_id = {d["id"]: d for d in irs_data["discoveries"]}
    assert len(by_id) == 6
    for cid in ("w23-irs-01", "w23-irs-02", "w23-irs-03", "w23-irs-04", "w23-irs-05", "w23-irs-06"):
        assert cid in by_id
        assert verdicts_by_id[cid]["verdict"] == "CONFIRMED_WITH_CAVEAT"

    assert by_id["w23-irs-01"]["headline_metric_usd"] == 1_130_000
    assert by_id["w23-irs-02"]["headline_metric_usd"] == 1_033_406
    assert by_id["w23-irs-03"]["headline_metric_usd"] == 547_425
    assert by_id["w23-irs-04"]["headline_metric_usd"] == 260_833
    assert by_id["w23-irs-05"]["headline_metric_usd"] == 249_784
    assert by_id["w23-irs-06"]["headline_metric_usd"] == 51_645

    result = {
        "aggregation_policy": "non_additive",
        "approved_count": 6,
        "part_x_direction_inversions": 0,
        "framing_caveat": (
            "All six California disclosures were formally reported on IRS Form 990 Schedule L (and "
            "board-approved where noted), with 0 Part X Line 5 vs. Line 22 direction inversions "
            "confirmed via raw XML HTTP Range verification. Framed strictly as nonprofit governance "
            "and California Corp. Code § 5236 oversight indicators, not proven fraud or adjudicated violations."
        ),
        "disclosures": [
            {
                "id": "w23-irs-01",
                "ein": "82-1948361",
                "org_name": "Community Health Centers of America",
                "city": "Salida",
                "tax_yr": "2025",
                "xml_object_id": "202643199349301254",
                "schedule_l_part_iv_usd": 1_130_000,
                "part_x_line5_receivable_from_related_usd": 185_470,
                "part_x_line22_loan_to_charity_usd": 6_018_876,
                "total_revenue_usd": 52_029_269,
                "operating_surplus_usd": 10_461_566,
                "caveat_note": (
                    "Formally disclosed on Schedule L, board-approved (BoardOrCommitteeApprovalInd=1), "
                    "and supported by written agreements (WrittenAgreementInd=1). Clearly distinguishes "
                    "the $6,018,876 Part X Line 22 operational loan TO the charity (liability owed by "
                    "CHCA) from the $185,470 Part X Line 5 receivable FROM the related party. Governance "
                    "indicator (missing whistleblower and document-retention policies despite $52.03M scale)."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w23-irs-02",
                "ein": "94-2742653",
                "org_name": "Mountain Valley Child and Family Services Inc.",
                "city": "Nevada City",
                "tax_yr": "2022 (FYE 2023-06-30)",
                "xml_object_id": "202420949349301027",
                "schedule_l_part_iv_usd": 1_033_406,
                "family_payroll_usd": 594_442,
                "related_party_leases_supplies_usd": 438_964,
                "gov_grants_usd": 8_944_131,
                "caveat_note": (
                    "All 12 family-employment and related-party lease transactions were formally "
                    "disclosed on Schedule L (4/4 independent board, COI=true). Long-operating rural "
                    "Nevada City STRTP with continued FYE 2024-06 operations ($11.24M rev, $3.69M net "
                    "assets); framed strictly as a governance/nepotism risk indicator, not proven fraud."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w23-irs-03",
                "ein": "91-2156504",
                "org_name": "DebtWave Credit Counseling Inc. (dba San Diego Financial Literacy Center)",
                "city": "Escondido",
                "tax_yr": "2023",
                "xml_object_id": "202411099349300216",
                "schedule_l_part_iv_usd": 547_425,
                "total_revenue_usd": 2_888_871,
                "net_assets_eoy_usd": 115_602,
                "caveat_note": (
                    "Formally disclosed on Schedule L ($547,425 IT consulting to Board Chairman's Triple "
                    "Three Inc = 18.95% of revenue and 4.74x net assets; 7/7 independent board, COI=true). "
                    "Fee-based 501(c)(3) credit-counseling org; Schedule L disclosure alone does not "
                    "establish above-FMV pricing or excess benefit."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w23-irs-04",
                "ein": "92-2808547",
                "org_name": "San Diego Made",
                "city": "San Diego",
                "tax_yr": "2025",
                "xml_object_id": "202622649349301232",
                "part_x_line5_loan_eoy_usd": 260_833,
                "part_x_line5_loan_boy_usd": 204_624,
                "part_x_line22_usd": 0,
                "written_agreement": False,
                "board_approved": True,
                "caveat_note": (
                    "Formally disclosed on Schedule L and reported as board-approved, though lacking a "
                    "written agreement (WrittenAgreementInd=0). Framed as an unwritten officer-affiliated "
                    "loan / California Corp. Code § 5236 governance red flag, not an adjudicated violation."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w23-irs-05",
                "ein": "84-3519874",
                "org_name": "Golden State Recuperative Care Inc.",
                "city": "Los Angeles",
                "tax_yr": "2025",
                "xml_object_id": "202602219349300155",
                "part_x_line5_loan_eoy_usd": 249_784,
                "part_x_line5_loan_boy_usd": 268_594,
                "part_x_line22_usd": 0,
                "gov_grants_usd": 1_840_448,
                "gov_grants_pct_of_rev": 99.999,
                "net_assets_eoy_usd": -589_954,
                "caveat_note": (
                    "Formally disclosed on Schedule L with reported board approval and written agreement "
                    "('LOAN AGAINST AMOUNT OWED' to CEO Ephrem Tilahun). Framed as a California Corp. "
                    "Code § 5236 officer-loan and solvency governance red flag at a 99.999%-government-"
                    "funded nonprofit with -$589,954 net assets, not a proven crime."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w23-irs-06",
                "ein": "45-2913797",
                "org_name": "Crestmont Loft",
                "city": "Bakersfield",
                "tax_yr": "2024 (FYE 2025-05-31)",
                "xml_object_id": "202600999349302100",
                "part_x_line5_loan_to_officer_usd": 51_645,
                "part_x_line22_offsetting_loan_from_officer_usd": 30_344,
                "gov_grants_usd": 1_237_603,
                "gov_grants_pct_of_rev": 91.73,
                "caveat_note": (
                    "Both officer loans were formally disclosed on Schedule L and reported as board-approved; "
                    "explicitly notes the offsetting $30,344 unwritten Part X Line 22 loan FROM Officer Dirk "
                    "Johnson TO the organization alongside the $51,645 unwritten Part X Line 5 loan TO Officer "
                    "Christie O'Neal. Framed as a California Corp. Code § 5236 governance red flag, not proven fraud."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
        ],
    }
    _assert_hygiene_clean(result, "track2_irs_xml")
    return result


def compute_track3_ca_fiscal_and_grants(
    fiscal_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 3: Live CA Open FI$Cal & Grants Portal × IRS Auto-Revocation & CA OAG (6 approved)."""
    by_id = {d["id"]: d for d in fiscal_data["discoveries"]}
    assert len(by_id) == 6

    zne = by_id["w23-fiscal-zero-net-energy-alliance-irs-revoked-cec-261m-post-rev-cash"]
    ogh = by_id["w23-fiscal-our-global-humanity-irs-revoked-oag-delinquent-hcai-1m-cash"]
    s4s = by_id["w23-fiscal-studios-4-students-irs-revoked-cac-203k-post-rev-cash"]
    eko = by_id["w23-fiscal-eko-multi-purpose-center-irs-revoked-cde-135k-post-rev-cash"]
    pu = by_id["w23-grants-fiscal-parent-university-fresno-oag-delinquent-cpuc-117m-capacity-gap"]
    rr = by_id["w23-fiscal-grants-root-and-rebound-oag-delinquent-bscc-cdcr-142m"]

    assert verdicts_by_id[ogh["id"]]["verdict"] == "CONFIRMED_UNREPORTED_BREAKTHROUGH"
    for cid in (zne["id"], s4s["id"], eko["id"], pu["id"], rr["id"]):
        assert verdicts_by_id[cid]["verdict"] == "CONFIRMED_WITH_CAVEAT"

    assert zne["amount_low_usd"] == 2_605_799.74
    assert zne["amount_high_usd"] == 7_457_129.05
    assert ogh["amount_low_usd"] == 1_000_000.0
    assert s4s["amount_low_usd"] == 202_545.9
    assert eko["amount_low_usd"] == 12_246.54
    assert eko["amount_high_usd"] == 134_890.3
    assert pu["amount_low_usd"] == 41_269.29
    assert pu["amount_high_usd"] == 1_174_434.0
    assert rr["amount_low_usd"] == 347_798.0
    assert rr["amount_high_usd"] == 1_423_220.0

    result = {
        "aggregation_policy": "non_additive",
        "grantee_records_verified": 6,
        "shared_entity_note": (
            "City of Richmond (EIN 94-6000403) is represented by ONE shared entity_id "
            "(`ent-w23-city-of-richmond`) linked to both Zero Net Energy Alliance's $250K "
            "sole-source lighting contract (Track 3) and the City's FY25 FAC 7th-year RHA "
            "Triple Disclaimer (Track 4)."
        ),
        "records": [
            {
                "id": ogh["id"],
                "entity_name": "Our Global Humanity, Inc.",
                "ein": "83-2211129",
                "ca_oag_ct_number": "CT0262632",
                "irs_auto_revocation_date": "2021-11-15",
                "post_revocation_hcai_cash_usd": 1_000_000.0,
                "mandatory_caveat": (
                    "IRS auto-revoked Nov. 15, 2021 (unreinstated; absent from Dec. 2026 EO BMF; 0 Form "
                    "990s) AND CA OAG Delinquent (CT0262632), yet received $1,000,000.00 in HCAI cash "
                    "($250K Dec. 2024 + $750K June 2025) while still claiming 501(c)(3) status on its live "
                    "website (ourglobalhumanity.org). No criminal fraud is alleged and Open FI$Cal does not "
                    "expose individual grant contract waivers."
                ),
                "verdict": "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            },
            {
                "id": zne["id"],
                "entity_name": "Zero Net Energy Alliance (DBA: ZNE Alliance)",
                "ein": "47-5562137",
                "irs_auto_revocation_date": "2025-11-15",
                "post_revocation_cec_cash_usd": 2_605_799.74,
                "multiyear_cec_cash_usd": 7_457_129.05,
                "city_of_richmond_sole_source_usd": 250_000.0,
                "mandatory_caveat": (
                    "CEC EPIC/clean-energy grants and municipal vendor contracts (including City of "
                    "Richmond's March 17, 2026 $250K sole-source lighting contract) frequently permit "
                    "for-profit or taxable entities; IRS 501(c)(3) auto-revocation does NOT establish "
                    "statutory ineligibility. Framed strictly as an unreinstated, non-filing revoked "
                    "501(c)(3) receiving $2.61M post-revocation state cash without public Form 990 transparency."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": s4s["id"],
                "entity_name": "Studios4Students (DBA: Studios 4 Students)",
                "ein": "84-3070745",
                "irs_auto_revocation_date": "2022-05-15",
                "post_revocation_cac_cash_usd": 202_545.90,
                "fy25_cac_cash_usd": 37_883.63,
                "mandatory_caveat": (
                    "Open FI$Cal does not separate California Arts Council grants from direct vendor "
                    "contracts (e.g., Arts in Corrections contracts that allow non-501(c)(3) vendors). "
                    "Do not assert statutory ineligibility without underlying CAC contracts; framed as "
                    "4 years of post-revocation state arts cash to an unreinstated, non-filing nonprofit."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": eko["id"],
                "entity_name": "EKO Multi Purpose Center, Inc.",
                "ein": "95-3419354",
                "irs_auto_revocation_date": "2026-01-15",
                "post_revocation_cde_cash_usd": 12_246.54,
                "fy22_25_cde_cash_usd": 134_890.30,
                "mandatory_caveat": (
                    "Under CA Education Code § 56366.1, CDE Non-Public School (NPS) certification is open "
                    "to both for-profit and nonprofit operators — IRS 501(c)(3) auto-revocation does NOT "
                    "disqualify an NPS from special-education tuition or general vendor payments. Headline "
                    "anchored to exact post-revocation CDE cash ($12,246.54) alongside FY22–FY25 context ($134,890.30)."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": pu["id"],
                "entity_name": "Parent University",
                "ein": "93-3905807",
                "ca_oag_ct_number": "CT0293467",
                "irs_ruling_month": "2024-05",
                "dec2026_bmf_revenue_usd": 108_359.0,
                "ty24_990_revenue_usd": 65_246.0,
                "cpuc_casf_award_usd": 1_174_434.0,
                "open_fiscal_disbursed_usd": 41_269.29,
                "mandatory_caveat": (
                    "Newly formed nonprofit (IRS 501(c)(3) ruling May 2024), explaining low TY2024 ($65,246, "
                    "18.0x ratio) revenue; Dec. 2026 IRS EO BMF already shows $108,359 revenue (10.8x ratio). "
                    "CPUC CASF grant is reimbursement-based ($41,269.29 or 3.5% disbursed) and IRS 501(c)(3) "
                    "is active; actionable defect is Dec. 2026 CA OAG Delinquent status (CT0293467)."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": rr["id"],
                "entity_name": "Root & Rebound",
                "ein": "46-3876220",
                "ca_oag_ct_number": "CT0201123",
                "irs_bmf_revenue_usd": 3_889_803.0,
                "cy25_26_bscc_net_cash_usd": 347_798.0,
                "fy23_25_bscc_cash_usd": 705_794.0,
                "cdcr_grant_award_usd": 717_426.0,
                "mandatory_caveat": (
                    "Maintains active IRS 501(c)(3) tax-exempt status ($3.89M annual revenue); CA OAG "
                    "Delinquency (CT0201123) is a curable administrative state-registry filing defect under "
                    "Gov. Code § 12586, NOT an allegation of fraud. Duplicate $55,227.00 BSCC payment on "
                    "2025-05-21 was reversed (-$55,227.00) in Open FI$Cal."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
        ],
    }
    _assert_hygiene_clean(result, "track3_ca_fiscal_and_grants")
    return result


def compute_track4_fac_single_audits(
    fac_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 4: Live GSA FAC FY2024–FY2025 Single Audits (6 approved: 3 Breakthrough, 3 Caveat)."""
    by_id = {d["id"]: d for d in fac_data["discoveries"]}
    assert len(by_id) == 6

    esp = by_id["w23-fac-esperanza-ffa-fy24-adverse-title-ive-450k-exec-settlement-qc"]
    mer = by_id["w23-fac-merced-fy25-dual-qualified-slfrf-home-23m-unvetted-contracts"]
    lav = by_id["w23-fac-la-verne-fy25-9-87m-title-iv-excess-cash-questioned-costs"]
    ric = by_id["w23-fac-richmond-fy25-7yr-triple-disclaimer-rha-31-9m-unaudited"]
    sci = by_id["w23-fac-scintillon-fy25-900k-unliquidated-nih-dod-indirect-drawdowns"]
    llu = by_id["w23-fac-loma-linda-univ-fy25-qualified-ntia-176k-broadband-qc"]

    for cid in (esp["id"], mer["id"], ric["id"]):
        assert verdicts_by_id[cid]["verdict"] == "CONFIRMED_UNREPORTED_BREAKTHROUGH"
    for cid in (lav["id"], sci["id"], llu["id"]):
        assert verdicts_by_id[cid]["verdict"] == "CONFIRMED_WITH_CAVEAT"

    assert esp["amount_low_usd"] == 450_000
    assert mer["amount_low_usd"] == 3_185_688
    assert mer["amount_high_usd"] == 23_361_562
    assert lav["amount_low_usd"] == 9_872_238
    assert lav["amount_high_usd"] == 10_662_472
    assert ric["amount_low_usd"] == 25_935_217
    assert ric["amount_high_usd"] == 31_879_403
    assert sci["amount_low_usd"] == 900_000
    assert llu["amount_low_usd"] == 176_003

    result = {
        "aggregation_policy": "non_additive",
        "single_audits_verified": 6,
        "audits": [
            {
                "id": esp["id"],
                "entity_name": "Esperanza Foster Family Agency, Inc.",
                "ein": "30-0710790",
                "uei": "E7E3GH3MD5H5",
                "report_id": "2024-12-GSAFAC-0000385046",
                "fac_accepted_date": "2025-10-09",
                "sefa_total_usd": 1_298_777,
                "known_questioned_costs_usd": 450_000,
                "caveat_note": (
                    "Adverse compliance opinion on Title IV-E Foster Care (ALN 93.658) with $450,000 "
                    "formal Known Questioned Costs (former-executive employment settlement charged to "
                    "foster care funds) + repeat board-oversight & CEO/COO credit-card MWs. GAAP opinion "
                    "was Unmodified, no criminal fraud is alleged, and final HHS/CDSS repayment demand is "
                    "not disclosed in the Single Audit."
                ),
                "verdict": "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            },
            {
                "id": mer["id"],
                "entity_name": "City of Merced",
                "ein": "94-6000371",
                "uei": "L6YVDNJHHSQ7",
                "report_id": "2025-06-GSAFAC-0000426650",
                "fac_accepted_date": "2026-08-25",
                "sefa_total_usd": 28_682_887,
                "unvetted_slfrf_contracts_usd": 23_361_562,
                "gross_sefa_misstatements_usd": 3_185_688,
                "federal_questioned_costs_usd": 0,
                "caveat_note": (
                    "Dual Qualified Compliance Opinions (SLFRF 21.027 & HOME 14.239), 100% failure across "
                    "$23.36M sampled SLFRF contracts, $3.19M gross SEFA misstatements, $7.67M fund-balance "
                    "restatement. Explicitly notes $0 formal auditor-quantified questioned costs (Davis-Bacon "
                    "QC could not be determined due to missing certified payrolls) and distinct from ent-mission-merced."
                ),
                "verdict": "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            },
            {
                "id": ric["id"],
                "entity_name": "City of Richmond",
                "ein": "94-6000403",
                "uei": "W856SVG77LP8",
                "report_id": "2025-06-GSAFAC-0000412627",
                "fac_accepted_date": "2026-04-01",
                "sefa_total_usd": 11_418_324,
                "unaudited_rha_assets_usd": 31_879_403,
                "unaudited_rha_net_position_usd": 25_935_217,
                "federal_questioned_costs_usd": 0,
                "caveat_note": (
                    "7th consecutive year of Triple Disclaimer of Opinion over $31.88M unaudited RHA assets "
                    "($25.94M net position) & 3 RHA component units ($416.61M BTA unauditable). Explicitly "
                    "states $0 City federal questioned costs and exact scope: Triple Disclaimer applies ONLY "
                    "to Business-Type Activities, RHA Enterprise Fund, and RHA's 3 component units — "
                    "Governmental Activities, General Fund, Port, Sewer, and $11.42M SEFA are Unmodified."
                ),
                "verdict": "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            },
            {
                "id": lav["id"],
                "entity_name": "University of La Verne",
                "ein": "95-1644026",
                "uei": "KGP6EXJ2DEM1",
                "report_id": "2025-06-GSAFAC-0000411024",
                "fac_accepted_date": "2026-03-26",
                "sefa_total_usd": 77_882_343,
                "known_questioned_costs_usd": 9_872_238,
                "drawdown_amount_usd": 10_662_472,
                "caveat_note": (
                    "CRITICAL CAVEAT: $9,872,238 Questioned Costs is an 18-day federal excess-cash TIMING "
                    "violation under 34 CFR 668.166(a), NOT missing or stolen funds. Full $10,662,472 "
                    "drawdown was disbursed to students 18 days after receipt, interest was calculated and "
                    "applied to the program, and Baker Tilly issued Unmodified GAAP and Unmodified federal "
                    "compliance opinions."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": sci["id"],
                "entity_name": "The Scintillon Institute",
                "ein": "45-4323888",
                "uei": "WAADZMTALN67",
                "report_id": "2025-12-GSAFAC-0000428335",
                "fac_accepted_date": "2026-09-29",
                "sefa_total_usd": 6_813_658,
                "potential_questioned_costs_usd": 900_000,
                "known_questioned_costs_usd": 0,
                "caveat_note": (
                    "CRITICAL CAVEAT: ~$900,000 is auditor-noted POTENTIAL questioned costs / unliquidated "
                    "Accounts Payable indirect-cost drawdowns from NIH/DoD R&D grants, NOT formal adjudicated "
                    "Known Questioned Costs. Leaf & Cole LLP issued Unmodified GAAP and Unmodified federal "
                    "compliance opinions and alleged no fraud or misappropriation."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": llu["id"],
                "entity_name": "Loma Linda University",
                "ein": "95-1816009",
                "uei": "SZAKFNU35ZX5",
                "report_id": "2025-06-GSAFAC-0000400414",
                "fac_accepted_date": "2026-03-24",
                "sefa_total_usd": 185_720_621,
                "known_questioned_costs_usd": 176_003,
                "caveat_note": (
                    "Qualified Compliance Opinion applies ONLY to NTIA ALN 11.028 (Connecting Minority "
                    "Communities Pilot Program, $176,003 formal Known QC by Ernst & Young LLP); GAAP and "
                    "all other major programs in LLU's $185.72M SEFA received Unmodified opinions. Management "
                    "prepayment/timing caveat: multi-year broadband service expenditure drawn down >30 days "
                    "before full vendor disbursement and misreported on FFR; full prepayment completed before "
                    "Jan. 14, 2026 grant end date; no fraud alleged."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
        ],
    }
    _assert_hygiene_clean(result, "track4_fac_single_audits")
    return result


def build_wave23_headline_discoveries() -> list[dict[str, Any]]:
    """Build 4 featured Wave 23 forensic discoveries (bringing featured total 103 -> 107)."""
    discoveries = [
        {
            "id": "fd-wave23-cms-partb-ambulance-emg-and-pain-asc-outliers",
            "module": "hidden_blindspots",
            "kicker": "Wave 23 · CMS Medicare Part B CY2024 Ambulance, Cross-Specialty EMG & Pain ASC Outliers (4 Approved NPIs)",
            "stat_display": "$9.10M CY24 Part B (4 NPIs) · $1.23M Suppressed (Azar) · -15.0% YoY (Chico ASC)",
            "title": "CMS Part B CY2024 Outliers: Horizon OC Ambulance (3.1x Surge), Dermatology & Podiatry EMG Outliers (Young & Azar / $1.23M Suppressed) & Chico Surgical Affiliates Pain ASC (-15% YoY)",
            "summary": (
                "Live mining of CMS Medicare Part B CY2022–CY2024 APIs, NPPES v2.1, CMS Medicare Revalidation, and "
                "HHS OIG LEIE (0 exclusions, 0 DOJ/FCA charges; 2 lab candidates rejected and strictly excluded after "
                "adversarial dedup proved Wave 11 coverage) surfaced 4 uncharged statistical billing outliers with "
                "full clinic/group context: (1) Orange private ambulance provider Horizon OC LLC (NPI 1548924574) "
                "surged 3.10x YoY to $1,414,599.38 across 3,106 benes (may reflect new hospital/SNF/dialysis "
                "contracts); (2) Tarzana dermatologist Dr. Edward Young, MD (NPI 1447324850; CMS Revalidation group "
                "reassignment to Riverside Medical Clinic Inc, 370 PAs) rose 2.80x YoY to $1,244,466.08 led by EMG/NCS "
                "(95886/95911); (3) podiatrist Dr. Edward Azar, DPM (NPI 1003291832; CY24 Montclair address 9675 "
                "Monte Vista Ave Ste D, current NPPES 534 N Campus Ave, Ontario; reassignments to Azar Foot & Ankle "
                "Specialist and Southern California Permanente Medical Group / SCPMG, 5,604 PAs) rose 2.77x to "
                "$2,027,308.50 with $1,231,415.71 (60.7%) in <11-bene suppressed lines; and (4) Chico Surgical "
                "Affiliates / Norcal Anesthesia and Pain Affiliates, Inc. (NPI 1306475645; Medicare-certified, "
                "AAAHC-accredited 3-OR interventional pain ASC) billed $4,411,945.37 ($7,907/bene), DOWN 15.0% YoY "
                "from $5.19M. Strictly non-additive; no fraud alleged."
            ),
            "ethics_tag": "Strictly Non-Additive · 0 OIG LEIE Exclusions · 0 DOJ/FCA Charges (2 Wave 11 Overlaps Excluded)",
            "source_url": "https://data.cms.gov/provider-summary-by-type-of-service/medicare-physician-other-practitioners",
            "source_label": "CMS Part B CY22–CY24 APIs, NPPES v2.1, CMS Revalidation & HHS OIG LEIE",
        },
        {
            "id": "fd-wave23-irs-xml-schedule-l-and-partx-officer-loans",
            "module": "nonprofit_990",
            "kicker": "Wave 23 · Untapped 2024 & 2026 IRS TEOS Form 990 XMLs (6 Verified Schedule L & Part X Disclosures)",
            "stat_display": "$1.13M CHCA · $1.03M Mountain Valley · $547K DebtWave · 3 Part-X-Verified Officer Loans",
            "title": "IRS 990 XMLs (0 Direction Inversions): Three Disclosed Schedule L Related-Party Outliers & Three Part-X-Verified Officer Loans (San Diego Made, Golden State Recuperative, Crestmont Loft)",
            "summary": (
                "Raw HTTP-Range XML verification across untapped 2024 and 2026 IRS TEOS archives confirmed 6 "
                "previously unreported California Form 990 governance indicators with ZERO Part X Line 5 vs. Line 22 "
                "direction inversions (all formally disclosed on Schedule L and board-approved where noted; framed "
                "as governance / California Corp. Code § 5236 red flags, not proven fraud): (1) Community Health "
                "Centers of America (EIN 82-1948361; $52.03M rev, missing whistleblower/doc-retention policies) "
                "disclosed $1,130,000 Schedule L Part IV plus a $185,470 Part X Line 5 receivable FROM related party "
                "distinct from its $6,018,876 Part X Line 22 operational loan TO the charity; (2) Mountain Valley "
                "Child & Family Services (EIN 94-2742653; rural Nevada City STRTP) disclosed $1,033,406 across 12 "
                "family payroll/lease transactions; (3) fee-based DebtWave Credit Counseling (EIN 91-2156504) paid "
                "$547,425 (18.95% of rev; 4.74x net assets) to Board Chairman's IT firm; (4) San Diego Made (EIN "
                "92-2808547) held a $260,833 Part X Line 5 unwritten officer-affiliated loan; (5) 99.999%-gov-funded "
                "Golden State Recuperative Care (EIN 84-3519874; -$590K net assets) held a $249,784 Part X Line 5 "
                "written loan to CEO Ephrem Tilahun; and (6) 91.7%-gov-funded Crestmont Loft (EIN 45-2913797) held "
                "a $51,645 unwritten Part X Line 5 loan to Officer Christie O'Neal alongside an offsetting $30,344 "
                "Part X Line 22 loan FROM Officer Dirk Johnson. Strictly non-additive."
            ),
            "ethics_tag": "Strictly Non-Additive · Raw 2024 & 2026 IRS TEOS XML Verified (0 Part X Direction Inversions)",
            "source_url": "https://apps.irs.gov/pub/epostcard/990/xml/2026/2026_TEOS_XML_11B.zip",
            "source_label": "IRS 2024 & 2026 TEOS Form 990 XMLs & ProPublica Nonprofit Explorer",
        },
        {
            "id": "fd-wave23-ca-fiscal-grants-revoked-and-oag-delinquent",
            "module": "payroll_it",
            "kicker": "Wave 23 · Live CA Open FI$Cal & Grants Portal × IRS Auto-Revocation & CA OAG (6 Grantees)",
            "stat_display": "$1.00M HCAI (Revoked+Delinquent) · $2.61M CEC · $203K CAC · $41K/$1.17M CPUC · $348K BSCC",
            "title": "CA Open FI$Cal & Grants Portal Screening Gaps: Our Global Humanity ($1.00M HCAI While Revoked & OAG-Delinquent), ZNE Alliance ($2.61M CEC + $250K Richmond), Studios4Students, EKO & Two OAG-Delinquent Grantees",
            "summary": (
                "Cross-matching live California Open FI$Cal (FY22–FY26) and California Grants Portal against the "
                "Dec. 2026 IRS Auto-Revocation List, IRS EO BMF, and CA OAG Registry surfaced 6 unreported state "
                "oversight gaps with full statutory caveats: (1) Our Global Humanity, Inc. (EIN 83-2211129, Lawndale; "
                "IRS auto-revoked Nov. 2021, unreinstated, 0 Form 990s, AND CA OAG Delinquent CT0262632) received "
                "$1,000,000.00 in HCAI cash (>3 years post-revocation) while still claiming 501(c)(3) status on its "
                "live website; (2) Zero Net Energy Alliance (EIN 47-5562137; revoked Nov. 2025) received $2,605,799.74 "
                "post-revocation CEC cash + a $250K City of Richmond sole-source contract (CEC EPIC/municipal contracts "
                "allow taxable/for-profit operators — 990 transparency gap, not statutory ineligibility); (3) "
                "Studios4Students (EIN 84-3070745; revoked May 2022) received $202,545.90 post-revocation CAC cash "
                "(Open FI$Cal does not separate CAC grants from vendor contracts); (4) EKO Multi Purpose Center (EIN "
                "95-3419354; revoked Jan. 2026) received $12,246.54 post-revocation CDE cash (Ed. Code § 56366.1 "
                "permits for-profit NPS schools); (5) newly formed Parent University (May 2024 ruling; Dec. 2026 EO "
                "BMF $108,359 rev = 10.8x vs. $65K TY24 = 18.0x; reimbursement-based $1.17M CPUC CASF with $41,269.29 "
                "disbursed) is CA OAG Delinquent; and (6) Root & Rebound (active IRS 501(c)(3), $3.89M rev) has a "
                "curable CA OAG Delinquency overlapping $347,798 CY25–26 BSCC cash + $717K CDCR grant. Strictly non-additive."
            ),
            "ethics_tag": "Strictly Non-Additive · Live Open FI$Cal + IRS Auto-Revocation + CA OAG (Statutory Caveats Intact)",
            "source_url": "https://open.fiscal.ca.gov/dept_vendor_transaction.html",
            "source_label": "CA Open FI$Cal, CA Grants Portal, Dec. 2026 IRS Auto-Revocation & CA OAG Registry",
        },
        {
            "id": "fd-wave23-fac-fy24-fy25-single-audit-breakthroughs",
            "module": "hidden_blindspots",
            "kicker": "Wave 23 · Live GSA FAC FY2024–FY2025 Single Audits (6 Verified PDFs; 0 FY26 Cures)",
            "stat_display": "$450K Esperanza Adverse · $23.36M Merced SLFRF · 7-Yr Richmond Disclaimer · $9.87M La Verne Timing QC",
            "title": "GSA FAC FY24–FY25 Single Audits: Esperanza FFA Adverse Title IV-E ($450K Known QC), City of Merced Dual Qualified ($23.36M SLFRF), Richmond 7-Yr RHA Disclaimer ($31.88M) & Three University/Research Cash-Mgmt Audits",
            "summary": (
                "Verbatim PDF verification of 6 unreported California GSA FAC Single Audits (all HTTP 200 verified; "
                "0 FY26 cures; 0 prior press) surfaced: (1) Esperanza Foster Family Agency (Fresno; FY24) logged an "
                "Adverse Compliance Opinion on Title IV-E Foster Care with $450,000 formal Known Questioned Costs "
                "(former-executive settlement charged to foster care funds; Unmodified GAAP); (2) City of Merced "
                "(FY25; distinct from Mission Merced) logged Dual Qualified Compliance Opinions (SLFRF & HOME), 100% "
                "failure on $23.36M sampled SLFRF contracts, and $3.19M SEFA misstatements ($0 formal QC); (3) City "
                "of Richmond (FY25; shared entity with ZNE Alliance) hit its 7th consecutive Triple Disclaimer over "
                "$31.88M unaudited RHA assets (limited strictly to RHA/BTA; $0 City federal QC; General Fund & $11.42M "
                "SEFA Unmodified); (4) University of La Verne (FY25) logged $9,872,238 Questioned Costs for an 18-day "
                "Title IV excess-cash TIMING violation (disbursed to students, interest applied, Unmodified opinions — "
                "NOT missing/stolen funds); (5) Scintillon Institute (FY25) logged Material Weakness 2025-001 citing "
                "~$900K in unliquidated AP indirect drawdowns (auditor-noted POTENTIAL QC, Unmodified opinions); and "
                "(6) Loma Linda University (FY25) logged a Qualified Opinion ONLY on NTIA 11.028 with $176,003 Known "
                "QC (management prepayment/timing caveat; GAAP & rest of $185.72M SEFA Unmodified). Strictly non-additive."
            ),
            "ethics_tag": "Strictly Non-Additive · Live GSA FAC Primary PDFs Verified (0 FY26 Cures, Scope Caveats Intact)",
            "source_url": "https://app.fac.gov/dissemination/summary/2024-12-GSAFAC-0000385046",
            "source_label": "GSA Federal Audit Clearinghouse (app.fac.gov) FY2024–FY2025 Single Audit PDFs",
        },
    ]
    assert len(discoveries) == 4
    _assert_hygiene_clean(discoveries, "wave23_headline_discoveries")
    return discoveries


def build_wave23_cases() -> list[dict[str, Any]]:
    """Build 12 skeptic-approved Wave 23 audited cases (strictly improper_payments or unverified_spending; 0 confirmed_fraud)."""
    cases: list[dict[str, Any]] = [
        # 1. CMS Track A: Horizon OC Ambulance (3.1x Surge) & Chico Surgical Affiliates Pain ASC (-15% YoY)
        {
            "id": "w23-cms-partb-ambulance-and-pain-asc-outliers-horizon-oc-chico-surgical-2022-2024",
            "title": "CMS Part B CY2024 Facility Outliers: Horizon OC Ambulance ($1.41M, 3.1x YoY Surge) & Chico Surgical Affiliates 3-OR Pain ASC ($4.41M Neurostimulators, Down 15% YoY)",
            "short_title": "Horizon OC ($1.41M) & Chico Surgical ASC ($4.41M, -15% YoY)",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Uncharged Statistical Medicare Part B Outliers (0 OIG LEIE Exclusions / 0 DOJ or FCA Charges)",
            "agency": "CMS Medicare Part B (CY2022–CY2024) — Horizon OC LLC & Norcal Anesthesia and Pain Affiliates, Inc.",
            "amount_low_usd": 1_414_599,
            "amount_high_usd": 5_826_545,
            "amount_display": "$1.41M Horizon OC · $4.41M Chico ASC (-15% YoY)",
            "amount_basis": (
                "Low bound = Horizon OC LLC CY2024 Medicare Part B payments ($1,414,599.38; 3.10x CY2023 "
                "$455,588.07); High bound = combined CY2024 Part B payments across Horizon OC LLC ($1,414,599.38) "
                "and Norcal Anesthesia and Pain Affiliates, Inc. DBA Chico Surgical Affiliates ($4,411,945.37, "
                "down 15.0% YoY from $5,187,887.75). Strictly non-additive across providers."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2022–2024",
            "era": "2018–2026",
            "region": "Orange & Butte Counties (Orange & Chico)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive uncharged statistical Medicare Part B outliers (0 HHS OIG LEIE "
                "exclusions, 0 DOJ/FCA charges, no allegation of fraud or unlawful conduct). Mandatory "
                "caveats: (1) Horizon OC LLC rapid ambulance growth can reflect legitimate new hospital, "
                "SNF, or dialysis transport contracts (one routine civil personal-injury tort suit is "
                "unrelated to Medicare billing); (2) Chico Surgical Affiliates (Norcal Anesthesia and Pain "
                "Affiliates, Inc.) is a Medicare-certified, AAAHC-accredited 3-OR Ambulatory Surgical "
                "Center specializing in interventional pain management where high per-beneficiary ASC "
                "implantable neurostimulator fees are structurally expected, and its CY2024 Part B total "
                "DECLINED 15.0% YoY from $5.19M to $4.41M."
            ),
            "summary": (
                "Live cross-referencing of CMS Medicare Part B CY2022–CY2024 Data APIs, NPPES v2.1, and "
                "HHS OIG LEIE (0 exclusions, 0 DOJ/FCA actions) documents two previously unreported "
                "California Medicare Part B facility billing outliers: (1) Orange private ambulance provider "
                "Horizon OC LLC (NPI 1548924574; 144 E Emerson Ave, Orange, CA 92865; enumerated Oct. 26, "
                "2021) surged 3.10x YoY from $455,588.07 in CY2023 to $1,414,599.38 in CY2024 across 3,106 "
                "beneficiaries and 37,080.3 services (led by A0429 $652,256.81, A0428 $466,894.58, A0425 "
                "$209,670.51, and A0427 $83,105.02), which can reflect new hospital, SNF, or dialysis "
                "transport contracts; and (2) Norcal Anesthesia and Pain Affiliates, Inc. (DBA Chico "
                "Surgical Affiliates, NPI 1306475645; 615 W East Ave, Chico, CA 95926; Medicare-certified, "
                "AAAHC-accredited 3-OR Ambulatory Surgical Center specializing in interventional pain "
                "management) recorded $4,411,945.37 across 558 beneficiaries ($7,906.71/bene) in implantable "
                "neurostimulator facility fees (63685 $1.18M, 64555 $828K, 63650 $612K, 64590 $544K, 27279 "
                "$277K) — notably DECLINING 15.0% YoY from $5,187,887.75 in CY2023. Framed strictly as "
                "uncharged statistical utilization outliers."
            ),
            "where_money_went": [
                {
                    "entity": "Horizon OC LLC (NPI 1548924574)",
                    "role": "Orange Private Ambulance Provider (0 OIG Exclusions / 0 DOJ Charges)",
                    "amount_note": "$1,414,599.38 CY24 Part B (3.10x YoY vs. $455.6K CY23; 3,106 benes; 37,080.3 services).",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "Norcal Anesthesia and Pain Affiliates, Inc. / Chico Surgical Affiliates (NPI 1306475645)",
                    "role": "Medicare-Certified, AAAHC-Accredited 3-OR Interventional Pain ASC (0 OIG / 0 DOJ)",
                    "amount_note": "$4,411,945.37 CY24 Part B ($7,906.71/bene; 558 benes; DOWN 15.0% YoY from $5.19M CY23).",
                    "entity_type": "Healthcare Provider",
                },
            ],
            "oversight_findings": [
                "Live CMS Part B CY2022–CY2024 Data APIs verified every dollar and service line to $0.00 variance.",
                "Live HHS OIG LEIE check confirmed 0 exclusions and 0 DOJ/FCA actions for both organizations.",
                "Chico Surgical Affiliates 15.0% YoY decline and 3-OR AAAHC-accredited ASC status explicitly disclosed.",
            ],
            "agency_response": "No public enforcement action or OIG LEIE exclusion as of Dec. 26, 2026; public CMS utilization data.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "CMS Medicare Part B Physician & Other Practitioners API (CY 2022–2024)",
                    "url": "https://data.cms.gov/provider-summary-by-type-of-service/medicare-physician-other-practitioners",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-26",
                },
                {
                    "title": "CMS NPPES NPI Registry API v2.1 (NPIs 1548924574 & 1306475645)",
                    "url": "https://npiregistry.cms.hhs.gov/api/?version=2.1&number=1548924574",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-26",
                },
            ],
        },
        # 2. CMS Track B: Cross-Specialty EMG/NCS Outliers (Edward Young, MD & Edward Azar, DPM)
        {
            "id": "w23-cms-partb-cross-specialty-emg-outliers-young-azar-2022-2024",
            "title": "CMS Part B CY2024 Cross-Specialty EMG Outliers: Dr. Edward Young, MD ($1.24M Dermatology EMG; Riverside Medical Clinic) & Dr. Edward Azar, DPM ($2.03M Podiatry / $1.23M Suppressed; SCPMG)",
            "short_title": "Young, MD ($1.24M) & Azar, DPM ($2.03M / $1.23M Suppressed)",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Uncharged Cross-Specialty Statistical Billing Outliers (0 OIG LEIE / 0 DOJ or FCA Charges)",
            "agency": "CMS Medicare Part B (CY2022–CY2024) — Riverside Medical Clinic Inc & SCPMG Reassignments Disclosed",
            "amount_low_usd": 1_231_416,
            "amount_high_usd": 3_271_775,
            "amount_display": "$3.27M CY24 Part B ($1.23M Suppressed)",
            "amount_basis": (
                "Low bound = Dr. Edward Azar, DPM's CY2024 CMS <11-beneficiary suppressed service-line gap "
                "($1,231,415.71, or 60.7% of $2,027,308.50); High bound = combined CY2024 Medicare Part B "
                "payments across Dr. Edward Young, MD ($1,244,466.08) and Dr. Edward Azar, DPM ($2,027,308.50). "
                "Strictly non-additive across practitioners."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2022–2024",
            "era": "2018–2026",
            "region": "Los Angeles & San Bernardino Counties (Tarzana, Montclair & Ontario)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive uncharged statistical cross-specialty billing anomalies (0 HHS OIG "
                "LEIE exclusions, 0 DOJ/FCA charges, no allegation of fraud or unlawful conduct). Mandatory "
                "disclosures: (1) Dr. Edward Young, MD (NPI 1447324850, Sole Proprietor = YES) holds a CMS "
                "Medicare Revalidation group reassignment to Riverside Medical Clinic Inc (370 PAs), so "
                "cross-specialty EMG/NCS billing under a Dermatology NPI may reflect multi-specialty group "
                "or supervisory billing arrangements; (2) Dr. Edward Azar, DPM (NPI 1003291832 / Org NPI "
                "1508310855, Sole Proprietor = YES) billed from 9675 Monte Vista Ave Ste D, Montclair in "
                "CY2024 (distinct from ent-montclair-palo-verde-cluster) with updated live NPPES location "
                "534 N Campus Ave, Ontario, CA 91764, holds CMS Revalidation reassignments to Azar Foot & "
                "Ankle Specialist (1 PA) and Southern California Permanente Medical Group (SCPMG, 5,604 PAs), "
                "and $1,231,415.71 (60.7%) sits in CMS-suppressed (<11 beneficiary) service lines."
            ),
            "summary": (
                "Live CMS Medicare Part B CY2022–CY2024 Data APIs, NPPES v2.1, CMS Revalidation, and HHS "
                "OIG LEIE (0 exclusions, 0 DOJ/FCA actions) identify two previously unreported California "
                "cross-specialty electrodiagnostic (EMG/NCS) statistical billing outliers: (1) Tarzana "
                "dermatologist Dr. Edward Young, MD (NPI 1447324850; Dermatology/Dermatopathology "
                "207ND0900X; Sole Proprietor = YES; 5204 Melvin Ave, Tarzana; CMS Revalidation group "
                "reassignment to Riverside Medical Clinic Inc with 370 PAs) rose 2.80x YoY from $445,208.87 "
                "to $1,244,466.08 across 593 beneficiaries and 38,721 services, led by 95886 Needle EMG "
                "($167,095.09), 95911 NCS ($120,166.08), 93880 Carotid Duplex ($115,155.80), 99213 "
                "($110,213.61), and 95925 ($104,562.33); and (2) podiatrist Dr. Edward Azar, DPM (NPI "
                "1003291832; Org NPI 1508310855; Foot & Ankle Surgery 213ES0103X; Sole Proprietor = YES; "
                "CMS CY2024 address 9675 Monte Vista Ave Ste D, Montclair — distinct from "
                "ent-montclair-palo-verde-cluster — and current live NPPES address 534 N Campus Ave, "
                "Ontario, CA 91764; reassignments to Azar Foot & Ankle Specialist and Southern California "
                "Permanente Medical Group / SCPMG with 5,604 PAs) rose 2.77x YoY from $731,874.16 to "
                "$2,027,308.50 across 616 beneficiaries ($795,892.79 visible lines led by 95912 $108,694.17, "
                "93925 $103,359.07, 95886 $101,054.63, plus $1,231,415.71 or 60.7% in CMS <11-beneficiary "
                "suppressed lines). Framed strictly as uncharged statistical anomalies."
            ),
            "where_money_went": [
                {
                    "entity": "Edward Young, MD (NPI 1447324850; Riverside Medical Clinic Inc Reassignment)",
                    "role": "Dermatologist with Riverside Medical Clinic Inc (370 PAs) Affiliation (0 OIG / 0 DOJ)",
                    "amount_note": "$1,244,466.08 CY24 Part B (2.80x YoY; 593 benes; 95886 EMG $167K, 95911 NCS $120K).",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "Edward Azar, DPM (NPI 1003291832 / 1508310855; Azar Foot & Ankle & SCPMG)",
                    "role": "Podiatrist (534 N Campus Ave, Ontario; SCPMG 5,604 PAs; 0 OIG / 0 DOJ)",
                    "amount_note": "$2,027,308.50 CY24 Part B (2.77x YoY; $795.9K visible + $1,231,415.71 [60.7%] suppressed gap).",
                    "entity_type": "Healthcare Provider",
                },
            ],
            "oversight_findings": [
                "Live CMS Part B CY2022–CY2024 Data APIs verified all totals and Azar's $1,231,415.71 suppressed gap to $0.00 variance.",
                "Live HHS OIG LEIE check confirmed 0 exclusions and 0 DOJ/FCA actions for both clinicians.",
                "CMS Revalidation group affiliations (Riverside Medical Clinic Inc & SCPMG) and Ontario-vs-Montclair addresses disclosed.",
            ],
            "agency_response": "No public enforcement action or OIG LEIE exclusion as of Dec. 26, 2026; public CMS utilization data.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "CMS Medicare Part B Physician & Other Practitioners API (CY 2022–2024)",
                    "url": "https://data.cms.gov/provider-summary-by-type-of-service/medicare-physician-other-practitioners",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-26",
                },
                {
                    "title": "CMS NPPES NPI Registry API v2.1 (NPIs 1447324850 & 1003291832)",
                    "url": "https://npiregistry.cms.hhs.gov/api/?version=2.1&number=1003291832",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-26",
                },
            ],
        },
        # 3. IRS Track A: Disclosed Schedule L Part IV Related-Party Outliers (CHCA, Mountain Valley, DebtWave)
        {
            "id": "w23-irs-xml-schedule-l-related-party-chca-mountain-valley-debtwave-2022-2025",
            "title": "IRS 990 XML Schedule L Governance Outliers: Community Health Centers of America ($1.13M; $6.02M Line 22 Loan TO Charity), Mountain Valley ($1.03M / 12 Family Deals) & DebtWave ($547K / 4.74x Net Assets)",
            "short_title": "CHCA ($1.13M), Mountain Valley ($1.03M) & DebtWave ($547K)",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Formally Disclosed IRS Form 990 Schedule L Governance Indicators (Not Proven Fraud)",
            "agency": "IRS Form 990 TEOS XMLs (2024_TEOS_XML_04A & 2026_TEOS_XML_11B) — CHCA, Mountain Valley & DebtWave",
            "amount_low_usd": 547_425,
            "amount_high_usd": 1_130_000,
            "amount_display": "$1.13M CHCA · $1.03M Mtn Valley · $547K DebtWave",
            "amount_basis": (
                "Low bound = DebtWave Credit Counseling Inc. TY2023 Schedule L Part IV IT consulting fee "
                "($547,425); High bound = Community Health Centers of America TY2025 Schedule L Part IV "
                "related-party leases & legal fees ($1,130,000), alongside Mountain Valley Child & Family "
                "Services TY2022 Schedule L Part IV ($1,033,406). Strictly non-additive across nonprofits."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2022–2025",
            "era": "2018–2026",
            "region": "Stanislaus, Nevada & San Diego Counties (Salida, Nevada City & Escondido)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive raw IRS Form 990 XML disclosures. Mandatory caveats: All three "
                "nonprofits formally disclosed these transactions on Form 990 Schedule L (and CHCA's "
                "leases/loans were board-approved with written agreements); framed strictly as nonprofit "
                "governance and self-dealing oversight red flags, NOT proven fraud or IRS penalties. "
                "Explicitly distinguishes CHCA's $6,018,876 Part X Line 22 operational loan TO the charity "
                "(liability owed by CHCA) from its $185,470 Part X Line 5 receivable FROM the related "
                "party; notes Mountain Valley is a long-operating rural Nevada City STRTP ($11.24M FYE "
                "2024-06 rev, $3.69M net assets) and DebtWave is a fee-based 501(c)(3) credit counselor."
            ),
            "summary": (
                "Raw HTTP-Range XML verification of untapped 2024 and 2026 IRS TEOS Form 990 archives "
                "surfaced three previously unreported California Schedule L Part IV related-party "
                "governance disclosures (all formally disclosed on Schedule L; framed as governance red "
                "flags, not proven fraud): (1) Community Health Centers of America (Salida, EIN 82-1948361; "
                "TY2025 XML 202643199349301254_public.xml; rapid growth to $52.03M rev & $10.46M surplus; "
                "9/9 independent board, COI=1, but Whistleblower=0 and DocRetention=0) disclosed $1,130,000 "
                "in board-approved, written Schedule L Part IV payments (RAN Health Services $771,000 clinic "
                "leases, Dr. Anitha Channabasavaiah $227,000 leases, Channaveerappa & Phipps $132,000 legal), "
                "plus a $185,470 Part X Line 5 receivable FROM related party distinct from a $6,018,876 Part "
                "X Line 22 operational loan TO the charity; (2) rural Nevada City STRTP Mountain Valley "
                "Child and Family Services Inc. (EIN 94-2742653; TY2022 XML 202420949349301027_public.xml; "
                "$8.94M GovGrants; 4/4 indep., COI=true) disclosed $1,033,406 across 12 related-party deals "
                "($594,442 payroll across 8 relatives of CEO/CFO + $438,964 facilities/supplies; continued "
                "FYE 2024-06 ops at $11.24M rev / $3.69M net assets); and (3) fee-based Escondido credit "
                "counselor DebtWave Credit Counseling Inc. (EIN 91-2156504; TY2023 XML "
                "202411099349300216_public.xml; 7/7 indep., COI=true) disclosed $547,425 in IT consulting "
                "fees to Board Chairman's Triple Three Inc — 18.95% of $2.89M revenue and 4.74x ending net "
                "assets of $115,602 (Schedule L disclosure alone does not establish above-FMV pricing)."
            ),
            "where_money_went": [
                {
                    "entity": "Community Health Centers of America (EIN 82-1948361)",
                    "role": "Salida FQHC/Clinic Network ($52.03M TY25 Rev; Board-Approved Written Leases)",
                    "amount_note": "$1,130,000 Sched L Part IV; $185,470 Part X Line 5 AR vs. $6,018,876 Line 22 loan TO charity.",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Mountain Valley Child and Family Services Inc. (EIN 94-2742653)",
                    "role": "Nevada City Rural STRTP ($8.94M GovGrants; 4/4 Indep. Board; COI=True)",
                    "amount_note": "$1,033,406 Sched L Part IV across 12 family-employment ($594K) & facility/supply ($439K) deals.",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "DebtWave Credit Counseling Inc. (EIN 91-2156504)",
                    "role": "Escondido Fee-Based 501(c)(3) Credit Counselor (7/7 Indep. Board; COI=True)",
                    "amount_note": "$547,425 Sched L Part IV IT consulting to Board Chairman's Triple Three Inc (4.74x net assets).",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "All three raw IRS TEOS XMLs were independently parsed via HTTP Range with $0.00 variance.",
                "CHCA Part X Line 5 ($185,470 receivable) vs. Part X Line 22 ($6,018,876 loan TO charity) verified with 0 direction inversion.",
                "All three transactions were formally disclosed on Form 990 Schedule L; framed as governance oversight indicators.",
            ],
            "agency_response": "Disclosed on sworn IRS Form 990 filings; no IRS penalty or enforcement action as of Dec. 26, 2026.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "IRS 2026 TEOS Form 990 XML Archive (CHCA TY2025 XML 202643199349301254)",
                    "url": "https://apps.irs.gov/pub/epostcard/990/xml/2026/2026_TEOS_XML_11B.zip",
                    "publisher": "Internal Revenue Service",
                    "date": "2026-12-26",
                },
                {
                    "title": "IRS 2024 TEOS Form 990 XML Archive (Mountain Valley & DebtWave XMLs)",
                    "url": "https://apps.irs.gov/pub/epostcard/990/xml/2024/2024_TEOS_XML_04A.zip",
                    "publisher": "Internal Revenue Service",
                    "date": "2026-12-26",
                },
                {
                    "title": "ProPublica Nonprofit Explorer — Community Health Centers of America (82-1948361)",
                    "url": "https://projects.propublica.org/nonprofits/organizations/821948361",
                    "publisher": "ProPublica",
                    "date": "2026-12-26",
                },
            ],
        },
        # 4. IRS Track B: Part-X-Verified Officer Loans (San Diego Made, Golden State Recuperative Care, Crestmont Loft)
        {
            "id": "w23-irs-xml-partx-verified-officer-loans-sd-made-golden-state-crestmont-2024-2025",
            "title": "IRS 990 XML Part-X-Verified Officer Loans (Corp. Code § 5236 Red Flags): San Diego Made ($261K Unwritten), Golden State Recuperative ($250K / 99.999% Gov-Funded) & Crestmont Loft ($51.6K vs. $30.3K Offset)",
            "short_title": "Part-X Officer Loans: SD Made ($261K), Golden State ($250K), Crestmont ($52K)",
            "domain": "Homelessness & Housing",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Formally Disclosed Part-X-Verified Officer Loan / Corp. Code § 5236 Governance Red Flags",
            "agency": "IRS Form 990 TEOS XMLs (2026_TEOS_XML_04A/08A/09A) — San Diego Made, Golden State & Crestmont Loft",
            "amount_low_usd": 51_645,
            "amount_high_usd": 260_833,
            "amount_display": "$261K SD Made · $250K Golden State · $51.6K Crestmont",
            "amount_basis": (
                "Low bound = Crestmont Loft Part X Line 5 unwritten loan to Officer Christie O'Neal "
                "($51,645, alongside offsetting $30,344 Part X Line 22 loan FROM Officer Dirk Johnson); "
                "High bound = San Diego Made Part X Line 5 unwritten officer-affiliated loan ($260,833), "
                "alongside Golden State Recuperative Care Part X Line 5 loan to CEO ($249,784). Strictly non-additive."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2024–2025",
            "era": "2018–2026",
            "region": "San Diego, Los Angeles & Kern Counties (San Diego, Los Angeles & Bakersfield)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive raw IRS Form 990 XML disclosures with 0 Part X Line 5 vs. Line 22 "
                "direction inversions. Mandatory caveats: All three officer loans were formally disclosed "
                "on Form 990 Schedule L and reported as board-approved; framed strictly as governance and "
                "California Corp. Code § 5236 red flags, NOT proven fraud or adjudicated legal violations. "
                "Explicitly discloses Crestmont Loft's offsetting $30,344 Part X Line 22 unwritten loan "
                "FROM Officer Dirk Johnson TO the organization alongside the $51,645 loan TO Officer "
                "Christie O'Neal, and Golden State Recuperative Care's written 'LOAN AGAINST AMOUNT OWED' "
                "disclosure."
            ),
            "summary": (
                "Raw HTTP-Range XML verification of 2026 IRS TEOS Form 990 archives confirmed three "
                "California nonprofits reporting Part X Line 5 (ReceivablesFromOfficersEtcGrp) loans FROM "
                "the charity TO officers/insiders with ZERO direction inversions (all formally disclosed "
                "on Schedule L and reported as board-approved; framed as California Corp. Code § 5236 "
                "governance red flags, not proven fraud): (1) San Diego Made (EIN 92-2808547; TY2025 XML "
                "202622649349301232_public.xml; $11,105 TY25 + $103,761 TY24 GovGrants) reported Part X "
                "Line 5 rising from $204,624 BOY to $260,833 EOY (Part X Line 22 = $0) for a board-approved "
                "but UNWRITTEN (WrittenAgreementInd=0) 'START-UP COSTS' loan to 'OFFICERS OWN'; (2) Los "
                "Angeles homeless recuperative-care provider Golden State Recuperative Care Inc. (EIN "
                "84-3519874; TY2025 XML 202602219349300155_public.xml; 99.999% government-funded with "
                "$1,840,448 GovGrants out of $1,840,462 rev, -$202,474 deficit, and -$589,954 negative net "
                "assets) reported a $249,784 Part X Line 5 receivable ($268,594 BOY; Part X Line 22 = $0) "
                "for a written, board-approved 'LOAN AGAINST AMOUNT OWED' to CEO Ephrem Tilahun (original "
                "principal $199,772); and (3) Bakersfield residential-care nonprofit Crestmont Loft (EIN "
                "45-2913797; TY2024 XML 202600999349302100_public.xml; 91.73% government-funded at $1.24M "
                "GovGrants) reported a $51,645 Part X Line 5 unwritten loan (blank purpose) to Officer "
                "Christie O'Neal alongside an offsetting $30,344 Part X Line 22 unwritten loan FROM Officer "
                "Dirk Johnson TO the organization."
            ),
            "where_money_went": [
                {
                    "entity": "San Diego Made (EIN 92-2808547)",
                    "role": "San Diego Arts Nonprofit (Board-Approved, WrittenAgreementInd=0)",
                    "amount_note": "$260,833 EOY Part X Line 5 unwritten officer-affiliated loan (Line 22 = $0).",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Golden State Recuperative Care Inc. (EIN 84-3519874)",
                    "role": "LA Recuperative Care Nonprofit (99.999% Gov-Funded; -$590K Net Assets)",
                    "amount_note": "$249,784 EOY Part X Line 5 written loan to CEO Ephrem Tilahun (Line 22 = $0).",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Crestmont Loft (EIN 45-2913797)",
                    "role": "Bakersfield Residential Care Nonprofit (91.7% Gov-Funded; Two-Way Officer Loans)",
                    "amount_note": "$51,645 Part X Line 5 unwritten loan to Officer Christie O'Neal; offsetting $30,344 Line 22 loan FROM Officer Dirk Johnson.",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "All three raw 2026 IRS TEOS XMLs verified Part X Line 5 vs. Line 22 direction to the exact dollar (0 inversions).",
                "All three officer loans were formally disclosed on Schedule L and reported as board-approved.",
                "Crestmont Loft's offsetting $30,344 Part X Line 22 loan FROM officer explicitly disclosed alongside its $51,645 Line 5 receivable.",
            ],
            "agency_response": "Disclosed on sworn IRS Form 990 filings; no AG or IRS enforcement action reported as of Dec. 26, 2026.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "IRS 2026 TEOS Form 990 XML Archive (San Diego Made TY2025 XML 202622649349301232)",
                    "url": "https://apps.irs.gov/pub/epostcard/990/xml/2026/2026_TEOS_XML_09A.zip",
                    "publisher": "Internal Revenue Service",
                    "date": "2026-12-26",
                },
                {
                    "title": "IRS 2026 TEOS Form 990 XML Archive (Golden State Recuperative TY2025 XML 202602219349300155)",
                    "url": "https://apps.irs.gov/pub/epostcard/990/xml/2026/2026_TEOS_XML_08A.zip",
                    "publisher": "Internal Revenue Service",
                    "date": "2026-12-26",
                },
                {
                    "title": "IRS 2026 TEOS Form 990 XML Archive (Crestmont Loft TY2024 XML 202600999349302100)",
                    "url": "https://apps.irs.gov/pub/epostcard/990/xml/2026/2026_TEOS_XML_04A.zip",
                    "publisher": "Internal Revenue Service",
                    "date": "2026-12-26",
                },
            ],
        },
        # 5. Track 3A: Our Global Humanity ($1.00M HCAI while IRS-Revoked + CA OAG Delinquent + Live 501(c)(3) Claim)
        {
            "id": "w23-ca-fiscal-our-global-humanity-irs-revoked-oag-delinquent-hcai-1m-2021-2026",
            "title": "Our Global Humanity, Inc. (EIN 83-2211129): $1.00M in HCAI Behavioral-Health Cash Paid >3 Years After IRS 501(c)(3) Auto-Revocation & While CA OAG Delinquent (Still Claims 501(c)(3) Live)",
            "short_title": "Our Global Humanity: $1.00M HCAI While Revoked & Delinquent",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "improper_payments",
            "severity_label": "Post-Revocation State Grant Disbursement to IRS-Revoked & CA OAG-Delinquent Recipient",
            "agency": "Department of Health Care Access and Information (HCAI) — Open FI$Cal FY2024–25",
            "amount_low_usd": 1_000_000,
            "amount_high_usd": 1_000_000,
            "amount_display": "$1.00M HCAI Cash (>3 Yrs Post-Rev.)",
            "amount_basis": (
                "Exact Open FI$Cal HCAI cash disbursements verified to the penny in "
                "Vendor_4140_HealthCareAccessandInforma_FY24.csv: $250,000.00 on 2024-12-09 plus "
                "$750,000.00 on 2025-06-02 = $1,000,000.00, paid more than 3 years after Nov. 15, 2021 "
                "IRS auto-revocation."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2021–2026",
            "era": "2018–2026",
            "region": "Los Angeles County (Lawndale)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Quadruple-verified live breakthrough (CONFIRMED_UNREPORTED_BREAKTHROUGH): IRS Auto-Revocation "
                "ZIP (revoked 2021-11-15, posted 2022-03-14, unreinstated, absent from Dec. 2026 EO BMF, 0 "
                "Form 990s), Dec. 2026 CA OAG Delinquent CSV (CT0262632, SOS 4201182), live Open FI$Cal HCAI "
                "vendor ledger ($1,000,000.00), and live organization website (ourglobalhumanity.org) still "
                "representing itself as a '501(c)(3) non-profit' and 'grant awardee of HCAI'. Mandatory caveat: "
                "No criminal fraud is alleged and Open FI$Cal does not expose individual grant contract waivers."
            ),
            "summary": (
                "Live cross-matching of California Open FI$Cal HCAI vendor files against the Dec. 2026 IRS "
                "Auto-Revocation List, IRS EO BMF, and CA OAG Registry surfaced an unreported $1.00M state "
                "grant screening failure: Lawndale-based Our Global Humanity, Inc. (EIN 83-2211129; 14549 "
                "Larch Ave, Lawndale, CA 90260; CA OAG CT0262632; SOS 4201182) had its federal 501(c)(3) "
                "status auto-revoked by the IRS effective November 15, 2021 (posted March 14, 2022; "
                "unreinstated, absent from the Dec. 2026 EO BMF with 0 alternate EINs and 0 Form 990s on "
                "ProPublica) and is listed as Delinquent on the Dec. 2026 CA OAG Registry (Gov. Code § 12586 "
                "prohibits delinquent charities from operating or soliciting). Despite both federal revocation "
                "and state delinquency, HCAI disbursed $1,000,000.00 across two Open FI$Cal payments "
                "($250,000.00 on Dec. 9, 2024 and $750,000.00 on June 2, 2025 — over 3 years post-revocation), "
                "while the organization's live website (ourglobalhumanity.org) continues to claim '501(c)(3) "
                "non-profit' status. No criminal fraud is alleged; Open FI$Cal does not expose contract waivers."
            ),
            "where_money_went": [
                {
                    "entity": "Our Global Humanity, Inc. (EIN 83-2211129 / CA OAG CT0262632)",
                    "role": "IRS-Revoked (2021) & CA OAG-Delinquent HCAI Grantee (Claims 501(c)(3) Live)",
                    "amount_note": "$1,000,000.00 HCAI cash ($250K Dec. 2024 + $750K June 2025; 0 Form 990s on record).",
                    "entity_type": "Nonprofit",
                }
            ],
            "oversight_findings": [
                "Live IRS Auto-Revocation ZIP & Dec. 2026 EO BMF confirm EIN 83-2211129 revoked 2021-11-15 with 0 alternate EINs.",
                "Live Dec. 2026 CA OAG Registry confirms Delinquent status (CT0262632).",
                "Live Open FI$Cal HCAI vendor file verified $1,000,000.00 disbursed >3 years post-revocation while website claims 501(c)(3) status.",
            ],
            "agency_response": "No public HCAI clawback or OAG enforcement action reported as of Dec. 26, 2026.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "CA Open FI$Cal HCAI Vendor Transactions FY2024 (Vendor_4140)",
                    "url": "https://adwoutputfilesadlsstore.blob.core.windows.net/transparency/DepartmentVendorTransactionFiles/Vendor_4140_HealthCareAccessandInforma_FY24.csv",
                    "publisher": "California Department of Finance / FI$Cal",
                    "date": "2026-12-26",
                },
                {
                    "title": "ProPublica Nonprofit Explorer — Our Global Humanity, Inc. (83-2211129)",
                    "url": "https://projects.propublica.org/nonprofits/organizations/832211129",
                    "publisher": "ProPublica",
                    "date": "2026-12-26",
                },
                {
                    "title": "Our Global Humanity — About Page (Live 501(c)(3) & HCAI Representation)",
                    "url": "https://ourglobalhumanity.org/about/",
                    "publisher": "Our Global Humanity, Inc.",
                    "date": "2026-12-26",
                },
            ],
        },
        # 6. Track 3B: Zero Net Energy Alliance ($2.61M Post-Revocation CEC Cash + $250K City of Richmond Sole-Source)
        {
            "id": "w23-ca-fiscal-zero-net-energy-alliance-irs-revoked-cec-and-richmond-2025-2026",
            "title": "Zero Net Energy Alliance (EIN 47-5562137): $2.61M Post-Revocation CEC Energy Cash & $250K City of Richmond Sole-Source Contract Without Form 990 Transparency (EPIC/Municipal Rules Permit Taxable Operators)",
            "short_title": "ZNE Alliance: $2.61M Post-Rev. CEC & $250K Richmond",
            "domain": "Corrections & Utilities",
            "taxonomy_id": "unverified_spending",
            "severity_label": "IRS-Revoked 501(c)(3) Transparency Gap (CEC EPIC & Municipal Contracts Allow Taxable Operators)",
            "agency": "California Energy Commission (CEC) & City of Richmond — Open FI$Cal FY2022–FY2026",
            "amount_low_usd": 2_605_800,
            "amount_high_usd": 7_457_129,
            "amount_display": "$2.61M Post-Rev. CEC · $250K Richmond",
            "amount_basis": (
                "Low bound = exact post-revocation CEC Open FI$Cal cash across 14 payments (2025-12-01 to "
                "2026-06-11) totaling $2,605,799.74; High bound = multi-year FY22–FY25 CEC Open FI$Cal cash "
                "($7,457,129.05), alongside City of Richmond's March 17, 2026 $250,000 sole-source lighting "
                "contract ($50K ECIA + $200K Economic Development General Fund). Strictly non-additive."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2022–2026",
            "era": "2018–2026",
            "region": "Yolo & Contra Costa Counties (Davis & Richmond)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "CRITICAL LEGAL NUANCE: California Energy Commission (CEC) EPIC/clean-energy grants and "
                "municipal vendor contracts (including City of Richmond's March 17, 2026 $250K sole-source "
                "contract) frequently permit for-profit or taxable entities — IRS 501(c)(3) auto-revocation "
                "does NOT establish statutory ineligibility for CEC or City of Richmond funds. Framed "
                "strictly as an unreinstated, non-filing revoked 501(c)(3) (0 Form 990s since FY2022) "
                "continuing to receive public clean-energy cash without public Form 990 accountability. "
                "Linked to shared entity `ent-w23-city-of-richmond` (also in Track 4 FAC audit)."
            ),
            "summary": (
                "Live cross-matching of California Open FI$Cal CEC vendor ledgers and City of Richmond "
                "Council agenda packets against the Dec. 2026 IRS Auto-Revocation List found that Davis-based "
                "Zero Net Energy Alliance (DBA ZNE Alliance, EIN 47-5562137) had its 501(c)(3) status "
                "auto-revoked effective November 15, 2025 (posted March 10, 2026; unreinstated and absent "
                "from the Dec. 2026 EO BMF with 0 alternate EINs and zero Form 990s filed since FY2022). "
                "After revocation, ZNE Alliance received 14 CEC Open FI$Cal payments totaling $2,605,799.74 "
                "(Dec. 1, 2025 through June 11, 2026; within $7,457,129.05 multi-year CEC cash) and a "
                "March 17, 2026 $250,000 sole-source lighting contract from the City of Richmond ($50K ECIA "
                "+ $200K Economic Development General Fund). Because CEC EPIC/clean-energy grants and "
                "municipal vendor contracts allow for-profit/taxable operators, this is framed strictly as "
                "a 501(c)(3)/Form 990 public-transparency gap rather than statutory ineligibility."
            ),
            "where_money_went": [
                {
                    "entity": "Zero Net Energy Alliance / ZNE Alliance (EIN 47-5562137)",
                    "role": "IRS-Revoked Clean-Energy Organization (0 Form 990s Since FY2022; Taxable Operator Allowed)",
                    "amount_note": "$2,605,799.74 post-revocation CEC cash ($7.46M multi-year) + $250K City of Richmond sole-source contract.",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "City of Richmond (EIN 94-6000403 / Shared Entity with Track 4 FAC Audit)",
                    "role": "Municipal Contracting Counterparty (March 17, 2026 Sole-Source Lighting Contract)",
                    "amount_note": "$250,000 sole-source contract ($50K ECIA + $200K Econ Dev GF) awarded 7 days after IRS public revocation posting.",
                    "entity_type": "Local Government",
                },
            ],
            "oversight_findings": [
                "Live IRS Auto-Revocation ZIP & Dec. 2026 EO BMF confirm EIN 47-5562137 revoked 2025-11-15, posted 2026-03-10, unreinstated.",
                "Live Open FI$Cal CEC FY25 ledger verified 14 post-revocation payments totaling $2,605,799.74 to the penny.",
                "City of Richmond March 17, 2026 agenda packet verified $250,000 sole-source contract; shared entity_id reused across Track 3 & Track 4.",
            ],
            "agency_response": "No public CEC or City of Richmond reinstatement inquiry reported as of Dec. 26, 2026.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "CA Open FI$Cal CEC Vendor Transactions FY2025 (Vendor_3360)",
                    "url": "https://adwoutputfilesadlsstore.blob.core.windows.net/transparency/DepartmentVendorTransactionFiles/Vendor_3360_EnergyResourcesConservation_FY25.csv",
                    "publisher": "California Department of Finance / FI$Cal",
                    "date": "2026-12-26",
                },
                {
                    "title": "City of Richmond City Council Agenda Packet (March 17, 2026 — $250K ZNE Alliance Contract)",
                    "url": "https://pub-richmond.escribemeetings.com/filestream.ashx?DocumentId=61123",
                    "publisher": "City of Richmond",
                    "date": "2026-03-17",
                },
                {
                    "title": "ProPublica Nonprofit Explorer — Zero Net Energy Alliance (47-5562137)",
                    "url": "https://projects.propublica.org/nonprofits/organizations/475562137",
                    "publisher": "ProPublica",
                    "date": "2026-12-26",
                },
            ],
        },
        # 7. Track 3C: Studios4Students ($203K CAC) & EKO Multi Purpose Center ($12.2K Post-Rev CDE)
        {
            "id": "w23-ca-fiscal-studios4students-cac-and-eko-multi-purpose-cde-irs-revoked-2022-2026",
            "title": "Post-Revocation State Payments With Vendor/NPS Caveats: Studios4Students ($202.5K CAC Over 4 Years) & EKO Multi Purpose Center ($12.2K Post-Revocation CDE / Ed. Code § 56366.1)",
            "short_title": "Studios4Students ($203K CAC) & EKO ($12.2K Post-Rev. CDE)",
            "domain": "IT & Procurement",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Post-Revocation 990 Transparency Gaps (CAC Vendor & CDE NPS Rules Permit Non-501(c)(3) Operators)",
            "agency": "California Arts Council (CAC) & California Department of Education (CDE) — Open FI$Cal FY2022–FY2026",
            "amount_low_usd": 12_247,
            "amount_high_usd": 202_546,
            "amount_display": "$202.5K CAC · $12.2K Post-Rev. CDE",
            "amount_basis": (
                "Low bound = EKO Multi Purpose Center exact post-revocation CDE cash across 15 payments "
                "(2026-02-05 to 2026-05-22) totaling $12,246.54 (within $134,890.30 FY22–FY25 context); "
                "High bound = Studios4Students exact post-revocation CAC cash across 66 payments (FY22–FY25, "
                "incl. $37,883.63 FY25 through 2026-05-27) totaling $202,545.90. Strictly non-additive."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2022–2026",
            "era": "2018–2026",
            "region": "Sacramento & Los Angeles Counties (Sacramento & Compton)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "CRITICAL LEGAL NUANCE: Neither case asserts statutory 501(c)(3) ineligibility. (1) Open "
                "FI$Cal does not separate California Arts Council grants from direct vendor/contractor "
                "service payments (such as Arts in Corrections contracts that allow non-501(c)(3) vendors); "
                "(2) Under California Education Code § 56366.1, CDE Non-Public School (NPS) certification is "
                "open to both for-profit and nonprofit operators, so IRS 501(c)(3) revocation does not "
                "disqualify an NPS from special-education tuition or general vendor payments. Framed "
                "strictly as unreinstated, non-filing 501(c)(3) transparency gaps."
            ),
            "summary": (
                "Cross-referencing live Open FI$Cal vendor ledgers against the Dec. 2026 IRS Auto-Revocation "
                "List and EO BMF surfaced two unreinstated, non-filing California nonprofits receiving "
                "post-revocation state cash, both carrying essential statutory caveats: (1) Sacramento-based "
                "Studios4Students (EIN 84-3070745; IRS auto-revoked May 15, 2022, posted Aug. 8, 2022, "
                "unreinstated, 0 Form 990s on ProPublica) received 66 post-revocation California Arts "
                "Council payments totaling $202,545.90 across FY22–FY25 (including 10 FY25 payments totaling "
                "$37,883.63 through May 27, 2026) — noting Open FI$Cal does not distinguish CAC grants from "
                "vendor contracts (e.g., Arts in Corrections) that permit non-501(c)(3) contractors; and "
                "(2) Compton-based EKO Multi Purpose Center, Inc. (EIN 95-3419354; 403 S Santa Fe Ave, "
                "Compton; IRS auto-revoked Jan. 15, 2026, posted April 14, 2026, unreinstated; last 990 "
                "FY2022) received 15 post-revocation CDE payments totaling $12,246.54 (Feb. 5–May 22, 2026, "
                "within $134,890.30 FY22–FY25) — noting CA Education Code § 56366.1 allows both for-profit "
                "and nonprofit CDE Non-Public Schools (NPS)."
            ),
            "where_money_went": [
                {
                    "entity": "Studios4Students (EIN 84-3070745)",
                    "role": "IRS-Revoked (2022) Sacramento Arts Payee (CAC Vendor vs. Grant Caveat)",
                    "amount_note": "$202,545.90 across 66 post-revocation CAC Open FI$Cal payments FY22–FY25 ($37.9K FY25).",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "EKO Multi Purpose Center, Inc. (EIN 95-3419354)",
                    "role": "IRS-Revoked (2026) Compton CDE NPS Payee (Ed. Code § 56366.1 Permits For-Profit NPS)",
                    "amount_note": "$12,246.54 exact post-revocation CDE cash (15 payments Feb.–May 2026; $134.9K FY22–FY25).",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Live IRS Auto-Revocation ZIP & Dec. 2026 EO BMF confirmed both EINs unreinstated with 0 alternate EINs.",
                "Live Open FI$Cal CAC & CDE FY25 vendor files verified post-revocation cash to the penny.",
                "CAC vendor-contract and CDE Ed. Code § 56366.1 NPS for-profit eligibility caveats strictly preserved.",
            ],
            "agency_response": "No public CAC or CDE review reported as of Dec. 26, 2026.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "CA Open FI$Cal CAC Vendor Transactions FY2025 (Vendor_8260)",
                    "url": "https://adwoutputfilesadlsstore.blob.core.windows.net/transparency/DepartmentVendorTransactionFiles/Vendor_8260_CAArtsCouncil_FY25.csv",
                    "publisher": "California Department of Finance / FI$Cal",
                    "date": "2026-12-26",
                },
                {
                    "title": "CA Open FI$Cal CDE Vendor Transactions FY2025 (Vendor_6100)",
                    "url": "https://adwoutputfilesadlsstore.blob.core.windows.net/transparency/DepartmentVendorTransactionFiles/Vendor_6100_DepartmentofEducation_FY25.csv",
                    "publisher": "California Department of Finance / FI$Cal",
                    "date": "2026-12-26",
                },
                {
                    "title": "CDE California School Directory — EKO Multi Purpose Center (CDS 19734376934723)",
                    "url": "https://sd.cde.ca.gov/schooldirectory/details?cdscode=19734376934723",
                    "publisher": "California Department of Education",
                    "date": "2026-12-26",
                },
            ],
        },
        # 8. Track 3D: CA OAG-Delinquent Active 501(c)(3) Grantees (Parent University & Root & Rebound)
        {
            "id": "w23-ca-grants-fiscal-parent-university-and-root-and-rebound-oag-delinquent-2024-2026",
            "title": "CA OAG-Delinquent Active 501(c)(3) Grantees: Parent University ($41.3K Disbursed of $1.17M CPUC CASF; Newly Formed May 2024) & Root & Rebound ($347.8K CY25–26 BSCC + $717K CDCR; Curable Filing Defect)",
            "short_title": "Parent Univ. ($41K/$1.17M CPUC) & Root & Rebound ($348K BSCC)",
            "domain": "Corrections & Utilities",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Current Dec. 2026 CA OAG Registry Delinquency Overlapping Active State Grants (Curable Filing Defect)",
            "agency": "CPUC, BSCC & CDCR — Open FI$Cal & CA Grants Portal (FY2023–FY2026)",
            "amount_low_usd": 41_269,
            "amount_high_usd": 1_423_220,
            "amount_display": "$41.3K/$1.17M CPUC · $347.8K BSCC / $1.42M",
            "amount_basis": (
                "Low bound = Parent University exact Open FI$Cal CPUC CASF reimbursement disbursed on "
                "2025-04-17 ($41,269.29, or 3.5% of its $1,174,434 reimbursement-based award); High bound = "
                "Root & Rebound combined FY23–FY25 BSCC cash ($705,794.00, incl. $347,798.00 net CY25–26) "
                "plus active $717,426 CDCR grant ($1,423,220). Strictly non-additive across grantees."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2024–2026",
            "era": "2018–2026",
            "region": "Fresno & Alameda Counties (Fresno & Oakland)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Mandatory caveats: Both organizations maintain ACTIVE IRS 501(c)(3) tax-exempt status; "
                "CA OAG Delinquency (Gov. Code § 12586) is an administrative state-registry filing defect "
                "curable by submitting overdue RRF-1 filings/fees, NOT an allegation of fraud. (1) Parent "
                "University is a NEWLY FORMED nonprofit (IRS 501(c)(3) ruling May 2024), explaining low "
                "TY2024 ($65,246 = 18.0x ratio) revenue — Dec. 2026 IRS EO BMF already shows $108,359 "
                "revenue (10.8x ratio), and CPUC CASF is reimbursement-based ($41,269.29 or 3.5% disbursed); "
                "(2) Root & Rebound ($3.89M annual revenue) had a duplicate $55,227.00 BSCC payment on "
                "2025-05-21 reversed (-$55,227.00) in Open FI$Cal."
            ),
            "summary": (
                "Cross-matching live Dec. 2026 CA OAG Registry Delinquent files against Open FI$Cal and "
                "CA Grants Portal identified two active IRS 501(c)(3) grantees with curable CA OAG "
                "Delinquent status overlapping 2025–2026 state grants: (1) Fresno-based Parent University "
                "(EIN 93-3905807; CA OAG CT0293467 Delinquent; newly formed with IRS 501(c)(3) ruling May "
                "2024; Dec. 2026 IRS EO BMF revenue $108,359 = 10.8x award ratio vs. TY24 $65,246 = 18.0x) "
                "won a $1,174,434 reimbursement-based CPUC CASF Broadband Adoption Account award (Resolution "
                "T-17819, June 20, 2024) with $41,269.29 (3.5%) disbursed in Open FI$Cal on April 17, 2025; "
                "and (2) Oakland reentry-legal nonprofit Root & Rebound (EIN 46-3876220; CA OAG CT0201123 "
                "Delinquent; active IRS 501(c)(3) with $3,889,803 annual revenue) received $347,798.00 net "
                "CY2025–2026 BSCC cash (including $180,995.00 in FY25 through Feb. 20, 2026, within $705,794 "
                "FY23–FY25 BSCC cash; noting a duplicate $55,227.00 payment on May 21, 2025 was reversed) "
                "alongside an active $717,426 CDCR grant. Both OAG delinquencies are curable state-filing "
                "defects under Gov. Code § 12586, not fraud allegations."
            ),
            "where_money_went": [
                {
                    "entity": "Parent University (EIN 93-3905807 / CA OAG CT0293467)",
                    "role": "Newly Formed (May 2024) Active IRS 501(c)(3); Dec. 2026 CA OAG Delinquent",
                    "amount_note": "$41,269.29 disbursed (3.5%) of $1,174,434 reimbursement-based CPUC CASF grant (EO BMF rev $108,359).",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Root & Rebound (EIN 46-3876220 / CA OAG CT0201123)",
                    "role": "Active IRS 501(c)(3) ($3.89M Rev); Curable Dec. 2026 CA OAG Delinquency",
                    "amount_note": "$347,798.00 net CY25–26 BSCC cash ($705.8K FY23–25; $55.2K dup reversed) + $717,426 CDCR grant.",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Live Dec. 2026 CA OAG Registry confirms Delinquent status for CT0293467 and CT0201123.",
                "Live Dec. 2026 IRS EO BMF confirms active 501(c)(3) status for both ($108,359 rev Parent Univ.; $3.89M Root & Rebound).",
                "Open FI$Cal verified $41,269.29 CPUC cash, $347,798 net CY25–26 BSCC cash, and the -$55,227.00 reversal.",
            ],
            "agency_response": "Curable via CA OAG RRF-1 filing; no public CPUC/BSCC/CDCR clawback reported as of Dec. 26, 2026.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "CPUC Resolution T-17819 (June 20, 2024 — CASF Broadband Adoption Account Awards)",
                    "url": "https://docs.cpuc.ca.gov/PublishedDocs/Published/G000/M534/K255/534255802.PDF",
                    "publisher": "California Public Utilities Commission",
                    "date": "2024-06-20",
                },
                {
                    "title": "CA Open FI$Cal BSCC Vendor Transactions FY2025 (Vendor_5227)",
                    "url": "https://adwoutputfilesadlsstore.blob.core.windows.net/transparency/DepartmentVendorTransactionFiles/Vendor_5227_State&CommunityCorrections_FY25.csv",
                    "publisher": "California Department of Finance / FI$Cal",
                    "date": "2026-12-26",
                },
                {
                    "title": "ProPublica Nonprofit Explorer — Root & Rebound (46-3876220)",
                    "url": "https://projects.propublica.org/nonprofits/organizations/463876220",
                    "publisher": "ProPublica",
                    "date": "2026-12-26",
                },
            ],
        },
        # 9. Track 4A: Esperanza Foster Family Agency ($450K Adverse Title IV-E Known Questioned Costs)
        {
            "id": "w23-fac-esperanza-ffa-fy24-adverse-title-ive-450k-exec-settlement-qc-2024-2025",
            "title": "Esperanza Foster Family Agency, Inc. (FY2024 Single Audit): Adverse Title IV-E Compliance Opinion & $450,000 Known Questioned Costs Over Former-Executive Settlement Charged to Foster Care Funds",
            "short_title": "Esperanza FFA: Adverse Title IV-E & $450K Known QC",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "improper_payments",
            "severity_label": "GSA FAC Adverse Federal Compliance Opinion & $450,000 Formal Known Questioned Costs",
            "agency": "Esperanza Foster Family Agency, Inc. — HHS Title IV-E Foster Care (ALN 93.658) / GSA FAC",
            "amount_low_usd": 450_000,
            "amount_high_usd": 450_000,
            "amount_display": "$450,000 Known QC (Adverse Opinion)",
            "amount_basis": (
                "Exact auditor-verified formal Known Questioned Costs ($450,000) reported by Price Paige & "
                "Company in FY2024 Single Audit (FAC 2024-12-GSAFAC-0000385046, accepted Oct. 9, 2025) on "
                "Title IV-E Foster Care (ALN 93.658) within $1,298,777 SEFA."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2024–2025",
            "era": "2018–2026",
            "region": "Fresno County (Fresno)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "CONFIRMED_UNREPORTED_BREAKTHROUGH: Verbatim GSA FAC FY2024 Single Audit PDF verified "
                "(HTTP 200; 0 FY26 cures; 0 prior press). Mandatory caveat: GAAP financial-statement "
                "opinion was Unmodified, no criminal fraud is alleged, and whether HHS/CDSS has formally "
                "issued a final disallowance or repayment demand is not disclosed in the Single Audit."
            ),
            "summary": (
                "Verbatim review of Fresno-based Esperanza Foster Family Agency, Inc.'s FY2024 Single Audit "
                "(EIN 30-0710790; UEI E7E3GH3MD5H5; FAC 2024-12-GSAFAC-0000385046, accepted Oct. 9, 2025; "
                "audited by Price Paige & Company) uncovered an unreported Adverse Compliance Opinion on "
                "HHS Title IV-E Foster Care (ALN 93.658) with $450,000 in formal auditor-verified Known "
                "Questioned Costs — representing 34.6% of its $1,298,777 federal SEFA — after a former-"
                "executive employment settlement was charged directly to federal foster care funds, "
                "alongside repeat material weaknesses in board oversight and CEO/COO credit-card controls. "
                "The GAAP financial-statement opinion was Unmodified, no criminal fraud is alleged, and "
                "whether HHS/CDSS has issued a final disallowance demand is not disclosed."
            ),
            "where_money_went": [
                {
                    "entity": "Esperanza Foster Family Agency, Inc. (EIN 30-0710790 / UEI E7E3GH3MD5H5)",
                    "role": "Fresno Title IV-E Foster Care Provider (Adverse Opinion; Unmodified GAAP)",
                    "amount_note": "$450,000 formal Known Questioned Costs (former-executive settlement) on $1.30M SEFA.",
                    "entity_type": "Nonprofit",
                }
            ],
            "oversight_findings": [
                "Price Paige & Company issued an Adverse Compliance Opinion on Title IV-E Foster Care (ALN 93.658) with $450,000 Known QC.",
                "Repeat material weaknesses documented in board oversight and CEO/COO credit-card documentation.",
                "GAAP opinion was Unmodified; zero prior news coverage verified.",
            ],
            "agency_response": "Corrective Action Plan submitted with FY2024 Single Audit; HHS/CDSS final disallowance status not disclosed.",
            "reforms_status": "Pending",
            "sources": [
                {
                    "title": "GSA FAC FY2024 Single Audit Summary — Esperanza Foster Family Agency (2024-12-GSAFAC-0000385046)",
                    "url": "https://app.fac.gov/dissemination/summary/2024-12-GSAFAC-0000385046",
                    "publisher": "U.S. General Services Administration (FAC)",
                    "date": "2025-10-09",
                },
                {
                    "title": "GSA FAC FY2024 Single Audit PDF — Esperanza Foster Family Agency",
                    "url": "https://app.fac.gov/dissemination/report/pdf/2024-12-GSAFAC-0000385046",
                    "publisher": "U.S. General Services Administration (FAC)",
                    "date": "2025-10-09",
                },
            ],
        },
        # 10. Track 4B: City of Merced (FY25 Dual Qualified SLFRF & HOME; $23.36M Unvetted Contracts; $0 Formal QC)
        {
            "id": "w23-fac-city-of-merced-fy25-dual-qualified-slfrf-home-23m-contracts-2025-2026",
            "title": "City of Merced (FY2025 Single Audit): Dual Qualified Compliance Opinions (SLFRF & HOME), 100% Failure Across $23.36M Sampled SLFRF Contracts & $3.19M SEFA Misstatements ($0 Formal QC)",
            "short_title": "City of Merced: Dual Qualified ($23.36M SLFRF; $0 QC)",
            "domain": "Homelessness & Housing",
            "taxonomy_id": "unverified_spending",
            "severity_label": "GSA FAC Dual Qualified Federal Compliance Opinions ($0 Formal Questioned Costs)",
            "agency": "City of Merced — U.S. Treasury SLFRF (21.027) & HUD HOME (14.239) / GSA FAC",
            "amount_low_usd": 3_185_688,
            "amount_high_usd": 23_361_562,
            "amount_display": "$23.36M Unvetted SLFRF · $3.19M SEFA Errors ($0 QC)",
            "amount_basis": (
                "Low bound = $3,185,688 in gross SEFA misstatements; High bound = $23,361,562 in sampled "
                "SLFRF contracts with 100% procurement/debarment/wage-rate control failure within $28,682,887 "
                "SEFA ($7.67M fund-balance restatement also noted). Formal auditor-quantified questioned "
                "costs = $0."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2024–2026",
            "era": "2018–2026",
            "region": "Merced County (Merced)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "CONFIRMED_UNREPORTED_BREAKTHROUGH: Verbatim GSA FAC FY2025 Single Audit PDF verified "
                "(HTTP 200; accepted Aug. 25, 2026; 0 FY26 cures; 0 prior press). Mandatory caveats: "
                "Explicitly notes $0 formal auditor-quantified questioned costs (Finding 2025-006 could "
                "not determine Davis-Bacon questioned costs due to missing certified payrolls) and no "
                "fraud or debarment hits identified. Distinct legal entity from existing `ent-mission-merced` "
                "(Mission Merced Incorporated)."
            ),
            "summary": (
                "Verbatim review of the City of Merced's FY2025 Single Audit (EIN 94-6000371; UEI "
                "L6YVDNJHHSQ7; FAC 2025-06-GSAFAC-0000426650, accepted Aug. 25, 2026; Eide Bailly LLP; "
                "distinct from nonprofit Mission Merced Incorporated) uncovered unreported Dual Qualified "
                "Compliance Opinions on U.S. Treasury SLFRF (ALN 21.027) and HUD HOME (ALN 14.239) across "
                "its $28,682,887 SEFA, documenting a 100% control failure rate across $23,361,562 in "
                "sampled SLFRF contracts, $3,185,688 in gross SEFA misstatements, and a $7.67M prior-period "
                "fund-balance error restatement. Auditors reported $0 formal questioned costs (noting "
                "Finding 2025-006 could not quantify Davis-Bacon questioned costs due to missing certified "
                "payrolls) and identified no fraud or debarment hits."
            ),
            "where_money_went": [
                {
                    "entity": "City of Merced (EIN 94-6000371 / UEI L6YVDNJHHSQ7)",
                    "role": "Merced County Municipality (Distinct from Mission Merced Inc.; $0 Formal QC)",
                    "amount_note": "Dual Qualified (SLFRF/HOME); $23.36M sampled SLFRF contracts failed controls; $3.19M SEFA misstatements.",
                    "entity_type": "Local Government",
                }
            ],
            "oversight_findings": [
                "Eide Bailly LLP issued Dual Qualified Compliance Opinions on SLFRF (21.027) and HOME (14.239).",
                "100% control failure across $23,361,562 in sampled SLFRF contracts + $3,185,688 gross SEFA misstatements + $7.67M restatement.",
                "Explicitly $0 formal questioned costs (missing certified payrolls prevented Davis-Bacon QC calculation); no fraud identified.",
            ],
            "agency_response": "Corrective Action Plan filed with Aug. 25, 2026 FY25 Single Audit; no FY26 cure filed yet.",
            "reforms_status": "Pending",
            "sources": [
                {
                    "title": "GSA FAC FY2025 Single Audit Summary — City of Merced (2025-06-GSAFAC-0000426650)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000426650",
                    "publisher": "U.S. General Services Administration (FAC)",
                    "date": "2026-08-25",
                },
                {
                    "title": "GSA FAC FY2025 Single Audit PDF — City of Merced",
                    "url": "https://app.fac.gov/dissemination/report/pdf/2025-06-GSAFAC-0000426650",
                    "publisher": "U.S. General Services Administration (FAC)",
                    "date": "2026-08-25",
                },
            ],
        },
        # 11. Track 4C: City of Richmond (FY25 7th-Year Triple Disclaimer over $31.88M Unaudited RHA; Shared Entity)
        {
            "id": "w23-fac-city-of-richmond-fy25-7yr-triple-disclaimer-rha-31-9m-2025-2026",
            "title": "City of Richmond (FY2025 Single Audit): 7th Consecutive Year of Triple Disclaimer of Opinion Over $31.88M Unaudited Richmond Housing Authority Assets ($0 City Federal QC; Limited to RHA/BTA)",
            "short_title": "City of Richmond: 7-Yr Triple Disclaimer ($31.88M RHA; $0 QC)",
            "domain": "Homelessness & Housing",
            "taxonomy_id": "unverified_spending",
            "severity_label": "7th Consecutive GAAP Triple Disclaimer (Strictly Limited to RHA & Business-Type Activities; $0 Fed QC)",
            "agency": "City of Richmond / Richmond Housing Authority — GSA FAC FY2025 Single Audit",
            "amount_low_usd": 25_935_217,
            "amount_high_usd": 31_879_403,
            "amount_display": "$31.88M Unaudited RHA Assets ($0 Fed QC)",
            "amount_basis": (
                "Low bound = $25,935,217 unaudited Richmond Housing Authority net position; High bound = "
                "$31,879,403 unaudited RHA total assets (rendering $416.61M Business-Type Activities "
                "unauditable). City federal questioned costs = $0; General Fund, Governmental Activities, "
                "Port of Richmond, Municipal Sewer, and $11,418,324 SEFA received Unmodified opinions."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2019–2026",
            "era": "2018–2026",
            "region": "Contra Costa County (Richmond)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "CONFIRMED_UNREPORTED_BREAKTHROUGH: Verbatim GSA FAC FY2025 Single Audit PDF verified "
                "(HTTP 200; accepted April 1, 2026; 0 FY26 cures; 0 prior press on FY25 7th-year disclaimer). "
                "Mandatory scope caveat: Explicitly states $0 City federal questioned costs and exact "
                "opinion scope — the Triple Disclaimer applies ONLY to Business-Type Activities, the RHA "
                "Enterprise Fund, and RHA's three discretely presented component units, while Governmental "
                "Activities, General Fund, Port of Richmond, Municipal Sewer, and the City's $11.42M SEFA "
                "received Unmodified opinions. Reuses ONE shared `ent-w23-city-of-richmond` entity_id with "
                "Track 3's Zero Net Energy Alliance case."
            ),
            "summary": (
                "Verbatim review of the City of Richmond's FY2025 Single Audit (EIN 94-6000403; UEI "
                "W856SVG77LP8; FAC 2025-06-GSAFAC-0000412627, accepted April 1, 2026; Badawi & Associates, "
                "CPAs) documents a seventh consecutive year of Triple Disclaimer of Opinion over "
                "$31,879,403 in unaudited Richmond Housing Authority (RHA) assets ($25,935,217 net position) "
                "and all three RHA discretely presented component units, rendering $416.61M in Business-Type "
                "Activities unauditable. Crucially, the City logged $0 federal questioned costs and the "
                "Triple Disclaimer is strictly limited to Business-Type Activities, the RHA Enterprise Fund, "
                "and RHA's three component units — Governmental Activities, the General Fund, Port of "
                "Richmond, Municipal Sewer, and the City's $11,418,324 SEFA all received Unmodified opinions."
            ),
            "where_money_went": [
                {
                    "entity": "City of Richmond (EIN 94-6000403 / UEI W856SVG77LP8)",
                    "role": "Contra Costa Municipality (7th-Yr RHA/BTA Disclaimer Only; $0 City Fed QC; Shared Entity)",
                    "amount_note": "$31,879,403 unaudited RHA assets ($25.94M net position); General Fund & $11.42M SEFA Unmodified.",
                    "entity_type": "Local Government",
                }
            ],
            "oversight_findings": [
                "Badawi & Associates issued 7th consecutive Triple Disclaimer strictly over RHA Enterprise Fund, 3 RHA component units, and Business-Type Activities.",
                "Governmental Activities, General Fund, Port of Richmond, Municipal Sewer, and $11,418,324 SEFA received Unmodified opinions ($0 City federal QC).",
                "Shared entity `ent-w23-city-of-richmond` linked across Track 3 (ZNE Alliance $250K contract) and Track 4 (FY25 Single Audit).",
            ],
            "agency_response": "RHA RAD conversion/wind-down ongoing; 7th consecutive FY25 audit still lacked auditable RHA financials.",
            "reforms_status": "Pending",
            "sources": [
                {
                    "title": "GSA FAC FY2025 Single Audit Summary — City of Richmond (2025-06-GSAFAC-0000412627)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000412627",
                    "publisher": "U.S. General Services Administration (FAC)",
                    "date": "2026-04-01",
                },
                {
                    "title": "GSA FAC FY2025 Single Audit PDF — City of Richmond",
                    "url": "https://app.fac.gov/dissemination/report/pdf/2025-06-GSAFAC-0000412627",
                    "publisher": "U.S. General Services Administration (FAC)",
                    "date": "2026-04-01",
                },
            ],
        },
        # 12. Track 4D: Higher Ed & Research Cash-Management / NTIA Audits (La Verne, Scintillon, Loma Linda)
        {
            "id": "w23-fac-la-verne-scintillon-loma-linda-fy25-cash-mgmt-and-ntia-qc-2025-2026",
            "title": "CA University & Research FY2025 Single Audits: Univ. of La Verne ($9.87M 18-Day Excess-Cash Timing QC), Scintillon Institute (~$900K Potential AP Drawdown QC) & Loma Linda Univ. ($176K NTIA Qualified QC)",
            "short_title": "La Verne ($9.87M Timing), Scintillon (~$900K Pot.) & LLU ($176K)",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "improper_payments",
            "severity_label": "GSA FAC Cash-Management Timing & Broadband Prepayment Questioned Costs (No Fraud Alleged)",
            "agency": "University of La Verne, The Scintillon Institute & Loma Linda University — GSA FAC FY2025",
            "amount_low_usd": 176_003,
            "amount_high_usd": 9_872_238,
            "amount_display": "$9.87M Timing QC · ~$900K Potential · $176K NTIA QC",
            "amount_basis": (
                "Low bound = Loma Linda University formal Known Questioned Costs on NTIA ALN 11.028 "
                "($176,003); High bound = University of La Verne formal Questioned Costs for 18-day Title IV "
                "excess-cash timing violation ($9,872,238 on $10,662,472 drawdown — disbursed to students), "
                "alongside Scintillon Institute's ~$900,000 auditor-noted POTENTIAL QC (not formal Known QC). "
                "Strictly non-additive across institutions."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2024–2026",
            "era": "2018–2026",
            "region": "Los Angeles, San Diego & San Bernardino Counties (La Verne, San Diego & Loma Linda)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive GSA FAC FY2025 Single Audits (0 FY26 cures; 0 prior press; no fraud "
                "or misappropriation alleged). CRITICAL CAVEATS: (1) University of La Verne's $9,872,238 "
                "Questioned Costs is an 18-day excess-cash TIMING violation under 34 CFR 668.166(a), NOT "
                "missing or stolen funds — the full $10,662,472 drawdown was disbursed to students 18 days "
                "after receipt, interest was calculated and applied, and Baker Tilly issued Unmodified GAAP "
                "and Unmodified compliance opinions; (2) Scintillon Institute's ~$900,000 is auditor-noted "
                "POTENTIAL questioned costs / unliquidated AP indirect drawdowns (Unmodified GAAP & federal "
                "compliance opinions), NOT formal Known QC; (3) Loma Linda University's Qualified Opinion "
                "applies ONLY to NTIA ALN 11.028 ($176,003 Known QC; GAAP & all other major programs in "
                "$185.72M SEFA Unmodified), with management's prepayment/timing caveat that full broadband "
                "prepayment was completed before Jan. 14, 2026."
            ),
            "summary": (
                "Verbatim review of three unreported California university and biomedical-research FY2025 "
                "Single Audits surfaced distinct federal cash-management timing and reporting findings "
                "(no fraud or misappropriation alleged): (1) University of La Verne (EIN 95-1644026; UEI "
                "KGP6EXJ2DEM1; FAC 2025-06-GSAFAC-0000411024, accepted March 26, 2026; Baker Tilly; $77.88M "
                "SEFA) logged $9,872,238 in Questioned Costs for holding a $10,662,472 Title IV advance "
                "drawdown 18 days past the 7-day limit under 34 CFR 668.166(a) — an 18-day excess-cash "
                "timing violation (NOT missing/stolen funds: disbursed to students, interest applied, "
                "Unmodified GAAP and Unmodified compliance opinions); (2) San Diego's The Scintillon "
                "Institute (EIN 45-4323888; UEI WAADZMTALN67; FAC 2025-12-GSAFAC-0000428335, accepted Sept. "
                "29, 2026; Leaf & Cole; $6.81M SEFA) logged Material Weakness 2025-001 citing ~$900,000 in "
                "unliquidated Accounts Payable indirect costs drawn down from NIH/DoD R&D grants (auditor-"
                "noted POTENTIAL questioned costs, NOT formal Known QC; Unmodified GAAP & federal compliance "
                "opinions); and (3) Loma Linda University (EIN 95-1816009; UEI SZAKFNU35ZX5; FAC "
                "2025-06-GSAFAC-0000400414, accepted March 24, 2026; Ernst & Young; $185.72M SEFA) logged a "
                "Qualified Compliance Opinion ONLY on NTIA ALN 11.028 with $176,003 formal Known Questioned "
                "Costs for drawing multi-year broadband reimbursement >30 days before full vendor payment "
                "and misreporting it on the FFR (management completed full prepayment before Jan. 14, 2026; "
                "GAAP and all other major programs Unmodified)."
            ),
            "where_money_went": [
                {
                    "entity": "University of La Verne (EIN 95-1644026 / UEI KGP6EXJ2DEM1)",
                    "role": "Private University (18-Day Title IV Timing Violation; Unmodified Opinions)",
                    "amount_note": "$9,872,238 timing QC on $10.66M Title IV drawdown (disbursed to students; interest applied).",
                    "entity_type": "Higher Education",
                },
                {
                    "entity": "The Scintillon Institute (EIN 45-4323888 / UEI WAADZMTALN67)",
                    "role": "San Diego Biomedical Research Nonprofit (Unmodified Opinions; Potential QC Only)",
                    "amount_note": "~$900,000 auditor-noted potential QC / unliquidated AP indirect drawdowns on $6.81M R&D SEFA.",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Loma Linda University (EIN 95-1816009 / UEI SZAKFNU35ZX5)",
                    "role": "Private University (Qualified ONLY on NTIA 11.028; Rest of $185.72M SEFA Unmodified)",
                    "amount_note": "$176,003 formal Known QC on NTIA broadband prepayment timing/FFR reporting (cured Jan. 2026 per mgmt).",
                    "entity_type": "Higher Education",
                },
            ],
            "oversight_findings": [
                "University of La Verne: $9.87M is an 18-day excess-cash timing violation (disbursed to students, interest applied, Unmodified opinions).",
                "Scintillon Institute: ~$900K is auditor-noted potential QC / unliquidated AP (not formal Known QC; Unmodified opinions).",
                "Loma Linda University: Qualified Opinion limited solely to NTIA 11.028 ($176,003 Known QC); management prepayment/timing caveat disclosed.",
            ],
            "agency_response": "All three institutions submitted Corrective Action Plans with their FY2025 Single Audits; FY2026 verification pending.",
            "reforms_status": "Pending",
            "sources": [
                {
                    "title": "GSA FAC FY2025 Single Audit Summary — University of La Verne (2025-06-GSAFAC-0000411024)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000411024",
                    "publisher": "U.S. General Services Administration (FAC)",
                    "date": "2026-03-26",
                },
                {
                    "title": "GSA FAC FY2025 Single Audit Summary — The Scintillon Institute (2025-12-GSAFAC-0000428335)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-12-GSAFAC-0000428335",
                    "publisher": "U.S. General Services Administration (FAC)",
                    "date": "2026-09-29",
                },
                {
                    "title": "GSA FAC FY2025 Single Audit Summary — Loma Linda University (2025-06-GSAFAC-0000400414)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000400414",
                    "publisher": "U.S. General Services Administration (FAC)",
                    "date": "2026-03-24",
                },
            ],
        },
    ]

    assert len(cases) == 12
    for c in cases:
        assert c["taxonomy_id"] in {"improper_payments", "unverified_spending"}, (
            f"Wave 23 case {c['id']} has disallowed taxonomy {c['taxonomy_id']}"
        )
    _assert_hygiene_clean(cases, "wave23_cases")
    return cases


def build_wave23_entities() -> list[dict[str, Any]]:
    """Build 22 new Wave 23 entities (including ONE shared `ent-w23-city-of-richmond` across Track 3 & Track 4)."""
    entities = [
        # Track 1: CMS Part B (4 approved providers; rejected labs excluded)
        {
            "id": "ent-w23-horizon-oc-llc",
            "name": "Horizon OC LLC (NPI 1548924574)",
            "type": "Healthcare Provider",
            "role": "Orange Private Ambulance Provider (0 OIG LEIE / 0 DOJ Charges)",
            "exposure_spend_note": "$1,414,599.38 CY24 Part B (3.10x YoY vs. $455.6K CY23; 3,106 benes; uncharged statistical outlier).",
            "political_activity_note": None,
            "case_ids": ["w23-cms-partb-ambulance-and-pain-asc-outliers-horizon-oc-chico-surgical-2022-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w23-norcal-anesthesia-chico-asc",
            "name": "Norcal Anesthesia and Pain Affiliates, Inc. / Chico Surgical Affiliates (NPI 1306475645)",
            "type": "Healthcare Provider",
            "role": "Chico 3-OR AAAHC-Accredited Interventional Pain ASC (0 OIG LEIE / 0 DOJ Charges)",
            "exposure_spend_note": "$4,411,945.37 CY24 Part B ($7,906.71/bene; 558 benes; DOWN 15.0% YoY from $5.19M CY23).",
            "political_activity_note": None,
            "case_ids": ["w23-cms-partb-ambulance-and-pain-asc-outliers-horizon-oc-chico-surgical-2022-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w23-edward-young-md",
            "name": "Edward Young, MD (NPI 1447324850)",
            "type": "Healthcare Provider",
            "role": "Tarzana Dermatologist — Riverside Medical Clinic Inc Reassignment (0 OIG / 0 DOJ)",
            "exposure_spend_note": "$1,244,466.08 CY24 Part B (2.80x YoY; cross-specialty EMG/NCS; Riverside Medical Clinic Inc 370 PAs).",
            "political_activity_note": None,
            "case_ids": ["w23-cms-partb-cross-specialty-emg-outliers-young-azar-2022-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w23-edward-azar-dpm",
            "name": "Edward Azar, DPM (NPI 1003291832)",
            "type": "Healthcare Provider",
            "role": "Ontario/Montclair Podiatrist — Azar Foot & Ankle & SCPMG Reassignment (0 OIG / 0 DOJ)",
            "exposure_spend_note": "$2,027,308.50 CY24 Part B ($1,231,415.71 [60.7%] suppressed; 534 N Campus Ave, Ontario; distinct from ent-montclair-palo-verde-cluster).",
            "political_activity_note": None,
            "case_ids": ["w23-cms-partb-cross-specialty-emg-outliers-young-azar-2022-2024"],
            "corruption_ids": [],
        },
        # Track 2: IRS TEOS Form 990 XMLs (6 approved nonprofits)
        {
            "id": "ent-w23-chca",
            "name": "Community Health Centers of America (EIN 82-1948361)",
            "type": "Nonprofit",
            "role": "Salida Health Clinic Nonprofit ($52.03M TY25 Rev; Disclosed Schedule L)",
            "exposure_spend_note": "$1,130,000 Sched L Part IV; $185,470 Part X Line 5 receivable vs. $6,018,876 Line 22 operational loan TO charity.",
            "political_activity_note": None,
            "case_ids": ["w23-irs-xml-schedule-l-related-party-chca-mountain-valley-debtwave-2022-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w23-mountain-valley-cfs",
            "name": "Mountain Valley Child and Family Services Inc. (EIN 94-2742653)",
            "type": "Nonprofit",
            "role": "Nevada City Rural STRTP ($8.94M GovGrants; Disclosed Schedule L)",
            "exposure_spend_note": "$1,033,406 TY22 Sched L Part IV across 12 family-employment & facility/supply transactions (4/4 indep. board).",
            "political_activity_note": None,
            "case_ids": ["w23-irs-xml-schedule-l-related-party-chca-mountain-valley-debtwave-2022-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w23-debtwave-credit-counseling",
            "name": "DebtWave Credit Counseling Inc. (EIN 91-2156504)",
            "type": "Nonprofit",
            "role": "Escondido Fee-Based 501(c)(3) Credit Counselor (Disclosed Schedule L)",
            "exposure_spend_note": "$547,425 TY23 Sched L Part IV IT consulting to Board Chairman's Triple Three Inc (18.95% of rev; 4.74x net assets).",
            "political_activity_note": None,
            "case_ids": ["w23-irs-xml-schedule-l-related-party-chca-mountain-valley-debtwave-2022-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w23-san-diego-made",
            "name": "San Diego Made (EIN 92-2808547)",
            "type": "Nonprofit",
            "role": "San Diego Arts Nonprofit (Disclosed Unwritten Officer-Affiliated Loan)",
            "exposure_spend_note": "$260,833 TY25 Part X Line 5 unwritten officer-affiliated loan (Line 22 = $0; board-approved; Corp. Code § 5236 red flag).",
            "political_activity_note": None,
            "case_ids": ["w23-irs-xml-partx-verified-officer-loans-sd-made-golden-state-crestmont-2024-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w23-golden-state-recuperative",
            "name": "Golden State Recuperative Care Inc. (EIN 84-3519874)",
            "type": "Nonprofit",
            "role": "Los Angeles Recuperative Care Nonprofit (99.999% Gov-Funded; -$590K Net Assets)",
            "exposure_spend_note": "$249,784 TY25 Part X Line 5 written loan to CEO Ephrem Tilahun (Line 22 = $0; Corp. Code § 5236 & solvency red flag).",
            "political_activity_note": None,
            "case_ids": ["w23-irs-xml-partx-verified-officer-loans-sd-made-golden-state-crestmont-2024-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w23-crestmont-loft",
            "name": "Crestmont Loft (EIN 45-2913797)",
            "type": "Nonprofit",
            "role": "Bakersfield Residential Care Nonprofit (91.7% Gov-Funded; Two-Way Officer Loans)",
            "exposure_spend_note": "$51,645 Part X Line 5 unwritten loan to Officer Christie O'Neal alongside offsetting $30,344 Line 22 loan FROM Officer Dirk Johnson.",
            "political_activity_note": None,
            "case_ids": ["w23-irs-xml-partx-verified-officer-loans-sd-made-golden-state-crestmont-2024-2025"],
            "corruption_ids": [],
        },
        # Track 3: CA Open FI$Cal & Grants Portal (6 approved grantees)
        {
            "id": "ent-w23-our-global-humanity",
            "name": "Our Global Humanity, Inc. (EIN 83-2211129)",
            "type": "Nonprofit",
            "role": "Lawndale IRS-Revoked (2021) & CA OAG-Delinquent HCAI Grantee",
            "exposure_spend_note": "$1,000,000.00 HCAI cash (>3 yrs post-revocation; 0 Form 990s; still claims 501(c)(3) status on live website).",
            "political_activity_note": None,
            "case_ids": ["w23-ca-fiscal-our-global-humanity-irs-revoked-oag-delinquent-hcai-1m-2021-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w23-zero-net-energy-alliance",
            "name": "Zero Net Energy Alliance / ZNE Alliance (EIN 47-5562137)",
            "type": "Nonprofit",
            "role": "Davis IRS-Revoked (Nov. 2025) Clean-Energy Organization (990 Transparency Gap)",
            "exposure_spend_note": "$2,605,799.74 post-revocation CEC cash ($7.46M multi-year) + $250K City of Richmond sole-source contract (EPIC/municipal rules allow taxable operators).",
            "political_activity_note": None,
            "case_ids": ["w23-ca-fiscal-zero-net-energy-alliance-irs-revoked-cec-and-richmond-2025-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w23-studios4students",
            "name": "Studios4Students (EIN 84-3070745)",
            "type": "Nonprofit",
            "role": "Sacramento IRS-Revoked (May 2022) Arts Payee (CAC Vendor vs. Grant Caveat)",
            "exposure_spend_note": "$202,545.90 across 66 post-revocation CAC Open FI$Cal payments FY22–FY25 (0 Form 990s).",
            "political_activity_note": None,
            "case_ids": ["w23-ca-fiscal-studios4students-cac-and-eko-multi-purpose-cde-irs-revoked-2022-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w23-eko-multi-purpose-center",
            "name": "EKO Multi Purpose Center, Inc. (EIN 95-3419354)",
            "type": "Nonprofit",
            "role": "Compton IRS-Revoked (Jan. 2026) CDE NPS Payee (Ed. Code § 56366.1 Caveat)",
            "exposure_spend_note": "$12,246.54 exact post-revocation CDE cash ($134.9K FY22–FY25; Ed. Code § 56366.1 permits for-profit NPS schools).",
            "political_activity_note": None,
            "case_ids": ["w23-ca-fiscal-studios4students-cac-and-eko-multi-purpose-cde-irs-revoked-2022-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w23-parent-university",
            "name": "Parent University (EIN 93-3905807)",
            "type": "Nonprofit",
            "role": "Fresno Newly Formed (May 2024) Active IRS 501(c)(3); Dec. 2026 CA OAG Delinquent",
            "exposure_spend_note": "$41,269.29 disbursed (3.5%) of $1.17M reimbursement-based CPUC CASF grant (Dec. 2026 EO BMF rev $108,359 = 10.8x).",
            "political_activity_note": None,
            "case_ids": ["w23-ca-grants-fiscal-parent-university-and-root-and-rebound-oag-delinquent-2024-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w23-root-and-rebound",
            "name": "Root & Rebound (EIN 46-3876220)",
            "type": "Nonprofit",
            "role": "Oakland Active IRS 501(c)(3) ($3.89M Rev); Curable Dec. 2026 CA OAG Delinquency",
            "exposure_spend_note": "$347,798.00 net CY25–26 BSCC cash ($705.8K FY23–25; $55.2K dup reversed) + $717,426 CDCR grant.",
            "political_activity_note": None,
            "case_ids": ["w23-ca-grants-fiscal-parent-university-and-root-and-rebound-oag-delinquent-2024-2026"],
            "corruption_ids": [],
        },
        # Track 4: GSA FAC Single Audits (6 entities; City of Richmond SHARED across Track 3 & Track 4)
        {
            "id": "ent-w23-esperanza-ffa",
            "name": "Esperanza Foster Family Agency, Inc. (EIN 30-0710790)",
            "type": "Nonprofit",
            "role": "Fresno Title IV-E Foster Care Provider (Adverse Opinion; Unmodified GAAP)",
            "exposure_spend_note": "$450,000 formal Known Questioned Costs (former-executive settlement charged to Title IV-E) on $1.30M SEFA.",
            "political_activity_note": None,
            "case_ids": ["w23-fac-esperanza-ffa-fy24-adverse-title-ive-450k-exec-settlement-qc-2024-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w23-city-of-merced",
            "name": "City of Merced (EIN 94-6000371)",
            "type": "Local Government",
            "role": "Merced County Municipality (Distinct from ent-mission-merced; Dual Qualified, $0 QC)",
            "exposure_spend_note": "Dual Qualified (SLFRF/HOME); 100% failure across $23.36M sampled SLFRF contracts; $3.19M SEFA misstatements ($0 formal QC).",
            "political_activity_note": None,
            "case_ids": ["w23-fac-city-of-merced-fy25-dual-qualified-slfrf-home-23m-contracts-2025-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w23-city-of-richmond",
            "name": "City of Richmond (EIN 94-6000403)",
            "type": "Local Government",
            "role": "Contra Costa Municipality (Shared Entity: FY25 7-Yr RHA Disclaimer & $250K ZNE Contract)",
            "exposure_spend_note": "7th-year Triple Disclaimer strictly on $31.88M RHA/BTA ($0 City federal QC; General Fund & $11.42M SEFA Unmodified) + $250K sole-source ZNE Alliance contract.",
            "political_activity_note": None,
            "case_ids": [
                "w23-ca-fiscal-zero-net-energy-alliance-irs-revoked-cec-and-richmond-2025-2026",
                "w23-fac-city-of-richmond-fy25-7yr-triple-disclaimer-rha-31-9m-2025-2026",
            ],
            "corruption_ids": [],
        },
        {
            "id": "ent-w23-university-of-la-verne",
            "name": "University of La Verne (EIN 95-1644026)",
            "type": "Higher Education",
            "role": "La Verne Private University (18-Day Title IV Excess-Cash Timing Violation; Unmodified)",
            "exposure_spend_note": "$9,872,238 timing QC on $10.66M Title IV drawdown (disbursed to students, interest applied, NOT missing/stolen).",
            "political_activity_note": None,
            "case_ids": ["w23-fac-la-verne-scintillon-loma-linda-fy25-cash-mgmt-and-ntia-qc-2025-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w23-scintillon-institute",
            "name": "The Scintillon Institute (EIN 45-4323888)",
            "type": "Nonprofit",
            "role": "San Diego Biomedical Research Nonprofit (Unmodified Opinions; Potential QC Only)",
            "exposure_spend_note": "~$900,000 auditor-noted potential QC / unliquidated AP indirect drawdowns from NIH/DoD R&D ($0 formal Known QC).",
            "political_activity_note": None,
            "case_ids": ["w23-fac-la-verne-scintillon-loma-linda-fy25-cash-mgmt-and-ntia-qc-2025-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w23-loma-linda-university",
            "name": "Loma Linda University (EIN 95-1816009)",
            "type": "Higher Education",
            "role": "Loma Linda Private University (Qualified ONLY on NTIA 11.028; $185.72M SEFA)",
            "exposure_spend_note": "$176,003 formal Known QC on NTIA broadband prepayment timing/FFR reporting (GAAP & other major programs Unmodified).",
            "political_activity_note": None,
            "case_ids": ["w23-fac-la-verne-scintillon-loma-linda-fy25-cash-mgmt-and-ntia-qc-2025-2026"],
            "corruption_ids": [],
        },
    ]
    assert len(entities) == 22
    _assert_hygiene_clean(entities, "wave23_entities")
    return entities


def build_wave23_timeline_events() -> list[dict[str, Any]]:
    """Build 8 chronological Wave 23 timeline milestones (all <= 2026-12-26)."""
    events = [
        {
            "id": "tl-w23-cms-partb-cy24-outliers-2024-12",
            "date": "2024-12-31",
            "year": 2024,
            "track": "waste",
            "title": "Four Uncharged CA Medicare Part B Outliers Total $9.10M Across Ambulance, Cross-Specialty EMG & Pain ASC",
            "amount_display": "$9.10M CY24 Part B (4 NPIs)",
            "summary": (
                "CMS CY2024 Part B data documents Horizon OC LLC ($1.41M, 3.1x YoY), Dr. Edward Young, MD "
                "($1.24M, Riverside Medical Clinic Inc), Dr. Edward Azar, DPM ($2.03M / $1.23M suppressed, "
                "SCPMG), and Chico Surgical Affiliates ($4.41M, down 15% YoY; 3-OR AAAHC ASC), all with 0 "
                "OIG LEIE exclusions."
            ),
            "linked_case_ids": [
                "w23-cms-partb-ambulance-and-pain-asc-outliers-horizon-oc-chico-surgical-2022-2024",
                "w23-cms-partb-cross-specialty-emg-outliers-young-azar-2022-2024",
            ],
            "linked_corruption_ids": [],
            "source_url": "https://data.cms.gov/provider-summary-by-type-of-service/medicare-physician-other-practitioners",
            "source_label": "CMS Medicare Part B CY2024 API & NPPES v2.1",
        },
        {
            "id": "tl-w23-our-global-humanity-hcai-1m-2025-06",
            "date": "2025-06-02",
            "year": 2025,
            "track": "waste",
            "title": "HCAI Completes $1.00M Cash Payout to Our Global Humanity >3 Years After IRS 501(c)(3) Revocation",
            "amount_display": "$1.00M HCAI Cash",
            "summary": (
                "HCAI disburses $750,000 (following $250,000 in Dec. 2024) to Lawndale-based Our Global "
                "Humanity, Inc. (EIN 83-2211129) despite Nov. 2021 IRS auto-revocation and CA OAG "
                "Delinquent status while its website still claims 501(c)(3) status."
            ),
            "linked_case_ids": ["w23-ca-fiscal-our-global-humanity-irs-revoked-oag-delinquent-hcai-1m-2021-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://projects.propublica.org/nonprofits/organizations/832211129",
            "source_label": "CA Open FI$Cal, IRS Auto-Revocation & CA OAG",
        },
        {
            "id": "tl-w23-esperanza-ffa-adverse-fac-2025-10",
            "date": "2025-10-09",
            "year": 2025,
            "track": "waste",
            "title": "GSA FAC Accepts Esperanza FFA FY24 Audit: Adverse Title IV-E Opinion & $450K Executive-Settlement QC",
            "amount_display": "$450K Known QC (Adverse)",
            "summary": (
                "Esperanza Foster Family Agency's FY24 Single Audit logs an Adverse Compliance Opinion on "
                "Title IV-E Foster Care with $450,000 formal Known Questioned Costs over a former-executive "
                "settlement charged to foster care funds (Unmodified GAAP)."
            ),
            "linked_case_ids": ["w23-fac-esperanza-ffa-fy24-adverse-title-ive-450k-exec-settlement-qc-2024-2025"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2024-12-GSAFAC-0000385046",
            "source_label": "GSA Federal Audit Clearinghouse",
        },
        {
            "id": "tl-w23-zne-alliance-richmond-contract-2026-03",
            "date": "2026-03-17",
            "year": 2026,
            "track": "reforms",
            "title": "City of Richmond Awards $250K Sole-Source Contract to IRS-Revoked Zero Net Energy Alliance",
            "amount_display": "$250K Richmond · $2.61M CEC",
            "summary": (
                "Seven days after IRS publicly posts ZNE Alliance's Nov. 2025 auto-revocation, City of "
                "Richmond awards a $250K sole-source lighting contract alongside $2.61M in post-revocation "
                "CEC cash (taxable operators permitted; Form 990 transparency gap)."
            ),
            "linked_case_ids": ["w23-ca-fiscal-zero-net-energy-alliance-irs-revoked-cec-and-richmond-2025-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://pub-richmond.escribemeetings.com/filestream.ashx?DocumentId=61123",
            "source_label": "City of Richmond & CA Open FI$Cal",
        },
        {
            "id": "tl-w23-la-verne-and-loma-linda-fac-2026-03",
            "date": "2026-03-26",
            "year": 2026,
            "track": "waste",
            "title": "GSA FAC Accepts Univ. of La Verne ($9.87M 18-Day Timing QC) & Loma Linda Univ. ($176K NTIA QC)",
            "amount_display": "$9.87M Timing · $176K NTIA QC",
            "summary": (
                "March 2026 FAC filings log University of La Verne's $9.87M 18-day Title IV excess-cash "
                "timing violation (disbursed to students, Unmodified opinions) and Loma Linda University's "
                "Qualified Opinion solely on NTIA 11.028 ($176,003 Known QC)."
            ),
            "linked_case_ids": ["w23-fac-la-verne-scintillon-loma-linda-fy25-cash-mgmt-and-ntia-qc-2025-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000411024",
            "source_label": "GSA Federal Audit Clearinghouse",
        },
        {
            "id": "tl-w23-city-of-richmond-7yr-disclaimer-2026-04",
            "date": "2026-04-01",
            "year": 2026,
            "track": "waste",
            "title": "GSA FAC Accepts City of Richmond FY25 Audit: 7th Consecutive Triple Disclaimer on $31.88M RHA",
            "amount_display": "$31.88M Unaudited RHA ($0 QC)",
            "summary": (
                "City of Richmond's FY25 Single Audit marks a 7th consecutive Triple Disclaimer strictly over "
                "$31.88M unaudited RHA assets and Business-Type Activities ($0 City federal QC; General Fund "
                "& $11.42M SEFA Unmodified)."
            ),
            "linked_case_ids": ["w23-fac-city-of-richmond-fy25-7yr-triple-disclaimer-rha-31-9m-2025-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000412627",
            "source_label": "GSA Federal Audit Clearinghouse",
        },
        {
            "id": "tl-w23-city-of-merced-dual-qualified-fac-2026-08",
            "date": "2026-08-25",
            "year": 2026,
            "track": "waste",
            "title": "GSA FAC Accepts City of Merced FY25 Audit: Dual Qualified Opinions & $23.36M Unvetted SLFRF",
            "amount_display": "$23.36M SLFRF ($0 Formal QC)",
            "summary": (
                "City of Merced's FY25 Single Audit issues Dual Qualified Compliance Opinions (SLFRF & HOME), "
                "100% failure across $23.36M sampled SLFRF contracts, and $3.19M SEFA misstatements ($0 "
                "formal questioned costs)."
            ),
            "linked_case_ids": ["w23-fac-city-of-merced-fy25-dual-qualified-slfrf-home-23m-contracts-2025-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000426650",
            "source_label": "GSA Federal Audit Clearinghouse",
        },
        {
            "id": "tl-w23-scintillon-and-irs-xml-filings-2026-09",
            "date": "2026-09-29",
            "year": 2026,
            "track": "waste",
            "title": "GSA FAC Accepts Scintillon Institute FY25 Audit (~$900K Potential AP Drawdown QC) Alongside 2026 IRS 990 XML Officer-Loan Disclosures",
            "amount_display": "~$900K Potential QC · 3 Officer Loans",
            "summary": (
                "Scintillon Institute's FY25 audit logs Material Weakness 2025-001 (~$900K potential QC on "
                "unliquidated AP indirect drawdowns; Unmodified opinions), alongside 2026 IRS TEOS XML "
                "filings exposing Part-X-verified officer loans at San Diego Made, Golden State Recuperative "
                "Care, and Crestmont Loft."
            ),
            "linked_case_ids": [
                "w23-fac-la-verne-scintillon-loma-linda-fy25-cash-mgmt-and-ntia-qc-2025-2026",
                "w23-irs-xml-partx-verified-officer-loans-sd-made-golden-state-crestmont-2024-2025",
            ],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2025-12-GSAFAC-0000428335",
            "source_label": "GSA FAC & IRS 2026 TEOS Form 990 XMLs",
        },
    ]
    assert len(events) == 8
    for ev in events:
        assert ev["date"] <= AS_OF_DATE, f"Timeline date exceeds cutoff: {ev['date']}"
    _assert_hygiene_clean(events, "wave23_timeline_events")
    return events


def build_wave23_forensics() -> dict[str, Any]:
    """Assemble and assertion-verify the complete Wave 23 forensic output payload."""
    verdict_data = _load(VERDICT_PATH)
    cms_data = _load(CMS_PATH)
    irs_data = _load(IRS_PATH)
    fiscal_data = _load(FISCAL_PATH)
    fac_data = _load(FAC_PATH)

    meta = verdict_data["metadata"]
    sc = meta["summary_counts"]
    assert meta["total_candidates_audited"] == 24
    assert sc["CONFIRMED_UNREPORTED_BREAKTHROUGH"] == 4
    assert sc["CONFIRMED_WITH_CAVEAT"] == 18
    assert sc["REJECT"] == 2
    assert meta["zero_overlap_audit"]["case_ein_npi_uei_overlaps"] == 2
    assert meta["zero_overlap_audit"]["cross_wave23_overlaps"] == 0

    verdicts_by_id: dict[str, dict[str, Any]] = {}
    for track_list in verdict_data["verdicts_by_track"].values():
        for v in track_list:
            verdicts_by_id[v["id"]] = v
    assert len(verdicts_by_id) == 24

    track1 = compute_track1_cms_partb_outliers(cms_data, verdicts_by_id)
    track2 = compute_track2_irs_xml(irs_data, verdicts_by_id)
    track3 = compute_track3_ca_fiscal_and_grants(fiscal_data, verdicts_by_id)
    track4 = compute_track4_fac_single_audits(fac_data, verdicts_by_id)
    headline_discoveries = build_wave23_headline_discoveries()
    assert len(headline_discoveries) == 4

    payload = {
        "metadata": {
            "script": "scripts/forensic_wave23_breakthroughs.py",
            "wave": 23,
            "as_of_date": AS_OF_DATE,
            "generated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "aggregation_policy": "non_additive",
            "skeptic_verdict_summary": {
                "total_audited": 24,
                "confirmed_unreported_breakthrough": 4,
                "confirmed_with_caveat": 18,
                "rejected_and_excluded": 2,
                "approved_for_integration": 22,
                "wave11_overlaps_caught_and_excluded": 2,
                "shared_entities_reused": 1,
                "oig_leie_exclusions_among_4_cms_providers": 0,
                "doj_or_fca_charges_among_4_cms_providers": 0,
            },
            "skeptic_caveats_enforced": [
                "Two Wave 11 overlapping lab candidates ($9.58M combined CY24 Part B) are STRICTLY EXCLUDED from all Wave 23 outputs, cases, entities, and timeline events.",
                "Shared Entity Hygiene: ONE shared `ent-w23-city-of-richmond` (EIN 94-6000403) linked to BOTH Track 3 (ZNE Alliance $250K sole-source contract) and Track 4 (FY25 FAC 7th-year RHA disclaimer); zero conflation of `ent-mission-merced` with `City of Merced` or `ent-montclair-palo-verde-cluster` with `Edward Azar, DPM`.",
                "CMS (4 approved): Uncharged statistical anomalies (0 OIG LEIE, 0 DOJ/FCA); discloses Riverside Medical Clinic Inc (Young), SCPMG + Montclair-vs-Ontario address (534 N Campus Ave, Ontario) + $1.23M suppressed gap (Azar), and 15.0% YoY decline + 3-OR AAAHC ASC context (Chico Surgical Affiliates).",
                "IRS XML (6 approved): Formally disclosed on Schedule L (board-approved where noted); framed as governance / Corp. Code § 5236 red flags, not proven fraud; distinguishes CHCA's $6.02M Line 22 loan TO charity from $185K Line 5 receivable, and Crestmont Loft's offsetting $30.3K Line 22 loan FROM officer.",
                "CA Open FI$Cal & Grants (6 approved): Never overstates statutory 501(c)(3) ineligibility for CEC EPIC/municipal contracts (ZNE Alliance), CAC vendor contracts (Studios4Students), or CDE NPS schools (EKO, Ed. Code § 56366.1); highlights Our Global Humanity's live 501(c)(3) claim despite IRS revocation + OAG Delinquency; notes Parent University newly formed May 2024 (Dec. 2026 EO BMF $108,359 rev = 10.8x vs. $65K TY24 = 18.0x, reimbursement-based) and Root & Rebound's curable state-filing defect.",
                "FAC Single Audits (6 approved): University of La Verne $9.87M is an 18-day excess-cash timing violation (disbursed to students, interest applied, Unmodified opinions), NOT missing/stolen funds; Scintillon ~$900K is auditor-noted potential QC (Unmodified opinions), NOT formal Known QC; Loma Linda management prepayment/timing caveat (Qualified ONLY on NTIA 11.028); Merced & Richmond $0 formal QC (Richmond disclaimer limited to RHA/BTA); Esperanza FFA $450K Adverse Title IV-E Known QC.",
            ],
        },
        "headline_discoveries": headline_discoveries,
        "cms_partb_ambulance_emg_and_pain_asc_outliers": track1,
        "irs_2024_2026_xml_schedule_l_and_officer_loans": track2,
        "ca_fiscal_grants_revoked_and_oag_delinquent": track3,
        "fac_fy24_fy25_single_audits": track4,
        "methodology_and_ethics_disclaimer": (
            "All 24 Wave 23 candidates were adversarially audited by breakthrough-skeptic-23 against live CMS Part B "
            "CY2022–CY2024 APIs, NPPES v2.1, CMS Revalidation, HHS OIG LEIE, untapped 2024 & 2026 IRS TEOS Form 990 "
            "XML archives via HTTP Range, Dec. 2026 IRS Auto-Revocation & CA EO BMF, CA Open FI$Cal, CA Grants "
            "Portal, Dec. 2026 CA OAG Registry, and verbatim FY2024–FY2025 GSA FAC Single Audit PDFs. Two lab "
            "candidates overlapping Wave 11 ($9.58M) were strictly excluded; all 22 approved discoveries are "
            "integrated across 12 cases classified strictly as improper_payments or unverified_spending "
            "(0 confirmed_fraud) under a strict non-additive policy."
        ),
    }
    _assert_hygiene_clean(payload, "wave23_forensics_payload")
    return payload


def main() -> None:
    payload = build_wave23_forensics()
    OUT_JSON.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    cases = build_wave23_cases()
    entities = build_wave23_entities()
    events = build_wave23_timeline_events()
    print(
        f"Generated {OUT_JSON.relative_to(REPO_ROOT)} "
        f"({OUT_JSON.stat().st_size:,} B) — 4 featured discoveries, "
        f"{len(cases)} cases, {len(entities)} new entities, {len(events)} timeline events "
        f"(22/24 skeptic-approved, 2 Wave 11 overlaps strictly excluded, all #372 caveats enforced, 0 hygiene artifacts)."
    )


if __name__ == "__main__":
    main()
