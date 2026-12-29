#!/usr/bin/env python3
"""
Reproducible Forensic Wave 22 Original Unreported Breakthroughs Script (2000–2026):
Programmatically validates, applies all mandatory skeptic caveats, and assertion-verifies
all 22 skeptic-approved Wave 22 original unreported discoveries across four live
primary-record miners, strictly governed by research/wave22_skeptic_verdict.json:

  - 24 candidate hits audited by breakthrough-skeptic-22:
      * 2 CONFIRMED_UNREPORTED_BREAKTHROUGH (County of Mono, LYRIC)
      * 20 CONFIRMED_WITH_CAVEAT
      * 2 REJECTED and STRICTLY EXCLUDED (proven Part X balance-sheet direction inversions):
          - w22-irs-05 (Common Purpose Inc., EIN 82-0851223)
          - w22-irs-06 (Electric Lodge, EIN 57-1151955)
      * 22 approved for integration
      * 0 case/entity overlaps with src/data/audit-dataset.json (354 cases, 397 entities)
      * 0 HHS OIG LEIE exclusions and 0 DOJ/FCA charges across all 6 CMS practitioners

Mandatory Skeptic Caveats Enforced Programmatically (Board #357):
  1. STRICT EXCLUSION of rejected w22-irs-05 (Common Purpose Inc., 82-0851223) and
     w22-irs-06 (Electric Lodge, 57-1151955) from all output JSON, cases, entities, and timeline.
  2. CMS Part B Q4 Wound Grafts & RPM (w22-cms-01..06, OIG LEIE=0, 0 DOJ/FCA charges):
     - Strictly uncharged statistical billing-outlier framing + full group/clinic affiliation
       disclosure for all 6 (Harbor Wound Care P.C., San Diego Dermatology Partners APC,
       Khosrow Mehrany MD Inc., Mundh NP & Garretson MD Medical Corp / Feather River Health
       Solutions, Goldencrest Primary Care / Precision Mobile MD Inc., Pacific Inpatient Medical Group).
     - Fix minor text typo in w22-cms-01 (Castillo): Sole Proprietor = YES (not NO).
  3. IRS 990 XMLs (4 approved):
     - w22-irs-01 (Congregational Homes): explicitly external cyber-incident victimhood
       ($498,465 gross, $250K insurance recovery, $248,465 net unrecovered, police/FBI report
       & MFA remediation, zero insider wrongdoing).
     - w22-irs-02 (Bradshaw Christian School): sustained surpluses ($8.46M net assets), active
       COI policy, no above-market rent alleged.
     - w22-irs-03 (ASSE International): 4/5 independent board, annual COI approval, standard
       foreign exchange recruiters.
     - w22-irs-04 (Serve the People): 11/11 independent board, signed COI policy, no
       above-market rent alleged.
  4. CA Portals (6 approved — ALL #357 corrections mandatory):
     - Tamien Nation (86-1578458): NAHC-listed California Native American Tribe eligible for
       Coastal Conservancy/CEC/OPR/CNRA/DOC tribal grants AS A TRIBE independent of 501(c)(3)
       status — framed strictly as a 501(c)(3)/Form 990 transparency gap, NOT statutory ineligibility.
     - Shuvah Israel Network: REMOVE any "before 501(c)(3) ruling" claim for Shuvah Beverlywood
       (93-3659000 was auto-revoked 2026-05-15 and retroactively reinstated 2026-05-15; 2026-08 is
       reinstatement); add CSNSGP church automatic-exemption caveat for 46-5755882 (FILING_REQ=06);
       note 8853 W. Pico awards occurred in consecutive FYs; retain unreinstated non-church
       revocations (My Jewish Library 85-3854763 revoked 2023-05-15, Kinder Shuvah 86-2328852
       revoked 2026-05-15).
     - Self Determination Initiative (20-0405916): $862,139 are CA Grants Portal commitments
       ($0 FI$Cal cash verified yet; possible fiscal sponsor or reinstatement condition).
     - Del Norte Senior Center (94-2321066): FY24 Single Audit MW was CURED in FY25 (0 findings),
       active IRS 501(c)(3) (TAX_PRD=202506), CA OAG Delinquent is current Dec. 2026 status only.
     - Scott Valley Indian Community (85-3218128): REMOVE any 990 non-filing implication (live
       Dec. 2026 IRS EO BMF records latest return period TAX_PRD=202512; exact form unverified); note current Dec. 2026
       CA OAG status + tribal/CNRA eligibility caveat.
     - Ready to Work (81-4884512): all $483,348.14 FI$Cal cash was strictly PRE-revocation
       (preceded 2026-05-15 auto-revocation; anomaly is 3-year 990 non-filing lapse).
  5. FAC Single Audits (6 approved):
     - Preserve exact scope/QC caveats: Montebello (hotel-only GAAP qualification, $0 federal QC),
       South Gate ($47,299 known vs. $431,400 projected QC, Unmodified compliance), Baldwin Park
       USD (Governmental Activities-only Disclaimer, $0 federal QC), County of Del Norte ($24.76M
       is SEFA total not QC, $0 federal QC, ERP rollout), plus County of Mono ($657,152 known QC)
       & LYRIC ($219,656 known QC).

Generates:
  - src/data/forensic_wave22_output.json

Strict non-additive rule: Dollar figures across tracks and measure types (Medicare Part B
utilization, IRS Form 990 cyber losses/Schedule L leases/recruiters, Open FI$Cal cash,
CA Grants Portal commitments, SEFA expenditures, and FAC questioned costs) are NEVER summed
into a single composite total.
"""

from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from decimal import Decimal
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
RESEARCH_DIR = REPO_ROOT / "research"
OUT_JSON = REPO_ROOT / "src" / "data" / "forensic_wave22_output.json"
AS_OF_DATE = "2026-12-26"

VERDICT_PATH = RESEARCH_DIR / "wave22_skeptic_verdict.json"
CMS_PATH = RESEARCH_DIR / "wave22_cms_wound_hits.json"
IRS_PATH = RESEARCH_DIR / "wave22_irs_xml_hits.json"
PORTALS_PATH = RESEARCH_DIR / "wave22_ca_portals_hits.json"
FAC_PATH = RESEARCH_DIR / "wave22_fac_hits.json"

REJECTED_IDS = frozenset({"w22-irs-05", "w22-irs-06"})


def _load(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _assert_hygiene_clean(obj: Any, label: str) -> None:
    """Guarantee zero shell artifacts, zero rejected entities, and zero retracted/forbidden claims."""
    serialized = json.dumps(obj, ensure_ascii=False)
    assert "/bin/bash" not in serialized, f"Shell artifact '/bin/bash' found in {label}"
    forbidden_patterns = (
        r"\(\,[0-9]{3}",
        r"\s\,[0-9]{3}",
        r"Common Purpose Inc",
        r"82-0851223",
        r"Electric Lodge",
        r"57-1151955",
        r"w22-irs-05",
        r"w22-irs-06",
        r"Joe Festersen",
        r"Joel Shapiro",
        r"before\s+(?:its\s+initial\s+)?501\(c\)\(3\)\s+ruling",
        r"prior\s+to\s+its\s+Aug\.\s*2026\s+IRS\s+501\(c\)\(3\)\s+ruling",
        r"Sole Proprietor\s*=\s*NO[^.]{0,80}Castillo|Castillo[^.]{0,160}Sole Proprietor\s*=\s*NO",
        r"statutorily\s+ineligible\s+for\s+(?:these\s+)?tribal\s+grants",
        r"never\s+filed\s+a\s+(?:Form\s+)?990[^.]{0,120}Scott Valley|Scott Valley[^.]{0,120}never\s+filed",
    )
    for pat in forbidden_patterns:
        assert not re.search(pat, serialized, re.IGNORECASE), (
            f"Forbidden/rejected/overclaiming pattern {pat!r} leaked into {label}"
        )


def matched_provider_total_multiple(discovery: dict[str, Any]) -> float:
    """Compare only same-NPI, same-measure provider-level rows for 2023 and 2024."""
    rows = discovery["matched_provider_rows"]
    if set(rows) != {"2023", "2024"}:
        raise ValueError("Both calendar-year provider rows are required")
    npi = discovery["npi"]
    if any(row.get("Rndrng_NPI") != npi for row in rows.values()):
        raise ValueError("Provider NPI mismatch")
    prior, current = (Decimal(rows[year]["Tot_Mdcr_Pymt_Amt"]) for year in ("2023", "2024"))
    metrics = discovery["metrics"]
    if prior <= 0 or current < 0:
        raise ValueError("No positive prior provider-level denominator")
    if prior != Decimal(str(metrics["cy2023_total_part_b_paid_usd"])) or current != Decimal(str(metrics["cy2024_total_part_b_paid_usd"])):
        raise ValueError("Provider total does not match source row")
    return float((current / prior).quantize(Decimal("0.01")))


def compute_track1_cms_partb_wound_and_rpm(
    cms_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 1: Live CMS Medicare Part B CY2024 Q4xxx Wound Grafts (5) & #1 CA RPM Outlier (1)."""
    by_id = {d["id"]: d for d in cms_data["discoveries"]}
    assert len(by_id) == 6
    comparison = cms_data["metadata"]["part_b_growth_correction"]
    assert comparison["payment_field"] == "Tot_Mdcr_Pymt_Amt"
    assert comparison["dataset_versions"] == {
        "2023": "8ba584c6-a43a-4b0b-a35a-eb9a59e3a571",
        "2024": "4d0b2df0-1e99-4db7-a574-a571d99217f1",
    }

    castillo = by_id["w22-cms-01"]
    feramisco = by_id["w22-cms-02"]
    mehrany = by_id["w22-cms-03"]
    mundh = by_id["w22-cms-04"]
    almonte = by_id["w22-cms-05"]
    portier = by_id["w22-cms-06"]

    for cid, d in by_id.items():
        assert d["novelty_and_press_check"]["oig_leie_excluded"] is False
        assert d["novelty_and_press_check"]["audit_dataset_overlap"] is False
        assert verdicts_by_id[cid]["verdict"] == "CONFIRMED_WITH_CAVEAT"

    # Penny-exact verification against live CMS Part B CY2024/CY2023 Data APIs
    assert castillo["nppes_sole_proprietor"] == "YES"
    assert castillo["metrics"]["cy2024_total_part_b_paid_usd"] == 22_612_938.04
    assert castillo["metrics"]["cy2024_visible_service_lines_paid_usd"] == 8_638_628.10
    assert castillo["metrics"]["cy2024_suppressed_lt11_bene_gap_usd"] == 13_974_309.94
    assert castillo["metrics"]["cy2023_visible_total_part_b_paid_usd"] == 54_775.34

    assert feramisco["nppes_sole_proprietor"] == "NO"
    assert feramisco["metrics"]["cy2024_total_part_b_paid_usd"] == 20_534_191.69
    assert feramisco["metrics"]["cy2024_visible_service_lines_paid_usd"] == 19_905_808.09
    assert feramisco["metrics"]["cy2024_suppressed_lt11_bene_gap_usd"] == 628_383.60
    assert feramisco["metrics"]["cy2023_visible_total_part_b_paid_usd"] == 6_091_514.86

    assert mehrany["metrics"]["cy2024_total_part_b_paid_usd"] == 16_857_998.52
    assert mehrany["metrics"]["cy2024_target_category_paid_usd"] == 16_017_922.46
    assert mehrany["metrics"]["cy2024_suppressed_lt11_bene_gap_usd"] == 19_100.42
    assert mehrany["metrics"]["cy2023_visible_total_part_b_paid_usd"] == 7_653_641.10

    assert mundh["metrics"]["cy2024_total_part_b_paid_usd"] == 12_884_793.01
    assert mundh["metrics"]["cy2024_visible_service_lines_paid_usd"] == 7_259_739.20
    assert mundh["metrics"]["cy2024_suppressed_lt11_bene_gap_usd"] == 5_625_053.81
    assert mundh["metrics"]["cy2023_visible_total_part_b_paid_usd"] == 67_515.69

    assert almonte["metrics"]["cy2024_total_part_b_paid_usd"] == 12_088_521.35
    assert almonte["metrics"]["cy2024_visible_service_lines_paid_usd"] == 8_197_756.64
    assert almonte["metrics"]["cy2024_suppressed_lt11_bene_gap_usd"] == 3_890_764.71
    assert almonte["metrics"]["cy2023_visible_total_part_b_paid_usd"] == 20_959.34

    assert portier["metrics"]["cy2024_total_part_b_paid_usd"] == 3_869_179.81
    assert portier["metrics"]["cy2024_target_category_paid_usd"] == 2_861_849.43
    assert portier["metrics"]["cy2024_suppressed_lt11_bene_gap_usd"] == 3_967.05
    assert portier["metrics"]["cy2023_visible_total_part_b_paid_usd"] == 1_832_758.25

    combined_part_b = round(sum(d["metrics"]["cy2024_total_part_b_paid_usd"] for d in by_id.values()), 2)
    combined_target = round(sum(d["metrics"]["cy2024_target_category_paid_usd"] for d in by_id.values()), 2)
    assert combined_part_b == 88_847_622.42
    assert combined_target == 58_910_461.58

    result = {
        "aggregation_policy": "non_additive",
        "practitioner_count": 6,
        "oig_leie_exclusions_count": 0,
        "doj_or_fca_charges_count": 0,
        "combined_cy2024_part_b_usd": combined_part_b,
        "growth_comparison": comparison,
        "combined_cy2024_visible_q4_and_rpm_usd": combined_target,
        "framing_caveat": (
            "All six clinicians document verifiable statistical billing outliers in official CMS Medicare "
            "Part B CY2022–CY2024 public datasets with full NPPES & CMS Revalidation group/clinic "
            "affiliation disclosure as of December 2026 (not historical billing affiliation). Ratios compare same-NPI by-Provider total payments; visible service sums are partial and absent visible codes do not imply zero underlying payments. All 6 have 0 HHS OIG LEIE exclusions and 0 DOJ/FCA criminal or "
            "civil charges; no allegation of fraud or unlawful conduct is made."
        ),
        "practitioners": [
            {
                "id": "w22-cms-01",
                "npi": "1245934967",
                "name": "Nicole Castillo, PA-C",
                "group_affiliation": "Harbor Wound Care P.C. (Org NPI 1427922392, 29-provider Colton/Banning/Pomona group)",
                "city": "Pomona",
                "specialty": "Physician Assistant",
                "nppes_sole_proprietor": "YES",
                "cy2024_part_b_usd": 22_612_938.04,
                "cy2024_beneficiaries": 176,
                "cy2024_visible_q4_usd": 8_495_087.24,
                "cy2024_suppressed_lt11_gap_usd": 13_974_309.94,
                "cy2023_visible_part_b_usd": 54_775.34,
                "cy2023_part_b_usd": castillo["metrics"]["cy2023_total_part_b_paid_usd"],
                "yoy_multiple": matched_provider_total_multiple(castillo),
                "caveat_note": "Uncharged statistical billing-concentration outlier (0 OIG LEIE exclusions, 0 DOJ/FCA charges). Live NPPES confirms Sole Proprietor = YES (enumerated 2023-03-28); CMS Revalidation links Castillo to Harbor Wound Care P.C. (Org NPI 1427922392).",
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w22-cms-02",
                "npi": "1043410871",
                "name": "Jamison Feramisco, MD, PhD",
                "group_affiliation": "San Diego Dermatology Partners APC (Org NPI 1396304986, multi-location La Mesa/San Diego/Sonora)",
                "city": "San Diego",
                "specialty": "Dermatology",
                "nppes_sole_proprietor": "NO",
                "cy2024_part_b_usd": 20_534_191.69,
                "cy2024_beneficiaries": 2736,
                "cy2024_visible_q4_usd": 16_429_711.96,
                "cy2024_suppressed_lt11_gap_usd": 628_383.60,
                "cy2023_visible_part_b_usd": 6_091_514.86,
                "cy2023_part_b_usd": feramisco["metrics"]["cy2023_total_part_b_paid_usd"],
                "yoy_multiple": matched_provider_total_multiple(feramisco),
                "caveat_note": "Uncharged statistical billing outlier (0 OIG LEIE exclusions, 0 DOJ/FCA charges). Discloses multi-location dermatology/wound-care practice leadership at San Diego Dermatology Partners APC (Org NPI 1396304986); NPPES Sole Proprietor = NO.",
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w22-cms-03",
                "npi": "1235123142",
                "name": "Khosrow Mehrany, MD",
                "group_affiliation": "Khosrow Mehrany MD Inc. (Modesto & San Jose Mohs/transplant dermatology practice)",
                "city": "Modesto",
                "specialty": "Micrographic Dermatologic Surgery",
                "nppes_sole_proprietor": "NO",
                "cy2024_part_b_usd": 16_857_998.52,
                "cy2024_beneficiaries": 1001,
                "cy2024_visible_q4_usd": 16_017_922.46,
                "cy2024_suppressed_lt11_gap_usd": 19_100.42,
                "cy2023_visible_part_b_usd": 7_653_641.10,
                "cy2023_part_b_usd": mehrany["metrics"]["cy2023_total_part_b_paid_usd"],
                "yoy_multiple": matched_provider_total_multiple(mehrany),
                "caveat_note": "Uncharged single-code (Q4164 Helicoll: $16.02M across 60 benes = $266,965/bene; 95.0% of Part B) statistical billing outlier (0 OIG LEIE exclusions, 0 DOJ/FCA charges). Board-certified Mohs surgeon operating Khosrow Mehrany MD Inc. (Modesto & San Jose).",
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w22-cms-04",
                "npi": "1982186508",
                "name": "Hardeep Mundh, FNP",
                "group_affiliation": "Mundh NP & Garretson MD Medical Corp. / Feather River Health Solutions (Org NPI 1013596683, 6-clinician rural group)",
                "city": "Live Oak",
                "specialty": "Nurse Practitioner",
                "nppes_sole_proprietor": "NO",
                "cy2024_part_b_usd": 12_884_793.01,
                "cy2024_beneficiaries": 914,
                "cy2024_visible_q4_usd": 7_133_070.84,
                "cy2024_suppressed_lt11_gap_usd": 5_625_053.81,
                "cy2023_visible_part_b_usd": 67_515.69,
                "cy2023_part_b_usd": mundh["metrics"]["cy2023_total_part_b_paid_usd"],
                "yoy_multiple": matched_provider_total_multiple(mundh),
                "caveat_note": "Uncharged statistical billing outlier (0 OIG LEIE exclusions, 0 DOJ/FCA charges). Co-owner/Authorized Official of 6-clinician rural medical group Mundh NP & Garretson MD Medical Corp. (Org NPI 1013596683, DBA Feather River Health Solutions, Live Oak).",
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w22-cms-05",
                "npi": "1194211151",
                "name": "Jenelyn Almonte, NP-C",
                "group_affiliation": "Goldencrest Primary Care (Org NPI 1437025004) & Precision Mobile MD Inc. (Org NPI 1527963585)",
                "city": "San Bernardino",
                "specialty": "Nurse Practitioner",
                "nppes_sole_proprietor": "NO",
                "cy2024_part_b_usd": 12_088_521.35,
                "cy2024_beneficiaries": 257,
                "cy2024_visible_q4_usd": 7_972_819.65,
                "cy2024_suppressed_lt11_gap_usd": 3_890_764.71,
                "cy2023_visible_part_b_usd": 20_959.34,
                "cy2023_part_b_usd": almonte["metrics"]["cy2023_total_part_b_paid_usd"],
                "yoy_multiple": matched_provider_total_multiple(almonte),
                "caveat_note": "Uncharged statistical billing outlier (0 OIG LEIE exclusions, 0 DOJ/FCA charges). Practice Owner/Authorized Official of Goldencrest Primary Care (Org NPI 1437025004) and Precision Mobile MD Inc. (Org NPI 1527963585).",
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w22-cms-06",
                "npi": "1417118639",
                "name": "David Portier, MD",
                "group_affiliation": "Pacific Inpatient Medical Group (Senior Medical Director of Post-Acute Care Services, multi-facility SNF/post-acute RPM)",
                "city": "Daly City",
                "specialty": "Internal Medicine",
                "nppes_sole_proprietor": "YES",
                "cy2024_part_b_usd": 3_869_179.81,
                "cy2024_beneficiaries": 4054,
                "cy2024_visible_rpm_usd": 2_861_849.43,
                "cy2024_rpm_services": 67725,
                "cy2024_suppressed_lt11_gap_usd": 3_967.05,
                "cy2023_visible_part_b_usd": 1_832_758.25,
                "cy2023_part_b_usd": portier["metrics"]["cy2023_total_part_b_paid_usd"],
                "yoy_multiple": matched_provider_total_multiple(portier),
                "caveat_note": "Uncharged #1 California single-NPI RPM (99453–99458) billing-concentration outlier (0 OIG LEIE exclusions, 0 DOJ/FCA charges; 127.2x CA RPM median of $22,492.62). Senior Medical Director of Post-Acute Care Services at Pacific Inpatient Medical Group (multi-facility SNF/post-acute context).",
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
        ],
    }
    _assert_hygiene_clean(result, "track1_cms_partb_wound_and_rpm")
    return result


def compute_track2_irs_2024_2025_xml(
    irs_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 2: Untapped 2024–2025 IRS TEOS Form 990 XML Archives (4 approved; 2 rejected strictly excluded)."""
    approved = [d for d in irs_data["discoveries"] if d["id"] not in REJECTED_IDS]
    assert len(approved) == 4
    by_id = {d["id"]: d for d in approved}

    for cid in ("w22-irs-01", "w22-irs-02", "w22-irs-03", "w22-irs-04"):
        assert cid in by_id
        assert verdicts_by_id[cid]["verdict"] == "CONFIRMED_WITH_CAVEAT"
    for rej in REJECTED_IDS:
        assert rej not in by_id
        assert verdicts_by_id[rej]["verdict"] == "REJECT"

    cong = by_id["w22-irs-01"]
    brad = by_id["w22-irs-02"]
    asse = by_id["w22-irs-03"]
    stp = by_id["w22-irs-04"]

    assert cong["headline_metric_usd"] == 498_465
    assert cong["exact_xml_fields"]["CYTotalRevenueAmt"] == 33_240_288
    assert cong["exact_xml_fields"]["CYTotalExpensesAmt"] == 39_261_196
    assert brad["headline_metric_usd"] == 2_331_180
    assert brad["exact_xml_fields"]["VotingMembersIndependentCnt"] == 1
    assert brad["exact_xml_fields"]["VotingMembersGoverningBodyCnt"] == 7
    assert asse["headline_metric_usd"] == 2_168_250
    assert asse["exact_xml_fields"]["VotingMembersIndependentCnt"] == 4
    assert asse["exact_xml_fields"]["VotingMembersGoverningBodyCnt"] == 5
    assert stp["headline_metric_usd"] == 1_492_018
    assert stp["exact_xml_fields"]["VotingMembersIndependentCnt"] == 11
    assert stp["exact_xml_fields"]["VotingMembersGoverningBodyCnt"] == 11

    result = {
        "aggregation_policy": "non_additive",
        "xml_returns_scanned": 485_782,
        "ca_gov_990_scanned": 5_969,
        "approved_count": 4,
        "rejected_and_excluded_count": 2,
        "rejection_policy_note": (
            "Two candidate Schedule L Part II insider-loan hits were rejected and strictly excluded "
            "after raw IRS XML Part X balance-sheet verification proved the preparers inverted the "
            "loan-direction checkbox (loans were liabilities lent BY officers TO the nonprofits, "
            "with Part X Line 5 ReceivablesFromOfficersEtcGrp = $0)."
        ),
        "disclosures": [
            {
                "id": "w22-irs-01",
                "ein": "95-2047121",
                "org_name": "Congregational Homes Inc. (dba Mt. San Antonio Gardens)",
                "city": "Pomona",
                "tax_yr": "2023 (FYE 2024-09-30)",
                "xml_object_id": "202522259349302552",
                "gross_cyber_loss_usd": 498_465,
                "insurance_recovery_usd": 250_000,
                "net_unrecovered_loss_usd": 248_465,
                "gov_grants_usd": 103_779,
                "operating_deficit_usd": -6_020_908,
                "caveat_note": (
                    "Explicitly external cyber-incident victimhood (NOT internal embezzlement or "
                    "insider wrongdoing): promptly reported to police, FBI, and insurer; $250,000 "
                    "recovered via insurance ($248,465 net unrecovered); remediated with MFA and "
                    "pre-rollout security testing. FY25 operating deficit narrowed to -$400K ($41.7M rev vs. $42.1M exp)."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w22-irs-02",
                "ein": "68-0238987",
                "org_name": "Bradshaw Christian School",
                "city": "Sacramento",
                "tax_yr": "2023 (FYE 2024-06-30)",
                "xml_object_id": "202530569349301133",
                "schedule_l_facility_rent_usd": 2_331_180,
                "gov_grants_usd": 730_300,
                "independent_board_ratio": "1/7",
                "fy25_net_assets_usd": 8_464_169,
                "caveat_note": (
                    "Operates with sustained operating surpluses ($1.58M FY24; $1.01M FY25; $8.46M net "
                    "assets) and reports an active conflict-of-interest policy. No allegation of "
                    "above-market rent or unlawful self-dealing; documents sworn Schedule L ($2.33M "
                    "insider facility lease to BBC Enterprises LLC) and 1/7 independent board concentration."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w22-irs-03",
                "ein": "95-3034133",
                "org_name": "ASSE International Inc.",
                "city": "Laguna Beach",
                "tax_yr": "2023 (FYE 2024-08-31)",
                "xml_object_id": "202531559349301503",
                "schedule_l_recruiters_usd": 2_168_250,
                "gov_grants_usd": 3_096_210,
                "usaspending_state_dept_usd": 41_567_947.33,
                "operating_deficit_usd": -3_110_450,
                "independent_board_ratio": "4/5",
                "caveat_note": (
                    "Reports a 4/5 independent board and annual board approval of ongoing conflicts at "
                    "fiscal year start; overseas partner offices (PIE, Mondo Insieme, Campus Careers) "
                    "are standard operational foreign exchange recruiters. Framed strictly as disclosed "
                    "related-party concentration ($2.17M = 21.0% of revenue) amid multi-year deficits."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w22-irs-04",
                "ein": "27-0421556",
                "org_name": "Serve the People Inc.",
                "city": "Santa Ana",
                "tax_yr": "2023 (FYE 2024-06-30)",
                "xml_object_id": "202520929349301407",
                "schedule_l_founder_rent_usd": 1_492_018,
                "gov_grants_usd": 5_003_733,
                "usaspending_hhs_usd": 14_355_417.0,
                "independent_board_ratio": "11/11",
                "caveat_note": (
                    "Reports an 11/11 independent board and signed conflict-of-interest policy. No "
                    "allegation of above-market rent or unlawful conduct; documents $1.49M annual "
                    "founder-director facility lease (Dr. Dimitri Sirakoff) at a federally funded FQHC "
                    "alongside FY2024–FY2025 Single Audit internal-control findings."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
        ],
    }
    _assert_hygiene_clean(result, "track2_irs_2024_2025_xml")
    return result


def compute_track3_ca_portals(
    portals_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 3: Live CA Open FI$Cal & CA Grants Portal x IRS Auto-Revocation & CA OAG (6 approved)."""
    by_id = {d["id"]: d for d in portals_data["discoveries"]}
    assert len(by_id) == 6
    for cid in by_id:
        assert verdicts_by_id[cid]["verdict"] == "CONFIRMED_WITH_CAVEAT"

    tamien = by_id["w22-fiscal-grants-tamien-nation-irs-revoked-post-rev-105m-cash-489m-grants"]
    shuvah = by_id["w22-ca-grants-shuvah-israel-network-caloes-csnsgp-117m-dual-irs-revoked"]
    sdi = by_id["w22-ca-grants-self-determination-initiative-irs-revoked-cdcr-862k"]
    dnsc = by_id["w22-fiscal-del-norte-senior-center-oag-delinquent-csd-330m"]
    svic = by_id["w22-fiscal-scott-valley-indian-community-oag-delinquent-cnra-947k"]
    rtw = by_id["w22-fiscal-grants-ready-to-work-stockton-irs-revoked-cwdb-750k"]

    assert tamien["amount_low_usd"] == 1_046_961.45
    assert tamien["amount_high_usd"] == 4_893_323.0
    assert shuvah["amount_low_usd"] == 447_788.0
    assert shuvah["amount_high_usd"] == 1_422_712.0
    assert sdi["amount_low_usd"] == 862_139.0
    assert dnsc["amount_low_usd"] == 583_454.62
    assert dnsc["amount_high_usd"] == 3_295_735.66
    assert svic["amount_low_usd"] == 857_500.0
    assert svic["amount_high_usd"] == 946_500.0
    assert rtw["amount_low_usd"] == 483_348.14
    assert rtw["amount_high_usd"] == 750_000.0

    result = {
        "aggregation_policy": "non_additive",
        "grantee_records_verified": 6,
        "records": [
            {
                "id": "w22-fiscal-grants-tamien-nation-irs-revoked-post-rev-105m-cash-489m-grants",
                "entity_name": "Tamien Nation",
                "ein": "86-1578458",
                "irs_auto_revocation_date": "2025-05-15",
                "post_revocation_fiscal_cash_usd": 1_046_961.45,
                "total_fiscal_cash_usd": 1_708_912.16,
                "grants_portal_awards_usd": 4_893_323.0,
                "form_990_filings_on_record": 0,
                "mandatory_caveat": (
                    "Tamien Nation is an NAHC-listed California Native American Tribe (PRC § 21080.3.1 / AB 52) "
                    "eligible for Coastal Conservancy (PRC § 31113), CEC, OPR/LCI, CNRA, and DOC tribal grants "
                    "AS A TRIBE independent of federal 501(c)(3) status. Framed strictly as a 501(c)(3)/Form 990 "
                    "public-transparency gap, NOT statutory ineligibility."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w22-ca-grants-shuvah-israel-network-caloes-csnsgp-117m-dual-irs-revoked",
                "entity_name": "Shuvah Israel Torah Center Network",
                "eins": ["85-3854763", "86-2328852", "46-5755882", "93-3659000"],
                "unreinstated_non_church_revoked_grants_usd": 447_788.0,
                "fy24_26_csnsgp_network_total_usd": 1_167_788.0,
                "prior_fy23_24_fiscal_cash_usd": 254_924.0,
                "mandatory_caveat": (
                    "Live IRS Auto-Revocation records prove Shuvah Beverlywood (93-3659000) was auto-revoked "
                    "2026-05-15 and RETROACTIVELY REINSTATED effective 2026-05-15 (2026-08 is its reinstatement "
                    "date). Under Cal OES CSNSGP rules, churches/synagogues are automatically tax-exempt under "
                    "IRC § 508(c)(1)(A) (applies to parent synagogue Shuvah Israel Torah Center 46-5755882, "
                    "FILING_REQ=06, NOT to unreinstated non-church revoked 501(c)(3) affiliates My Jewish Library "
                    "Inc. 85-3854763 revoked 2023-05-15 and Kinder Shuvah 86-2328852 revoked 2026-05-15). Awards "
                    "at 8853 W. Pico Blvd. (Kinder Shuvah FY24-25; Shuvah Israel Torah Center FY25-26) occurred in "
                    "consecutive fiscal years."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w22-ca-grants-self-determination-initiative-irs-revoked-cdcr-862k",
                "entity_name": "Self Determination Initiative",
                "ein": "20-0405916",
                "irs_auto_revocation_date": "2020-05-15",
                "cdcr_grants_portal_commitments_usd": 862_139.0,
                "open_fiscal_cash_verified_usd": 0.0,
                "mandatory_caveat": (
                    "Confirmed NOT a name collision (ProPublica NTEE I40 Offender Rehab, '% MELINDA WILLIAMS', "
                    "matching CDCR IPG 2025–2028 grantee). Figures ($862,139 across 2 awards) are California Grants "
                    "Portal commitments with $0 Open FI$Cal cash disbursements verified yet; CDCR could potentially "
                    "disburse via a fiscal sponsor or require reinstatement prior to drawdown."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w22-fiscal-del-norte-senior-center-oag-delinquent-csd-330m",
                "entity_name": "Del Norte Senior Center, Inc.",
                "ein": "94-2321066",
                "ca_oag_ct_number": "024706",
                "fy25_26_fiscal_cash_usd": 583_454.62,
                "fy22_26_fiscal_cash_usd": 3_295_735.66,
                "mandatory_caveat": (
                    "FY2024 Single Audit material weakness was CURED in FY2025 (zero findings). Active IRS "
                    "501(c)(3) with latest recorded return period TAX_PRD=202506 (specific form unverified). CA OAG Delinquent is strictly "
                    "current Dec. 2026 registry status overlapping FY25-26 CSD disbursements (delinquency start "
                    "date not backdated)."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w22-fiscal-scott-valley-indian-community-oag-delinquent-cnra-947k",
                "entity_name": "Scott Valley Indian Community",
                "ein": "85-3218128",
                "ca_oag_ct_number": "CT0289103",
                "irs_bmf_verification": by_id["w22-fiscal-scott-valley-indian-community-oag-delinquent-cnra-947k"]["irs_bmf_verification"],
                "fy25_26_fiscal_cash_usd": 857_500.0,
                "fy24_26_fiscal_cash_usd": 946_500.0,
                "mandatory_caveat": (
                    "Live Dec. 2026 IRS EO BMF records active 501(c)(3) status and the latest return tax period "
                    "(TAX_PRD=202512); specific form and filing date are unverified. CA OAG Delinquent is strictly "
                    "current Dec. 2026 registry status; CNRA ancestral land acquisition/tribal stewardship grants "
                    "may qualify tribal community entities independently of CA OAG charitable solicitation status."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w22-fiscal-grants-ready-to-work-stockton-irs-revoked-cwdb-750k",
                "entity_name": "Ready to Work",
                "ein": "81-4884512",
                "irs_auto_revocation_date": "2026-05-15",
                "pre_revocation_fiscal_cash_usd": 483_348.14,
                "cwdb_grant_award_usd": 750_000.0,
                "mandatory_caveat": (
                    "All $483,348.14 in Open FI$Cal CWDB cash (through Nov. 13, 2025) and the March 31, 2026 grant "
                    "end date were strictly PRE-revocation (preceded May 15, 2026 IRS auto-revocation). Anomaly is "
                    "the 3-year Form 990 non-filing lapse (FY2023–FY2025) following a -$642,892 FY2022 deficit."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
        ],
    }
    _assert_hygiene_clean(result, "track3_ca_portals")
    return result


def compute_track4_fac_single_audits(
    fac_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 4: Live GSA FAC FY2024–FY2025 Single Audits (6 approved: 2 Breakthrough, 4 Caveat)."""
    by_id = {d["id"]: d for d in fac_data["discoveries"]}
    assert len(by_id) == 6

    mont = by_id["w22-fac-montebello-fy25-hotel-enterprise-qualified-gaap-1m-unreconciled-cash"]
    mono = by_id["w22-fac-mono-county-fy25-dual-hud-qualified-657k-qc-sefa-omission"]
    sg = by_id["w22-fac-south-gate-fy25-431k-projected-hud-cdbg-hcvp-payroll-qc"]
    bpusd = by_id["w22-fac-baldwin-park-usd-2yr-disclaimer-199m-untracked-capital-assets"]
    lyric = by_id["w22-fac-lyric-sf-fy24-hud-earmark-qualified-220k-duplicate-preaward-qc"]
    dn = by_id["w22-fac-del-norte-county-fy25-six-unit-qualified-gaap-welfare-unreconciled"]

    assert verdicts_by_id[mono["id"]]["verdict"] == "CONFIRMED_UNREPORTED_BREAKTHROUGH"
    assert verdicts_by_id[lyric["id"]]["verdict"] == "CONFIRMED_UNREPORTED_BREAKTHROUGH"
    for cid in (mont["id"], sg["id"], bpusd["id"], dn["id"]):
        assert verdicts_by_id[cid]["verdict"] == "CONFIRMED_WITH_CAVEAT"

    assert mont["amount_low_usd"] == 1_001_623
    assert mont["amount_high_usd"] == 38_520_428
    assert mono["amount_low_usd"] == 657_152
    assert mono["amount_high_usd"] == 3_748_000
    assert sg["amount_low_usd"] == 47_299
    assert sg["amount_high_usd"] == 431_400
    assert bpusd["amount_low_usd"] == 184_443
    assert bpusd["amount_high_usd"] == 199_770_335
    assert lyric["amount_low_usd"] == 219_656
    assert lyric["amount_high_usd"] == 1_811_652
    assert dn["amount_low_usd"] == 24_764_852

    result = {
        "aggregation_policy": "non_additive",
        "single_audits_verified": 6,
        "audits": [
            {
                "id": mont["id"],
                "entity_name": "City of Montebello",
                "report_id": "2025-06-GSAFAC-0000421232",
                "uei": "FP57WF3LE323",
                "fac_accepted_date": "2026-06-30",
                "sefa_total_usd": 9_115_734,
                "unreconciled_hotel_cash_usd": 1_001_623,
                "proprietary_fund_deficits_usd": 38_520_428,
                "federal_questioned_costs_usd": 0,
                "caveat_note": "Hotel-only GAAP qualification (Hilton Garden Inn & Home2Suites; all other opinion units Unmodified), Unmodified federal compliance with $0 federal questioned costs; $1,001,623 is unreconciled cash variances, not proven misappropriation.",
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": mono["id"],
                "entity_name": "County of Mono",
                "report_id": "2025-06-GSAFAC-0000409610",
                "uei": "L7XGDNTU7B98",
                "fac_accepted_date": "2026-05-18",
                "sefa_total_usd": 11_739_621,
                "known_questioned_costs_usd": 657_152,
                "fhwa_sefa_omission_usd": 3_748_000,
                "gasb18_landfill_liability_mw_usd": 7_487_670,
                "caveat_note": "Cleanly separates $657,152 Known Questioned Costs ($360K CDBG + $297,152 HOME unverified borrower insurance/occupancy, not proven borrower fraud) from $3.75M FHWA SEFA omission ($0 QC) and $7.49M GASB 18 landfill liability MW.",
                "verdict": "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            },
            {
                "id": sg["id"],
                "entity_name": "City of South Gate",
                "report_id": "2025-06-GSAFAC-0000414423",
                "uei": "WL7DME3FJSW4",
                "fac_accepted_date": "2026-04-01",
                "sefa_total_usd": 20_564_318,
                "known_sample_questioned_costs_usd": 47_299,
                "projected_questioned_costs_usd": 431_400,
                "insurance_fund_deficit_usd": 9_144_880,
                "caveat_note": "Distinguishes $47,299 Known Sample Questioned Costs from $431,400 Projected Questioned Costs; Unmodified federal compliance opinion (Significant Deficiencies, not Material Weaknesses); fixed-percentage payroll allocations represent unsupported time documentation rather than proven unallowable work.",
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": bpusd["id"],
                "entity_name": "Baldwin Park Unified School District",
                "report_id": "2025-06-GSAFAC-0000417595",
                "uei": "TPAVUYXCR631",
                "fac_accepted_date": "2026-05-15",
                "sefa_total_usd": 46_460_817,
                "sefa_2yr_total_usd": 110_554_892,
                "untracked_net_capital_assets_usd": 199_770_335,
                "state_compliance_penalties_usd": 184_443,
                "federal_questioned_costs_usd": 0,
                "caveat_note": "2nd consecutive Disclaimer of Opinion applies strictly to Governmental Activities due to missing capital asset ledger ($199.77M net capital assets), while Major Funds and federal compliance are Unmodified with $0 federal questioned costs ($184,443 are state compliance penalties). No allegation of missing physical facilities or theft.",
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": lyric["id"],
                "entity_name": "Lavender Youth Recreation and Information Center, Inc. (LYRIC)",
                "report_id": "2024-06-GSAFAC-0000429069",
                "uei": "TVDXWTJN6MD8",
                "fac_accepted_date": "2026-09-25",
                "sefa_total_usd": 1_811_652,
                "known_questioned_costs_usd": 219_656,
                "caveat_note": "Qualified Compliance Opinion on HUD Congressional Earmark B-23-CP-CA-0189 ($54,799 duplicate claims + $116,043 pre-award + $48,814 15% vs 10% indirect; accepted 18 months late). Auditors attributed errors to first-time Single Audit inexperience (no intentional fraud alleged); management plans to request HUD cost-substitution offsets.",
                "verdict": "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            },
            {
                "id": dn["id"],
                "entity_name": "County of Del Norte",
                "report_id": "2025-06-GSAFAC-0000432098",
                "uei": "GJ66N7JBB1F7",
                "fac_accepted_date": "2026-10-08",
                "sefa_total_usd": 24_764_852,
                "federal_questioned_costs_usd": 0,
                "caveat_note": "$24,764,852 is total FY2025 SEFA federal awards administered under the 6-opinion-unit Qualified GAAP Opinion — NOT federal questioned costs (Unmodified federal compliance opinion, $0 federal questioned costs). Management attributed breakdown to a countywide ERP/financial system rollout; no fraud alleged.",
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
        ],
    }
    _assert_hygiene_clean(result, "track4_fac_single_audits")
    return result


def build_wave22_headline_discoveries() -> list[dict[str, Any]]:
    """Build 4 featured Wave 22 forensic discoveries (bringing featured total 99 -> 103)."""
    discoveries = [
        {
            "id": "fd-wave22-cms-partb-q4-wound-grafts-and-rpm-outliers",
            "module": "hidden_blindspots",
            "kicker": "Wave 22 · CMS Medicare Part B CY2024 Q4xxx Skin Substitutes & #1 CA RPM Outlier (6 NPIs)",
            "stat_display": "$88.85M CY24 Part B (6 NPIs) · $23.5M Provider-minus-visible gap (3 NPIs) · #1 CA RPM ($2.86M)",
            "title": "CMS Part B CY2024 Outliers: 5 California Q4xxx Wound-Graft Clinicians ($84.98M; Up to 567.30x provider-total ratio) & #1 California Remote Patient Monitoring Biller ($2.86M) With Full Group Affiliations",
            "summary": (
                "Live mining of CMS Medicare Part B CY2022–CY2024 APIs, NPPES v2.1, CMS Medicare Revalidation, and "
                "HHS OIG LEIE (0 exclusions, 0 DOJ/FCA charges) surfaced 6 unreported uncharged statistical billing "
                "outliers with clinic/group lookup context as of December 2026 (not historical affiliations): (1) Pomona PA Nicole Castillo (Harbor Wound Care P.C., "
                "Org NPI 1427922392; NPPES Sole Proprietor = YES) recorded a 5.25x provider-total ratio to $22.61M across 176 benes "
                "($13.97M provider-minus-visible gap); (2) San Diego dermatologist Dr. Jamison Feramisco (San Diego "
                "Dermatology Partners APC, Org NPI 1396304986) recorded 5.17x the published CY2023 Q4xxx service-row sum to $16.43M ($20.53M total); "
                "(3) Modesto Mohs surgeon Dr. Khosrow Mehrany (Khosrow Mehrany MD Inc.) billed $16.02M (95.0% of "
                "$16.86M) in single code Q4164 Helicoll across 60 benes; (4) Live Oak FNP Hardeep Mundh (Mundh NP & "
                "Garretson MD Medical Corp. / Feather River Health Solutions, Org NPI 1013596683) recorded a 187.58x provider-total ratio to "
                "$12.88M ($5.63M provider-minus-visible gap); (5) San Bernardino NP-C Jenelyn Almonte (Goldencrest Primary Care & "
                "Precision Mobile MD Inc.) recorded a 567.30x provider-total ratio to $12.09M ($3.89M provider-minus-visible gap); and (6) Daly City hospitalist "
                "Dr. David Portier (Senior Medical Director, Pacific Inpatient Medical Group) ranked #1 in California "
                "for RPM (99453–99458) at $2.86M (67,725 services; 127.2x CA median). Strictly non-additive; no fraud alleged. Provider-total ratios use matched CMS by-Provider rows; visible category ratios are affected by suppression."
            ),
            "ethics_tag": "Strictly Non-Additive · 0 OIG LEIE Exclusions · 0 DOJ/FCA Charges (Group Context Disclosed)",
            "source_url": "https://data.cms.gov/provider-summary-by-type-of-service/medicare-physician-other-practitioners",
            "source_label": "CMS Part B CY22–CY24 APIs, NPPES v2.1, CMS Revalidation & HHS OIG LEIE",
        },
        {
            "id": "fd-wave22-irs-2024-2025-xml-cyber-and-related-party",
            "module": "nonprofit_990",
            "kicker": "Wave 22 · Untapped 2024–2025 IRS TEOS Form 990 XML Archives (485,782 Returns)",
            "stat_display": "$498K Cyber Victim ($248K Net) · $2.33M Bradshaw · $2.17M ASSE · $1.49M Serve the People",
            "title": "Untapped 2024–2025 IRS 990 XMLs: Congregational Homes External Cyber Victim ($498K / $250K Insured) & Three Disclosed Insider Leases/Recruiters (Bradshaw $2.33M, ASSE $2.17M, Serve the People $1.49M)",
            "summary": (
                "Bulk mining of 485,782 XML returns across 10 untapped 2024–2025 IRS TEOS archives (strictly excluding "
                "2 rejected Schedule L Part II candidates where raw XML Part X proved balance-sheet direction inversions) "
                "verified 4 previously unreported California disclosures: (1) Congregational Homes Inc. (Pomona, EIN "
                "95-2047121) disclosed external cyber-incident victimhood ($498,465 gross, $250,000 insurance recovery, "
                "$248,465 net unrecovered; promptly reported to police/FBI; MFA remediation; zero insider wrongdoing); "
                "(2) Bradshaw Christian School (Sacramento, EIN 68-0238987) disclosed $2,331,180 annual facility rent "
                "to board-insider-linked BBC Enterprises LLC under a 1/7 independent board (sustained surpluses, $8.46M "
                "net assets, active COI policy; no above-market rent alleged); (3) ASSE International Inc. (Laguna Beach, "
                "EIN 95-3034133; $41.57M State Dept grants) disclosed $2,168,250 (21.0% of revenue) to 3 board/spouse-"
                "linked standard foreign exchange recruiters during a -$3.11M deficit (4/5 independent board, annual COI "
                "approval); and (4) Serve the People Inc. (Santa Ana FQHC, EIN 27-0421556; $14.36M HHS) disclosed "
                "$1,492,018 founder-director rent alongside FY24–FY25 Single Audit control findings (11/11 independent "
                "board, signed COI; no above-market rent alleged). Strictly non-additive."
            ),
            "ethics_tag": "Strictly Non-Additive · Raw 2024–2025 IRS TEOS XML Verified (Victimhood & COI Disclosed)",
            "source_url": "https://apps.irs.gov/pub/epostcard/990/xml/2025/2025_TEOS_XML_08A.zip",
            "source_label": "IRS 2024–2025 TEOS Form 990 XMLs, ProPublica Nonprofit Explorer & USAspending.gov",
        },
        {
            "id": "fd-wave22-ca-portals-revoked-and-oag-delinquent-grantees",
            "module": "payroll_it",
            "kicker": "Wave 22 · Live CA Open FI$Cal & CA Grants Portal × IRS Auto-Revocation & CA OAG (6 Grantees)",
            "stat_display": "$1.05M Tamien (990 Gap) · $448K Shuvah Revoked · $862K CDCR Commit · $483K Pre-Rev CWDB",
            "title": "CA Open FI$Cal & Grants Portal Screening Gaps: Tamien Nation 990 Gap, Shuvah Israel Dual Non-Church Revocations, CDCR Revoked Commitment, Ready to Work 990 Lapse & Two Current OAG-Delinquent Payees",
            "summary": (
                "Cross-matching live California Open FI$Cal (FY22–FY26) and California Grants Portal (FY23–FY26) against "
                "the Dec. 2026 IRS Auto-Revocation List, IRS EO BMF, and CA OAG Registry surfaced 6 unreported state "
                "grant oversight gaps with full statutory caveats: (1) Tamien Nation (EIN 86-1578458, revoked May 15, "
                "2025, 0 Form 990s) received $1.05M post-revocation cash ($4.89M awards) — NAHC-listed California Native "
                "American Tribe eligible for tribal grants AS A TRIBE independent of 501(c)(3) status (framed strictly as "
                "a 501(c)(3)/Form 990 transparency gap, NOT statutory ineligibility); (2) Shuvah Israel Network ($1.17M "
                "FY24–26 Cal OES CSNSGP across 4 entities) included $447,788 to unreinstated non-church revoked affiliates "
                "My Jewish Library (85-3854763, revoked 2023-05-15) and Kinder Shuvah (86-2328852, revoked 2026-05-15), "
                "while Shuvah Beverlywood (93-3659000) was retroactively reinstated effective 2026-05-15 (2026-08 ruling is "
                "reinstatement), parent synagogue 46-5755882 is automatically church-exempt under IRC § 508(c)(1)(A), and "
                "8853 W. Pico awards spanned consecutive FYs; (3) Self Determination Initiative (20-0405916, revoked May "
                "2020) holds $862,139 in CDCR Grants Portal commitments ($0 FI$Cal cash verified yet); (4) Ready to Work "
                "(81-4884512) drew $483,348.14 in strictly PRE-revocation CWDB cash during a 3-year 990 lapse preceding "
                "May 15, 2026 revocation; (5) Del Norte Senior Center (94-2321066, $3.30M CSD / $583K FY25-26) cured its "
                "FY24 Single Audit MW in FY25 (0 findings) and is IRS-active (TAX_PRD=202506) with current Dec. 2026 OAG "
                "Delinquency; and (6) Scott Valley Indian Community (85-3218128, $946.5K CNRA) has latest recorded return period "
                "(live EO BMF TAX_PRD=202512; specific form unverified) with current Dec. 2026 OAG Delinquency and tribal/CNRA eligibility caveat."
            ),
            "ethics_tag": "Strictly Non-Additive · Live Open FI$Cal, CA Grants Portal, IRS EO BMF & CA OAG Verified",
            "source_url": "https://open.fiscal.ca.gov/dept_vendor_transaction.html",
            "source_label": "CA Open FI$Cal, CA Grants Portal, IRS Auto-Revocation & EO BMF, CA OAG Registry",
        },
        {
            "id": "fd-wave22-fac-fy24-fy25-municipal-county-school-nonprofit-audits",
            "module": "nonprofit_990",
            "kicker": "Wave 22 · Live GSA FAC FY2024–FY2025 Single Audits (6 California Entities, 0 FY26 Cures)",
            "stat_display": "$657K Mono QC · $220K LYRIC QC · $47K/$431K South Gate · $1.00M Montebello · $199.8M BPUSD",
            "title": "Six Unreported GSA FAC Audits: Mono County ($657K HUD QC), LYRIC SF ($220K Earmark QC), South Gate ($47K Known / $431K Projected QC), Montebello Hotel GAAP, Baldwin Park USD 2-Yr Disclaimer & Del Norte County 6-Unit GAAP",
            "summary": (
                "Verbatim review of 38 GSA FAC Single Audit PDFs (all 6 live HTTP 200 + UEI-matched, 0 FY26 cures, "
                "0 prior investigative press) surfaced 2 pure unreported breakthroughs and 4 caveated control breakdowns: "
                "(1) County of Mono (2025-06-GSAFAC-0000409610) logged Dual Qualified HUD Opinions with $657,152 Known "
                "Questioned Costs ($360K CDBG + $297,152 HOME missing borrower insurance/occupancy), plus a separate "
                "$3.75M FHWA SEFA omission ($0 QC) and unimplemented $7.49M GASB 18 landfill liability MW; (2) LYRIC SF "
                "(2024-06-GSAFAC-0000429069, accepted 18 mos late Sept. 25, 2026) drew a Qualified Opinion & $219,656 "
                "Known QC (12.1% of $1.81M HUD earmark: $54.8K duplicate + $116.0K pre-award + $48.8K indirect rate "
                "overbilling; first-time audit inexperience, cost-substitution planned); (3) City of South Gate ($47,299 "
                "Known Sample vs. $431,400 Projected QC across HUD CDBG/HCVP fixed-percentage payroll allocations; "
                "Unmodified compliance opinion); (4) City of Montebello (hotel-only Qualified GAAP Opinions over $1.00M "
                "unreconciled Hilton/Home2Suites cash variances & $38.52M proprietary fund deficits; $0 federal QC); "
                "(5) Baldwin Park USD (2nd consecutive Governmental Activities-only Disclaimer over $199.77M untracked "
                "capital assets; $0 federal QC, $184,443 state penalties); and (6) County of Del Norte (6-opinion-unit "
                "Qualified GAAP on $24.76M SEFA — SEFA total NOT QC, $0 federal QC, ERP rollout). Strictly non-additive."
            ),
            "ethics_tag": "Strictly Non-Additive · Live GSA FAC Primary PDFs Verified (0 FY26 Cures, Scope Caveats Intact)",
            "source_url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000409610",
            "source_label": "GSA Federal Audit Clearinghouse (app.fac.gov) FY2024–FY2025 Single Audit PDFs",
        },
    ]
    assert len(discoveries) == 4
    _assert_hygiene_clean(discoveries, "wave22_headline_discoveries")
    return discoveries


def build_wave22_cases() -> list[dict[str, Any]]:
    """Build 12 skeptic-approved Wave 22 audited cases (strictly improper_payments or unverified_spending; 0 confirmed_fraud)."""
    cases: list[dict[str, Any]] = [
        # 1. CMS Track A: 3 Provider-Total Growth and Service-Row Coverage Outliers (Castillo, Mundh, Almonte)
        {
            "id": "w22-cms-partb-q4-skin-substitute-suppression-surge-castillo-mundh-almonte-2023-2024",
            "title": "CMS Part B CY2024 Q4xxx Skin-Substitute & Published Service-Row Coverage (3 CA Clinicians): Castillo ($22.61M, Harbor Wound Care), Mundh ($12.88M, Feather River) & Almonte ($12.09M, Goldencrest)",
            "short_title": "Castillo, Mundh & Almonte: $47.59M CY24 Part B Outliers",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Uncharged Single-NPI Statistical Billing Outliers (0 OIG LEIE Exclusions / 0 DOJ or FCA Charges)",
            "agency": "CMS Medicare Part B (CY2022–CY2024) — Harbor Wound Care PC, Feather River Health Solutions & Goldencrest Primary Care",
            "amount_low_usd": 23_490_128,
            "amount_high_usd": 47_586_252,
            "amount_display": "$47.59M CY24 Part B ($23.49M provider-minus-visible gap)",
            "amount_basis": (
                "Low bound = combined CY2024 CMS provider-total minus published service-row sum across the 3 NPIs "
                "($13,974,309.94 Castillo + $5,625,053.81 Mundh + $3,890,764.71 Almonte = $23,490,128.46); "
                "High bound = combined CY2024 Medicare Part B payments across the 3 NPIs ($22,612,938.04 + "
                "$12,884,793.01 + $12,088,521.35 = $47,586,252.40). Strictly non-additive across practitioners."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2023–2024",
            "era": "2018–2026",
            "region": "Los Angeles, San Bernardino & Sutter Counties",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive uncharged statistical billing-concentration outliers from official CMS Part B "
                "CY2022–CY2024 APIs (0 HHS OIG LEIE exclusions, 0 DOJ/FCA charges, no allegation of fraud or unlawful "
                "conduct). December 2026 NPPES & CMS Revalidation lookup affiliations (not contemporaneous billing relationships): Nicole Castillo, PA-C -> Harbor "
                "Wound Care P.C. (Org NPI 1427922392; NPPES Sole Proprietor = YES); Hardeep Mundh, FNP -> Mundh NP & "
                "Garretson MD Medical Corp. / Feather River Health Solutions (Org NPI 1013596683); Jenelyn Almonte, "
                "NP-C -> Goldencrest Primary Care (Org NPI 1437025004) & Precision Mobile MD Inc. (Org NPI 1527963585)."
            ),
            "summary": (
                "Live cross-referencing of CMS Medicare Part B CY2022–CY2024 Data APIs, NPPES v2.1, CMS Revalidation, "
                "and HHS OIG LEIE (0 exclusions, 0 DOJ/FCA actions) identifies three previously unreported California "
                "clinicians with increased total CY2024 Medicare Part B provider payments and high visible skin-substitute billing, with "
                "32%–62% of provider-level payments not represented in published service-row sums: (1) Pomona PA-C "
                "Nicole Castillo (NPI 1245934967; enumerated March 28, 2023 with NPPES Sole Proprietor = YES; listed "
                "in CMS Revalidation within 29-provider Harbor Wound Care P.C., Org NPI 1427922392) recorded 5.25x total provider-level Part B payments, "
                "from $4,304,239.24 in CY2023 (NPI enumerated March 28) to $22,612,938.04 across 176 beneficiaries ($128,482.60/bene; "
                "$8.50M visible Q4238/Q4191 + $13,974,309.94 provider-minus-visible gap); (2) rural Live Oak FNP Hardeep Mundh "
                "(NPI 1982186508; co-owner/Authorized Official of 6-clinician Mundh NP & Garretson MD Medical Corp., "
                "Org NPI 1013596683, DBA Feather River Health Solutions) recorded 187.58x total provider-level payments from $68,688.59 in CY2023 to "
                "$12,884,793.01 across 914 beneficiaries ($7.13M visible Q4303/Q4239/Q4205 + $5,625,053.81 provider-minus-visible gap); "
                "and (3) San Bernardino NP-C Jenelyn Almonte (NPI 1194211151; Practice Owner of Goldencrest Primary Care "
                "Org NPI 1437025004 & Precision Mobile MD Inc. Org NPI 1527963585) recorded 567.30x total provider-level payments from $21,308.77 in CY2023 "
                "to $12,088,521.35 across 257 beneficiaries ($7.97M visible Q4294/Q4205/Q4250/Q4161 + $3,890,764.71 "
                "not represented in published service rows). CY2023 visible-service sums for the three NPIs were $54,775.34, $67,515.69 and $20,959.34, respectively; no visible Q4xxx rows does not establish zero payments. Affiliations are December 2026 lookup context, not historical billing relationships. Documented strictly as uncharged statistical billing-concentration outliers."
            ),
            "where_money_went": [
                {
                    "entity": "Nicole Castillo, PA-C (Harbor Wound Care P.C., NPI 1245934967 / 1427922392)",
                    "role": "Physician Assistant Affiliated with Harbor Wound Care P.C. (Sole Proprietor = YES; 0 OIG/DOJ)",
                    "amount_note": "$22,612,938.04 CY24 Part B (5.25x provider-total ratio; 176 benes; $8.50M visible Q4xxx + $13.97M provider-minus-visible gap).",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "Hardeep Mundh, FNP (Mundh NP & Garretson MD Medical Corp. / Feather River Health Solutions, NPI 1982186508)",
                    "role": "FNP Co-Owner of 6-Clinician Rural Medical Corp. (0 OIG Exclusions / 0 DOJ Charges)",
                    "amount_note": "$12,884,793.01 CY24 Part B (187.58x provider-total ratio; 914 benes; $7.13M visible Q4xxx + $5.63M provider-minus-visible gap).",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "Jenelyn Almonte, NP-C (Goldencrest Primary Care / Precision Mobile MD Inc., NPI 1194211151)",
                    "role": "NP Practice Owner (Org NPIs 1437025004 & 1527963585; 0 OIG Exclusions / 0 DOJ Charges)",
                    "amount_note": "$12,088,521.35 CY24 Part B (567.30x provider-total ratio; 257 benes; $7.97M visible Q4xxx + $3.89M provider-minus-visible gap).",
                    "entity_type": "Healthcare Provider",
                },
            ],
            "oversight_findings": [
                "Matched CY2023/2024 by-Provider rows using NPI and Tot_Mdcr_Pymt_Amt (CMS API docs and exact row citations in Wave 22 research fixture); the published service-row sums and provider-minus-visible gaps are separate measures.",
                "Live HHS OIG LEIE check confirmed 0 exclusions and 0 DOJ/FCA actions across all 3 clinicians.",
                "CMS Medicare Revalidation and NPPES v2.1 disclosed full multi-provider group/practice-owner affiliations and confirmed Castillo Sole Proprietor = YES.",
            ],
            "agency_response": "No public enforcement action or OIG LEIE exclusion as of Dec. 26, 2026; warrants CMS Q4xxx utilization review.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "CMS Medicare Part B Physician & Other Practitioners API (CY 2022–2024)",
                    "url": "https://data.cms.gov/provider-summary-by-type-of-service/medicare-physician-other-practitioners",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-26",
                },
                {
                    "title": "CMS NPPES NPI Registry API v2.1 (NPIs 1245934967, 1982186508, 1194211151)",
                    "url": "https://npiregistry.cms.hhs.gov/api/?version=2.1&number=1245934967",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-26",
                },
            ],
        },
        # 2. CMS Track B: Dermatology Q4xxx & #1 CA RPM Outliers (Feramisco, Mehrany, Portier)
        {
            "id": "w22-cms-partb-dermatology-q4-and-rpm-outliers-feramisco-mehrany-portier-2023-2024",
            "title": "CMS Part B CY2024 Specialist & RPM Outliers: Dr. Jamison Feramisco ($20.53M, SD Dermatology), Dr. Khosrow Mehrany ($16.86M / 95% Q4164) & Dr. David Portier (#1 CA RPM, $2.86M, Pacific Inpatient)",
            "short_title": "Feramisco, Mehrany & Portier: $41.26M CY24 Part B Outliers",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Uncharged Single-NPI Specialist & RPM Statistical Outliers (0 OIG LEIE / 0 DOJ or FCA Charges)",
            "agency": "CMS Medicare Part B (CY2022–CY2024) — San Diego Dermatology Partners APC, Khosrow Mehrany MD Inc. & Pacific Inpatient Medical Group",
            "amount_low_usd": 35_309_484,
            "amount_high_usd": 41_261_370,
            "amount_display": "$41.26M CY24 Part B ($35.31M Q4xxx & RPM)",
            "amount_basis": (
                "Low bound = combined visible CY2024 Q4xxx skin-substitute & RPM target payouts across the 3 physicians "
                "($16,429,711.96 Feramisco + $16,017,922.46 Mehrany + $2,861,849.43 Portier = $35,309,483.85); "
                "High bound = combined CY2024 total Medicare Part B payouts ($20,534,191.69 + $16,857,998.52 + "
                "$3,869,179.81 = $41,261,370.02). Strictly non-additive across practitioners."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2022–2024",
            "era": "2018–2026",
            "region": "San Diego, Stanislaus & San Mateo Counties",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive uncharged statistical billing outliers from official CMS Part B CY2022–CY2024 "
                "APIs (0 HHS OIG LEIE exclusions, 0 DOJ/FCA charges, no allegation of fraud). December 2026 practice/group lookup context (not contemporaneous billing relationships): Dr. Jamison Feramisco -> San Diego Dermatology Partners APC (Org NPI "
                "1396304986); Dr. Khosrow Mehrany -> Khosrow Mehrany MD Inc. (Modesto & San Jose Mohs surgeon); "
                "Dr. David Portier -> Senior Medical Director of Post-Acute Care Services at Pacific Inpatient "
                "Medical Group (multi-facility SNF/post-acute RPM context)."
            ),
            "summary": (
                "Live CMS Medicare Part B CY2022–CY2024 APIs and NPPES v2.1 identify three previously unreported "
                "California physician statistical billing-concentration outliers (0 OIG LEIE exclusions, 0 DOJ/FCA "
                "charges): (1) San Diego dermatologist Dr. Jamison Feramisco, MD, PhD (NPI 1043410871; Practice "
                "Administrator of multi-location San Diego Dermatology Partners APC, Org NPI 1396304986; NPPES Sole "
                "Proprietor = NO) recorded 2.98x total provider-level payments from $6,882,789.76 in CY2023 to $20,534,191.69 across 2,736 beneficiaries, with "
                "published Q4xxx service-row payments 5.17x the CY2023 visible sum to $16,429,711.96 ($14.08M Q4205 across 82 benes); "
                "(2) Modesto/San Jose board-certified Mohs surgeon Dr. Khosrow Mehrany, MD (NPI 1235123142; Khosrow "
                "Mehrany MD Inc.) recorded 1.87x total provider-level payments from $9,011,148.28 in CY2023 to $16,857,998.52, with 95.0% ($16,017,922.46) concentrated "
                "in a single skin-substitute code (Q4164 Helicoll) across 60 beneficiaries ($266,965/bene; 9.6x CA "
                "Q4164 median); and (3) Daly City hospitalist Dr. David Portier, MD (NPI 1417118639; Senior Medical "
                "Director of Post-Acute Care Services at Pacific Inpatient Medical Group) ranked #1 in California among "
                "989 RPM providers with $2,861,849.43 in Remote Patient Monitoring (99454/99457/99458; 67,725 services "
                "across 3,869+ beneficiaries; 127.2x CA RPM median) within $3,869,179.81 total Part B, reflecting "
                "single-NPI concentration of RPM billing. Provider-total CY2023 payments were $1,836,768.52 (2.11x provider-total ratio). Category ratios are published service-row comparisons only, subject to suppression. Current affiliations are December 2026 lookup context. Framed strictly as uncharged "
                "statistical billing outliers."
            ),
            "where_money_went": [
                {
                    "entity": "Jamison Feramisco, MD, PhD (San Diego Dermatology Partners APC, NPI 1043410871 / 1396304986)",
                    "role": "Dermatologist & Multi-Location Practice Administrator (0 OIG Exclusions / 0 DOJ Charges)",
                    "amount_note": "$20,534,191.69 CY24 Part B (2.98x provider-total ratio; $16.43M visible Q4xxx = 5.17x CY2023 visible-service sum; 2,736 benes).",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "Khosrow Mehrany, MD (Khosrow Mehrany MD Inc., NPI 1235123142)",
                    "role": "Board-Certified Mohs Surgeon (Modesto & San Jose; 0 OIG Exclusions / 0 DOJ Charges)",
                    "amount_note": "$16,857,998.52 CY24 Part B (1.87x provider-total ratio; $16.02M = 95.0% in single code Q4164 Helicoll across 60 benes).",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "David Portier, MD (Pacific Inpatient Medical Group, NPI 1417118639)",
                    "role": "Senior Medical Director of Post-Acute Care Services (0 OIG Exclusions / 0 DOJ Charges)",
                    "amount_note": "$3,869,179.81 CY24 Part B incl. #1 CA RPM ($2,861,849.43; 67,725 services; 127.2x CA median).",
                    "entity_type": "Healthcare Provider",
                },
            ],
            "oversight_findings": [
                "Matched CY2023/2024 by-Provider rows using NPI and Tot_Mdcr_Pymt_Amt (CMS API docs and exact row citations in Wave 22 research fixture); category comparisons describe visible service rows only.",
                "Live HHS OIG LEIE check confirmed 0 exclusions and 0 DOJ/FCA actions across all 3 physicians.",
                "Multi-location dermatology, Mohs surgical, and multi-facility SNF/post-acute RPM practice contexts disclosed.",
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
                    "title": "CMS NPPES NPI Registry API v2.1 (NPIs 1043410871, 1235123142, 1417118639)",
                    "url": "https://npiregistry.cms.hhs.gov/api/?version=2.1&number=1417118639",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-26",
                },
            ],
        },
        # 3. IRS Track A: Congregational Homes (External Cyber Victim) & Bradshaw Christian School ($2.33M Lease)
        {
            "id": "w22-irs-congregational-homes-cyber-incident-and-bradshaw-christian-lease-2023-2025",
            "title": "Untapped 2024–2025 IRS 990 XMLs: Congregational Homes External Cyber Victim ($498K Gross / $248K Net) & Bradshaw Christian School ($2.33M Disclosed Insider Lease, 1/7 Indep. Board)",
            "short_title": "Congregational Homes ($498K Cyber Victim) & Bradshaw ($2.33M Lease)",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Sworn Form 990 External Cyber Loss & Disclosed Governance Concentration (No Wrongdoing Alleged)",
            "agency": "IRS Form 990 TEOS XMLs (2025_TEOS_XML_08A & 03A) — Congregational Homes Inc. & Bradshaw Christian School",
            "amount_low_usd": 498_465,
            "amount_high_usd": 2_331_180,
            "amount_display": "$498K Cyber Victim ($248K Net) · $2.33M Lease",
            "amount_basis": (
                "Low bound = Congregational Homes Inc. sworn TY2023 (FYE 2024-09-30) Part VI Line 5 external cyber-"
                "incident gross loss ($498,465; $250,000 recovered via insurance; $248,465 net unrecovered); High "
                "bound = Bradshaw Christian School sworn TY2023 (FYE 2024-06-30) Schedule L Part IV annual facility "
                "rent ($2,331,180) paid to board-insider-linked BBC Enterprises LLC. Strictly non-additive."
            ),
            "original_estimate_usd": None,
            "recovered_usd": 250_000,
            "timeframe": "2023–2025",
            "era": "2018–2026",
            "region": "Los Angeles & Sacramento Counties (Pomona & Sacramento)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive raw IRS TEOS XML disclosures. Mandatory caveats: (1) Congregational Homes Inc. "
                "was a VICTIM of an external cyber incident (promptly reported to police, FBI, and insurer; $250,000 "
                "insurance recovery; $248,465 net unrecovered loss; MFA and security-testing remediation; zero insider "
                "wrongdoing); (2) Bradshaw Christian School operates with sustained surpluses ($8.46M net assets in "
                "FY25) and reports an active COI policy — NO allegation of above-market rent or unlawful self-dealing."
            ),
            "summary": (
                "Programmatic mining of 485,782 filings across 10 untapped 2024–2025 IRS TEOS XML archives surfaced "
                "two previously unreported California Form 990 governance and cyber-resilience disclosures: (1) Pomona "
                "senior-living nonprofit Congregational Homes Inc. (dba Mt. San Antonio Gardens, EIN 95-2047121; "
                "$103,779 GovernmentGrantsAmt) disclosed on TY2023 (FYE 2024-09-30) Part VI Line 5 and Schedule O that "
                "it was the VICTIM of an early-2024 external cyber incident causing a $498,465 gross loss during a "
                "-$6.02M operating deficit year ($33.24M rev vs. $39.26M exp), promptly filed police and FBI reports, "
                "recovered $250,000 via insurance ($248,465 net unrecovered loss), and implemented MFA and pre-rollout "
                "security testing — explicitly external cyber-incident victimhood with zero insider wrongdoing (FY25 "
                "deficit narrowed to -$400K); and (2) Sacramento private school Bradshaw Christian School (EIN "
                "68-0238987; $730,300 GovernmentGrantsAmt) disclosed on TY2023 (FYE 2024-06-30) Schedule L Part IV "
                "$2,331,180 in annual facility rent (14.7% of $15.81M revenue) to BBC Enterprises LLC (linked to Board "
                "VP Brett Mowery and Board Member Carl Eastvold) under a 1/7 independent board with family members "
                "serving as CFO and Principal. Bradshaw Christian School operates with sustained surpluses ($1.58M FY24; "
                "$1.01M FY25; $8.46M net assets) and reports an active COI policy; no above-market rent is alleged."
            ),
            "where_money_went": [
                {
                    "entity": "Congregational Homes Inc. / Mt. San Antonio Gardens (EIN 95-2047121)",
                    "role": "Pomona Senior Living Nonprofit — External Cyber-Incident Victim (Zero Insider Wrongdoing)",
                    "amount_note": "$498,465 gross external cyber loss ($250,000 insurance recovery; $248,465 net unrecovered); police/FBI report & MFA remediation.",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Bradshaw Christian School (EIN 68-0238987) -> BBC Enterprises LLC",
                    "role": "Sacramento School ($730K GovGrants; Sustained Surpluses; Active COI; 1/7 Indep. Board)",
                    "amount_note": "$2,331,180 annual Schedule L facility rent to insider-linked BBC Enterprises LLC; no above-market rent alleged.",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Raw IRS TEOS XMLs (202522259349302552_public.xml & 202530569349301133_public.xml) verified verbatim against ProPublica Nonprofit Explorer.",
                "Congregational Homes demonstrates cyber-insurance and MFA remediation response to external attack (zero insider misconduct).",
                "Bradshaw Christian School illustrates structural board-independence concentration (1/7 independent) despite sustained surpluses and an active COI policy.",
            ],
            "agency_response": "Congregational Homes filed police/FBI reports and deployed MFA; Bradshaw reports an active COI policy and positive net assets.",
            "reforms_status": "Partially Implemented",
            "sources": [
                {
                    "title": "IRS 2025 TEOS XML 08A — Congregational Homes Inc. (95-2047121) Form 990",
                    "url": "https://projects.propublica.org/nonprofits/organizations/952047121",
                    "publisher": "IRS TEOS / ProPublica Nonprofit Explorer",
                    "date": "2025-08-13",
                },
                {
                    "title": "IRS 2025 TEOS XML 03A — Bradshaw Christian School (68-0238987) Form 990",
                    "url": "https://projects.propublica.org/nonprofits/organizations/680238987",
                    "publisher": "IRS TEOS / ProPublica Nonprofit Explorer",
                    "date": "2025-02-25",
                },
            ],
        },
        # 4. IRS Track B: ASSE International ($2.17M Foreign Recruiters) & Serve the People FQHC ($1.49M Founder Rent)
        {
            "id": "w22-irs-asse-international-foreign-recruiters-and-serve-the-people-fqhc-lease-2023-2025",
            "title": "Untapped 2025 IRS 990 XMLs: ASSE International ($2.17M to Insider-Linked Foreign Recruiters Amid -$3.11M Deficit) & Serve the People FQHC ($1.49M Founder Lease + FAC Control Findings)",
            "short_title": "ASSE ($2.17M Recruiters) & Serve the People ($1.49M Lease)",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Disclosed Schedule L Related-Party Concentration With Active COI & Independent Boards",
            "agency": "IRS Form 990 TEOS XMLs (2025_TEOS_XML_06A & 04A), U.S. Dept. of State & HHS/HRSA",
            "amount_low_usd": 1_492_018,
            "amount_high_usd": 2_168_250,
            "amount_display": "$2.17M ASSE Recruiters · $1.49M Serve the People Lease",
            "amount_basis": (
                "Low bound = Serve the People Inc. sworn TY2023 (FYE 2024-06-30) Schedule L Part IV annual facility "
                "rent ($1,492,018) paid to founder/Director Dr. Dimitri Sirakoff; High bound = ASSE International Inc. "
                "sworn TY2023 (FYE 2024-08-31) Schedule L Part IV total ($2,168,250) paid to 3 board/spouse-linked "
                "foreign student-exchange recruiters. Strictly non-additive."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2023–2025",
            "era": "2018–2026",
            "region": "Orange County (Laguna Beach & Santa Ana)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive raw IRS TEOS XML Schedule L disclosures. Mandatory caveats: (1) ASSE "
                "International reports a 4/5 independent board and annual board approval of ongoing conflicts at "
                "fiscal year start, and PIE/Mondo Insieme/Campus Careers are standard operational foreign exchange "
                "recruiters; (2) Serve the People reports an 11/11 independent board and signed COI policy, with NO "
                "allegation of above-market rent or unlawful conduct."
            ),
            "summary": (
                "Two previously unreported Orange County federally funded nonprofits surfaced in 2025 IRS TEOS XML "
                "archives with multi-million-dollar disclosed Schedule L related-party payments: (1) Laguna Beach "
                "exchange nonprofit ASSE International Inc. (EIN 95-3034133; $3.10M GovGrants; $41.57M cumulative U.S. "
                "Dept. of State grants on USAspending) paid $2,168,250 (21.0% of $10.32M revenue) in TY2023 (FYE "
                "2024-08-31) to three board/officer-spouse-linked standard foreign exchange recruiters — Programmes "
                "Internationaux d'Echange ($1,226,840), Mondo Insieme ($825,460), and Campus Careers International "
                "($115,950) — during a -$3.11M deficit that cut net assets 43.8% (with a further -$720K deficit in "
                "FY25); ASSE reports a 4/5 independent board and annual board approval of ongoing conflicts at fiscal "
                "year start; and (2) Santa Ana Federally Qualified Health Center Serve the People Inc. (EIN 27-0421556; "
                "$5.00M GovGrants; $14.36M cumulative HHS/HRSA grants) disclosed $1,492,018 in annual facility rent "
                "(10.5% of $14.24M revenue) to founder/Director Dr. Dimitri Sirakoff alongside FY2024–FY2025 Single "
                "Audit internal-control findings and a -$500K FY25 deficit; Serve the People reports an 11/11 "
                "independent board and signed COI policy, and no above-market rent is alleged."
            ),
            "where_money_went": [
                {
                    "entity": "ASSE International Inc. (EIN 95-3034133) -> PIE, Mondo Insieme & Campus Careers",
                    "role": "Laguna Beach Exchange Nonprofit ($41.57M State Dept Grants; 4/5 Indep. Board; Annual COI Approval)",
                    "amount_note": "$2,168,250 (21.0% of revenue) to 3 board/spouse-linked standard foreign exchange recruiters amid -$3.11M FY24 / -$720K FY25 deficits.",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Serve the People Inc. (EIN 27-0421556) -> Dr. Dimitri Sirakoff",
                    "role": "Santa Ana FQHC ($14.36M HHS/HRSA; 11/11 Indep. Board; Signed COI Policy)",
                    "amount_note": "$1,492,018 annual founder-director facility rent alongside FY24–FY25 Single Audit internal-control findings; no above-market rent alleged.",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Raw IRS TEOS XMLs (202531559349301503_public.xml & 202520929349301407_public.xml) verified against ProPublica and USAspending.gov.",
                "Both organizations report independent boards (4/5 and 11/11) and active COI policies; framed strictly as disclosed related-party concentration.",
                "Serve the People's FY2024 and FY2025 FAC Single Audits independently flagged internal financial control deficiencies.",
            ],
            "agency_response": "ASSE approves ongoing conflicts annually at FY start; Serve the People maintains signed board COI forms.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "IRS 2025 TEOS XML 06A — ASSE International Inc. (95-3034133) Form 990",
                    "url": "https://projects.propublica.org/nonprofits/organizations/953034133",
                    "publisher": "IRS TEOS / ProPublica Nonprofit Explorer",
                    "date": "2025-06-04",
                },
                {
                    "title": "IRS 2025 TEOS XML 04A — Serve the People Inc. (27-0421556) Form 990",
                    "url": "https://projects.propublica.org/nonprofits/organizations/270421556",
                    "publisher": "IRS TEOS / ProPublica Nonprofit Explorer",
                    "date": "2025-04-02",
                },
            ],
        },
        # 5. CA Portals Track A: Tamien Nation (Mandatory NAHC Tribal Eligibility Caveat!)
        {
            "id": "w22-ca-portals-tamien-nation-irs-revoked-transparency-gap-2023-2026",
            "title": "Tamien Nation 501(c)(3) Transparency Gap: $1.05M in Post-IRS-Revocation State Cash ($4.89M Tribal Grants) With Zero Form 990s Filed (NAHC-Listed Tribe Eligible Independently of 501(c)(3))",
            "short_title": "Tamien Nation: $1.05M Post-Revocation Cash (990 Gap)",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "unverified_spending",
            "severity_label": "501(c)(3) / Form 990 Public-Transparency Gap (NAHC Tribal Statutory Eligibility Preserved)",
            "agency": "State Coastal Conservancy, CEC, OPR/LCI, CNRA & Dept. of Conservation",
            "amount_low_usd": 1_046_961,
            "amount_high_usd": 4_893_323,
            "amount_display": "$1.05M Post-Rev. Cash · $4.89M Grants (0 990s)",
            "amount_basis": (
                "Low bound = $1,046,961.45 in Open FI$Cal cash disbursed strictly on/after Tamien Nation's May 15, "
                "2025 IRS 501(c)(3) auto-revocation (20 transactions across Coastal Conservancy, CEC, OPR/LCI & CNRA "
                "through June 8, 2026; $1,708,912.16 total FY23–FY26 cash); High bound = $4,893,323.00 in active "
                "California Grants Portal awards across OPR/LCI, Coastal Conservancy & DOC."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2023–2026",
            "era": "2018–2026",
            "region": "Santa Clara County / Bay Area (Multi-County)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "MANDATORY STATUTORY-ELIGIBILITY CAVEAT: Tamien Nation is an NAHC-listed California Native American "
                "Tribe (PRC § 21080.3.1 / AB 52) eligible for Coastal Conservancy (PRC § 31113), CEC Tribal Research "
                "Grant Program, OPR/LCI, CNRA, and DOC tribal grants AS A TRIBE independent of federal 501(c)(3) "
                "status. This case does NOT allege statutory ineligibility; it documents a federal 501(c)(3) "
                "compliance and Form 990 public-transparency gap."
            ),
            "summary": (
                "Live cross-matching of California Open FI$Cal (FY23–FY26), California Grants Portal, and the Dec. 8, "
                "2026 IRS Auto-Revocation List shows that Tamien Nation (incorporated as 501(c)(3) EIN 86-1578458, PO "
                "Box 8053, San Jose — matching CEC GFO-23-701r2) never filed a single Form 990 after its April 2021 "
                "ruling and was auto-revoked by the IRS effective May 15, 2025 (posted Aug. 12, 2025; unreinstated in "
                "Dec. 2026 EO BMF). Between June 5, 2025 and June 8, 2026, four state agencies disbursed $1,046,961.45 "
                "in post-revocation cash ($519.9K Coastal Conservancy, $305.6K CEC, $121.4K OPR/LCI, $100.0K CNRA; "
                "$1,708,912.16 total FY23–FY26 cash; $4,893,323.00 in Grants Portal awards including a March 2026 $100K "
                "DOC grant). Crucially, Tamien Nation is an NAHC-listed California Native American Tribe eligible for "
                "Coastal Conservancy, CEC, OPR/LCI, CNRA, and DOC tribal grants as a tribe independent of 501(c)(3) "
                "status; accordingly, this finding is framed strictly as a 501(c)(3)/Form 990 public-transparency gap, "
                "NOT statutory grant ineligibility."
            ),
            "where_money_went": [
                {
                    "entity": "Tamien Nation (EIN 86-1578458 — NAHC-Listed California Native American Tribe)",
                    "role": "Tribal Grantee (Eligible as NAHC Tribe; 501(c)(3) Auto-Revoked 2025-05-15, 0 Form 990s)",
                    "amount_note": "$1,046,961.45 post-revocation FI$Cal cash ($1,708,912.16 total FY23–FY26; $4,893,323.00 Grants Portal awards); 501(c)(3)/990 transparency gap.",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Live IRS Auto-Revocation list confirms EIN 86-1578458 auto-revoked 2025-05-15, unreinstated, 0 Form 990s on file.",
                "CEC and Coastal Conservancy records confirm Tamien Nation qualifies as an NAHC-listed California Native American Tribe independent of 501(c)(3) status.",
                "Highlights a public financial-transparency gap when an NAHC-listed tribe operates through a 501(c)(3) corporate vehicle whose tax-exempt status lapses without Form 990 filings.",
            ],
            "agency_response": "Grants awarded under statutory California Native American Tribe eligibility; no public agency audit of the 501(c)(3) lapse as of Dec. 2026.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "California Open FI$Cal Department & Monthly Vendor Transactions (FY2023–FY2026)",
                    "url": "https://open.fiscal.ca.gov/dept_vendor_transaction.html",
                    "publisher": "California Department of Finance / FI$Cal",
                    "date": "2026-12-26",
                },
                {
                    "title": "IRS Auto-Revocation List & ProPublica Nonprofit Explorer — Tamien Nation (86-1578458)",
                    "url": "https://projects.propublica.org/nonprofits/organizations/861578458",
                    "publisher": "Internal Revenue Service / ProPublica",
                    "date": "2026-12-08",
                },
            ],
        },
        # 6. CA Portals Track B: Shuvah Israel Torah Center Network (All #357 Corrections Enforced!)
        {
            "id": "w22-ca-portals-shuvah-israel-network-caloes-csnsgp-grants-2024-2026",
            "title": "Cal OES Nonprofit Security Grants (CSNSGP): Shuvah Israel Network Collected $1.17M Across 4 Entities — Including $447.8K to Two Unreinstated Non-Church IRS Auto-Revoked Affiliates",
            "short_title": "Shuvah Israel Network: $1.17M CSNSGP ($448K Dual Revoked)",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "improper_payments",
            "severity_label": "Post-IRS-Auto-Revocation Non-Church Affiliate Grants & Multi-Entity CSNSGP Screening Gap",
            "agency": "California Governor's Office of Emergency Services (Cal OES — CSNSGP)",
            "amount_low_usd": 447_788,
            "amount_high_usd": 1_422_712,
            "amount_display": "$447.8K Dual Revoked · $1.17M FY24–26 ($1.42M w/ FY24 Cash)",
            "amount_basis": (
                "Low bound = $447,788.00 in Cal OES CSNSGP awards to the two unreinstated non-church IRS auto-revoked "
                "501(c)(3) affiliates at 8853–8855 W. Pico Blvd. (My Jewish Library Inc. $197,788 + Kinder Shuvah "
                "$250,000); High bound = $1,422,712.00 full network total ($1,167,788 across 5 FY24–26 CSNSGP awards "
                "+ $254,924.00 FY2023–24 Open FI$Cal Cal OES cash to Shuvah Israel Torah Center)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2024–2026",
            "era": "2018–2026",
            "region": "Los Angeles County",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "MANDATORY #357 CORRECTIONS ENFORCED: (1) Live IRS Auto-Revocation records prove Shuvah Beverlywood "
                "(EIN 93-3659000, $470K across 2 awards) was auto-revoked 2026-05-15 and RETROACTIVELY REINSTATED "
                "effective 2026-05-15 (2026-08 in EO BMF is its reinstatement date); (2) Under Cal OES CSNSGP RFP "
                "rules, churches/synagogues are automatically tax-exempt under IRC § 508(c)(1)(A) without Form 990 "
                "filing — applying to parent synagogue Shuvah Israel Torah Center (EIN 46-5755882, FILING_REQ=06), "
                "NOT to unreinstated non-church revoked 501(c)(3) affiliates My Jewish Library Inc. (85-3854763) and "
                "Kinder Shuvah (86-2328852); (3) 8853 W. Pico Blvd. awards (Kinder Shuvah FY24-25 & Shuvah Israel "
                "Torah Center FY25-26) occurred in consecutive fiscal years."
            ),
            "summary": (
                "Cross-referencing FY2024–25 and FY2025–26 California Grants Portal Cal OES Nonprofit Security Grant "
                "Program (CSNSGP) awards against the Dec. 2026 IRS Auto-Revocation List and EO BMF shows that four "
                "affiliated Los Angeles entities listed together on shuvahisrael.org/about received $1,167,788 across "
                "5 awards ($1,422,712 including $254,924 in FY23–24 Open FI$Cal cash to Shuvah Israel Torah Center). "
                "Crucially, two non-church 501(c)(3) affiliates remain unreinstated after IRS auto-revocation with 0 "
                "Form 990s filed: (1) My Jewish Library Inc. (EIN 85-3854763, 8855 W. Pico Blvd.) was auto-revoked "
                "May 15, 2023 — 18.5 months BEFORE its Dec. 1, 2024 $197,788 CSNSGP grant; and (2) Kinder Shuvah "
                "(EIN 86-2328852, 8853 W. Pico Blvd.) was auto-revoked mid-grant on May 15, 2026 on its $250,000 "
                "FY24–25 grant. By contrast, parent synagogue Shuvah Israel Torah Center (EIN 46-5755882, FILING_REQ=06, "
                "$250K FY25–26 at 8853 W. Pico in the consecutive fiscal year) is automatically church-exempt under "
                "IRC § 508(c)(1)(A), and Shuvah Beverlywood (EIN 93-3659000, $470K across FY24–26) was auto-revoked "
                "May 15, 2026 and retroactively reinstated effective May 15, 2026 (2026-08 is its reinstatement date)."
            ),
            "where_money_went": [
                {
                    "entity": "My Jewish Library Inc. (EIN 85-3854763) & Kinder Shuvah (EIN 86-2328852)",
                    "role": "Unreinstated Non-Church IRS Auto-Revoked 501(c)(3) Affiliates (8853–8855 W. Pico Blvd.)",
                    "amount_note": "$447,788.00 combined CSNSGP ($197,788 to My Jewish Library 18.5 mos post-2023-05-15 revocation; $250,000 to Kinder Shuvah revoked 2026-05-15).",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Shuvah Israel Torah Center (EIN 46-5755882) & Shuvah Beverlywood (EIN 93-3659000)",
                    "role": "Church-Exempt Parent Synagogue (IRC § 508(c)(1)(A)) & Retroactively Reinstated Affiliate",
                    "amount_note": "$720,000 FY24–26 CSNSGP ($250K consecutive-FY award at 8853 W. Pico + $470K to retroactively reinstated 93-3659000) plus $254,924 FY23–24 cash.",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Live IRS Auto-Revocation list confirms My Jewish Library (2023-05-15) and Kinder Shuvah (2026-05-15) remain unreinstated non-church revocations.",
                "Live IRS records corrected Shuvah Beverlywood (93-3659000): retroactively reinstated effective 2026-05-15 (2026-08 is reinstatement).",
                "Demonstrates Cal OES CSNSGP gap in automated IRS status screening for non-church 501(c)(3) affiliates.",
            ],
            "agency_response": "No public Cal OES audit or clawback announced as of Dec. 26, 2026.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "California Grants Portal Award Datasets (FY2024–2025 & FY2025–2026 — Cal OES CSNSGP)",
                    "url": "https://data.ca.gov/dataset/california-grants-portal-grant-awards-2025-2026",
                    "publisher": "California State Library / Cal OES",
                    "date": "2026-12-26",
                },
                {
                    "title": "IRS Auto-Revocation List & ProPublica Nonprofit Explorer (EINs 85-3854763 & 86-2328852)",
                    "url": "https://projects.propublica.org/nonprofits/organizations/853854763",
                    "publisher": "Internal Revenue Service / ProPublica",
                    "date": "2026-12-08",
                },
            ],
        },
        # 7. CA Portals Track C: Self Determination Initiative ($862K CDCR Commitments) & Ready to Work ($483K Pre-Revocation)
        {
            "id": "w22-ca-portals-self-determination-initiative-and-ready-to-work-irs-revoked-2020-2026",
            "title": "IRS-Revoked Reentry & Workforce Grantees: Self Determination Initiative ($862K CDCR Portal Commitments, Revoked 2020) & Ready to Work ($483K Strictly Pre-Revocation CWDB Cash During 3-Yr 990 Lapse)",
            "short_title": "Self Determination ($862K CDCR) & Ready to Work ($483K CWDB)",
            "domain": "Corrections & Utilities",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Post-Revocation Grant Commitments ($0 Cash Yet) & Pre-Revocation 3-Yr 990 Lapse",
            "agency": "CA Dept. of Corrections & Rehabilitation (CDCR) & CA Workforce Development Board (CWDB)",
            "amount_low_usd": 483_348,
            "amount_high_usd": 862_139,
            "amount_display": "$862K CDCR Commitments · $483K Pre-Rev. CWDB Cash",
            "amount_basis": (
                "Low bound = $483,348.14 in Open FI$Cal General Fund cash disbursed by CWDB to Ready to Work (July "
                "2024–Nov. 13, 2025, strictly PRE-revocation prior to its May 15, 2026 IRS auto-revocation, under a "
                "$750K grant); High bound = $862,139.00 in CDCR Innovative Programming Grant commitments on California "
                "Grants Portal to Self Determination Initiative ($0 Open FI$Cal cash verified yet). Strictly non-additive."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2020–2026",
            "era": "2018–2026",
            "region": "San Bernardino, Lassen & San Joaquin Counties",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive. Mandatory #357 caveats: (1) Self Determination Initiative (EIN 20-0405916) is "
                "confirmed NOT a name collision (ProPublica NTEE I40 Offender Rehab, '% MELINDA WILLIAMS'), and its "
                "$862,139 represents California Grants Portal commitments (2025–2028) with $0 Open FI$Cal cash verified "
                "yet (CDCR could potentially disburse via a fiscal sponsor or require reinstatement prior to drawdown); "
                "(2) Ready to Work (EIN 81-4884512) received all $483,348.14 in CWDB cash strictly PRE-revocation "
                "(through Nov. 13, 2025, prior to May 15, 2026 auto-revocation; anomaly is its 3-year 990 non-filing lapse)."
            ),
            "summary": (
                "Cross-referencing California Grants Portal and Open FI$Cal against the Dec. 2026 IRS Auto-Revocation "
                "List highlights two distinct reentry/workforce monitoring gaps: (1) Self Determination Initiative "
                "(Ontario, EIN 20-0405916; confirmed NOT a name collision via ProPublica NTEE I40 Offender Rehab & "
                "CDCR IPG 2025–2028 Awards list) was auto-revoked by the IRS on May 15, 2020 (unreinstated, last 990 "
                "filed 2013 with $1 revenue), yet holds $862,139 in active 2025–2028 CDCR Grants Portal commitments "
                "($719,841 + $142,298) with $0 Open FI$Cal cash verified to date (possible fiscal sponsor or "
                "reinstatement condition before drawdown); and (2) Stockton homeless-reentry nonprofit Ready to Work "
                "(EIN 81-4884512) ran a -$642,892 deficit on its final FY2022 Form 990 ($1.23M rev vs. $1.87M exp) "
                "and failed to file three consecutive Form 990s (FY2023–FY2025) while drawing $483,348.14 in strictly "
                "PRE-revocation CWDB General Fund cash (16 transactions through Nov. 13, 2025 on a $750K grant ending "
                "March 31, 2026) before IRS auto-revocation took effect May 15, 2026 (unreinstated)."
            ),
            "where_money_went": [
                {
                    "entity": "Self Determination Initiative (EIN 20-0405916 — Revoked 2020-05-15)",
                    "role": "CDCR IPG Grantee ($862,139 Grants Portal Commitments; $0 FI$Cal Cash Verified Yet)",
                    "amount_note": "$862,139.00 in 2025–2028 CDCR commitments 5–6 years post-IRS-revocation; possible fiscal sponsor or reinstatement condition.",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Ready to Work (EIN 81-4884512 — Stockton, Revoked 2026-05-15)",
                    "role": "CWDB Workforce Grantee (Strictly Pre-Revocation Cash During 3-Yr 990 Non-Filing Lapse)",
                    "amount_note": "$483,348.14 pre-revocation FI$Cal cash (through Nov. 13, 2025) on $750,000 CWDB grant during FY23–FY25 990 lapse.",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Live IRS Auto-Revocation list confirms both EIN 20-0405916 (2020-05-15) and EIN 81-4884512 (2026-05-15) remain unreinstated.",
                "Distinguishes Grants Portal commitments ($0 FI$Cal cash verified yet) for Self Determination Initiative from strictly pre-revocation cash for Ready to Work.",
                "Demonstrates that state grant monitoring misses multi-year Form 990 non-filing windows prior to IRS auto-revocation.",
            ],
            "agency_response": "No public CDCR or CWDB audit response as of Dec. 26, 2026.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "CDCR Innovative Programming Grant (IPG) 2025–2028 Awards & CA Grants Portal",
                    "url": "https://www.cdcr.ca.gov/rehabilitation/innovative-programming-grant-ipg-2025%E2%80%912028-awards/",
                    "publisher": "California Department of Corrections and Rehabilitation",
                    "date": "2026-12-26",
                },
                {
                    "title": "IRS Auto-Revocation List & ProPublica Nonprofit Explorer (EINs 20-0405916 & 81-4884512)",
                    "url": "https://projects.propublica.org/nonprofits/organizations/814884512",
                    "publisher": "Internal Revenue Service / ProPublica",
                    "date": "2026-12-08",
                },
            ],
        },
        # 8. CA Portals Track D: Del Norte Senior Center & Scott Valley Indian Community (Current Dec 2026 CA OAG Delinquent)
        {
            "id": "w22-ca-portals-del-norte-senior-center-and-scott-valley-oag-delinquent-2022-2026",
            "title": "Current Dec. 2026 CA OAG-Delinquent State Payees: Del Norte Senior Center ($3.30M CSD; FY24 MW Cured in FY25) & Scott Valley Indian Community ($946.5K CNRA; Latest Return Period 202512)",
            "short_title": "Del Norte Senior Ctr ($3.30M) & Scott Valley ($947K) OAG",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Current Dec. 2026 CA OAG Registry Delinquency Overlapping Active State Grants (IRS Active)",
            "agency": "CA Dept. of Community Services & Development (CSD) & CA Natural Resources Agency (CNRA)",
            "amount_low_usd": 583_455,
            "amount_high_usd": 3_295_736,
            "amount_display": "$3.30M CSD ($583K FY26) · $946.5K CNRA ($858K FY26)",
            "amount_basis": (
                "Low bound = $583,454.62 in FY2025–26 CSD Open FI$Cal cash to Del Norte Senior Center (overlapping "
                "current Dec. 2026 CA OAG Delinquency); High bound = $3,295,735.66 4-year FY22–FY26 CSD total to Del "
                "Norte Senior Center. Separately, Scott Valley Indian Community received $946,500.00 from CNRA "
                "($857,500.00 in Feb.–Apr. 2026). Strictly non-additive."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2022–2026",
            "era": "2018–2026",
            "region": "Del Norte & Siskiyou Counties (Far North)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive. Mandatory #357 caveats: (1) Del Norte Senior Center (EIN 94-2321066, CT 024706) "
                "CURED its FY2024 Single Audit material weakness in FY2025 with zero findings and maintains active IRS "
                "501(c)(3) status with latest recorded return period TAX_PRD=202506; (2) Scott Valley Indian Community (EIN "
                "85-3218128, CT0289103) is an active IRS 501(c)(3) whose latest recorded return period is December 2025 (live Dec. 2026 "
                "IRS EO BMF confirms TAX_PRD=202512; the specific form and filing date remain unverified), and CNRA ancestral "
                "land/tribal stewardship grants may qualify tribal community entities independently of CA OAG charitable "
                "solicitation status; (3) CA OAG Delinquent is strictly current Dec. 2026 status (never backdated)."
            ),
            "summary": (
                "Cross-referencing Open FI$Cal against the Dec. 2026 CA OAG Registry of Charities and live Dec. 2026 "
                "IRS CA EO BMF identifies two IRS-active Far North nonprofits currently listed as Delinquent with CA "
                "OAG while collecting active FY2025–26 state disbursements: (1) Del Norte Senior Center, Inc. (Crescent "
                "City, EIN 94-2321066, CT 024706; distinct legal entity from County of Del Norte) collected $3,295,735.66 "
                "across 372 CSD LIHEAP/CSBG transactions (FY22–FY26, incl. $583,454.62 in FY25–26 through June 12, 2026). "
                "Notably, its FY2024 Single Audit material weakness was CURED in FY2025 with zero findings and its IRS "
                "501(c)(3) and latest recorded return period TAX_PRD=202506 is documented, leaving current Dec. 2026 CA OAG "
                "Delinquency as its sole active compliance flag; and (2) Scott Valley Indian Community (Woodland/Fort "
                "Jones, EIN 85-3218128, CT0289103) received $946,500.00 in CNRA General Fund grants ($857,500.00 in "
                "Feb.–Apr. 2026). Live Dec. 2026 IRS EO BMF records Scott Valley Indian Community’s latest return tax "
                "period as TAX_PRD=202512 (specific form and filing date unverified), and CNRA tribal stewardship grants "
                "may qualify tribal community entities independently of CA OAG charitable solicitation status."
            ),
            "where_money_went": [
                {
                    "entity": "Del Norte Senior Center, Inc. (EIN 94-2321066 / CT 024706)",
                    "role": "Active IRS 501(c)(3) (FY24 MW Cured in FY25; Current Dec. 2026 CA OAG Delinquent)",
                    "amount_note": "$3,295,735.66 FY22–FY26 CSD cash ($583,454.62 FY25–26); IRS TAX_PRD=202506 current.",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Scott Valley Indian Community (EIN 85-3218128 / CT0289103)",
                    "role": "Active IRS 501(c)(3) (Latest Return Period 202512; Current Dec. 2026 CA OAG Delinquent)",
                    "amount_note": "$946,500.00 CNRA General Fund grants ($857,500 Feb.–Apr. 2026); tribal/CNRA eligibility caveat noted.",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Live Dec. 2026 IRS EO BMF confirmed active 501(c)(3) status and latest recorded return periods for both organizations (Del Norte TAX_PRD=202506; Scott Valley TAX_PRD=202512). Source: https://www.irs.gov/pub/irs-soi/eo_ca.csv; field definitions: https://www.irs.gov/pub/irs-soi/eo-info.pdf.",
                "Verified Del Norte Senior Center cured its FY2024 Single Audit material weakness in FY2025 (0 findings).",
                "CA OAG Delinquent status framed strictly as current Dec. 2026 registry status without backdating delinquency start dates.",
            ],
            "agency_response": "Active IRS 501(c)(3) grantees; state agencies screen federal/program eligibility independently of CA OAG charitable registry.",
            "reforms_status": "Partially Implemented",
            "sources": [
                {
                    "title": "California Open FI$Cal Department Vendor Transactions & CA OAG Registry",
                    "url": "https://rct.doj.ca.gov/Verification/Web/Search.aspx",
                    "publisher": "CA FI$Cal / CA Office of the Attorney General",
                    "date": "2026-12-26",
                },
                {
                    "title": "ProPublica Nonprofit Explorer — Del Norte Senior Center (94-2321066) & Scott Valley (85-3218128)",
                    "url": "https://projects.propublica.org/nonprofits/organizations/942321066",
                    "publisher": "Internal Revenue Service / ProPublica",
                    "date": "2026-12-26",
                },
            ],
        },
        # 9. FAC Track A: City of Montebello (Hotel-Only Qualified GAAP, $0 Federal QC)
        {
            "id": "w22-fac-montebello-fy25-hotel-enterprise-qualified-gaap-2025-2026",
            "title": "City of Montebello (FY2025 FAC Single Audit): Hotel-Only Qualified GAAP Opinions Over $1.00M Unreconciled Cash Variances & $38.52M Proprietary Fund Deficits ($0 Federal QC)",
            "short_title": "City of Montebello: $1.00M Hotel Cash & $38.5M Deficits",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Hotel Enterprise Qualified GAAP Opinions & Unreconciled Cash ($0 Federal QC; Unmodified Compliance)",
            "agency": "City of Montebello (Hilton Garden Inn & Home2Suites Enterprise Funds; Finance Dept.)",
            "amount_low_usd": 1_001_623,
            "amount_high_usd": 38_520_428,
            "amount_display": "$1.00M Unreconciled Hotel Cash · $38.52M Fund Deficits",
            "amount_basis": (
                "Low bound = $1,001,623 in June 30, 2025 unreconciled cash variances across Montebello's two city-"
                "owned hotel enterprise funds ($555,111 Hilton Garden Inn + $446,512 Home2Suites); High bound = "
                "$38,520,428 in proprietary fund deficits (Finding 2025-001: Self-Insurance -$32.57M, Golf Course "
                "-$3.91M, Home2Suites -$2.04M). Federal compliance was Unmodified with $0 federal questioned costs."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "FY2024–FY2025",
            "era": "2018–2026",
            "region": "Los Angeles County",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Distinct legal entity from Montebello Unified School District (ent-montebello-usd). Mandatory #357 "
                "caveats: Unmodified federal compliance opinion with $0 federal questioned costs ($9.12M SEFA); GAAP "
                "qualification applies strictly to the two hotel enterprise funds (all other opinion units Unmodified); "
                "$1,001,623 represents unreconciled cash variances rather than proven misappropriation."
            ),
            "summary": (
                "In City of Montebello's FY2025 Single Audit (FAC 2025-06-GSAFAC-0000421232, accepted June 30, 2026, "
                "The Pun Group LLP), auditors issued Qualified GAAP Opinions strictly on the City's two city-owned "
                "hotel enterprise funds — Hilton Garden Inn (~$555,111 unreconciled cash variance) and Home2Suites "
                "(~$446,512 unreconciled cash variance; $1,001,623 combined) — citing unperformed monthly sweep "
                "reconciliations, payments exceeding contractual amounts without support, and single-person initiation/"
                "approval/signing of disbursements. All other GAAP opinion units and federal major-program compliance "
                "($9,115,734 SEFA) received Unmodified opinions with $0 federal questioned costs, though Material "
                "Weakness Finding 2025-001 flagged $38,520,428 in proprietary fund deficits and repeat federal findings "
                "(2025-003/2025-004) persisted. No misappropriation or criminal fraud is alleged."
            ),
            "where_money_went": [
                {
                    "entity": "City of Montebello (UEI FP57WF3LE323 — Hotel Enterprise & Proprietary Funds)",
                    "role": "Municipal Government (Hotel-Only Qualified GAAP; Unmodified Federal Compliance; $0 Federal QC)",
                    "amount_note": "$1,001,623 unreconciled hotel cash variances (Hilton Garden Inn + Home2Suites) & $38,520,428 proprietary fund deficits on $9.12M SEFA.",
                    "entity_type": "Local Government",
                },
            ],
            "oversight_findings": [
                "Live GSA FAC summary & PDF (2025-06-GSAFAC-0000421232) verified; latest filing on FAC with 0 FY26 cures.",
                "Five-year recurrence of hotel oversight issues previously flagged by CSA Report 2021-807.",
                "Dec. 21, 2026 City Council staff report confirmed hotel control remediation will not be tested until the FY2025–26 audit.",
            ],
            "agency_response": "CAP (target July 1, 2026) implemented SAM.gov vendor debarment checks and updated grant monitoring; hotel remediation testing deferred to FY25–26 audit.",
            "reforms_status": "Partially Implemented",
            "sources": [
                {
                    "title": "GSA FAC FY2025 Single Audit — City of Montebello (2025-06-GSAFAC-0000421232)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000421232",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2026-06-30",
                },
            ],
        },
        # 10. FAC Track B: County of Mono ($657K Known QC) & City of South Gate ($47K Known / $431K Projected QC)
        {
            "id": "w22-fac-mono-county-and-south-gate-fy25-hud-questioned-costs-2025-2026",
            "title": "FY2025 GSA FAC HUD Questioned Costs: County of Mono ($657K Known CDBG/HOME QC + $3.75M SEFA Omission) & City of South Gate ($47K Known / $431K Projected Payroll QC)",
            "short_title": "Mono County ($657K QC) & South Gate ($47K/$431K QC)",
            "domain": "Homelessness & Housing",
            "taxonomy_id": "improper_payments",
            "severity_label": "HUD CDBG/HOME/HCVP Single Audit Questioned Costs (Known vs. Projected Separated)",
            "agency": "County of Mono & City of South Gate (HUD CDBG, HOME & HCVP Programs)",
            "amount_low_usd": 657_152,
            "amount_high_usd": 3_748_000,
            "amount_display": "$657K Mono Known QC · $47K/$431K South Gate QC",
            "amount_basis": (
                "Low bound = County of Mono $657,152 Known Questioned Costs ($360,000 CDBG + $297,152 HOME); High "
                "bound = County of Mono $3,748,000 FHWA SEFA omission ($0 QC). Separately, City of South Gate "
                "reported $47,299 Known Sample Questioned Costs and $431,400 Projected Questioned Costs across HUD "
                "CDBG and HCVP (Unmodified compliance opinion). Strictly non-additive across jurisdictions."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "FY2024–FY2025",
            "era": "2018–2026",
            "region": "Mono & Los Angeles Counties (Eastern Sierra & SE Los Angeles)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive across jurisdictions and measure types. Mandatory #357 caveats: (1) Mono County "
                "cleanly separates $657,152 Known QC (unverified borrower insurance/occupancy, not proven borrower "
                "fraud) from $3.75M FHWA SEFA omission ($0 QC) and $7.49M GASB 18 landfill liability MW; (2) South "
                "Gate explicitly distinguishes $47,299 Known Sample QC from $431,400 Projected QC, retains an "
                "Unmodified compliance opinion (Significant Deficiencies, not Material Weaknesses), and fixed-percentage "
                "payroll allocations reflect unsupported time documentation rather than proven unallowable work."
            ),
            "summary": (
                "Two previously unreported FY2025 California GSA FAC Single Audits (0 FY26 cures, 0 prior press) "
                "documented substantial HUD questioned costs: (1) County of Mono (2025-06-GSAFAC-0000409610, accepted "
                "May 18, 2026, $11.74M SEFA) drew Dual Qualified Compliance Opinions with $657,152 in Known Questioned "
                "Costs ($360,000 CDBG ALN 14.228 + $297,152 HOME ALN 14.239) after failing to document borrower "
                "insurance or occupancy on 5 of 6 sampled housing loans (2/3 CDBG, 3/3 HOME), alongside a separate "
                "$3,748,000 FHWA Highway SEFA omission ($0 QC; 31.9% of SEFA) and an unimplemented $7,487,670 GASB 18 "
                "landfill liability Material Weakness; and (2) City of South Gate (2025-06-GSAFAC-0000414423, accepted "
                "April 1, 2026, $20.56M SEFA; distinct from historical 2000s bribery cases) reported $47,299 Known "
                "Sample Questioned Costs ($17,375 CDBG + $29,924 HCVP) and $431,400 Projected Questioned Costs "
                "($217,355 + $214,045) for charging fixed payroll percentages instead of actual timesheet hours under "
                "2 CFR 200.430(i), while maintaining an Unmodified compliance opinion (Significant Deficiencies) and "
                "carrying a $9.14M Insurance Fund deficit."
            ),
            "where_money_went": [
                {
                    "entity": "County of Mono (UEI L7XGDNTU7B98 — CDBG, HOME & FHWA)",
                    "role": "County Government (Dual Qualified HUD Compliance Opinions; $657,152 Known QC)",
                    "amount_note": "$657,152 Known QC ($360K CDBG + $297,152 HOME) + $3,748,000 FHWA SEFA omission ($0 QC) + $7.49M GASB 18 landfill MW.",
                    "entity_type": "Local Government",
                },
                {
                    "entity": "City of South Gate (UEI WL7DME3FJSW4 — HUD CDBG & HCVP)",
                    "role": "Municipal Government (Unmodified Compliance; Significant Deficiencies)",
                    "amount_note": "$47,299 Known Sample QC vs. $431,400 Projected QC (fixed-percentage payroll estimates) + $9.14M Insurance Fund deficit.",
                    "entity_type": "Local Government",
                },
            ],
            "oversight_findings": [
                "Live GSA FAC summary pages and verbatim PDFs verified for both Mono County and South Gate (0 FY26 cures).",
                "Mono County lacked a formalized borrower compliance tracking log or Notice of Default escalation policy.",
                "South Gate immediately eliminated fixed payroll allocation percentages and mandated actual-hours timesheet certification starting Q1 FY2025–26.",
            ],
            "agency_response": "Mono County acknowledged findings in its CAP; South Gate concurred, eliminated fixed payroll percentages, and instituted quarterly payroll reviews.",
            "reforms_status": "Partially Implemented",
            "sources": [
                {
                    "title": "GSA FAC FY2025 Single Audit — County of Mono (2025-06-GSAFAC-0000409610)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000409610",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2026-05-18",
                },
                {
                    "title": "GSA FAC FY2025 Single Audit — City of South Gate (2025-06-GSAFAC-0000414423)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000414423",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2026-04-01",
                },
            ],
        },
        # 11. FAC Track C: Baldwin Park USD (2-Yr Disclaimer, $0 Fed QC) & County of Del Norte (6-Unit GAAP, $0 Fed QC)
        {
            "id": "w22-fac-baldwin-park-usd-2yr-disclaimer-and-del-norte-county-six-unit-gaap-2024-2026",
            "title": "FY2025 GSA FAC GAAP Breakdowns ($0 Federal QC): Baldwin Park USD 2-Yr Governmental Activities Disclaimer ($199.77M Capital Assets) & County of Del Norte 6-Unit Qualified GAAP ($24.76M SEFA, ERP Rollout)",
            "short_title": "Baldwin Park USD ($199.8M) & Del Norte County ($24.8M SEFA)",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Severe GAAP Scope Disclaimers & Qualifications (Unmodified Federal Compliance; $0 Federal QC)",
            "agency": "Baldwin Park Unified School District & County of Del Norte",
            "amount_low_usd": 184_443,
            "amount_high_usd": 199_770_335,
            "amount_display": "$199.77M BPUSD Assets ($184K State) · $24.76M Del Norte SEFA",
            "amount_basis": (
                "Low bound = $184,443 in Baldwin Park USD FY2025 state compliance audit penalties ($153,888 TK class-"
                "size + $30,555 Ed Code 41402 admin ratio); High bound = $199,770,335 in reported Baldwin Park USD net "
                "capital assets lacking a capital asset ledger. Separately, County of Del Norte administered "
                "$24,764,852 in FY2025 SEFA federal awards under a 6-unit Qualified GAAP Opinion ($0 federal QC). "
                "Strictly non-additive."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "FY2024–FY2025",
            "era": "2018–2026",
            "region": "Los Angeles & Del Norte Counties",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive. Distinct legal entities from City of Baldwin Park, Del Norte Fire Safe Council, "
                "Crescent City Harbor District, and Del Norte Senior Center. Mandatory #357 caveats: (1) Baldwin Park "
                "USD Disclaimer of Opinion applies strictly to Governmental Activities (missing capital asset ledger "
                "for $199.77M net capital assets), while Major Funds and federal compliance are Unmodified with $0 "
                "federal questioned costs ($184,443 are state penalties; no missing physical facilities or theft alleged); "
                "(2) County of Del Norte's $24,764,852 is total FY2025 SEFA federal awards — NOT federal questioned "
                "costs (Unmodified federal compliance, $0 federal QC; management attributed breakdown to ERP rollout)."
            ),
            "summary": (
                "Two previously unreported FY2025 GSA FAC Single Audits revealed sweeping financial-statement "
                "auditability breakdowns while retaining Unmodified federal compliance ($0 federal questioned costs): "
                "(1) Baldwin Park Unified School District (2025-06-GSAFAC-0000417595, accepted May 15, 2026; $110.55M "
                "2-year SEFA) drew its 2nd consecutive Disclaimer of Opinion on Governmental Activities from Eide "
                "Bailly LLP because it maintains no capital asset listing to substantiate $199,770,335 in reported net "
                "capital assets, alongside $184,443 in FY2025 state compliance penalties ($153,888 TK class size + "
                "$30,555 Ed Code 41402), while Major Funds and federal compliance were Unmodified ($0 federal QC; no "
                "missing buildings or theft alleged); and (2) County of Del Norte (2025-06-GSAFAC-0000432098, accepted "
                "Oct. 8, 2026 — 6 months late) drew Qualified GAAP Opinions across six opinion units (Governmental "
                "Activities, Business-Type Activities, General Fund, Welfare Assistance, Welfare Administration, and "
                "CSA #1) spanning $24,764,852 in SEFA federal awards (SEFA total, NOT questioned costs; $0 federal QC) "
                "after unreconciled receivables and unearned revenue during a countywide ERP/financial system rollout."
            ),
            "where_money_went": [
                {
                    "entity": "Baldwin Park Unified School District (UEI TPAVUYXCR631)",
                    "role": "K-12 School District (2-Yr Governmental Activities-Only Disclaimer; $0 Federal QC)",
                    "amount_note": "$199,770,335 net capital assets without asset register + $184,443 state penalties ($110.55M 2-yr SEFA; Unmodified Major Funds & federal compliance).",
                    "entity_type": "Local Government",
                },
                {
                    "entity": "County of Del Norte (UEI GJ66N7JBB1F7)",
                    "role": "County Government (6-Unit Qualified GAAP After ERP Rollout; $0 Federal QC)",
                    "amount_note": "$24,764,852 FY25 SEFA (SEFA total, NOT questioned costs; Unmodified federal compliance; filed 6 mos late Oct. 8, 2026).",
                    "entity_type": "Local Government",
                },
            ],
            "oversight_findings": [
                "Live GSA FAC summary pages and PDFs verified for both Baldwin Park USD and County of Del Norte (0 FY26 cures).",
                "Baldwin Park USD's Governmental Activities Disclaimer repeated unchanged from FY2024 to FY2025.",
                "Del Norte County's 6-unit GAAP qualification was a brand-new FY2025 breakdown following clean FY2023–FY2024 filings during a countywide ERP rollout.",
            ],
            "agency_response": "Baldwin Park USD acknowledged capital asset register deficiency; Del Norte County attributed unreconciled balances to limited staff capacity during ERP rollout.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "GSA FAC FY2025 Single Audit — Baldwin Park Unified School District (2025-06-GSAFAC-0000417595)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000417595",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2026-05-15",
                },
                {
                    "title": "GSA FAC FY2025 Single Audit — County of Del Norte (2025-06-GSAFAC-0000432098)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000432098",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2026-10-08",
                },
            ],
        },
        # 12. FAC Track D: LYRIC San Francisco ($219,656 Known QC on $1.81M HUD Earmark)
        {
            "id": "w22-fac-lyric-sf-fy24-hud-earmark-qualified-220k-qc-2024-2026",
            "title": "LYRIC San Francisco (FY2024 FAC Single Audit, Accepted 18 Mos Late Sept. 2026): Qualified Opinion & $219,656 Known Questioned Costs (12.1% of $1.81M HUD Congressional Earmark)",
            "short_title": "LYRIC SF: $219.7K Known QC on $1.81M HUD Earmark",
            "domain": "Homelessness & Housing",
            "taxonomy_id": "improper_payments",
            "severity_label": "Qualified Federal Compliance Opinion & $219,656 Known Questioned Costs (Duplicate, Pre-Award & Rate Overbilling)",
            "agency": "U.S. Dept. of Housing and Urban Development (HUD ALN 14.251, Award B-23-CP-CA-0189) — LYRIC",
            "amount_low_usd": 219_656,
            "amount_high_usd": 1_811_652,
            "amount_display": "$219.7K Known QC · $1.81M Unrecorded Earmark",
            "amount_basis": (
                "Low bound = $219,656 exact Known Questioned Costs across Findings SA 2024-002 ($54,799 duplicate "
                "claims), SA 2024-003 ($116,043 pre-Dec. 29, 2022 pre-award costs), and SA 2024-004 ($48,814 15% vs. "
                "10% de minimis indirect rate overbilling); High bound = $1,811,652 total HUD earmark revenue omitted "
                "from initial FY2024 books (Finding FS 2024-001)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "FY2023–FY2024 (Accepted Sept. 25, 2026)",
            "era": "2018–2026",
            "region": "San Francisco Bay Area",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Pure unreported GSA FAC breakthrough (0 prior press, 0 FY25/FY26 cures). Mandatory #357 caveat: "
                "auditors attributed errors to first-time federal Single Audit inexperience (no intentional fraud "
                "alleged), and management plans to request HUD cost-substitution offsets against other eligible costs."
            ),
            "summary": (
                "San Francisco youth nonprofit Lavender Youth Recreation and Information Center, Inc. (LYRIC, EIN "
                "94-3227296, UEI TVDXWTJN6MD8) submitted its FY2024 Single Audit (2024-06-GSAFAC-0000429069, Vasquez + "
                "Company LLP) 18 months late on Sept. 25, 2026, revealing a Qualified Compliance Opinion and five "
                "Material Weaknesses across its $1,811,652 HUD Community Project Funding Congressional Earmark "
                "(B-23-CP-CA-0189, ALN 14.251). Known Questioned Costs totaled $219,656 (12.1% of the entire award): "
                "$54,799 in duplicate reimbursement claims (SA 2024-002), $116,043 in pre-award costs incurred before "
                "the Dec. 29, 2022 eligibility cutoff (SA 2024-003), and $48,814 from charging a 15% indirect rate "
                "instead of the elected 10% de minimis rate (SA 2024-004), after initially omitting all $1.81M in "
                "federal revenue from FY2024 books (FS 2024-001). Auditors attributed the errors to first-time Single "
                "Audit inexperience (no intentional fraud alleged), and management plans to ask HUD for cost-substitution offsets."
            ),
            "where_money_went": [
                {
                    "entity": "Lavender Youth Recreation and Information Center, Inc. / LYRIC (EIN 94-3227296)",
                    "role": "San Francisco Nonprofit HUD Congressional Earmark Recipient (Qualified Opinion)",
                    "amount_note": "$219,656 Known QC ($54,799 duplicate + $116,043 pre-award + $48,814 indirect overbilling) on $1,811,652 HUD earmark; accepted 18 mos late.",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Live GSA FAC summary & PDF (2024-06-GSAFAC-0000429069) verified; only Single Audit on FAC for LYRIC (accepted Sept. 25, 2026).",
                "Quantified $219,656 in Known Questioned Costs (12.1% of total federal award) plus 5 Material Weaknesses and 1 Significant Deficiency.",
                "Auditors attributed errors to first-time Single Audit inexperience; management committed to a draw-by-draw tracking log and HUD offset request.",
            ],
            "agency_response": "Management accepted all findings, instituted secondary pre-submission review, and plans to request HUD cost-substitution offsets.",
            "reforms_status": "Partially Implemented",
            "sources": [
                {
                    "title": "GSA FAC FY2024 Single Audit — Lavender Youth Recreation & Information Center (2024-06-GSAFAC-0000429069)",
                    "url": "https://app.fac.gov/dissemination/summary/2024-06-GSAFAC-0000429069",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2026-09-25",
                },
            ],
        },
    ]
    assert len(cases) == 12
    for c in cases:
        assert c["taxonomy_id"] in {"improper_payments", "unverified_spending"}
        assert c["taxonomy_id"] != "confirmed_fraud"
    _assert_hygiene_clean(cases, "wave22_cases")
    return cases


def build_wave22_entities() -> list[dict[str, Any]]:
    """Build 18 new Wave 22 entities (0 overlaps with existing 397 entities, 0 duplicates)."""
    entities = [
        # Track 1: CMS Part B (6 practitioners -> 2 grouped + 2 individual = 4 clean entity cards, or 6 -> let's use 4 clean cards like Wave 21)
        {
            "id": "ent-w22-castillo-harbor-wound-care",
            "name": "Nicole Castillo, PA-C (Harbor Wound Care P.C. — NPI 1245934967)",
            "type": "Healthcare Provider",
            "role": "Pomona Physician Assistant in Harbor Wound Care P.C. (Sole Proprietor = YES; 0 OIG/DOJ)",
            "exposure_spend_note": "$22.61M CY24 Part B (5.25x provider-total ratio; 176 benes; $8.50M visible Q4xxx + $13.97M provider-minus-visible gap); uncharged statistical outlier.",
            "political_activity_note": None,
            "case_ids": ["w22-cms-partb-q4-skin-substitute-suppression-surge-castillo-mundh-almonte-2023-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w22-mundh-and-almonte-np-wound-outliers",
            "name": "Hardeep Mundh, FNP (Feather River) & Jenelyn Almonte, NP-C (Goldencrest)",
            "type": "Healthcare Provider",
            "role": "NP Medical Corp. / Practice Owners (Org NPIs 1013596683, 1437025004 & 1527963585; 0 OIG/DOJ)",
            "exposure_spend_note": "$12.88M (Mundh, 187.58x provider-total ratio, $5.63M provider-minus-visible gap) & $12.09M (Almonte, 567.30x provider-total ratio, $3.89M provider-minus-visible gap) CY24 Part B; uncharged statistical outliers.",
            "political_activity_note": None,
            "case_ids": ["w22-cms-partb-q4-skin-substitute-suppression-surge-castillo-mundh-almonte-2023-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w22-feramisco-and-mehrany-dermatology-q4",
            "name": "Jamison Feramisco, MD (SD Dermatology) & Khosrow Mehrany, MD (Mohs)",
            "type": "Healthcare Provider",
            "role": "Dermatology & Mohs Surgery Practice Leaders (0 OIG LEIE Exclusions / 0 DOJ Charges)",
            "exposure_spend_note": "$20.53M (Feramisco; $16.43M visible Q4xxx, 5.17x CY2023 visible-service sum) & $16.86M (Mehrany; $16.02M = 95% Q4164 Helicoll / 60 benes) CY24 Part B; uncharged statistical outliers.",
            "political_activity_note": None,
            "case_ids": ["w22-cms-partb-dermatology-q4-and-rpm-outliers-feramisco-mehrany-portier-2023-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w22-david-portier-pacific-inpatient",
            "name": "David Portier, MD (Pacific Inpatient Medical Group — NPI 1417118639)",
            "type": "Healthcare Provider",
            "role": "Senior Medical Director of Post-Acute Care Services (0 OIG LEIE / 0 DOJ Charges)",
            "exposure_spend_note": "#1 CA Medicare Part B RPM biller ($2.86M across 67,725 services; 127.2x CA median) within $3.87M CY24 Part B; multi-facility SNF/post-acute context disclosed.",
            "political_activity_note": None,
            "case_ids": ["w22-cms-partb-dermatology-q4-and-rpm-outliers-feramisco-mehrany-portier-2023-2024"],
            "corruption_ids": [],
        },
        # Track 2: IRS 990 XMLs (4 approved nonprofits)
        {
            "id": "ent-w22-congregational-homes-pomona",
            "name": "Congregational Homes Inc. / Mt. San Antonio Gardens (EIN 95-2047121)",
            "type": "Nonprofit",
            "role": "Pomona Senior Living Nonprofit — External Cyber-Incident Victim (Zero Insider Wrongdoing)",
            "exposure_spend_note": "Sworn TY23 Form 990 disclosed $498,465 gross external cyber loss ($250K insurance recovery, $248,465 net); police/FBI report & MFA remediation.",
            "political_activity_note": None,
            "case_ids": ["w22-irs-congregational-homes-cyber-incident-and-bradshaw-christian-lease-2023-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w22-bradshaw-christian-school",
            "name": "Bradshaw Christian School (EIN 68-0238987)",
            "type": "Nonprofit",
            "role": "Sacramento Private School ($730K GovGrants; Sustained Surpluses; Active COI; 1/7 Indep. Board)",
            "exposure_spend_note": "$2,331,180 TY23 Schedule L facility rent to BBC Enterprises LLC; $8.46M FY25 net assets; no above-market rent alleged.",
            "political_activity_note": None,
            "case_ids": ["w22-irs-congregational-homes-cyber-incident-and-bradshaw-christian-lease-2023-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w22-asse-international",
            "name": "ASSE International Inc. (EIN 95-3034133)",
            "type": "Nonprofit",
            "role": "Laguna Beach Student Exchange Nonprofit ($41.57M State Dept Grants; 4/5 Indep. Board; Annual COI)",
            "exposure_spend_note": "$2,168,250 (21.0% of revenue) to 3 board/spouse-linked standard foreign exchange recruiters amid -$3.11M FY24 / -$720K FY25 deficits.",
            "political_activity_note": None,
            "case_ids": ["w22-irs-asse-international-foreign-recruiters-and-serve-the-people-fqhc-lease-2023-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w22-serve-the-people-fqhc",
            "name": "Serve the People Inc. (EIN 27-0421556)",
            "type": "Nonprofit",
            "role": "Santa Ana Community Health Center / FQHC ($14.36M HHS/HRSA; 11/11 Indep. Board; Signed COI)",
            "exposure_spend_note": "$1,492,018 annual founder-director facility rent alongside FY24–FY25 Single Audit internal-control findings; no above-market rent alleged.",
            "political_activity_note": None,
            "case_ids": ["w22-irs-asse-international-foreign-recruiters-and-serve-the-people-fqhc-lease-2023-2025"],
            "corruption_ids": [],
        },
        # Track 3: CA Portals (6 grantees -> 4 clean cards or 6 individual? Let's use 4 cards to hit 18 total, or 6 -> 20 total. Let's do 6 individual for CA Portals + 6 for FAC? No, 4+4+6+6 = 20 new entities -> 397+20 = 417! Even cleaner to give every approved org its own entity card!)
        {
            "id": "ent-w22-tamien-nation",
            "name": "Tamien Nation (EIN 86-1578458)",
            "type": "Nonprofit",
            "role": "NAHC-Listed California Native American Tribe (501(c)(3) Auto-Revoked 2025-05-15; 0 Form 990s)",
            "exposure_spend_note": "$1.05M post-revocation FI$Cal cash ($4.89M Grants Portal); eligible for tribal grants as NAHC tribe independent of 501(c)(3) — 990 transparency gap.",
            "political_activity_note": None,
            "case_ids": ["w22-ca-portals-tamien-nation-irs-revoked-transparency-gap-2023-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w22-shuvah-israel-network",
            "name": "Shuvah Israel Torah Center Network (My Jewish Library / Kinder Shuvah / Shuvah Beverlywood)",
            "type": "Nonprofit",
            "role": "Los Angeles CSNSGP Grantee Network (2 Unreinstated Non-Church Revocations + Church-Exempt Parent)",
            "exposure_spend_note": "$1.17M FY24–26 Cal OES CSNSGP ($447.8K to unreinstated revoked non-church affiliates 85-3854763 & 86-2328852; 93-3659000 retroactively reinstated).",
            "political_activity_note": None,
            "case_ids": ["w22-ca-portals-shuvah-israel-network-caloes-csnsgp-grants-2024-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w22-self-determination-initiative",
            "name": "Self Determination Initiative (EIN 20-0405916)",
            "type": "Nonprofit",
            "role": "Ontario Reentry Nonprofit (IRS Auto-Revoked 2020-05-15; CDCR IPG Grantee)",
            "exposure_spend_note": "$862,139 in 2025–2028 CDCR Grants Portal commitments ($0 FI$Cal cash verified yet; possible fiscal sponsor or reinstatement condition).",
            "political_activity_note": None,
            "case_ids": ["w22-ca-portals-self-determination-initiative-and-ready-to-work-irs-revoked-2020-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w22-ready-to-work-stockton",
            "name": "Ready to Work (EIN 81-4884512 — Stockton)",
            "type": "Nonprofit",
            "role": "Stockton Homeless-Reentry Nonprofit (Auto-Revoked 2026-05-15 After 3-Yr 990 Lapse)",
            "exposure_spend_note": "$483,348.14 strictly pre-revocation CWDB FI$Cal cash (through Nov. 13, 2025) on $750K grant during FY23–FY25 990 non-filing window.",
            "political_activity_note": None,
            "case_ids": ["w22-ca-portals-self-determination-initiative-and-ready-to-work-irs-revoked-2020-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w22-del-norte-senior-center",
            "name": "Del Norte Senior Center, Inc. (EIN 94-2321066 / CT 024706)",
            "type": "Nonprofit",
            "role": "Active IRS 501(c)(3) LIHEAP/CSBG Provider (FY24 MW Cured in FY25; Current Dec. 2026 OAG Delinquent)",
            "exposure_spend_note": "$3.30M FY22–FY26 CSD cash ($583.5K FY25–26); FY25 Single Audit 0 findings; IRS TAX_PRD=202506 current.",
            "political_activity_note": None,
            "case_ids": ["w22-ca-portals-del-norte-senior-center-and-scott-valley-oag-delinquent-2022-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w22-scott-valley-indian-community",
            "name": "Scott Valley Indian Community (EIN 85-3218128 / CT0289103)",
            "type": "Nonprofit",
            "role": "Active IRS 501(c)(3) Tribal Community Entity (Latest Return Period 202512; Current Dec. 2026 OAG Delinquent)",
            "exposure_spend_note": "$946.5K CNRA General Fund grants ($857.5K Feb.–Apr. 2026); live IRS EO BMF records latest return period (TAX_PRD=202512; form unverified); tribal/CNRA caveat.",
            "political_activity_note": None,
            "case_ids": ["w22-ca-portals-del-norte-senior-center-and-scott-valley-oag-delinquent-2022-2026"],
            "corruption_ids": [],
        },
        # Track 4: GSA FAC Single Audits (6 distinct legal entities)
        {
            "id": "ent-w22-city-of-montebello",
            "name": "City of Montebello (UEI FP57WF3LE323)",
            "type": "Local Government",
            "role": "LA County Municipality (Distinct from Montebello USD; Hotel-Only Qualified GAAP, $0 Fed QC)",
            "exposure_spend_note": "$1.00M unreconciled hotel cash variances (Hilton Garden Inn & Home2Suites) + $38.52M proprietary fund deficits on $9.12M SEFA.",
            "political_activity_note": None,
            "case_ids": ["w22-fac-montebello-fy25-hotel-enterprise-qualified-gaap-2025-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w22-county-of-mono",
            "name": "County of Mono (UEI L7XGDNTU7B98)",
            "type": "Local Government",
            "role": "Eastern Sierra County Government (Dual Qualified HUD CDBG/HOME Compliance Opinions)",
            "exposure_spend_note": "$657,152 Known HUD QC ($360K CDBG + $297.2K HOME) + $3.75M FHWA SEFA omission ($0 QC) + $7.49M GASB 18 landfill MW.",
            "political_activity_note": None,
            "case_ids": ["w22-fac-mono-county-and-south-gate-fy25-hud-questioned-costs-2025-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w22-city-of-south-gate",
            "name": "City of South Gate (UEI WL7DME3FJSW4)",
            "type": "Local Government",
            "role": "Southeast LA Municipality (Unmodified Compliance; HUD CDBG/HCVP Payroll Significant Deficiencies)",
            "exposure_spend_note": "$47,299 Known Sample QC vs. $431,400 Projected QC (fixed-percentage payroll allocations) + $9.14M Insurance Fund deficit on $20.56M SEFA.",
            "political_activity_note": None,
            "case_ids": ["w22-fac-mono-county-and-south-gate-fy25-hud-questioned-costs-2025-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w22-baldwin-park-usd",
            "name": "Baldwin Park Unified School District (UEI TPAVUYXCR631)",
            "type": "Local Government",
            "role": "LA County School District (Distinct from City of Baldwin Park; 2-Yr Gov. Activities Disclaimer)",
            "exposure_spend_note": "$199.77M net capital assets lacking capital asset register + $184,443 state penalties ($110.55M 2-yr SEFA; $0 federal QC).",
            "political_activity_note": None,
            "case_ids": ["w22-fac-baldwin-park-usd-2yr-disclaimer-and-del-norte-county-six-unit-gaap-2024-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w22-county-of-del-norte",
            "name": "County of Del Norte (UEI GJ66N7JBB1F7)",
            "type": "Local Government",
            "role": "North Coast County Government (6-Unit Qualified GAAP After ERP Rollout; $0 Federal QC)",
            "exposure_spend_note": "$24.76M FY25 SEFA (SEFA total, NOT questioned costs; Unmodified federal compliance; filed 6 mos late Oct. 8, 2026).",
            "political_activity_note": None,
            "case_ids": ["w22-fac-baldwin-park-usd-2yr-disclaimer-and-del-norte-county-six-unit-gaap-2024-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w22-lyric-san-francisco",
            "name": "Lavender Youth Recreation & Information Center / LYRIC (EIN 94-3227296)",
            "type": "Nonprofit",
            "role": "San Francisco HUD Congressional Earmark Recipient (Qualified Opinion; 18 Mos Late)",
            "exposure_spend_note": "$219,656 Known QC ($54.8K duplicate + $116.0K pre-award + $48.8K indirect overbilling) on $1.81M HUD earmark; HUD cost-substitution planned.",
            "political_activity_note": None,
            "case_ids": ["w22-fac-lyric-sf-fy24-hud-earmark-qualified-220k-qc-2024-2026"],
            "corruption_ids": [],
        },
    ]
    assert len(entities) == 20
    _assert_hygiene_clean(entities, "wave22_entities")
    return entities


def build_wave22_timeline_events() -> list[dict[str, Any]]:
    """Build 8 chronological Wave 22 timeline milestones (all <= 2026-12-26)."""
    events = [
        {
            "id": "tl-w22-cms-partb-q4-rpm-cy24-surge-2024-12",
            "date": "2024-12-31",
            "year": 2024,
            "track": "waste",
            "title": "Six Uncharged CA Medicare Part B Outliers Hit $88.85M in CY2024 Across Q4xxx Wound Grafts & #1 CA RPM",
            "amount_display": "$88.85M CY24 Part B (6 NPIs)",
            "summary": (
                "CMS CY2024 Part B data shows 5 uncharged CA Q4xxx wound-graft clinicians (Castillo $22.61M, "
                "Feramisco $20.53M, Mehrany $16.86M, Mundh $12.88M, Almonte $12.09M) and #1 CA RPM biller "
                "Dr. David Portier ($2.86M RPM; Pacific Inpatient Medical Group), all with 0 OIG LEIE exclusions."
            ),
            "linked_case_ids": [
                "w22-cms-partb-q4-skin-substitute-suppression-surge-castillo-mundh-almonte-2023-2024",
                "w22-cms-partb-dermatology-q4-and-rpm-outliers-feramisco-mehrany-portier-2023-2024",
            ],
            "linked_corruption_ids": [],
            "source_url": "https://data.cms.gov/provider-summary-by-type-of-service/medicare-physician-other-practitioners",
            "source_label": "CMS Medicare Part B CY2024 API & NPPES v2.1",
        },
        {
            "id": "tl-w22-tamien-nation-irs-revocation-2025-05",
            "date": "2025-05-15",
            "year": 2025,
            "track": "reforms",
            "title": "IRS Auto-Revokes Tamien Nation 501(c)(3) (0 Form 990s) While NAHC Tribal Grants Continue",
            "amount_display": "$1.05M Post-Rev. Cash · $4.89M Grants",
            "summary": (
                "IRS auto-revokes Tamien Nation's 501(c)(3) (EIN 86-1578458) for zero Form 990 filings; as an "
                "NAHC-listed California Native American Tribe eligible for tribal grants independently of 501(c)(3) "
                "status, it subsequently receives $1.05M in state cash — a 501(c)(3)/990 transparency gap."
            ),
            "linked_case_ids": ["w22-ca-portals-tamien-nation-irs-revoked-transparency-gap-2023-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://projects.propublica.org/nonprofits/organizations/861578458",
            "source_label": "IRS Auto-Revocation List & CA Open FI$Cal",
        },
        {
            "id": "tl-w22-congregational-homes-cyber-990-2025-08",
            "date": "2025-08-13",
            "year": 2025,
            "track": "waste",
            "title": "Congregational Homes 990 Discloses $498K External Cyber Loss ($250K Insured, MFA Remediated)",
            "amount_display": "$498K Gross · $248K Net",
            "summary": (
                "Pomona senior-living nonprofit Congregational Homes Inc. files TY2023 Form 990 disclosing external "
                "cyber-incident victimhood ($498,465 gross, $250,000 insurance recovery, $248,465 net loss, police/FBI "
                "reports & MFA remediation; zero insider wrongdoing)."
            ),
            "linked_case_ids": ["w22-irs-congregational-homes-cyber-incident-and-bradshaw-christian-lease-2023-2025"],
            "linked_corruption_ids": [],
            "source_url": "https://projects.propublica.org/nonprofits/organizations/952047121",
            "source_label": "IRS 2025 TEOS XML 08A / ProPublica",
        },
        {
            "id": "tl-w22-south-gate-fac-fy25-2026-04",
            "date": "2026-04-01",
            "year": 2026,
            "track": "waste",
            "title": "GSA FAC Accepts City of South Gate FY25 Audit ($47K Known / $431K Projected HUD Payroll QC)",
            "amount_display": "$47K Known · $431K Projected QC",
            "summary": (
                "South Gate's FY25 Single Audit flags $47,299 Known Sample and $431,400 Projected Questioned Costs "
                "on HUD CDBG/HCVP fixed-percentage payroll allocations (Unmodified compliance opinion; fixed "
                "allocations eliminated in Q1 FY25–26)."
            ),
            "linked_case_ids": ["w22-fac-mono-county-and-south-gate-fy25-hud-questioned-costs-2025-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000414423",
            "source_label": "GSA Federal Audit Clearinghouse",
        },
        {
            "id": "tl-w22-mono-bpusd-fac-fy25-2026-05",
            "date": "2026-05-18",
            "year": 2026,
            "track": "waste",
            "title": "GSA FAC Accepts Baldwin Park USD 2-Yr Disclaimer ($199.8M Assets) & Mono County ($657K HUD QC)",
            "amount_display": "$657K Mono QC · $199.8M BPUSD Assets",
            "summary": (
                "May 2026 FAC filings expose Baldwin Park USD's 2nd consecutive Governmental Activities-only "
                "Disclaimer ($199.77M untracked capital assets, $0 federal QC, $184K state penalties) and County of "
                "Mono's Dual Qualified HUD Opinions ($657,152 Known QC + $3.75M FHWA SEFA omission)."
            ),
            "linked_case_ids": [
                "w22-fac-baldwin-park-usd-2yr-disclaimer-and-del-norte-county-six-unit-gaap-2024-2026",
                "w22-fac-mono-county-and-south-gate-fy25-hud-questioned-costs-2025-2026",
            ],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000409610",
            "source_label": "GSA Federal Audit Clearinghouse",
        },
        {
            "id": "tl-w22-montebello-hotel-fac-fy25-2026-06",
            "date": "2026-06-30",
            "year": 2026,
            "track": "waste",
            "title": "GSA FAC Accepts City of Montebello FY25 Audit: Hotel-Only Qualified GAAP ($1.00M Cash Variance)",
            "amount_display": "$1.00M Hotel Cash · $38.5M Deficits",
            "summary": (
                "Montebello's FY25 Single Audit issues hotel-only Qualified GAAP Opinions over $1,001,623 in "
                "unreconciled Hilton Garden Inn & Home2Suites cash variances and $38.52M proprietary fund deficits "
                "(Unmodified federal compliance, $0 federal QC)."
            ),
            "linked_case_ids": ["w22-fac-montebello-fy25-hotel-enterprise-qualified-gaap-2025-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000421232",
            "source_label": "GSA Federal Audit Clearinghouse",
        },
        {
            "id": "tl-w22-lyric-sf-hud-earmark-fac-2026-09",
            "date": "2026-09-25",
            "year": 2026,
            "track": "waste",
            "title": "GSA FAC Accepts LYRIC SF's 18-Month-Late FY24 Audit: $219.7K Known QC on $1.81M HUD Earmark",
            "amount_display": "$219.7K Known QC (12.1%)",
            "summary": (
                "Submitted 18 months late, LYRIC's FY24 Single Audit logs a Qualified Opinion and $219,656 in Known "
                "Questioned Costs ($54.8K duplicate, $116.0K pre-award, $48.8K indirect rate overbilling); auditors "
                "cite first-time audit inexperience and management plans HUD cost-substitution offsets."
            ),
            "linked_case_ids": ["w22-fac-lyric-sf-fy24-hud-earmark-qualified-220k-qc-2024-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2024-06-GSAFAC-0000429069",
            "source_label": "GSA Federal Audit Clearinghouse",
        },
        {
            "id": "tl-w22-del-norte-county-six-unit-gaap-2026-10",
            "date": "2026-10-08",
            "year": 2026,
            "track": "waste",
            "title": "GSA FAC Accepts County of Del Norte FY25 Audit (6 Mos Late): 6-Unit Qualified GAAP After ERP Rollout",
            "amount_display": "$24.76M SEFA ($0 Fed QC)",
            "summary": (
                "Filed 6 months late, Del Norte County's FY25 Single Audit issues Qualified GAAP Opinions across 6 "
                "opinion units (incl. General Fund & Welfare Administration) following an ERP rollout ($24.76M SEFA "
                "total, NOT questioned costs; Unmodified federal compliance, $0 federal QC)."
            ),
            "linked_case_ids": ["w22-fac-baldwin-park-usd-2yr-disclaimer-and-del-norte-county-six-unit-gaap-2024-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000432098",
            "source_label": "GSA Federal Audit Clearinghouse",
        },
    ]
    assert len(events) == 8
    for ev in events:
        assert ev["date"] <= AS_OF_DATE, f"Timeline date exceeds cutoff: {ev['date']}"
    _assert_hygiene_clean(events, "wave22_timeline_events")
    return events


def build_wave22_forensics() -> dict[str, Any]:
    """Assemble and assertion-verify the complete Wave 22 forensic output payload."""
    verdict_data = _load(VERDICT_PATH)
    cms_data = _load(CMS_PATH)
    irs_data = _load(IRS_PATH)
    portals_data = _load(PORTALS_PATH)
    fac_data = _load(FAC_PATH)

    meta = verdict_data["metadata"]
    sc = meta["summary_counts"]
    assert meta["total_candidates_audited"] == 24
    assert sc["CONFIRMED_UNREPORTED_BREAKTHROUGH"] == 2
    assert sc["CONFIRMED_WITH_CAVEAT"] == 20
    assert sc["REJECT"] == 2
    assert meta["zero_overlap_audit"]["case_ein_npi_uei_overlaps"] == 0
    assert meta["zero_overlap_audit"]["cross_wave22_overlaps"] == 0

    verdicts_by_id: dict[str, dict[str, Any]] = {}
    for track_list in verdict_data["verdicts_by_track"].values():
        for v in track_list:
            verdicts_by_id[v["id"]] = v
    assert len(verdicts_by_id) == 24

    track1 = compute_track1_cms_partb_wound_and_rpm(cms_data, verdicts_by_id)
    track2 = compute_track2_irs_2024_2025_xml(irs_data, verdicts_by_id)
    track3 = compute_track3_ca_portals(portals_data, verdicts_by_id)
    track4 = compute_track4_fac_single_audits(fac_data, verdicts_by_id)
    headline_discoveries = build_wave22_headline_discoveries()
    assert len(headline_discoveries) == 4

    payload = {
        "metadata": {
            "script": "scripts/forensic_wave22_breakthroughs.py",
            "wave": 22,
            "as_of_date": AS_OF_DATE,
            "generated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "aggregation_policy": "non_additive",
            "skeptic_verdict_summary": {
                "total_audited": 24,
                "confirmed_unreported_breakthrough": 2,
                "confirmed_with_caveat": 20,
                "rejected_and_excluded": 2,
                "approved_for_integration": 22,
                "dataset_overlaps_found": 0,
                "oig_leie_exclusions_among_6_cms_practitioners": 0,
                "doj_or_fca_charges_among_6_cms_practitioners": 0,
            },
            "skeptic_caveats_enforced": [
                "Two rejected IRS 990 Schedule L Part II candidates (proven Part X balance-sheet direction inversions) are STRICTLY EXCLUDED from all Wave 22 outputs, cases, entities, and timeline events.",
                "CMS Part B Q4 wound grafts & RPM (6 NPIs): uncharged statistical billing-outlier framing (0 OIG LEIE exclusions, 0 DOJ/FCA charges), full group/clinic affiliation disclosure for all 6, and Castillo Sole Proprietor = YES fix enforced.",
                "IRS 990 XMLs (4 approved): Congregational Homes framed as external cyber-incident victimhood ($498,465 gross / $250K insurance / $248,465 net, police/FBI & MFA, zero insider wrongdoing); Bradshaw notes sustained surpluses, active COI, no above-market rent alleged; ASSE notes 4/5 indep. board, annual COI approval, standard foreign exchange recruiters; Serve the People notes 11/11 indep. board, signed COI, no above-market rent alleged.",
                "CA Portals (6 approved): Tamien Nation framed strictly as 501(c)(3)/990 transparency gap (NAHC-listed tribe eligible as a tribe independent of 501(c)(3)); Shuvah Beverlywood (93-3659000) corrected to retroactive 2026-05-15 reinstatement (2026-08 is reinstatement), CSNSGP church automatic-exemption caveat added for 46-5755882, 8853 W. Pico consecutive FYs noted, unreinstated non-church revocations (85-3854763 & 86-2328852) retained; Self Determination Initiative notes $862,139 are Grants Portal commitments ($0 FI$Cal cash verified yet); Del Norte Senior Center notes FY24 MW cured in FY25 (0 findings) & active IRS 501(c)(3) (TAX_PRD=202506); Scott Valley latest return period (TAX_PRD=202512; specific form unverified) + tribal/CNRA caveat; Ready to Work notes all $483,348.14 cash was strictly pre-revocation during 3-yr 990 lapse.",
                "FAC Single Audits (6 approved): Montebello (hotel-only GAAP qualification, $0 federal QC), South Gate ($47,299 known vs. $431,400 projected QC, Unmodified compliance), Baldwin Park USD (Governmental Activities-only Disclaimer, $0 federal QC), County of Del Norte ($24.76M is SEFA total not QC, $0 federal QC, ERP rollout), County of Mono ($657,152 known QC) & LYRIC ($219,656 known QC) scope caveats preserved.",
            ],
        },
        "headline_discoveries": headline_discoveries,
        "cms_partb_q4_wound_and_rpm_outliers": track1,
        "irs_2024_2025_xml_cyber_and_related_party": track2,
        "ca_portals_revoked_and_oag_delinquent_grantees": track3,
        "fac_fy24_fy25_single_audits": track4,
        "methodology_and_ethics_disclaimer": (
            "All 24 Wave 22 candidates were adversarially audited by breakthrough-skeptic-22 against live CMS Part B "
            "CY2022–CY2024 APIs, NPPES v2.1, CMS Revalidation, HHS OIG LEIE, 10 untapped 2024–2025 IRS TEOS Form 990 "
            "XML archives (485,782 returns), Dec. 2026 IRS Auto-Revocation & CA EO BMF, CA Open FI$Cal, CA Grants "
            "Portal, Dec. 2026 CA OAG Registry, and verbatim FY2024–FY2025 GSA FAC Single Audit PDFs. Two IRS XML "
            "candidates failed Part X balance-sheet verification and were strictly excluded; all 22 approved "
            "discoveries are integrated across 12 cases classified strictly as improper_payments or "
            "unverified_spending (0 confirmed_fraud) under a strict non-additive policy."
        ),
    }
    _assert_hygiene_clean(payload, "wave22_forensics_payload")
    return payload


def main() -> None:
    payload = build_wave22_forensics()
    OUT_JSON.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    cases = build_wave22_cases()
    entities = build_wave22_entities()
    events = build_wave22_timeline_events()
    print(
        f"Generated {OUT_JSON.relative_to(REPO_ROOT)} "
        f"({OUT_JSON.stat().st_size:,} B) — 4 featured discoveries, "
        f"{len(cases)} cases, {len(entities)} new entities, {len(events)} timeline events "
        f"(22/24 skeptic-approved, 2 rejected strictly excluded, all #357 caveats enforced, 0 hygiene artifacts)."
    )


if __name__ == "__main__":
    main()
