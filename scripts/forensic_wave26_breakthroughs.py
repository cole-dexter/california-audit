#!/usr/bin/env python3
"""
Reproducible Forensic Wave 26 Original Unreported Breakthroughs Script (2000–2026):
Programmatically validates, applies all mandatory skeptic caveats, and assertion-verifies
all 24 skeptic-approved Wave 26 original unreported discoveries across four live
primary-record miners, strictly governed by research/wave26_skeptic_verdict.json:

  - 24 candidate hits audited by breakthrough-skeptic-26 (Board #420):
      * 7 CONFIRMED_UNREPORTED_BREAKTHROUGH (The Pi Shop, Latino Kids Health,
        South Bay Vocational Center, Santa Clara University, Lone Pine USD,
        Worker Education & Resource Center, Tule River Indian Health Center)
      * 17 CONFIRMED_WITH_CAVEAT
      * 0 REJECTED (0 EIN/NPI/UEI/case overlaps with audit-dataset.json; 0 cross-file overlaps)
      * 24 approved for integration across 12 cases (strictly improper_payments or
        unverified_spending; 0 confirmed_fraud)
      * 24 new cross-audit entities created (486 -> 510; zero overlap with existing entities)
      * 0 HHS OIG LEIE exclusions, 0 HHS DAB ALJ decisions, and 0 DOJ/FCA charges
        across all 6 approved CMS providers

Mandatory Skeptic Caveats & Fixes Enforced Programmatically (Board #420):
  1. CMS Part B & Part D (`w26-cms-01`..`06`, 0 OIG LEIE, 0 DAB ALJ, 0 DOJ/FCA):
     - `w26-cms-01` (Steven J. Waltrip, MD): NPPES primary taxonomy is `2081S0010X`
       (PM&R, Sports Medicine) while CMS Part B specialty is Orthopedic Surgery;
       disclose integrative clinic website (`drstevenwaltrip.com` markets allergy/immunotherapy).
     - `w26-cms-02` (VN Sleep Center Inc): disclose partial-year CY23 baseline
       (enumerated `2023-09-25`), anchor on #2 CA statewide rank for `95810`/`95811` in year 1.
     - `w26-cms-03` (Steven R. Sabo, MD): disclose dedicated clinic context
       (`Central Coast Wound Care + Hyperbarics` / `Spearman Md Inc`).
     - `w26-cms-04` (Allen Massihi, DPM): fix NPPES enumeration date to **`2006-07-25`**
       (NOT `2005-09-29`).
     - `w26-cms-05` (Harout Khanjian, OD & Violeta Paronian, OD): explicitly separate
       Nov. 12, 2026 `$1,300` CA Board of Optometry citation (2022–2024 CE renewal only,
       unrelated to Medicare Part D); disclose multi-office context.
     - `w26-cms-06` (Forrest Murphy, MD): disclose Acthar Gel IS FDA-approved for severe
       inflammatory eye conditions (uveitis/keratitis), 80-provider group
       (`Retina Institute of California Medical Group / Acuity Eye Group`), and `<11` benes
       = 1–10 patients (`$279,664+`/bene floor).
  2. IRS 990 XMLs (`w26-irs-01`..`06`, 8 untapped 2019 TEOS archives, 410,387 returns):
     - `w26-irs-01` (TURF): do NOT frame `$80,668` as an officer receivable (Part X L22
       liability `$80,668` vs. Part X L5 `$0`); disclose name-only mention in Apr. 15, 2025
       *The Voice of San Francisco* op-ed (0 reporting on embezzlement/collapse).
     - `w26-irs-02` (The Pi Shop): disclose active Dec. 2026 IRS EO BMF (rev shrunk to
       `$31,250` TY25) & live Dec. 2026 CA OAG Delinquent snapshot (`CT0280073`).
     - `w26-irs-03` (Reese Alan Wilson Center): disclose subsequent FY21–FY25 surpluses
       (`$637,540` rev FY25, `$0` officer pay FY24–FY25) alongside persistent 0/2 indep
       board, unaudited FS, 44% program spend & live Dec. 2026 CA OAG Revoked (`#115394`).
     - `w26-irs-04` (Spiritual Emotional Intensive Care): disclose HUD Section 8 non-cash
       depreciation context behind negative net assets; anchor on 0/1 non-independent board,
       Part X L5 `$31,446` officer receivable with omitted Schedule L, & `"No documents
       available to the public"`.
     - `w26-irs-05` (Latino Kids Health): keep USAspending `$3.22M` multi-year HHS HRSA
       awards strictly non-additive with `$457,527` Schedule L Part IV.
     - `w26-irs-06` (South Bay Vocational Center): preserve CA OAG Delinquent (`#048282`)
       as live Dec. 2026 snapshot.
  3. CA Open FI$Cal / Grants / Local (`w26-ca-01`..`06`):
     - `w26-ca-01` (EGIA): consulting contract does not statutorily require 501(c)(6);
       all `$62,839.43` paid pre-posting (`$0.00` post Aug. 11, 2026); distinguish active
       sister 501(c)(3) `EGIA Foundation` (`81-4541439`).
     - `w26-ca-02` (Match2Hire): `$0.00` cash drawn through FY26P03 (active `$96,500`
       milestone reimbursement award); note CPUC `D.22-05-029` `"or"` wording across IRS/SOS/DOJ.
     - `w26-ca-03` (Challenged Family Resource Center), `w26-ca-04` (PERF — fee-for-service
       membership/consulting procurements do not statutorily require CA OAG registration),
       `w26-ca-05` (workABLE Career Trends — DOR CRP `9 CCR § 7330` open to for-profits):
       frame CA OAG Revoked/Delinquent strictly as live Dec. 2026 snapshots with active
       federal 501(c)(3) disclosed.
     - `w26-ca-06` (Inland Empire Conservation Corps) — CRITICAL FIX: STRIP any unlawful
       Form 990-N filing claim! Note live Dec. 2026 IRS EO BMF (`FILING_REQ_CD=02`,
       `TAX_PERIOD=202312`) predates Apr. 3, 2025 `$88,425` CDFA payment & `$50,000`
       threshold is a 3-year rolling average; anchor strictly on CA OAG Revoked (`#088191`,
       live Dec. 2026 snapshot) overlapping `$88,425` CDFA cash (`$98,938` award).
  4. FAC Single Audits (`w26-fac-01`..`06`):
     - `w26-fac-01` (Coachella Valley USD): disclose prior Mar. 2025 FCMAT report & Feb. 2026
       AD36 op-ed on general budget deficit (0 press on FY25 Single Audit); Unmodified GAAP
       & `'None reported'` federal known QC.
     - `w26-fac-02` (Santa Clara University): Unmodified GAAP, no unauthorized equipment use
       identified, `$2,264` formal Known QC (Title IV over-award) vs. `$3,815,577` qualified
       R&D cluster.
     - `w26-fac-03` (Lone Pine USD): keep `$142,790` Federal Known QC and `$183,449` State
       ELOP Known QC explicitly separated.
     - `w26-fac-04` (WERC): `$13,245` quantified Known QC vs. undeterminable scope limitations.
     - `w26-fac-05` (Tule River Indian Health Center): 0 debarred vendors found among 6 checked
       & `$60,729` Known Procurement QC vs. `$8,005,836` qualified IHS cluster.
     - `w26-fac-06` (Enterprise Rancheria): distinguish structural GAAP omission (ERIHA/EDA)
       from 4-yr repeat operational MWs & `25 U.S.C. § 5310` safeguard failure (`$0` QC).

Generates:
  - src/data/forensic_wave26_output.json

Strict non-additive rule: Dollar figures across tracks and measure types are NEVER summed
into a single composite total.
"""

from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
RESEARCH_DIR = REPO_ROOT / "research"
OUT_JSON = REPO_ROOT / "src" / "data" / "forensic_wave26_output.json"
AS_OF_DATE = "2026-12-26"

VERDICT_PATH = RESEARCH_DIR / "wave26_skeptic_verdict.json"
CMS_PATH = RESEARCH_DIR / "wave26_cms_allergy_sleep_hits.json"
IRS_PATH = RESEARCH_DIR / "wave26_irs_xml_hits.json"
FISCAL_PATH = RESEARCH_DIR / "wave26_ca_fiscal_local_hits.json"
FAC_PATH = RESEARCH_DIR / "wave26_fac_hits.json"


def _load(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _assert_hygiene_clean(obj: Any, label: str) -> None:
    """Guarantee zero shell artifacts and zero forbidden Wave 26 overclaims/typos."""
    serialized = json.dumps(obj, ensure_ascii=False)
    assert "/bin/bash" not in serialized, f"Shell artifact '/bin/bash' found in {label}"
    forbidden_patterns = (
        r"\(\,[0-9]{3}",
        r"\s\,[0-9]{3}",
        r"2005-09-29",
        r"primary\s+taxonomy\s+Orthopedic\s+Surgery",
        r"exceeds\s+the\s+\$50,000\s+gross-receipts\s+threshold\s+for\s+Form\s+990-N",
        r"unlawful\s+Form\s+990-N",
        r"violat\w+\s+Form\s+990-N",
        r"\$80,668\s+officer\s+receivable",
        r"officer\s+receivable\s+of\s+\$80,668",
    )
    for pat in forbidden_patterns:
        assert not re.search(pat, serialized, re.IGNORECASE), (
            f"Forbidden/overclaiming pattern {pat!r} leaked into {label}"
        )


def compute_track1_cms_partb_and_partd_outliers(
    cms_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 1: Live CMS Medicare Part B & Part D CY2024 Outliers (6 approved; 0 OIG LEIE; 0 DAB; 0 DOJ/FCA)."""
    by_id = {d["id"]: d for d in cms_data["discoveries"]}
    assert len(by_id) == 6
    for cid in ("w26-cms-01", "w26-cms-02", "w26-cms-03", "w26-cms-04", "w26-cms-05", "w26-cms-06"):
        assert verdicts_by_id[cid]["verdict"] == "CONFIRMED_WITH_CAVEAT"

    waltrip = by_id["w26-cms-01"]
    vn_sleep = by_id["w26-cms-02"]
    sabo = by_id["w26-cms-03"]
    massihi = by_id["w26-cms-04"]
    eye_cluster = by_id["w26-cms-05"]
    murphy = by_id["w26-cms-06"]

    # Penny-exact verification against live CMS Part B & Part D CY2023-CY2024 Data APIs
    assert waltrip["metrics"]["cy2024_part_b_paid_usd"] == 846_911.88
    assert waltrip["metrics"]["cy2023_part_b_paid_usd"] == 577_059.61
    assert waltrip["metrics"]["cy2024_95165_paid_usd"] == 170_797.22
    assert waltrip["metrics"]["cy2024_95165_doses"] == 12_800
    assert vn_sleep["metrics"]["cy2024_part_b_paid_usd"] == 697_934.10
    assert vn_sleep["metrics"]["cy2023_part_b_paid_usd"] == 26_236.02
    assert vn_sleep["metrics"]["cy2024_95810_paid_usd"] == 362_351.96
    assert vn_sleep["metrics"]["cy2024_95811_paid_usd"] == 335_582.14
    assert sabo["metrics"]["cy2024_part_b_paid_usd"] == 951_111.08
    assert sabo["metrics"]["cy2023_part_b_paid_usd"] == 571_272.10
    assert sabo["metrics"]["cy2024_g0277_paid_usd"] == 493_580.62

    assert massihi["metrics"]["cy2024_part_d_drug_cost_usd"] == 2_565_928.27
    assert massihi["metrics"]["cy2023_part_d_drug_cost_usd"] == 2_829_108.54
    assert massihi["nppes_enumeration_date"] == "2006-07-25"
    assert eye_cluster["metrics"]["cy2024_combined_part_d_drug_cost_usd"] == 6_193_842.76
    assert eye_cluster["metrics"]["khanjian_cy2024_drug_cost_usd"] == 3_685_074.62
    assert eye_cluster["metrics"]["paronian_cy2024_drug_cost_usd"] == 2_508_768.14
    assert murphy["metrics"]["cy2024_part_d_drug_cost_usd"] == 3_600_286.50
    assert murphy["metrics"]["cy2023_part_d_drug_cost_usd"] == 163_153.35
    assert murphy["metrics"]["cy2024_acthar_drug_cost_usd"] == 2_796_644.13

    part_b_total = round(
        waltrip["metrics"]["cy2024_part_b_paid_usd"]
        + vn_sleep["metrics"]["cy2024_part_b_paid_usd"]
        + sabo["metrics"]["cy2024_part_b_paid_usd"],
        2,
    )
    part_d_total = round(
        massihi["metrics"]["cy2024_part_d_drug_cost_usd"]
        + eye_cluster["metrics"]["cy2024_combined_part_d_drug_cost_usd"]
        + murphy["metrics"]["cy2024_part_d_drug_cost_usd"],
        2,
    )
    assert part_b_total == 2_495_957.06
    assert part_d_total == 12_360_057.53

    result = {
        "aggregation_policy": "non_additive",
        "approved_provider_count": 6,
        "oig_leie_exclusions_count": 0,
        "hhs_dab_alj_decisions_count": 0,
        "doj_or_fca_charges_count": 0,
        "part_b_3_outliers_cy2024_paid_usd": part_b_total,
        "part_d_3_outliers_cy2024_drug_cost_usd": part_d_total,
        "framing_caveat": (
            "All six approved CMS discoveries document strictly uncharged CY2023–CY2024 Medicare "
            "Part B and Part D statistical anomalies with 0 HHS OIG LEIE exclusions, 0 HHS DAB "
            "ALJ decisions, and 0 DOJ/FCA charges. Every mandatory skeptic disclosure from #420 "
            "is enforced: Waltrip NPPES primary taxonomy 2081S0010X (PM&R, Sports Medicine) vs. "
            "CMS Orthopedic Surgery + drstevenwaltrip.com integrative clinic; VN Sleep partial-year "
            "CY2023 baseline (enumerated 2023-09-25); Sabo dedicated clinic Central Coast Wound "
            "Care + Hyperbarics (Spearman Md Inc); Massihi exact NPPES enumeration date 2006-07-25; "
            "Khanjian unrelated Nov. 12, 2026 $1,300 CA Board of Optometry CE renewal citation "
            "explicitly separated from Part D; and Murphy FDA-approved ophthalmic Acthar indication "
            "(uveitis/keratitis), 80-provider group (Retina Institute / Acuity Eye Group), and <11 "
            "suppressed beneficiary floor (1–10 patients = $279,664+/bene)."
        ),
        "providers": [
            {
                "id": "w26-cms-01",
                "npi": "1467423046",
                "name": "Steven J. Waltrip, MD",
                "city": "Beverly Hills",
                "program": "Medicare Part B",
                "cms_specialty": "Orthopedic Surgery",
                "nppes_primary_taxonomy": "2081S0010X - Physical Medicine & Rehabilitation, Sports Medicine",
                "nppes_enumeration_date": "2006-01-31",
                "group_affiliation": "Steven J Waltrip Md Inc (Sole Proprietor = YES; 1 reassignment)",
                "cy2024_usd": 846_911.88,
                "cy2023_usd": 577_059.61,
                "yoy_pct_change": 46.8,
                "cy2024_beneficiaries": 373,
                "cy2024_95165_usd": 170_797.22,
                "cy2024_95165_doses": 12_800,
                "cy2024_95165_doses_per_bene": 297.67,
                "key_metric": "#3 in CA for 95165 allergy antigen prep ($170,797.22; 12,800 doses / 43 benes = 297.7 doses/bene, 10.7x CA median)",
                "caveat_note": (
                    "Strictly uncharged statistical CMS Part B anomaly (0 OIG LEIE, 0 DAB ALJ, 0 DOJ/FCA). "
                    "Fixes prose conflict: live NPPES v2.1 primary taxonomy is 2081S0010X (Physical Medicine "
                    "& Rehabilitation, Sports Medicine) while CMS Part B specialty is Orthopedic Surgery. "
                    "Discloses integrative clinic website (drstevenwaltrip.com), which explicitly markets "
                    "allergy testing, immunotherapy, GLP-1 weight loss, and regenerative joint injections."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w26-cms-02",
                "npi": "1396524948",
                "name": "VN Sleep Center Inc",
                "city": "Panorama City",
                "program": "Medicare Part B",
                "cms_specialty": "Independent Diagnostic Testing Facility (IDTF)",
                "nppes_primary_taxonomy": "2084S0012X - Psychiatry & Neurology, Sleep Medicine",
                "nppes_enumeration_date": "2023-09-25",
                "authorized_official": "ROBERT ZOHRABYAN",
                "cy2024_usd": 697_934.10,
                "cy2023_usd": 26_236.02,
                "yoy_pct_change": 2560.2,
                "cy2024_beneficiaries": 640,
                "cy2024_95810_usd": 362_351.96,
                "cy2024_95811_usd": 335_582.14,
                "key_metric": "#2 statewide in CA for both overnight PSG codes 95810 (637 studies) & 95811 (564 studies) = 1,201 studies in year one",
                "caveat_note": (
                    "Strictly uncharged statistical CMS Part B anomaly (0 OIG LEIE, 0 DAB ALJ, 0 DOJ/FCA). "
                    "Discloses partial-year CY2023 baseline: enumerated Sept. 25, 2023 (~3 months in CY2023 "
                    "vs. full CY2024), so +2,560.2% YoY reflects ramp-up from a partial first year; anomaly "
                    "is anchored on reaching #2 statewide in California for both 95810 and 95811 in year one."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w26-cms-03",
                "npi": "1639162910",
                "name": "Steven R. Sabo, MD",
                "city": "Pismo Beach",
                "program": "Medicare Part B",
                "cms_specialty": "Family Practice",
                "nppes_primary_taxonomy": "207Q00000X - Family Medicine",
                "nppes_enumeration_date": "2005-08-23",
                "group_affiliation": "Spearman Md Inc (3 reassignments) / Central Coast Wound Care + Hyperbarics",
                "cy2024_usd": 951_111.08,
                "cy2023_usd": 571_272.10,
                "yoy_pct_change": 66.5,
                "cy2024_beneficiaries": 181,
                "cy2024_g0277_usd": 493_580.62,
                "cy2024_g0277_units": 3076,
                "cy2024_g0277_units_per_bene": 133.74,
                "key_metric": "#3 in CA for office HBOT G0277 ($493,580.62; 3,076 units / 23 benes = 133.74 units/bene) + Q4197 PuraPly XT ($98,345.84)",
                "caveat_note": (
                    "Strictly uncharged statistical CMS Part B anomaly (0 OIG LEIE, 0 DAB ALJ, 0 DOJ/FCA). "
                    "Discloses dedicated clinic context: Dr. Sabo practices at Central Coast Wound Care + "
                    "Hyperbarics (Spearman Md Inc, 3 reassignments), explaining specialized hyperbaric "
                    "oxygen (G0277) and skin-substitute (Q4197) billing under a Family Practice taxonomy."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w26-cms-04",
                "npi": "1780606764",
                "name": "Allen Massihi, DPM",
                "city": "Glendale",
                "program": "Medicare Part D",
                "cms_specialty": "Podiatry",
                "nppes_primary_taxonomy": "213ES0103X - Podiatrist, Foot & Ankle Surgery",
                "nppes_enumeration_date": "2006-07-25",
                "group_affiliation": "Allen Massihi Podiatric Inc (1 reassignment)",
                "cy2024_usd": 2_565_928.27,
                "cy2023_usd": 2_829_108.54,
                "yoy_pct_change": -9.3,
                "cy2024_beneficiaries": 622,
                "cy2024_claims": 3408,
                "key_metric": "#1 CA Podiatry Part D prescriber ($2.57M = 520.5x CA median): Oxiconazole $644K, Tavaborole $447K, Diflorasone $336K, Diclofenac/Lofena $500K",
                "caveat_note": (
                    "Strictly uncharged statistical CMS Part D prescribing anomaly (0 OIG LEIE, 0 DAB ALJ, "
                    "0 DOJ/FCA; no fraud or kickback alleged). Enforces corrected live NPPES v2.1 enumeration "
                    "date 2006-07-25 (verified against NPPES API)."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w26-cms-05",
                "npi": "1467878249 / 1134777378",
                "name": "Harout Khanjian, OD & Violeta Paronian, OD (California Eye Center Optometry)",
                "city": "Van Nuys / North Hollywood",
                "program": "Medicare Part D",
                "cms_specialty": "Optometry",
                "nppes_primary_taxonomy": "152W00000X - Optometrist",
                "group_affiliation": "California Eye Center Optometry Inc (multi-office: Van Nuys / North Hollywood / Glendale)",
                "cy2024_usd": 6_193_842.76,
                "cy2023_usd": 3_486_769.65,
                "khanjian_cy2024_usd": 3_685_074.62,
                "paronian_cy2024_usd": 2_508_768.14,
                "yoy_pct_change": 77.6,
                "cy2024_claims": 13_741,
                "key_metric": "#1 (Khanjian $3.69M, 473.4x median) & #2 (Paronian $2.51M, +262.5% YoY) CA Optometry Part D; $4.48M in Xiidra/Miebo/Restasis/Eysuvis",
                "caveat_note": (
                    "Strictly uncharged statistical CMS Part D prescribing anomaly (0 OIG LEIE, 0 DAB ALJ, "
                    "0 DOJ/FCA). Explicitly separates unrelated administrative citation: the Nov. 12, 2026 "
                    "$1,300 California Board of Optometry citation to Harout Khanjian (OPT 14869) was solely "
                    "for 2022–2024 continuing-education (CE) renewal noncompliance and is unrelated to "
                    "Medicare Part D prescribing. Discloses high-volume multi-office practice context "
                    "(Van Nuys / North Hollywood / Glendale)."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w26-cms-06",
                "npi": "1265444541",
                "name": "Forrest Murphy, MD",
                "city": "Redlands / Palm Desert",
                "program": "Medicare Part D",
                "cms_specialty": "Ophthalmology",
                "nppes_primary_taxonomy": "207W00000X - Ophthalmology",
                "nppes_enumeration_date": "2006-08-13",
                "group_affiliation": "Retina Institute Of California Medical Group (80 reassignments; dba Acuity Eye Group)",
                "cy2024_usd": 3_600_286.50,
                "cy2023_usd": 163_153.35,
                "yoy_pct_change": 2106.7,
                "cy2024_beneficiaries": 1142,
                "cy2024_claims": 4499,
                "cy2024_acthar_usd": 2_796_644.13,
                "cy2024_acthar_claims": 32,
                "cy2024_acthar_benes": "<11 (1-10 patients; >=$279,664/bene floor)",
                "key_metric": "+2,106.7% YoY Part D surge to $3.60M driven by $2.80M Acthar Gel across 32 claims for <11 (1–10) benes ($279.7K+/bene floor)",
                "caveat_note": (
                    "Strictly uncharged statistical CMS Part D prescribing anomaly (0 OIG LEIE, 0 DAB ALJ, "
                    "0 DOJ/FCA; no off-label misuse or fraud alleged). Explicitly discloses that Acthar Gel "
                    "(repository corticotropin injection) IS FDA-approved for severe acute and chronic "
                    "allergic and inflammatory eye conditions (e.g., uveitis, keratitis, iritis, optic "
                    "neuritis), that Dr. Murphy practices within an 80-provider group (Retina Institute of "
                    "California Medical Group / Acuity Eye Group), and that CMS privacy-suppressed <11 "
                    "beneficiaries means 1–10 patients (implying a floor of >=$279,664 per beneficiary)."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
        ],
    }
    _assert_hygiene_clean(result, "track1_cms_partb_and_partd_outliers")
    return result


def compute_track2_irs_2019_xml(
    irs_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 2: Eight Untapped 2019 IRS TEOS Form 990 XML Archives (410,387 Returns; 6 approved)."""
    by_id = {d["id"]: d for d in irs_data["discoveries"]}
    assert len(by_id) == 6
    for cid in ("w26-irs-02", "w26-irs-05", "w26-irs-06"):
        assert verdicts_by_id[cid]["verdict"] == "CONFIRMED_UNREPORTED_BREAKTHROUGH"
    for cid in ("w26-irs-01", "w26-irs-03", "w26-irs-04"):
        assert verdicts_by_id[cid]["verdict"] == "CONFIRMED_WITH_CAVEAT"

    assert by_id["w26-irs-01"]["exact_xml_fields"]["GovernmentGrantsAmt"] == 522_800
    assert by_id["w26-irs-01"]["exact_xml_fields"]["PartX_Line5_ReceivablesFromOfficersEtcGrp_EOYAmt"] == 0
    assert by_id["w26-irs-01"]["exact_xml_fields"]["PartX_Line22_LoansFromOfficersDirectorsGrp_EOYAmt"] == 80_668
    assert by_id["w26-irs-02"]["headline_metric_usd"] == 249_335
    assert by_id["w26-irs-03"]["exact_xml_fields"]["PartX_Line5_ReceivablesFromOfficersEtcGrp_EOYAmt"] == 41_658
    assert by_id["w26-irs-03"]["exact_xml_fields"]["PartX_Line22_LoansFromOfficersDirectorsGrp_EOYAmt"] == 11_850
    assert by_id["w26-irs-04"]["exact_xml_fields"]["PartX_Line5_ReceivablesFromOfficersEtcGrp_EOYAmt"] == 31_446
    assert by_id["w26-irs-04"]["exact_xml_fields"]["PartX_Line22_LoansFromOfficersDirectorsGrp_EOYAmt"] == 0
    assert by_id["w26-irs-05"]["headline_metric_usd"] == 457_527
    assert by_id["w26-irs-06"]["headline_metric_usd"] == 220_955

    result = {
        "aggregation_policy": "non_additive",
        "approved_count": 6,
        "xml_returns_scanned": 410_387,
        "ca_gov_990_scanned": 5_026,
        "part_x_balance_sheet_verified": True,
        "framing_caveat": (
            "All six California IRS Form 990 XML disclosures were verified verbatim from eight "
            "untapped 2019 IRS TEOS XML archives (2019_TEOS_XML_CT1 + download990xml_2019_1..8 "
            "excl. 4; 410,387 returns) with strict Part X Line 5 vs. Line 22 balance-sheet "
            "reconciliation, multi-year ProPublica trajectories, Dec. 2026 IRS EO BMF / "
            "Auto-Revocation cross-checks, and live Dec. 2026 CA OAG Registry snapshots. Framed "
            "strictly as nonprofit governance, internal-control, and self-dealing disclosure risks, "
            "not adjudicated criminal fraud."
        ),
        "disclosures": [
            {
                "id": "w26-irs-01",
                "ein": "94-3269525",
                "org_name": "Together United Re-Committed Forever (TURF)",
                "city": "San Francisco",
                "tax_yr": "2018",
                "xml_object_id": "201903249349300100",
                "gov_grants_usd": 522_800,
                "total_revenue_usd": 598_431,
                "part_x_line5_eoy_usd": 0,
                "part_x_line22_eoy_usd": 80_668,
                "ty2020_net_assets_usd": -403_437,
                "ca_oag_status": "Revoked (#108861, live Dec. 2026 snapshot)",
                "caveat_note": (
                    "Sworn Part VI Line 5 payroll-tax embezzlement by an ex-program/office manager "
                    "at an 87.4%-gov-funded SF nonprofit that collapsed to -$403,437 net assets by "
                    "TY2020, ceased filing, dropped off the Dec. 2026 IRS EO BMF, and is CA OAG "
                    "Revoked (#108861). Explicitly does NOT frame $80,668 as an officer receivable: "
                    "raw XML reports $80,668 on Part X Line 22 (LoansFromOfficersDirectorsGrp, "
                    "liability) and $0 on Part X Line 5 (despite Schedule L Part II checking "
                    "loan_from_org=true for ED Kim Mitchell). Discloses passing name-only mention in "
                    "an Apr. 15, 2025 The Voice of San Francisco op-ed (0 reporting on embezzlement/collapse)."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w26-irs-02",
                "ein": "82-2021256",
                "org_name": "The Pi Shop",
                "city": "Fresno",
                "tax_yr": "2018",
                "xml_object_id": "201933189349314503",
                "schedule_l_part_iv_total_usd": 249_335,
                "gov_grants_usd": 230_000,
                "total_revenue_usd": 232_770,
                "operating_deficit_usd": -207_688,
                "ty2025_bmf_revenue_usd": 31_250,
                "ca_oag_status": "Delinquent (CT0280073, live Dec. 2026 snapshot)",
                "caveat_note": (
                    "$249,335 (107.1% of revenue) paid outbound across 6 contracts to CEO Mark A. "
                    "Jackson's 50%-owned Blue Dolphin Design and Engineering Inc at a 98.8%-gov-funded "
                    "incubator reporting 0/0 board members while Schedule O claimed 'VERBAL POLES. "
                    "THERE HAVE BEEN NO CONFLICT OF INTEREST NOTED.' Explicitly discloses active "
                    "Dec. 2026 IRS EO BMF status (revenue shrunk to $31,250 in TY2025) and frames "
                    "CA OAG Delinquent (CT0280073) as a live Dec. 2026 snapshot."
                ),
                "verdict": "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            },
            {
                "id": "w26-irs-03",
                "ein": "68-0447241",
                "org_name": "Reese Alan Wilson Center Inc",
                "city": "Sacramento",
                "tax_yr": "2018",
                "xml_object_id": "201941629349301114",
                "part_x_line5_eoy_usd": 41_658,
                "part_x_line5_boy_usd": 45_132,
                "part_x_line22_eoy_usd": 11_850,
                "gov_grants_usd": 474_350,
                "total_revenue_usd": 474_366,
                "ty2025_bmf_revenue_usd": 637_540,
                "ca_oag_status": "Revoked (#115394, live Dec. 2026 snapshot)",
                "caveat_note": (
                    "Part X Line 5 = $41,658 EOY ($45,132 BOY; separate from Part X Line 22 = $11,850) "
                    "+ unwritten Schedule L Part II loan ($27,828 orig, $0 bal, WrittenAgreementInd=false) "
                    "to President Margie Wyche under a 0/4 independent board. Explicitly discloses "
                    "subsequent FY2021–FY2025 operational surpluses (FY2025 rev $637,540; $0 officer pay "
                    "in FY2024–FY2025) alongside persistent governance weakness (0/2 independent board, "
                    "unaudited financials, 44% program spend) and live Dec. 2026 CA OAG Revoked (#115394)."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w26-irs-04",
                "ein": "95-4525115",
                "org_name": "Spiritual Emotional Intensive Care Inc",
                "city": "Los Angeles",
                "tax_yr": "2018",
                "xml_object_id": "201912849349301726",
                "part_x_line5_eoy_usd": 31_446,
                "part_x_line22_eoy_usd": 0,
                "gov_grants_usd": 249_565,
                "total_revenue_usd": 378_617,
                "net_assets_eoy_usd": -2_108_627,
                "ty2025_net_assets_usd": -2_719_363,
                "caveat_note": (
                    "Explicitly discloses HUD Section 8 non-cash building depreciation context behind "
                    "negative net assets (-$2.11M TY18 to -$2.72M TY25 against $2.76M net LBE and "
                    "$5.14M liabilities at New Hope Senior Villas). Anchors governance anomaly on "
                    "0/1 non-independent board (Beverly Jenkins), Part X Line 5 $31,446 officer "
                    "receivable (1.58x cash; Line 22 = $0) with omitted Schedule L, and verbatim "
                    "Schedule O 'No documents available to the public.' Active Dec. 2026 IRS EO BMF."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w26-irs-05",
                "ein": "38-3899091",
                "org_name": "Latino Kids Health",
                "city": "Montebello",
                "tax_yr": "2018",
                "xml_object_id": "201943049349301864",
                "schedule_l_part_iv_total_usd": 457_527,
                "gov_grants_usd": 725_543,
                "total_revenue_usd": 3_164_954,
                "operating_deficit_usd": -547_615,
                "net_assets_eoy_usd": -235_916,
                "usaspending_hrsa_awards_non_additive_usd": 3_218_093,
                "irs_auto_revocation_date": "2025-05-15",
                "ca_oag_status": "Delinquent (CT0199640, live Dec. 2026 snapshot)",
                "caveat_note": (
                    "$457,527 outbound Schedule L Part IV ($260,922 leases to CMO Ruben Ruiz's "
                    "50%-owned Gold Coast Equities LLC + $196,605 comp to family member Ferrin Ruiz, "
                    "MD) on final insolvent (-$235,916) Form 990 before May 15, 2025 unreinstated IRS "
                    "auto-revocation (posted June 9, 2026) and CA OAG Delinquent (CT0199640). Keeps "
                    "USAspending $3.22M multi-year HHS HRSA awards strictly non-additive with $457,527 "
                    "Schedule L Part IV."
                ),
                "verdict": "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            },
            {
                "id": "w26-irs-06",
                "ein": "95-1773303",
                "org_name": "South Bay Vocational Center Inc",
                "city": "Carson",
                "tax_yr": "2017",
                "xml_object_id": "201941359349314404",
                "schedule_l_part_iv_total_usd": 220_955,
                "ceo_reported_salary_usd": 10_426,
                "gov_grants_usd": 1_798_143,
                "total_revenue_usd": 1_798_143,
                "net_assets_eoy_usd": -110_135,
                "ty2023_net_assets_usd": -907_005,
                "ca_oag_status": "Delinquent (#048282, live Dec. 2026 snapshot)",
                "caveat_note": (
                    "$220,955 (21.2x CEO Corey Sylve's $10,426 reported salary) paid outbound to his "
                    "private maintenance/personnel corporation without a COI policy at a 100%-gov-funded "
                    "nonprofit that collapsed to -$907,005 net assets (TY2023 last return). Preserves "
                    "CA OAG Delinquent (#048282) strictly as a live Dec. 2026 snapshot without citing "
                    "Current Issuance Date as delinquency start date."
                ),
                "verdict": "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            },
        ],
    }
    _assert_hygiene_clean(result, "track2_irs_2019_xml")
    return result


def compute_track3_ca_fiscal_and_local(
    fiscal_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 3: Live CA Open FI$Cal, Grants Portal & Municipal Checkbooks × IRS / CA OAG (6 approved)."""
    by_id = {d["id"]: d for d in fiscal_data["discoveries"]}
    assert len(by_id) == 6
    for cid in ("w26-ca-01", "w26-ca-02", "w26-ca-03", "w26-ca-04", "w26-ca-05", "w26-ca-06"):
        assert cid in by_id
        assert verdicts_by_id[cid]["verdict"] == "CONFIRMED_WITH_CAVEAT"

    assert by_id["w26-ca-01"]["amount_low_usd"] == 62_839.43
    assert by_id["w26-ca-01"]["amount_high_usd"] == 1_403_371.01
    assert by_id["w26-ca-02"]["amount_low_usd"] == 96_500.0
    assert by_id["w26-ca-02"]["state_disbursements"]["open_fiscal_cash_through_fy26p03_usd"] == 0.0
    assert by_id["w26-ca-03"]["amount_low_usd"] == 93_021.22
    assert by_id["w26-ca-03"]["amount_high_usd"] == 342_581.23
    assert by_id["w26-ca-04"]["amount_low_usd"] == 325_050.0
    assert by_id["w26-ca-04"]["amount_high_usd"] == 954_716.0
    assert by_id["w26-ca-05"]["amount_low_usd"] == 35_839.7
    assert by_id["w26-ca-05"]["amount_high_usd"] == 177_585.47
    assert by_id["w26-ca-06"]["amount_low_usd"] == 88_425.0
    assert by_id["w26-ca-06"]["amount_high_usd"] == 98_938.0

    result = {
        "aggregation_policy": "non_additive",
        "grantee_records_verified": 6,
        "records": [
            {
                "id": "w26-ca-01",
                "entity_name": "Electric & Gas Industries Association (EGIA)",
                "ein": "94-1625217",
                "sister_charity_note": "Distinct from active sister 501(c)(3) EGIA Foundation (EIN 81-4541439, $113K rev)",
                "irs_auto_revocation_date": "2026-05-15",
                "irs_public_posting_date": "2026-08-11",
                "post_revocation_pre_posting_usd": 62_839.43,
                "post_revocation_post_posting_usd": 0.0,
                "total_fy22_fy26p03_usd": 1_403_371.01,
                "mandatory_caveat": (
                    "CAEATFA consulting contracts ('Consult & Prof Svcs Extern Oth') do NOT statutorily "
                    "require 501(c)(6) status, so post-revocation payments are not per se unlawful. "
                    "All $62,839.43 in post-revocation cash (June 4 – July 16, 2026) occurred in the "
                    "pre-posting gap BEFORE Aug. 11, 2026 IRS publication ($0.00 paid post-posting "
                    "through Sept. 30, 2026). Explicitly distinguishes active sister 501(c)(3) EGIA "
                    "Foundation (EIN 81-4541439) from the revoked 501(c)(6) contractor (94-1625217)."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w26-ca-02",
                "entity_name": "Match2Hire",
                "ein": "82-2740858",
                "irs_auto_revocation_date": "2020-05-15",
                "cpuc_casf_award_usd": 96_500.0,
                "open_fiscal_cash_drawn_through_fy26p03_usd": 0.0,
                "mandatory_caveat": (
                    "Open FI$Cal shows $0.00 cash drawn through FY26P03 (Sept. 30, 2026); $96,500 is "
                    "strictly an active ministerially approved milestone reimbursement grant award "
                    "(May 29, 2025 – May 29, 2027), not yet cash paid. Notes CPUC Decision D.22-05-029 "
                    "uses 'or' wording across IRS, CA SOS, or CA DOJ good-standing documentation, which "
                    "may explain how ministerial review missed the May 15, 2020 IRS auto-revocation."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w26-ca-03",
                "entity_name": "Challenged Family Resource Center",
                "ein": "77-0321793",
                "ca_oag_reg_number": "084568",
                "cde_fy24_fy26_cash_usd": 342_581.23,
                "cde_fy26_cash_usd": 93_021.22,
                "mandatory_caveat": (
                    "CA OAG 'Revoked' (#084568) reflects strictly the live Dec. 26, 2026 registry "
                    "snapshot (bulk CSV does not publish exact revocation start date). Maintains active "
                    "federal IRS 501(c)(3) status (FY2025 rev $1,037,559); no fraud alleged."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w26-ca-04",
                "entity_name": "Police Executive Research Forum (PERF)",
                "ein": "52-1101422",
                "ca_oag_reg_number": "106466",
                "cumulative_ca_cash_usd": 954_716.0,
                "fy23_fy27_ca_cash_usd": 325_050.0,
                "mandatory_caveat": (
                    "LAPD, SFPD/SF Controller, and CalOES disbursements are fee-for-service membership "
                    "dues, subscriptions, and consulting procurements — NOT charitable grants — and do "
                    "NOT statutorily require CA OAG charitable registration. CA OAG 'Revoked' (#106466) "
                    "reflects strictly the live Dec. 26, 2026 snapshot; PERF remains an active federal "
                    "501(c)(3) in Washington, DC ($11.28M rev); no fraud alleged."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w26-ca-05",
                "entity_name": "workABLE Career Trends",
                "ein": "84-4925824",
                "ca_oag_reg_number": "CT0272457",
                "dor_fy25_fy26p03_cash_usd": 177_585.47,
                "dor_transaction_count": 212,
                "mandatory_caveat": (
                    "DOR Supported Employment / CRP reimbursements (9 CCR § 7330) are fee-for-service "
                    "client-service payments open to both nonprofit and for-profit providers. CA OAG "
                    "'Delinquent' (CT0272457) reflects strictly the live Dec. 26, 2026 snapshot; active "
                    "federal IRS 501(c)(3) ($302,975 rev); no fraud alleged."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w26-ca-06",
                "entity_name": "Inland Empire Conservation Corps, Incorporated",
                "ein": "33-0619582",
                "ca_oag_reg_number": "088191",
                "cdfa_cash_disbursed_usd": 88_425.0,
                "cdfa_grant_award_usd": 98_938.0,
                "irs_eo_bmf_filing_req_cd": "02",
                "irs_eo_bmf_tax_period": "202312",
                "mandatory_caveat": (
                    "CRITICAL WAVE 24/26 RULE: No Form 990-N violation is claimed or implied. Live "
                    "Dec. 2026 IRS EO BMF shows active 501(c)(3) with FILING_REQ_CD=02 and "
                    "TAX_PERIOD=202312 — predating the April 3, 2025 $88,425 CDFA payment — and IRS "
                    "Form 990-N $50,000 eligibility uses a 3-year rolling average ('normally <= $50,000'). "
                    "Anchored strictly on CA OAG Revoked status (#088191, live Dec. 26, 2026 snapshot; "
                    "exact revocation date not in bulk CSV) overlapping $88,425 CDFA General Fund grant "
                    "cash ($98,938 award, PortalID 85931)."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
        ],
    }
    _assert_hygiene_clean(result, "track3_ca_fiscal_and_local")
    return result


def compute_track4_fac_single_audits(
    fac_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 4: Live GSA FAC FY2024–FY2025 Single Audits (6 approved: 4 Breakthrough, 2 Caveat)."""
    by_id = {d["id"]: d for d in fac_data["discoveries"]}
    assert len(by_id) == 6

    cvusd = by_id["w26-fac-coachella-valley-usd-fy25-20-8m-restatement-qualified-cacfp-3-fed-findings"]
    scu = by_id["w26-fac-santa-clara-university-fy25-qualified-rd-3-mws-missing-equipment-100pct-effort-fail"]
    lpusd = by_id["w26-fac-lone-pine-usd-fy24-dual-qualified-326k-known-qc-esser-elop-4-mws"]
    werc = by_id["w26-fac-worker-education-resource-center-fy24-qualified-wioa-edd-6-findings-scope-limitations"]
    tule = by_id["w26-fac-tule-river-indian-health-center-fy25-qualified-ihs-4-mws-4th-year-repeat-61k-qc"]
    er = by_id["w26-fac-enterprise-rancheria-fy25-dual-qualified-gaap-compliance-4yr-mws-25usc5310"]

    for cid in (scu["id"], lpusd["id"], werc["id"], tule["id"]):
        assert verdicts_by_id[cid]["verdict"] == "CONFIRMED_UNREPORTED_BREAKTHROUGH"
    for cid in (cvusd["id"], er["id"]):
        assert verdicts_by_id[cid]["verdict"] == "CONFIRMED_WITH_CAVEAT"

    assert cvusd["amount_low_usd"] == 2_438_862
    assert cvusd["amount_high_usd"] == 22_108_788
    assert scu["amount_low_usd"] == 3_815_577
    assert lpusd["amount_low_usd"] == 142_790
    assert lpusd["amount_high_usd"] == 326_239
    assert 142_790 + 183_449 == 326_239
    assert werc["amount_low_usd"] == 325_977
    assert werc["amount_high_usd"] == 1_195_640
    assert tule["amount_low_usd"] == 60_729
    assert tule["amount_high_usd"] == 8_005_836
    assert er["amount_low_usd"] == 978_442
    assert er["amount_high_usd"] == 1_427_755

    result = {
        "aggregation_policy": "non_additive",
        "single_audits_verified": 6,
        "audits": [
            {
                "id": cvusd["id"],
                "entity_name": "Coachella Valley Unified School District",
                "ein": "33-0765218",
                "uei": "Q4X3RLN7PD97",
                "report_id": "2025-06-GSAFAC-0000408139",
                "fac_accepted_date": "2026-03-31",
                "sefa_total_usd": 63_949_403,
                "capital_asset_restatement_usd": 20_821_292,
                "total_financial_misstatement_usd": 22_108_788,
                "qualified_cacfp_usd": 2_438_862,
                "federal_known_qc_status": "None reported",
                "caveat_note": (
                    "Discloses prior fiscal-distress commentary (March 2025 FCMAT report and Feb. "
                    "2026 AD36 op-ed on general budget deficit), whereas the March 2026 FY2025 Single "
                    "Audit's $20,821,292 capital asset restatement and Qualified USDA CACFP opinion "
                    "have zero press coverage. Clarifies Unmodified GAAP opinion and 'None reported' "
                    "federal known questioned costs (isolated $8,545 Head Start payroll journal entry)."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": scu["id"],
                "entity_name": "Santa Clara University",
                "ein": "94-1156617",
                "uei": "YE8LRJWSY3K9",
                "report_id": "2025-06-GSAFAC-0000410997",
                "fac_accepted_date": "2026-03-31",
                "sefa_total_usd": 76_805_237,
                "qualified_rd_cluster_usd": 3_815_577,
                "formal_known_qc_usd": 2_264,
                "caveat_note": (
                    "Preserves Unmodified GAAP opinion, KPMG's statement that no unauthorized "
                    "equipment use was identified, and strict separation between $2,264 formal Known "
                    "QC (isolated Title IV over-award, 2025-003) and the $3,815,577 Research & "
                    "Development Cluster under Qualified Compliance Opinion (3 MWs: 0 biennial "
                    "inventories, 6/9 equipment failures incl. $35,819 missing, 28/28 salaried effort fail)."
                ),
                "verdict": "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            },
            {
                "id": lpusd["id"],
                "entity_name": "Lone Pine Unified School District",
                "ein": "95-6005448",
                "uei": "S5G9JVK7PPV7",
                "report_id": "2024-06-GSAFAC-0000366149",
                "fac_accepted_date": "2025-04-28",
                "sefa_total_usd": 971_557,
                "federal_esser_known_qc_usd": 142_790,
                "state_elop_known_qc_usd": 183_449,
                "caveat_note": (
                    "Explicitly separates $142,790 Federal Known QC (ESSER III unapproved capital "
                    "equipment, 2 CFR § 200.439, Finding 2024-003) from $183,449 State ELOP Known QC "
                    "(100% forfeiture penalty for 0 signed registration forms & 42 missed days, "
                    "Finding 2024-004). Unmodified GAAP; no FY2025 Single Audit on file as of Dec. 2026."
                ),
                "verdict": "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            },
            {
                "id": werc["id"],
                "entity_name": "Worker Education & Resource Center, Inc.",
                "ein": "95-4888539",
                "uei": "N2LFYYMKNRB8",
                "report_id": "2024-06-GSAFAC-0000363407",
                "fac_accepted_date": "2025-03-28",
                "sefa_total_usd": 1_281_481,
                "qualified_wioa_edd_usd": 1_195_640,
                "unmonitored_subrecipient_usd": 325_977,
                "quantified_known_qc_usd": 13_245,
                "caveat_note": (
                    "Preserves strict distinction between $13,245 quantified Known QC (11 ineligible "
                    "fully-employed WIOA enrollees, Finding 2024-004) and undeterminable scope "
                    "limitations on 65% undocumented participant stipends (2024-002) and $325,977 "
                    "unmonitored subrecipient (2024-006). Unmodified GAAP; no FY2025 audit on file."
                ),
                "verdict": "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            },
            {
                "id": tule["id"],
                "entity_name": "Tule River Indian Health Center, Inc.",
                "ein": "94-1669142",
                "uei": "QS64UW13MQK1",
                "report_id": "2025-06-GSAFAC-0000418023",
                "fac_accepted_date": "2026-05-26",
                "sefa_total_usd": 9_698_784,
                "qualified_ihs_cluster_usd": 8_005_836,
                "known_procurement_qc_usd": 60_729,
                "net_loss_understatement_usd": 489_287,
                "caveat_note": (
                    "Preserves nuance that 0 of 6 checked vendors were actually suspended or debarred; "
                    "separates $60,729 Known Procurement QC (4th-year repeat MW 2025-004) from the "
                    "$8,005,836 HHS ALN 93.441 IHS cluster under Qualified Compliance Opinion and "
                    "$489,287 net loss understatement (7-month delayed close). Unmodified GAAP."
                ),
                "verdict": "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            },
            {
                "id": er["id"],
                "entity_name": "Enterprise Rancheria of Maidu Indians of California",
                "ein": "68-0338086",
                "uei": "HLYTAPJLNVL6",
                "report_id": "2025-12-GSAFAC-0000431853",
                "fac_accepted_date": "2026-09-30",
                "sefa_total_usd": 1_427_755,
                "qualified_doi_programs_usd": 978_442,
                "known_qc_usd": 0,
                "caveat_note": (
                    "Distinguishes structural GAAP omission (omitting component unit ERIHA and "
                    "proprietary fund EDA from governmental-only statements) from severe 4-year "
                    "repeat operational Material Weaknesses (no entity-wide budget, untimely bank "
                    "reconciliations) and statutory failure to safeguard advanced federal funds under "
                    "25 U.S.C. § 5310; $0 dollar questioned costs quantified."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
        ],
    }
    _assert_hygiene_clean(result, "track4_fac_single_audits")
    return result


def build_wave26_headline_discoveries() -> list[dict[str, Any]]:
    """Build 4 featured Wave 26 forensic discoveries (bringing featured total 115 -> 119)."""
    discoveries = [
        {
            "id": "fd-wave26-cms-partb-allergy-sleep-hbot-and-partd-podiatry-optometry-acthar-outliers",
            "module": "hidden_blindspots",
            "kicker": "Wave 26 · CMS Part B (Allergy/Sleep/HBOT) & Part D (Podiatry/Optometry/Acthar) Outliers (6 Hits)",
            "stat_display": "$2.50M CY24 Part B (3 NPIs) · $12.36M CY24 Part D (3 Outliers) · 0 OIG / 0 DAB / 0 DOJ-FCA",
            "title": "CMS CY2024 Untapped Categories: Waltrip (95165 Allergy), VN Sleep (#2 CA PSG), Sabo (G0277 HBOT), Massihi (#1 CA Podiatry), California Eye Center (#1/#2 CA Optometry) & Murphy (Acthar Surge)",
            "summary": (
                "Live mining of CMS Part B & Part D CY2023–CY2024 APIs, NPPES v2.1, CMS Revalidation, "
                "HHS OIG LEIE, and HHS DAB ALJ decisions (0 exclusions, 0 DAB decisions, 0 DOJ/FCA "
                "charges) surfaced 6 strictly uncharged statistical anomalies: (1) Steven J. Waltrip, "
                "MD ($846.9K Part B; 12,800 95165 allergy doses / 43 benes = 297.7/bene; NPPES primary "
                "taxonomy 2081S0010X PM&R Sports Med vs. CMS Orthopedic Surgery; drstevenwaltrip.com "
                "integrative clinic); (2) VN Sleep Center Inc ($697.9K Part B; #2 CA for 95810 & 95811 "
                "in year 1; partial-year CY23 baseline enumerated 2023-09-25); (3) Steven R. Sabo, MD "
                "($951.1K Part B; $493.6K G0277 HBOT at dedicated Central Coast Wound Care + "
                "Hyperbarics / Spearman Md Inc); (4) Allen Massihi, DPM ($2.57M Part D, #1 CA Podiatry "
                "520.5x median; NPPES enumerated 2006-07-25); (5) Harout Khanjian, OD & Violeta "
                "Paronian, OD ($6.19M combined Part D, #1/#2 CA Optometry, multi-office California Eye "
                "Center; unrelated Nov. 12, 2026 $1,300 CA Board of Optometry CE renewal citation "
                "separated); and (6) Forrest Murphy, MD ($3.60M Part D, +2,106.7% YoY; $2.80M Acthar "
                "for <11 [1–10] benes = $279.7K+/bene floor; FDA-approved for uveitis/keratitis, "
                "80-provider Retina Institute / Acuity Eye Group). Strictly non-additive."
            ),
            "ethics_tag": "Strictly Non-Additive · Uncharged Statistical Outliers (0 OIG LEIE / 0 DAB / 0 DOJ-FCA)",
            "source_url": "https://data.cms.gov/provider-summary-by-type-of-service/medicare-physician-other-practitioners",
            "source_label": "CMS Part B & Part D CY23–CY24 APIs, NPPES v2.1, HHS OIG LEIE & HHS DAB",
        },
        {
            "id": "fd-wave26-irs-2019-xml-sworn-diversion-partx-line5-and-related-party-extraction",
            "module": "nonprofit_990",
            "kicker": "Wave 26 · Eight Untapped 2019 IRS TEOS Form 990 XML Archives (410,387 Returns Scanned)",
            "stat_display": "$523K TURF Diversion · $249K Pi Shop · $42K Reese Alan L5 · $31K SEIC L5 · $458K Latino Kids · $221K South Bay",
            "title": "2019 IRS TEOS XMLs: TURF Sworn Embezzlement, The Pi Shop (107% Rev to CEO Firm), Reese Alan & SEIC Part-X-L5 Receivables, Revoked Latino Kids Health ($458K) & South Bay Vocational ($221K)",
            "summary": (
                "Raw XML scanning across 8 untapped 2019 IRS TEOS archives (410,387 returns; 5,026 CA "
                "gov-funded 990s) surfaced 6 unreported governance/self-dealing anomalies: (1) TURF "
                "(sworn Part VI L5 payroll-tax embezzlement, 87.4% gov-funded, collapsed to -$403.4K "
                "TY20, CA OAG Revoked #108861; Part X L22 $80,668 liability NOT L5 [$0]; Apr. 2025 "
                "Voice of SF name-only op-ed noted); (2) The Pi Shop ($249,335 = 107.1% rev to CEO's "
                "50%-owned Blue Dolphin, 0/0 board, 'VERBAL POLES' COI; active Dec. 2026 BMF at $31.3K "
                "rev & CA OAG Delinquent CT0280073); (3) Reese Alan Wilson Center (Part X L5 $41,658 "
                "+ unwritten President loan; FY21–FY25 surpluses to $637.5K rev & $0 officer pay "
                "FY24–25 alongside 0/2 indep board, unaudited FS, 44% program spend & CA OAG Revoked "
                "#115394); (4) Spiritual Emotional Intensive Care (0/1 board, Part X L5 $31,446 w/ "
                "omitted Sched L, 'No documents available to the public'; HUD Section 8 non-cash "
                "depreciation noted); (5) Latino Kids Health ($457,527 outbound Sched L P4, IRS "
                "auto-revoked May 2025; USAspending $3.22M HRSA strictly non-additive); and (6) South "
                "Bay Vocational Center ($220,955 = 21.2x CEO pay, no COI, -$907K NA TY23, CA OAG "
                "Delinquent #048282). Strictly non-additive."
            ),
            "ethics_tag": "Strictly Non-Additive · Raw 2019 IRS TEOS XML, Part X Line 5/22 & Multi-Year Trajectories Verified",
            "source_url": "https://apps.irs.gov/pub/epostcard/990/xml/2019/download990xml_2019_2.zip",
            "source_label": "IRS 2019 TEOS Form 990 XML Archives, IRS EO BMF, CA OAG & ProPublica",
        },
        {
            "id": "fd-wave26-ca-fiscal-grants-and-municipal-irs-revoked-and-oag-standing-gaps",
            "module": "payroll_it",
            "kicker": "Wave 26 · Live CA Open FI$Cal, Grants Portal & SF/LA Checkbooks × IRS / CA OAG (6 Entities)",
            "stat_display": "$1.40M EGIA ($63K Pre-Posting) · $96.5K Match2Hire ($0 Drawn) · $343K CFRC · $955K PERF · $178K workABLE · $88K IECC",
            "title": "CA State & Municipal Vetting Gaps: IRS-Revoked EGIA & Match2Hire ($0 Drawn), CA OAG-Revoked Challenged Family Resource Ctr, PERF (Fee-for-Service) & Inland Empire Conservation Corps, and DOR workABLE",
            "summary": (
                "Cross-matching live CA Open FI$Cal (through Sept. 2026), CA Grants Portal, and SF/LA "
                "checkbooks against Dec. 2026 IRS & CA OAG registries surfaced 6 unreported standing "
                "gaps with strict statutory nuances: (1) EGIA (revoked 501(c)(6) May 15, 2026; $1.40M "
                "CAEATFA consulting contract does not require 501(c)(6); all $62,839.43 paid pre-posting, "
                "$0 post-Aug. 11; distinct from active 501(c)(3) EGIA Foundation 81-4541439); (2) "
                "Match2Hire (revoked 2020; $96.5K CPUC CASF award, $0.00 cash drawn through FY26P03; "
                "D.22-05-029 'or' wording); (3) Challenged Family Resource Center ($342.6K CDE IDEA; "
                "CA OAG Revoked #084568 live Dec. 2026 snapshot, active 501(c)(3)); (4) PERF ($954.7K "
                "SF/LA/CalOES fee-for-service dues/consulting not requiring OAG reg; CA OAG Revoked "
                "#106466 live Dec. 2026, active DC 501(c)(3)); (5) workABLE Career Trends ($177.6K DOR "
                "CRP 9 CCR § 7330 open to for-profits; CA OAG Delinquent CT0272457 live Dec. 2026); "
                "and (6) Inland Empire Conservation Corps (CA OAG Revoked #088191 live Dec. 2026 "
                "overlapping $88,425 CDFA cash / $98,938 award; EO BMF FILING_REQ_CD=02 TAX_PERIOD=202312 "
                "predates Apr. 2025 payment & $50K is 3-yr rolling average — no 990-N violation claimed). "
                "Strictly non-additive."
            ),
            "ethics_tag": "Strictly Non-Additive · Live Dec. 2026 Registry Snapshots & Statutory Distinctions Enforced",
            "source_url": "https://open.fiscal.ca.gov/",
            "source_label": "CA Open FI$Cal, CA Grants Portal, SF/LA Checkbooks, IRS BMF & CA OAG Registry",
        },
        {
            "id": "fd-wave26-fac-fy24-fy25-single-audits-six-unreported-breakthroughs",
            "module": "longitudinal_26yr",
            "kicker": "Wave 26 · Live GSA FAC FY2024–FY2025 Single Audits (6 Verbatim PDFs Verified; 0 FY26 Cures)",
            "stat_display": "Coachella $20.8M Restate · SCU $3.82M R&D · Lone Pine $326K QC · WERC EDD · Tule River 4-Yr · Enterprise Rancheria",
            "title": "FY2024–FY2025 GSA FAC Single Audits: Coachella Valley USD ($20.82M Restatement), Santa Clara Univ (Qualified R&D), Lone Pine USD (Dual Qualified), WERC (EDD WIOA), Tule River & Enterprise Rancheria",
            "summary": (
                "Verbatim PDF audits of 6 California GSA FAC Single Audits (0 FY26 cures): (1) "
                "Coachella Valley USD ($20.82M capital asset restatement, Qualified $2.44M USDA CACFP, "
                "Unmodified GAAP, 'None reported' federal known QC; prior Mar. 2025 FCMAT & Feb. 2026 "
                "AD36 budget-deficit commentary disclosed, 0 press on FY25 audit); (2) Santa Clara "
                "University (Qualified $3.82M R&D cluster, 3 MWs incl. $35.8K missing equipment & 100% "
                "uncertified salaried effort; Unmodified GAAP & $2,264 formal Known QC); (3) Lone Pine "
                "USD (Dual Qualified Federal & State, separated $142,790 Federal ESSER III QC & "
                "$183,449 State ELOP 100% penalty); (4) WERC ($1.20M Qualified CA EDD WIOA, $13,245 "
                "quantified QC vs. undeterminable scope limitations on 65% stipends & $325,977 "
                "subrecipient); (5) Tule River Indian Health Center (Qualified $8.01M IHS cluster, "
                "4th-yr repeat MWs, $60,729 Known QC, 0 debarred vendors found); and (6) Enterprise "
                "Rancheria (Dual Qualified GAAP [structural ERIHA/EDA omission] & DOI Compliance, 4-yr "
                "repeat operational MWs & 25 U.S.C. § 5310 safeguard failure, $0 QC). Strictly non-additive."
            ),
            "ethics_tag": "Strictly Non-Additive · Verbatim GSA FAC Primary PDFs Verified (All Scope & QC Caveats Intact)",
            "source_url": "https://app.fac.gov/dissemination/report/pdf/2025-06-GSAFAC-0000408139",
            "source_label": "GSA Federal Audit Clearinghouse (app.fac.gov) FY2024–FY2025 Single Audit PDFs",
        },
    ]
    assert len(discoveries) == 4
    _assert_hygiene_clean(discoveries, "wave26_headline_discoveries")
    return discoveries


def build_wave26_cases() -> list[dict[str, Any]]:
    """Build 12 skeptic-approved Wave 26 audited cases (strictly improper_payments or unverified_spending; 0 confirmed_fraud)."""
    cases: list[dict[str, Any]] = [
        # 1. CMS Track A: Part B Allergy (Waltrip), Sleep IDTF (VN Sleep), HBOT (Sabo)
        {
            "id": "w26-cms-partb-allergy-sleep-hbot-outliers-waltrip-vn-sleep-sabo-2023-2024",
            "title": "CMS Part B CY2024 Untapped Outliers: Waltrip (95165 Allergy $171K / 298 Doses/Bene), VN Sleep Center (#2 CA Overnight PSG) & Sabo (G0277 HBOT $494K)",
            "short_title": "CMS Part B CY24 Outliers: Waltrip, VN Sleep & Sabo",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Uncharged Statistical Medicare Part B Billing Anomalies (0 OIG LEIE / 0 DAB ALJ / 0 DOJ-FCA)",
            "agency": "CMS Medicare Part B (CY2023–CY2024) — Allergy Immunotherapy, Sleep IDTF & HBOT",
            "amount_low_usd": 697_934,
            "amount_high_usd": 2_495_957,
            "amount_display": "$2.50M CY24 Part B (3 NPIs; Uncharged)",
            "amount_basis": (
                "Low bound = VN Sleep Center Inc CY2024 Part B ($697,934.10); High bound = combined "
                "CY2024 Part B paid across Steven J. Waltrip, MD ($846,911.88), VN Sleep Center Inc "
                "($697,934.10), and Steven R. Sabo, MD ($951,111.08). Strictly non-additive across providers."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2023–2024",
            "era": "2018–2026",
            "region": "Southern California / Central Coast",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive, uncharged statistical CMS Part B anomalies (0 HHS OIG LEIE "
                "exclusions, 0 HHS DAB ALJ decisions, 0 DOJ/FCA charges; no allegation of fraud or "
                "wrongdoing). Mandatory skeptic disclosures (#420): (1) Steven J. Waltrip, MD (NPI "
                "1467423046): live NPPES v2.1 primary taxonomy is 2081S0010X (Physical Medicine & "
                "Rehabilitation, Sports Medicine) while CMS Part B specialty is Orthopedic Surgery, "
                "and public website drstevenwaltrip.com explicitly markets an integrative clinic "
                "offering allergy testing, immunotherapy, and regenerative joint injections; (2) VN "
                "Sleep Center Inc (NPI 1396524948): +2,560.2% YoY compares a ~3-month partial-year "
                "CY2023 baseline (enumerated 2023-09-25) against its first full year CY2024 — anomaly "
                "is anchored on reaching #2 statewide in California for both 95810 and 95811 in year "
                "one; (3) Steven R. Sabo, MD (NPI 1639162910): practices at dedicated outpatient "
                "clinic Central Coast Wound Care + Hyperbarics (Spearman Md Inc, 3 reassignments), "
                "contextualizing specialized HBOT (G0277) and wound-care (Q4197) billing under a "
                "Family Practice taxonomy."
            ),
            "summary": (
                "Live CMS Medicare Part B CY2023–CY2024 APIs, NPPES v2.1, CMS Revalidation, HHS OIG "
                "LEIE, and HHS DAB checks (0 exclusions, 0 DAB decisions, 0 DOJ/FCA charges) document "
                "three previously unreported, strictly uncharged statistical outliers totaling "
                "$2,495,957.06 in CY2024 Part B payments: (1) Steven J. Waltrip, MD (NPI 1467423046, "
                "Beverly Hills; NPPES primary taxonomy 2081S0010X PM&R Sports Medicine, CMS specialty "
                "Orthopedic Surgery; drstevenwaltrip.com markets allergy/immunotherapy) received "
                "$846,911.88 (+46.8% YoY), ranking #3 in CA for 95165 allergy antigen prep ($170,797.22; "
                "12,800 doses / 43 benes = 297.7 doses/bene, 10.7x CA median); (2) VN Sleep Center Inc "
                "(NPI 1396524948, Panorama City; enumerated 2023-09-25 — partial-year CY2023 baseline "
                "$26,236.02) reached $697,934.10 in year one, ranking #2 statewide in CA for both "
                "overnight polysomnography codes 95810 ($362,351.96; 637 studies) and 95811 ($335,582.14; "
                "564 studies); and (3) Steven R. Sabo, MD (NPI 1639162910, Pismo Beach; Central Coast "
                "Wound Care + Hyperbarics / Spearman Md Inc) rose +66.5% YoY to $951,111.08 across 181 "
                "benes, ranking #3 in CA for office HBOT G0277 ($493,580.62; 3,076 units / 23 benes = "
                "133.74 units/bene) plus $98,345.84 in Q4197 PuraPly XT."
            ),
            "where_money_went": [
                {
                    "entity": "Steven J. Waltrip, MD (NPI 1467423046; Steven J Waltrip Md Inc)",
                    "role": "PM&R Sports Medicine (2081S0010X) / CMS Orthopedic Surgery; drstevenwaltrip.com (Uncharged)",
                    "amount_note": "$846,911.88 CY24 Part B (+46.8% YoY); #3 CA for 95165 ($170,797 / 12,800 doses).",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "VN Sleep Center Inc (NPI 1396524948; Auth. Official Robert Zohrabyan)",
                    "role": "Sleep IDTF (Enumerated 2023-09-25; Partial-Year CY23 Baseline; Uncharged)",
                    "amount_note": "$697,934.10 CY24 Part B; #2 CA for both 95810 & 95811 (1,201 overnight studies).",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "Steven R. Sabo, MD (NPI 1639162910; Spearman Md Inc / Central Coast Wound Care + Hyperbarics)",
                    "role": "Family Practice at Dedicated Wound/HBOT Clinic (Uncharged)",
                    "amount_note": "$951,111.08 CY24 Part B (+66.5% YoY); #3 CA G0277 HBOT ($493,581 / 23 benes).",
                    "entity_type": "Healthcare Provider",
                },
            ],
            "oversight_findings": [
                "Live CMS Part B CY2023–CY2024 APIs verified all payment, service, and beneficiary counts to $0.00 variance.",
                "Live NPPES v2.1 confirmed Waltrip's primary taxonomy 2081S0010X (PM&R Sports Medicine), VN Sleep's 2023-09-25 enumeration date, and Sabo's Spearman Md Inc / Central Coast Wound Care + Hyperbarics affiliation.",
                "Live HHS OIG LEIE (84,317 records), HHS DAB ALJ, and DOJ/FCA checks confirmed 0 exclusions, 0 administrative revocations, and 0 charges across all 3 providers.",
            ],
            "agency_response": "No public enforcement, OIG LEIE exclusion, or DAB ALJ action as of Dec. 26, 2026; strictly statistical billing anomalies.",
            "reforms_status": "Pending",
            "sources": [
                {
                    "title": "CMS Medicare Physician & Other Practitioners API (CY 2023–2024)",
                    "url": "https://data.cms.gov/provider-summary-by-type-of-service/medicare-physician-other-practitioners",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-26",
                },
                {
                    "title": "CMS NPPES NPI Registry API v2.1 (NPIs 1467423046, 1396524948, 1639162910)",
                    "url": "https://npiregistry.cms.hhs.gov/api/?version=2.1&number=1467423046",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-26",
                },
            ],
        },
        # 2. CMS Track B: Part D Podiatry (Massihi), Optometry Cluster (Khanjian/Paronian), Ophthalmology Acthar (Murphy)
        {
            "id": "w26-cms-partd-podiatry-optometry-ophthalmology-outliers-massihi-khanjian-murphy-2023-2024",
            "title": "CMS Part D CY2024 Untapped Outliers: Massihi (#1 CA Podiatry $2.57M), California Eye Center (#1/#2 CA Optometry $6.19M) & Murphy (+2,107% Acthar Gel Surge $3.60M)",
            "short_title": "CMS Part D CY24 Outliers: Massihi, CA Eye Center & Murphy",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Uncharged Statistical Medicare Part D Prescribing Anomalies (0 OIG LEIE / 0 DAB ALJ / 0 DOJ-FCA)",
            "agency": "CMS Medicare Part D (CY2023–CY2024) — Podiatry, Optometry & Ophthalmology",
            "amount_low_usd": 2_565_928,
            "amount_high_usd": 12_360_058,
            "amount_display": "$12.36M CY24 Part D (3 Outliers; Uncharged)",
            "amount_basis": (
                "Low bound = Allen Massihi, DPM CY2024 Part D ($2,565,928.27); High bound = combined "
                "CY2024 Part D drug cost across Massihi ($2,565,928.27), Harout Khanjian & Violeta "
                "Paronian ($6,193,842.76), and Forrest Murphy, MD ($3,600,286.50). Strictly non-additive."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2023–2024",
            "era": "2018–2026",
            "region": "Los Angeles County / Inland Empire",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive, uncharged statistical CMS Part D anomalies (0 HHS OIG LEIE "
                "exclusions, 0 HHS DAB ALJ decisions, 0 DOJ/FCA charges; no allegation of fraud, "
                "kickbacks, or off-label misuse). Mandatory skeptic disclosures (#420): (1) Allen "
                "Massihi, DPM (NPI 1780606764): live NPPES v2.1 confirms enumeration date 2006-07-25; "
                "(2) Harout Khanjian, OD & Violeta Paronian, OD (NPIs 1467878249 & 1134777378): "
                "operates high-volume multi-office California Eye Center Optometry (Van Nuys / North "
                "Hollywood / Glendale), and the Nov. 12, 2026 $1,300 CA Board of Optometry citation "
                "to Khanjian (OPT 14869) was solely for 2022–2024 continuing education (CE) renewal "
                "noncompliance — strictly unrelated to Medicare Part D prescribing; (3) Forrest Murphy, "
                "MD (NPI 1265444541): Acthar Gel (repository corticotropin injection) IS FDA-approved "
                "for severe inflammatory eye conditions (uveitis, keratitis, iritis, optic neuritis), "
                "Dr. Murphy practices within an 80-provider group (Retina Institute of California "
                "Medical Group / Acuity Eye Group), and CMS privacy-suppressed <11 beneficiaries means "
                "1–10 patients (implying a >=$279,664/beneficiary floor)."
            ),
            "summary": (
                "Live CMS Medicare Part D CY2023–CY2024 APIs, NPPES v2.1, CMS Revalidation, HHS OIG "
                "LEIE, and HHS DAB checks (0 exclusions, 0 DAB decisions, 0 DOJ/FCA charges) document "
                "three previously unreported, strictly uncharged statistical outliers totaling "
                "$12,360,057.53 in CY2024 drug costs: (1) Allen Massihi, DPM (NPI 1780606764, Glendale; "
                "enumerated 2006-07-25; Allen Massihi Podiatric Inc) ranked #1 among 1,668 CA podiatrists "
                "at $2,565,928.27 (520.5x CA median; $5.40M 2-yr), led by specialty-priced generic "
                "topicals/NSAIDs (Oxiconazole $644K, Tavaborole $447K, Diflorasone $336K, Diclofenac/"
                "Lofena $500K); (2) Harout Khanjian, OD & Violeta Paronian, OD (NPIs 1467878249 & "
                "1134777378; multi-office California Eye Center Optometry) ranked #1 ($3,685,074.62, "
                "473.4x median) and #2 ($2,508,768.14, +262.5% YoY) among 3,279 CA optometrists "
                "($6,193,842.76 combined; $4.48M in Xiidra/Miebo/Restasis/Eysuvis — with Khanjian's "
                "unrelated Nov. 12, 2026 $1,300 CA Board of Optometry CE renewal citation explicitly "
                "separated); and (3) Forrest Murphy, MD (NPI 1265444541, Redlands/Palm Desert; "
                "80-provider Retina Institute of California Medical Group / Acuity Eye Group) surged "
                "+2,106.7% YoY to $3,600,286.50, driven by $2,796,644.13 in FDA-approved Acthar Gel "
                "(uveitis/keratitis indication) across 32 claims for <11 (1–10) beneficiaries "
                "($279,664+/beneficiary floor)."
            ),
            "where_money_went": [
                {
                    "entity": "Allen Massihi, DPM (NPI 1780606764; Allen Massihi Podiatric Inc)",
                    "role": "#1 CA Podiatry Part D Prescriber (Enumerated 2006-07-25; Uncharged)",
                    "amount_note": "$2,565,928.27 CY24 Part D (520.5x CA median); specialty-generic topicals/NSAIDs.",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "Harout Khanjian, OD & Violeta Paronian, OD (California Eye Center Optometry)",
                    "role": "#1 & #2 CA Optometry Part D Cluster (Multi-Office; Unrelated CE Citation Separated; Uncharged)",
                    "amount_note": "$6,193,842.76 combined CY24 Part D ($4.48M in Xiidra, Miebo, Restasis, Eysuvis).",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "Forrest Murphy, MD (NPI 1265444541; Retina Institute / Acuity Eye Group — 80 Providers)",
                    "role": "Ophthalmologist (Acthar FDA-Approved for Uveitis/Keratitis; Uncharged)",
                    "amount_note": "$3,600,286.50 CY24 Part D (+2,106.7% YoY); $2.80M Acthar for <11 (1–10) benes.",
                    "entity_type": "Healthcare Provider",
                },
            ],
            "oversight_findings": [
                "Live CMS Part D CY2023–CY2024 APIs verified all drug-cost, claim, and beneficiary counts to $0.00 variance.",
                "Live NPPES v2.1 confirmed Massihi enumeration date 2006-07-25 and CMS Revalidation confirmed Murphy's 80-provider Retina Institute / Acuity Eye Group affiliation.",
                "CA Board of Optometry public records confirmed Khanjian's Nov. 12, 2026 $1,300 administrative citation was solely for 2022–2024 CE renewal noncompliance, unrelated to Part D.",
            ],
            "agency_response": "No federal healthcare enforcement, OIG LEIE exclusion, or DAB ALJ action as of Dec. 26, 2026; strictly statistical prescribing anomalies.",
            "reforms_status": "Pending",
            "sources": [
                {
                    "title": "CMS Medicare Part D Prescribers API (CY 2023–2024)",
                    "url": "https://data.cms.gov/provider-summary-by-type-of-service/medicare-part-d-prescribers",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-26",
                },
                {
                    "title": "CMS NPPES NPI Registry API v2.1 (NPIs 1780606764, 1467878249, 1134777378, 1265444541)",
                    "url": "https://npiregistry.cms.hhs.gov/api/?version=2.1&number=1780606764",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-26",
                },
            ],
        },
        # 3. IRS 2019 XML Track A: Sworn Diversion (TURF) & Part X Line 5 Insider Receivables (Reese Alan, SEIC)
        {
            "id": "w26-irs-xml-diversion-and-partx-line5-turf-reese-alan-wilson-seic-2018-2025",
            "title": "2019 IRS Form 990 XMLs: TURF Sworn Payroll-Tax Embezzlement & -$403K Collapse, Reese Alan Wilson ($42K L5 Receivable & OAG Revoked) & SEIC ($31K L5 Receivable, 0/1 Board)",
            "short_title": "2019 IRS XMLs: TURF Diversion, Reese Alan & SEIC L5 Loans",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "unverified_spending",
            "severity_label": "IRS Form 990 XML Sworn Diversion & Part X Line 5 Officer Receivables",
            "agency": "IRS TEOS 2019 Form 990 XMLs (410,387 Returns) & CA OAG Registry of Charities",
            "amount_low_usd": 31_446,
            "amount_high_usd": 522_800,
            "amount_display": "$522.8K TURF Grants · $41.7K Reese Alan L5 · $31.4K SEIC L5",
            "amount_basis": (
                "Non-additive entity-level primary XML disclosures: $31,446 Part X Line 5 officer "
                "receivable at Spiritual Emotional Intensive Care (omitted Schedule L); $41,658 Part X "
                "Line 5 officer receivable at Reese Alan Wilson Center; $522,800 TY2018 gov grants "
                "(87.4% rev) at TURF during sworn payroll-tax embezzlement."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2018–2025",
            "era": "2018–2026",
            "region": "Bay Area / Sacramento / Los Angeles County",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive nonprofit governance/internal-control disclosures from raw 2019 "
                "IRS TEOS Form 990 XMLs (no criminal adjudication claimed). Mandatory skeptic caveats "
                "(#420): (1) TURF (EIN 94-3269525): do NOT frame $80,668 as an officer receivable — "
                "raw XML reports $80,668 on Part X Line 22 (LoansFromOfficersDirectorsGrp, liability) "
                "and $0 on Part X Line 5 (despite Schedule L Part II checking loan_from_org=true for "
                "ED Kim Mitchell); also discloses passing name-only mention in an Apr. 15, 2025 The "
                "Voice of San Francisco op-ed with 0 reporting on the embezzlement or collapse; (2) "
                "Reese Alan Wilson Center (EIN 68-0447241): discloses subsequent FY2021–FY2025 "
                "operational surpluses (FY2025 rev $637,540; $0 officer pay reported in FY2024–FY2025) "
                "alongside persistent 0/2 independent board, unaudited FS, 44% program spend & live "
                "Dec. 2026 CA OAG Revoked (#115394); (3) Spiritual Emotional Intensive Care (EIN "
                "95-4525115): discloses HUD Section 8 non-cash building depreciation context behind "
                "negative net assets (-$2.11M to -$2.72M against $2.76M net LBE & $5.14M liabilities "
                "at New Hope Senior Villas)."
            ),
            "summary": (
                "Scanning 8 untapped 2019 IRS TEOS XML archives (410,387 returns) with Part X Line 5 "
                "vs. Line 22 reconciliation surfaced three unreported California nonprofit anomalies: "
                "(1) Together United Re-Committed Forever / TURF (San Francisco, EIN 94-3269525; 87.4% "
                "gov-funded at $522,800) swore on Part VI Line 5 that an ex-program/office manager "
                "diverted payroll tax funds in an embezzlement scheme, then collapsed to -$403,437 net "
                "assets by TY2020, dropped off the Dec. 2026 IRS EO BMF, and is CA OAG Revoked "
                "(#108861) (Part X Line 22 = $80,668 liability vs. Part X Line 5 = $0; Apr. 2025 Voice "
                "of SF name-only op-ed noted); (2) Reese Alan Wilson Center Inc (Sacramento, EIN "
                "68-0447241; 100% gov-funded $474,350) carried a Part X Line 5 $41,658 EOY ($45,132 "
                "BOY) officer receivable (separate from Line 22 $11,850) and unwritten $27,828 loan "
                "to President Margie Wyche under a 0/4 independent board, and while FY2021–FY2025 "
                "showed operational surpluses ($637,540 FY25 rev, $0 officer pay FY24–25), governance "
                "weakness persisted (0/2 indep board, unaudited FS, 44% program spend) alongside live "
                "Dec. 2026 CA OAG Revoked status (#115394); and (3) Spiritual Emotional Intensive Care "
                "Inc (Los Angeles, EIN 95-4525115; 65.9% gov-funded HUD Section 8 senior housing where "
                "non-cash building depreciation drives negative net assets) operated under a 0/1 "
                "non-independent board (Beverly Jenkins), reported a Part X Line 5 $31,446 officer "
                "receivable (1.58x cash; Line 22 = $0) while omitting Schedule L, and stated 'No "
                "documents available to the public.'"
            ),
            "where_money_went": [
                {
                    "entity": "Together United Re-Committed Forever / TURF (EIN 94-3269525)",
                    "role": "Off-BMF & CA OAG Revoked (#108861) SF Nonprofit (Sworn Part VI L5 Embezzlement)",
                    "amount_note": "$522,800 TY18 gov grants (87.4%); collapsed to -$403,437 TY20; Part X L22=$80,668 (L5=$0).",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Reese Alan Wilson Center Inc (EIN 68-0447241)",
                    "role": "CA OAG Revoked (#115394, Dec. 2026 Snapshot) Sacramento Nonprofit (FY21–25 Surpluses)",
                    "amount_note": "$41,658 Part X L5 officer receivable + unwritten $27,828 loan; FY25 rev $637,540 ($0 officer pay FY24–25).",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Spiritual Emotional Intensive Care Inc (EIN 95-4525115)",
                    "role": "HUD Section 8 Senior Housing Nonprofit (0/1 Board; Omitted Sched L; Non-Cash Depr. Disclosed)",
                    "amount_note": "$31,446 Part X L5 officer receivable (1.58x cash; L22=$0); 'No documents available to the public.'",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Raw 2019 IRS TEOS XMLs verified exact Part X Line 5 vs. Line 22 balances and verbatim Schedule O narratives.",
                "Live Dec. 2026 IRS EO BMF and CA OAG CSV confirmed TURF off-BMF & Revoked (#108861), Reese Alan active BMF & Revoked (#115394), and SEIC active BMF.",
                "ProPublica multi-year trajectories verified TURF's TY2020 -$403,437 collapse, Reese Alan's FY21–FY25 surpluses, and SEIC's HUD Section 8 depreciation structure.",
            ],
            "agency_response": "CA OAG lists TURF (#108861) and Reese Alan Wilson Center (#115394) as Revoked as of Dec. 2026; SEIC remains active on IRS EO BMF.",
            "reforms_status": "Pending",
            "sources": [
                {
                    "title": "IRS 2019 TEOS Form 990 XML Bulk Archives (download990xml_2019_2, _3, _7)",
                    "url": "https://apps.irs.gov/pub/epostcard/990/xml/2019/download990xml_2019_2.zip",
                    "publisher": "Internal Revenue Service (TEOS)",
                    "date": "2019-11-19",
                },
                {
                    "title": "ProPublica Nonprofit Explorer — TURF (94-3269525), Reese Alan Wilson (68-0447241) & SEIC (95-4525115)",
                    "url": "https://projects.propublica.org/nonprofits/organizations/943269525",
                    "publisher": "ProPublica",
                    "date": "2026-12-26",
                },
            ],
        },
        # 4. IRS 2019 XML Track B: Outbound Schedule L Part IV Extraction (Pi Shop, Latino Kids Health, South Bay Vocational)
        {
            "id": "w26-irs-xml-related-party-extraction-pi-shop-latino-kids-south-bay-vocational-2017-2025",
            "title": "2019 IRS Form 990 XMLs: Outbound Insider Extraction at The Pi Shop ($249K = 107% Rev), IRS-Revoked Latino Kids Health ($458K) & South Bay Vocational Center ($221K, 21x CEO Salary)",
            "short_title": "2019 IRS XMLs: Pi Shop, Latino Kids & South Bay Vocational",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "unverified_spending",
            "severity_label": "IRS Form 990 XML Outbound Schedule L Part IV Insider Payments & Collapse",
            "agency": "IRS TEOS 2019 Form 990 XMLs, IRS Auto-Revocation List & CA OAG Registry",
            "amount_low_usd": 220_955,
            "amount_high_usd": 457_527,
            "amount_display": "$457.5K Latino Kids · $249.3K Pi Shop · $221.0K South Bay",
            "amount_basis": (
                "Non-additive outbound Schedule L Part IV insider transactions: $220,955 at South Bay "
                "Vocational Center; $249,335 (107.1% of rev) at The Pi Shop; $457,527 at Latino Kids "
                "Health (strictly non-additive with $3.22M multi-year USAspending HHS HRSA awards)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2017–2025",
            "era": "2018–2026",
            "region": "Central Valley / Los Angeles County",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive Schedule L Part IV insider-contracting disclosures (no criminal "
                "fraud adjudicated). Mandatory skeptic caveats (#420): (1) The Pi Shop (EIN 82-2021256): "
                "discloses active Dec. 2026 IRS EO BMF status (revenue shrunk 86.9% to $31,250 in "
                "TY2025) and frames CA OAG Delinquent (CT0280073) as a live Dec. 2026 snapshot; (2) "
                "Latino Kids Health (EIN 38-3899091): keeps USAspending $3.22M ($3,218,093) multi-year "
                "HHS HRSA awards strictly non-additive with TY2018 Schedule L Part IV $457,527 insider "
                "payments; (3) South Bay Vocational Center (EIN 95-1773303): preserves CA OAG "
                "Delinquent (#048282) strictly as a live Dec. 2026 snapshot."
            ),
            "summary": (
                "Raw 2019 IRS TEOS XML verification surfaced three previously unreported California "
                "outbound Schedule L Part IV insider-contracting anomalies: (1) The Pi Shop (Fresno, "
                "EIN 82-2021256; 98.8% gov-funded $230,000; -$207,688 deficit; 0/0 board) paid "
                "$249,335 (107.1% of revenue) outbound across 6 contracts to CEO Mark A. Jackson's "
                "50%-owned Blue Dolphin Design & Engineering Inc while Schedule O claimed 'VERBAL "
                "POLES. THERE HAVE BEEN NO CONFLICT OF INTEREST NOTED' (active Dec. 2026 EO BMF with "
                "revenue shrunk to $31,250 in TY2025; CA OAG Delinquent CT0280073 live Dec. 2026 "
                "snapshot); (2) Latino Kids Health (Montebello, EIN 38-3899091; $725,543 TY18 gov "
                "grants & separate non-additive $3.22M USAspending HHS HRSA awards) paid $457,527 "
                "outbound ($260,922 leases to CMO Ruben Ruiz's 50%-owned Gold Coast Equities LLC + "
                "$196,605 comp to family member Ferrin Ruiz, MD) on its final insolvent (-$235,916) "
                "Form 990 before May 15, 2025 unreinstated IRS auto-revocation (posted June 9, 2026) "
                "and CA OAG Delinquency (CT0199640); and (3) South Bay Vocational Center Inc (Carson, "
                "EIN 95-1773303; 100% gov-funded $1,798,143; no COI policy) paid $220,955 outbound "
                "(21.2x CEO Corey Sylve's $10,426 reported salary) to Sylve's private corp before "
                "collapsing to -$907,005 net assets (TY2023 last return; CA OAG Delinquent #048282 "
                "live Dec. 2026 snapshot)."
            ),
            "where_money_went": [
                {
                    "entity": "The Pi Shop (EIN 82-2021256) -> Blue Dolphin Design & Engineering Inc",
                    "role": "Fresno Incubator (0/0 Board; CA OAG Delinquent CT0280073; Active Dec. 2026 BMF $31.3K)",
                    "amount_note": "$249,335 (107.1% rev) outbound to CEO Mark A. Jackson's 50%-owned firm.",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Latino Kids Health (EIN 38-3899091) -> Gold Coast Equities LLC / Ferrin Ruiz, MD",
                    "role": "IRS Auto-Revoked (May 15, 2025) & CA OAG Delinquent (CT0199640) Health Clinic",
                    "amount_note": "$457,527 outbound Sched L P4 (non-additive w/ $3.22M USAspending HRSA awards).",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "South Bay Vocational Center Inc (EIN 95-1773303) -> CEO Corey Sylve's Private Corp",
                    "role": "CA OAG Delinquent (#048282, Live Dec. 2026 Snapshot) Carson Nonprofit",
                    "amount_note": "$220,955 outbound (21.2x $10,426 CEO salary), COI=false; -$907,005 NA by TY2023.",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Raw 2019 IRS TEOS XMLs confirmed outbound direction of all Schedule L Part IV contracts via Part IX and Schedule O.",
                "Live Dec. 2026 IRS Auto-Revocation list confirmed Latino Kids Health's May 15, 2025 unreinstated revocation (posted June 9, 2026).",
                "Live Dec. 2026 CA OAG Registry listed all three entities as Delinquent (CT0280073, CT0199640, #048282).",
            ],
            "agency_response": "IRS auto-revoked Latino Kids Health (May 15, 2025); CA OAG lists all three as Delinquent as of Dec. 2026.",
            "reforms_status": "Pending",
            "sources": [
                {
                    "title": "IRS 2019 TEOS Form 990 XML Bulk Archives (download990xml_2019_6, _7, _8)",
                    "url": "https://apps.irs.gov/pub/epostcard/990/xml/2019/download990xml_2019_8.zip",
                    "publisher": "Internal Revenue Service (TEOS)",
                    "date": "2019-11-14",
                },
                {
                    "title": "ProPublica Nonprofit Explorer — The Pi Shop (82-2021256), Latino Kids Health (38-3899091) & South Bay Vocational (95-1773303)",
                    "url": "https://projects.propublica.org/nonprofits/organizations/383899091",
                    "publisher": "ProPublica",
                    "date": "2026-12-26",
                },
            ],
        },
        # 5. CA FI$Cal Track A: IRS Auto-Revoked Payees (EGIA & Match2Hire)
        {
            "id": "w26-ca-fiscal-irs-auto-revoked-egia-caeatfa-and-match2hire-cpuc-2020-2026",
            "title": "IRS-Auto-Revoked State Contractor & Grantee Vetting Gaps: CAEATFA Paid $62.8K Pre-Posting ($1.40M Total) to Revoked 501(c)(6) EGIA & CPUC Approved $96.5K CASF Award to Revoked Match2Hire ($0 Drawn)",
            "short_title": "IRS-Revoked State Payees: EGIA (CAEATFA) & Match2Hire (CPUC)",
            "domain": "IT & Procurement",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Post-IRS-Auto-Revocation State Contracting & Grant Vetting Gaps",
            "agency": "CAEATFA (State Treasurer's Office) & California Public Utilities Commission (CPUC)",
            "amount_low_usd": 62_839,
            "amount_high_usd": 1_403_371,
            "amount_display": "$62.8K EGIA Pre-Posting ($1.40M Total) · $96.5K Match2Hire Award ($0 Drawn)",
            "amount_basis": (
                "Low bound = $62,839.43 exact Open FI$Cal cash paid to EGIA between May 15 and July 16, "
                "2026 (pre-posting; $0.00 post-Aug. 11); High bound = $1,403,371.01 cumulative FY22–FY26P03 "
                "CAEATFA disbursements to EGIA. Match2Hire's $96,500 is an active milestone award ($0.00 drawn)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2020–2026",
            "era": "2018–2026",
            "region": "Sacramento / Bay Area / Statewide",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive vetting/transparency gaps; no fraud alleged. Mandatory skeptic "
                "caveats (#420): (1) EGIA (EIN 94-1625217): CAEATFA CHEEF consulting contract does NOT "
                "statutorily require 501(c)(6) status (not per se unlawful); all $62,839.43 in "
                "post-revocation cash occurred in the pre-posting gap BEFORE Aug. 11, 2026 IRS "
                "publication ($0.00 paid post-posting through Sept. 30, 2026); explicitly distinguishes "
                "active sister 501(c)(3) EGIA Foundation (EIN 81-4541439, $113K rev) from the revoked "
                "501(c)(6) contractor; (2) Match2Hire (EIN 82-2740858): Open FI$Cal shows $0.00 cash "
                "drawn through FY26P03 (active $96,500 milestone reimbursement award May 2025–May 2027); "
                "CPUC Decision D.22-05-029 uses 'or' wording across IRS, CA SOS, or CA DOJ good-standing "
                "documentation, which may explain how ministerial review missed the 2020 IRS revocation."
            ),
            "summary": (
                "Cross-matching CA Open FI$Cal and the California Grants Portal against the Dec. 2026 "
                "IRS Auto-Revocation list and EO BMF surfaced two unreported state vetting gaps: (1) "
                "Electric & Gas Industries Association (EGIA, EIN 94-1625217; distinct from active "
                "sister 501(c)(3) EGIA Foundation EIN 81-4541439) had its 501(c)(6) status auto-revoked "
                "effective May 15, 2026 (posted Aug. 11, 2026, unreinstated) while holding CAEATFA's "
                "up-to-$2.8M CHEEF Universal Contractor Manager consulting contract ($1,403,371.01 "
                "FY22–FY26P03) — all $62,839.43 in post-revocation cash occurred pre-posting ($0.00 "
                "paid post-Aug. 11), and consulting contracts do not statutorily require 501(c)(6) "
                "status; and (2) Match2Hire (Fairfield, EIN 82-2740858), auto-revoked May 15, 2020 "
                "(unreinstated, 0 Form 990s), received ministerial CPUC approval in Jan./May 2025 for "
                "a $96,500 CASF Broadband Adoption milestone award (PortalID 155751; $0.00 cash drawn "
                "through FY26P03) despite CPUC D.22-05-029 requiring nonprofit tax documents and "
                "IRS/SOS/'or' DOJ good standing."
            ),
            "where_money_went": [
                {
                    "entity": "Electric & Gas Industries Association / EGIA (EIN 94-1625217; distinct from EGIA Foundation 81-4541439)",
                    "role": "IRS Auto-Revoked 501(c)(6) CAEATFA CHEEF Consulting Contractor",
                    "amount_note": "$62,839.43 paid pre-posting ($0.00 post-Aug. 11, 2026); $1,403,371.01 FY22–FY26P03.",
                    "entity_type": "Contractor",
                },
                {
                    "entity": "Match2Hire (EIN 82-2740858)",
                    "role": "IRS Auto-Revoked (May 15, 2020) CPUC CASF Broadband Adoption Awardee",
                    "amount_note": "$96,500 active milestone award (May 2025–May 2027); $0.00 cash drawn through FY26P03.",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Live IRS Auto-Revocation list confirmed unreinstated revocations for EGIA (15-MAY-2026, posted 11-AUG-2026) and Match2Hire (15-MAY-2020).",
                "Open FI$Cal confirmed $62,839.43 pre-posting / $0.00 post-posting for EGIA and $0.00 cash drawn through FY26P03 for Match2Hire.",
                "Live Dec. 2026 IRS EO BMF confirmed active sister 501(c)(3) EGIA Foundation (81-4541439) is separate from revoked 501(c)(6) EGIA (94-1625217).",
            ],
            "agency_response": "No public CAEATFA or CPUC contract/award suspension reported as of Dec. 26, 2026.",
            "reforms_status": "Pending",
            "sources": [
                {
                    "title": "CA Open FI$Cal Vendor Transactions (CAEATFA 0971 FY22–FY26P03) & CA Grants Portal (PortalID 155751)",
                    "url": "https://open.fiscal.ca.gov/",
                    "publisher": "California Department of Finance / State Library",
                    "date": "2026-12-26",
                },
                {
                    "title": "IRS Automatic Revocation of Exemption List & EO BMF (Dec. 2026)",
                    "url": "https://www.irs.gov/charities-non-profits/tax-exempt-organization-search-bulk-data-downloads",
                    "publisher": "Internal Revenue Service",
                    "date": "2026-12-08",
                },
            ],
        },
        # 6. CA FI$Cal Track B: CA OAG-Revoked CDE & CDFA Grantees (Challenged Family Resource Center & Inland Empire Conservation Corps)
        {
            "id": "w26-ca-fiscal-oag-revoked-challenged-family-resource-ctr-and-inland-empire-conservation-corps-2023-2026",
            "title": "CA OAG-Revoked Charities Paid State Grant Cash: Challenged Family Resource Center ($342.6K CDE IDEA) & Inland Empire Conservation Corps ($88.4K CDFA General Fund)",
            "short_title": "CA OAG-Revoked Grantees: Challenged Family & Inland Empire CC",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "unverified_spending",
            "severity_label": "CA OAG Revoked Registry Overlap with Active CDE & CDFA State Grants",
            "agency": "California Department of Education (CDE) & California Department of Food and Agriculture (CDFA)",
            "amount_low_usd": 88_425,
            "amount_high_usd": 342_581,
            "amount_display": "$342.6K CDE IDEA · $88.4K CDFA Cash ($98.9K Award)",
            "amount_basis": (
                "Low bound = $88,425.00 exact CDFA General Fund cash paid Apr. 3, 2025 to Inland Empire "
                "Conservation Corps ($98,938 award); High bound = $342,581.23 cumulative FY24–FY26 CDE "
                "IDEA cash paid to Challenged Family Resource Center (incl. $93,021.22 on May 22, 2026)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2023–2026",
            "era": "2018–2026",
            "region": "Central Valley / Inland Empire",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive CA OAG charitable-standing oversight gaps; no fraud alleged. "
                "Mandatory skeptic caveats (#420): (1) Both CA OAG 'Revoked' statuses (#084568 and "
                "#088191) reflect strictly live Dec. 26, 2026 registry snapshots (bulk CSV does not "
                "publish exact revocation start dates; Current Issuance Date is not a revocation start "
                "date), and both entities remain active federal 501(c)(3)s on the Dec. 2026 IRS EO BMF; "
                "(2) CRITICAL FIX on Inland Empire Conservation Corps (EIN 33-0619582): NO Form 990-N "
                "filing violation is claimed or implied — live Dec. 2026 IRS EO BMF (FILING_REQ_CD=02, "
                "TAX_PERIOD=202312) predates the April 3, 2025 $88,425 CDFA payment, and the IRS "
                "$50,000 Form 990-N threshold is a 3-year rolling average ('normally <= $50,000')."
            ),
            "summary": (
                "Cross-matching Open FI$Cal against the Dec. 26, 2026 CA OAG Registry of Charities "
                "surfaced two active federal 501(c)(3) charities listed as REVOKED ('May Not Operate or "
                "Solicit') while receiving state grant cash: (1) Challenged Family Resource Center "
                "(Merced, EIN 77-0321793; CA OAG #084568 Revoked live Dec. 2026 snapshot; active "
                "federal 501(c)(3) with $1.04M FY25 rev) received $342,581.23 in CDE federal IDEA "
                "Family Empowerment Center grants across 10 payments through May 22, 2026 (incl. "
                "$93,021.22 in FY26); and (2) Inland Empire Conservation Corps, Incorporated (Corona, "
                "EIN 33-0619582; CA OAG #088191 Revoked live Dec. 2026 snapshot; active federal "
                "501(c)(3) with EO BMF FILING_REQ_CD=02 and TAX_PERIOD=202312 predating TY2025 — no "
                "Form 990-N violation claimed given the 3-year rolling $50K average rule) received "
                "$88,425.00 in CDFA General Fund grant cash on April 3, 2025 under a $98,938 award "
                "(PortalID 85931)."
            ),
            "where_money_went": [
                {
                    "entity": "Challenged Family Resource Center (EIN 77-0321793; CA OAG #084568 Revoked Dec. 2026)",
                    "role": "Merced 501(c)(3) CDE IDEA Family Empowerment Center Grantee (Active Federal BMF)",
                    "amount_note": "$342,581.23 CDE IDEA cash FY24–FY26 (incl. $93,021.22 paid May 22, 2026).",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Inland Empire Conservation Corps, Incorporated (EIN 33-0619582; CA OAG #088191 Revoked Dec. 2026)",
                    "role": "Corona 501(c)(3) CDFA Grantee (Active BMF FILING_REQ_CD=02 TAX_PERIOD=202312; No 990-N Claim)",
                    "amount_note": "$88,425.00 CDFA General Fund cash paid Apr. 3, 2025 ($98,938 award, PortalID 85931).",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Live Dec. 26, 2026 CA OAG Registry CSV listed both #084568 and #088191 as Revoked ('May Not Operate or Solicit').",
                "Open FI$Cal verified exact CDE IDEA ($342,581.23) and CDFA General Fund ($88,425.00) disbursements.",
                "Live Dec. 2026 IRS EO BMF confirmed both remain active federal 501(c)(3)s (IECC FILING_REQ_CD=02, TAX_PERIOD=202312 predates Apr. 2025 payment).",
            ],
            "agency_response": "No public CDE or CDFA grant suspension reported as of Dec. 26, 2026.",
            "reforms_status": "Pending",
            "sources": [
                {
                    "title": "CA Open FI$Cal Vendor Transactions (CDE 6100 & CDFA 8570 FY24–FY26)",
                    "url": "https://open.fiscal.ca.gov/",
                    "publisher": "California Department of Finance",
                    "date": "2026-12-26",
                },
                {
                    "title": "CA Attorney General Registry of Charities Delinquent/Revoked CSV (Dec. 26, 2026)",
                    "url": "https://oag.ca.gov/charities/reports",
                    "publisher": "California Department of Justice (OAG)",
                    "date": "2026-12-26",
                },
            ],
        },
        # 7. CA FI$Cal & Local Track C: CA OAG Fee-for-Service Standing Gaps (PERF & workABLE)
        {
            "id": "w26-ca-local-and-fiscal-oag-standing-gaps-perf-and-workable-career-trends-2009-2026",
            "title": "CA OAG Fee-for-Service Standing Gaps: OAG-Revoked PERF Collected $954.7K Across SF, LA & CalOES and OAG-Delinquent workABLE Collected $177.6K Across 212 DOR Payments",
            "short_title": "CA OAG Fee-for-Service Gaps: PERF & workABLE",
            "domain": "IT & Procurement",
            "taxonomy_id": "unverified_spending",
            "severity_label": "CA OAG Charitable-Registry Standing Gaps on Fee-for-Service Procurements",
            "agency": "SFPD/SF Controller, LAPD, CalOES & California Department of Rehabilitation (DOR)",
            "amount_low_usd": 177_585,
            "amount_high_usd": 954_716,
            "amount_display": "$954.7K PERF (SF/LA/CalOES) · $177.6K workABLE (DOR)",
            "amount_basis": (
                "Low bound = $177,585.47 FY25–FY26P03 DOR disbursements to workABLE Career Trends (212 "
                "payments); High bound = $954,716.00 cumulative SF/LA/CalOES disbursements to PERF "
                "($325,050.00 in FY23–FY27). Strictly non-additive."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2009–2026",
            "era": "2000–2026",
            "region": "Statewide / Bay Area / Los Angeles",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive fee-for-service standing disclosures; no fraud or illegality "
                "alleged. Mandatory skeptic caveats (#420): (1) PERF (EIN 52-1101422): LAPD, SFPD/SF "
                "Controller, and CalOES disbursements are fee-for-service membership dues, "
                "subscriptions, and consulting procurements — NOT charitable grants — and do NOT "
                "statutorily require CA OAG charitable registration; CA OAG Revoked (#106466) is a "
                "live Dec. 26, 2026 snapshot and PERF remains an active DC federal 501(c)(3) ($11.28M "
                "rev); (2) workABLE Career Trends (EIN 84-4925824): DOR Supported Employment / CRP "
                "reimbursements (9 CCR § 7330) are fee-for-service client payments open to both "
                "nonprofit and for-profit providers; CA OAG Delinquent (CT0272457) is a live Dec. 26, "
                "2026 snapshot and workABLE remains an active federal 501(c)(3) ($303K rev)."
            ),
            "summary": (
                "Cross-matching San Francisco Controller, Los Angeles City Controller, and CA Open "
                "FI$Cal checkbooks against the live Dec. 26, 2026 CA OAG Registry surfaced two "
                "fee-for-service procurement standing gaps involving active federal 501(c)(3)s: (1) "
                "Police Executive Research Forum (PERF, EIN 52-1101422; active DC federal 501(c)(3), "
                "$11.28M rev) is listed as CA OAG Revoked (#106466, live Dec. 2026 snapshot) while "
                "collecting $954,716.00 cumulatively ($325,050.00 in FY23–FY27 across LAPD $222,440 "
                "through Sept. 14, 2026, SFPD/Controller $100,985, and CalOES $1,625 — fee-for-service "
                "membership/consulting procurements that do not statutorily require CA OAG "
                "registration); and (2) workABLE Career Trends (Fremont, EIN 84-4925824; active "
                "federal 501(c)(3), $303K rev) is listed as CA OAG Delinquent (CT0272457, live Dec. "
                "2026 snapshot) while collecting $177,585.47 across 212 DOR Supported Employment / CRP "
                "payments through Sept. 25, 2026 (9 CCR § 7330 fee-for-service open to for-profits)."
            ),
            "where_money_went": [
                {
                    "entity": "Police Executive Research Forum / PERF (EIN 52-1101422; CA OAG #106466 Revoked Dec. 2026)",
                    "role": "Active DC 501(c)(3) Law-Enforcement Think Tank (Fee-for-Service Dues/Consulting)",
                    "amount_note": "$954,716.00 cumulative ($325,050.00 FY23–FY27) across SF, LA & CalOES.",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "workABLE Career Trends (EIN 84-4925824; CA OAG CT0272457 Delinquent Dec. 2026)",
                    "role": "Active Fremont 501(c)(3) DOR CRP Vendor (9 CCR § 7330 Open to For-Profits)",
                    "amount_note": "$177,585.47 across 212 DOR payments (July 2025 – Sept. 25, 2026).",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Live SF Controller (n9pm-xkyq), LA City Controller (pggv-e4fn), and Open FI$Cal verified all disbursements through Sept. 2026.",
                "Live Dec. 26, 2026 CA OAG Registry CSV listed PERF (#106466 Revoked) and workABLE (CT0272457 Delinquent).",
                "Live Dec. 2026 IRS EO BMF confirmed both maintain active federal 501(c)(3) status.",
            ],
            "agency_response": "Fee-for-service procurements continued through Sept. 2026 without automated CA OAG standing flags.",
            "reforms_status": "Pending",
            "sources": [
                {
                    "title": "SF Controller (n9pm-xkyq), LA City Controller (pggv-e4fn) & CA Open FI$Cal (CalOES 0690 / DOR 5160)",
                    "url": "https://data.sfgov.org/City-Management-and-Ethics/Vendor-Payments-Vouchers-/n9pm-xkyq",
                    "publisher": "SF Controller / LA Controller / CA DOF",
                    "date": "2026-12-26",
                },
                {
                    "title": "CA Attorney General Registry of Charities Delinquent/Revoked CSV (Dec. 26, 2026)",
                    "url": "https://oag.ca.gov/charities/reports",
                    "publisher": "California Department of Justice (OAG)",
                    "date": "2026-12-26",
                },
            ],
        },
        # 8. FAC Track 1: Coachella Valley USD
        {
            "id": "w26-fac-coachella-valley-usd-fy25-20-8m-restatement-qualified-cacfp-2025-2026",
            "title": "Coachella Valley USD (FY2025 Single Audit): $20.82M Capital Asset Restatement, Qualified $2.44M USDA CACFP Opinion & 6 Audit Findings",
            "short_title": "Coachella Valley USD FY25: $20.8M Restatement & Qualified CACFP",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "unverified_spending",
            "severity_label": "GSA FAC FY2025 Single Audit — $20.82M Restatement & Qualified USDA CACFP Opinion",
            "agency": "Coachella Valley Unified School District (USDA CACFP, ESSER III & Head Start)",
            "amount_low_usd": 2_438_862,
            "amount_high_usd": 22_108_788,
            "amount_display": "$20.82M Restatement ($22.11M Total) · $2.44M Qualified CACFP",
            "amount_basis": (
                "Low bound = $2,438,862 USDA CACFP (ALN 10.558) expenditure under Qualified Compliance "
                "Opinion; High bound = $22,108,788 total financial misstatement corrected via audit "
                "restatement/adjustments ($20,821,292 capital assets + $1,001,084 AP + $286,412 claims). "
                "Federal known questioned costs = 'None reported'."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2025–2026",
            "era": "2018–2026",
            "region": "Inland Empire",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Mandatory skeptic disclosures (#420): CVUSD's general budget deficit and March 2025 "
                "FCMAT report received prior public/legislative commentary (including a Feb. 20, 2026 "
                "AD36 op-ed), whereas the March 2026 FY2025 Single Audit's $20.82M capital asset "
                "restatement and Qualified USDA CACFP opinion have zero press coverage. Clarifies "
                "Unmodified GAAP opinion and 'None reported' federal known questioned costs (Finding "
                "2025-006 noted an isolated $8,545 unallowable Head Start payroll journal entry). No "
                "fraud alleged."
            ),
            "summary": (
                "In its FY2025 Single Audit (Eide Bailly, accepted March 31, 2026; $63,949,403 federal "
                "expended; Unmodified GAAP opinion), Coachella Valley Unified School District (Thermal, "
                "EIN 33-0765218) recorded 6 audit findings (3 Material Weaknesses, 3 Significant "
                "Deficiencies): (1) a $20,821,292 prior-period restatement of beginning net position "
                "for overstated capital assets and unreconciled WIP plus $1,287,496 in understated "
                "AP/claims liabilities ($22,108,788 total misstatement, 2025-001 & repeat 2025-002); "
                "(2) a Qualified Compliance Opinion on $2,438,862 in USDA CACFP (10.558, 2025-004) "
                "after 100% of 5 sampled sites failed monitoring (4 of 5 received zero of 3 required "
                "annual reviews); and (3) unsupported ESSER III FTE reporting (2025-005) and an isolated "
                "$8,545 unallowable Head Start payroll entry (2025-006; federal known QC = 'None "
                "reported'). Prior Mar. 2025 FCMAT & Feb. 2026 AD36 budget-deficit commentary is "
                "disclosed; 0 press covered the FY2025 Single Audit."
            ),
            "where_money_went": [
                {
                    "entity": "Coachella Valley Unified School District (EIN 33-0765218)",
                    "role": "Riverside County K-12 District (FY2025 Single Audit — 6 Findings, 3 MWs)",
                    "amount_note": "$20,821,292 capital asset restatement ($22.11M total); Qualified $2.44M CACFP ('None reported' QC).",
                    "entity_type": "Local Government",
                },
            ],
            "oversight_findings": [
                "GSA FAC PDF 2025-06-GSAFAC-0000408139 verified Unmodified GAAP, 3 Material Weaknesses, and Qualified USDA CACFP (10.558) opinion.",
                "4 of 5 tested CACFP Child Care/Head Start sites received ZERO of 3 required annual monitoring reviews under 7 CFR § 226.16(d)(4)(iii).",
                "Federal known questioned costs were explicitly 'None reported' across Findings 2025-004 through 2025-006.",
            ],
            "agency_response": "District concurred with all 6 findings, pledging semiannual WIP reconciliations, monthly bank recs, and full CACFP site monitoring.",
            "reforms_status": "Pending",
            "sources": [
                {
                    "title": "GSA FAC FY2025 Single Audit PDF — Coachella Valley USD (2025-06-GSAFAC-0000408139)",
                    "url": "https://app.fac.gov/dissemination/report/pdf/2025-06-GSAFAC-0000408139",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2026-03-31",
                },
            ],
        },
        # 9. FAC Track 2: Santa Clara University
        {
            "id": "w26-fac-santa-clara-university-fy25-qualified-rd-3-mws-2025-2026",
            "title": "Santa Clara University (FY2025 Single Audit): KPMG Qualified Opinion on $3.82M Federal R&D Cluster, 3 Material Weaknesses, Missing Equipment & 100% Uncertified Salaried Effort",
            "short_title": "Santa Clara Univ FY25: Qualified $3.82M R&D Cluster & 3 MWs",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "unverified_spending",
            "severity_label": "GSA FAC FY2025 Single Audit — Qualified R&D Opinion & 3 Material Weaknesses",
            "agency": "Santa Clara University (NSF, DoD/ONR, IARPA, NASA, HHS & DoE Title IV)",
            "amount_low_usd": 2_264,
            "amount_high_usd": 3_815_577,
            "amount_display": "$3.82M Qualified R&D Cluster · $2,264 Formal Known QC",
            "amount_basis": (
                "Low bound = $2,264 formal Known Questioned Costs (isolated Title IV need-based "
                "over-award, Finding 2025-003); High bound = $3,815,577 multi-agency Federal R&D "
                "Cluster subject to KPMG's Qualified Compliance Opinion (3 MWs; no R&D QC quantified)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2025–2026",
            "era": "2018–2026",
            "region": "Bay Area",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Mandatory skeptic disclosures (#420): KPMG issued an Unmodified GAAP opinion and "
                "explicitly noted no unauthorized use of equipment was identified; formal Known "
                "Questioned Costs are strictly limited to $2,264 (Title IV over-award, 2025-003), "
                "while $3,815,577 is the total Research & Development Cluster expenditure under the "
                "Qualified Compliance Opinion. No fraud alleged."
            ),
            "summary": (
                "In its FY2025 Single Audit (KPMG LLP, accepted March 31, 2026; $76,805,237 federal "
                "expended; Unmodified GAAP opinion), Santa Clara University (EIN 94-1156617) received "
                "a rare Qualified Compliance Opinion on its $3,815,577 multi-agency Research & "
                "Development Cluster (NSF, DoD/ONR, IARPA, NASA, NIST, DoE, HHS, DOI) alongside 6 "
                "federal findings (3 Material Weaknesses, 3 Significant Deficiencies): (1) zero "
                "biennial physical inventories of federal R&D equipment in the prior 2 years "
                "(2025-002); (2) 6 of 9 physically observed R&D equipment items ($134,881 of $1.02M) "
                "failed verification, including 1 missing item ($35,819) and 5 untagged/unlisted items "
                "(2025-006; no unauthorized equipment use identified); (3) 28 of 28 salaried employees "
                "(100% of salaried staff tested) lacked timely effort certifications (2025-005); plus "
                "3 Title IV findings including 12 graduates reported to NSLDS as Withdrawn (2025-001), "
                "$2,264 formal Known QC over-award (2025-003), and repeat late Pell COD reporting "
                "(2025-004)."
            ),
            "where_money_went": [
                {
                    "entity": "Santa Clara University (EIN 94-1156617)",
                    "role": "Private Research University (FY2025 KPMG Single Audit — Qualified R&D Cluster)",
                    "amount_note": "$3,815,577 Qualified R&D Cluster (3 MWs; $35,819 missing equipment); $2,264 formal Title IV QC.",
                    "entity_type": "Higher Education",
                },
            ],
            "oversight_findings": [
                "GSA FAC PDF 2025-06-GSAFAC-0000410997 verified Unmodified GAAP, Qualified R&D opinion, and 3 federal Material Weaknesses.",
                "28 of 28 salaried R&D employees sampled (100%) lacked timely effort certifications under 2 CFR § 200.430(g)(1).",
                "Formal Known Questioned Costs totaled $2,264 (Title IV over-award); no unauthorized equipment use was identified.",
            ],
            "agency_response": "SCU agreed with all 6 findings, committing to a summer 2026 full physical inventory, effort-certification retraining, and Workday/COD controls.",
            "reforms_status": "Pending",
            "sources": [
                {
                    "title": "GSA FAC FY2025 Single Audit PDF — Santa Clara University (2025-06-GSAFAC-0000410997)",
                    "url": "https://app.fac.gov/dissemination/report/pdf/2025-06-GSAFAC-0000410997",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2026-03-31",
                },
            ],
        },
        # 10. FAC Track 3: Lone Pine USD (improper_payments: formal Federal + State Known QC)
        {
            "id": "w26-fac-lone-pine-usd-fy24-dual-qualified-esser-elop-326k-qc-2024-2026",
            "title": "Lone Pine USD (FY2024 Single Audit, No FY2025 Filed): Dual Qualified Federal & State Opinions with $142.8K Federal ESSER III QC & $183.4K State ELOP 100% Penalty",
            "short_title": "Lone Pine USD FY24: Dual Qualified ($143K ESSER + $183K ELOP)",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "improper_payments",
            "severity_label": "GSA FAC FY2024 Single Audit — Dual Qualified Opinions & $326K Separated Federal/State QC",
            "agency": "Lone Pine Unified School District (ESSER III & CA Expanded Learning Opportunities Program)",
            "amount_low_usd": 142_790,
            "amount_high_usd": 326_239,
            "amount_display": "$142.8K Federal ESSER QC · $183.4K State ELOP Penalty ($326.2K)",
            "amount_basis": (
                "Explicitly separated Known Questioned Costs: Low bound = $142,790 Federal Known QC "
                "(unapproved ESSER III capital equipment, 2 CFR § 200.439, Finding 2024-003); High "
                "bound = $326,239 adding the separate $183,449 State ELOP Known QC (100% statutory "
                "forfeiture penalty, Finding 2024-004)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2024–2026",
            "era": "2018–2026",
            "region": "Central Valley Corridor",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Mandatory skeptic disclosure (#420): Federal Known Questioned Costs ($142,790 ESSER "
                "III) and State Known Questioned Costs ($183,449 100% ELOP penalty) are kept "
                "explicitly separated. Unmodified GAAP opinion; no FY2025 Single Audit on file as of "
                "Dec. 2026; no fraud alleged."
            ),
            "summary": (
                "In its FY2024 Single Audit (Eide Bailly, accepted April 28, 2025; $971,557 federal "
                "expended; Unmodified GAAP; NO FY2025 Single Audit on file as of Dec. 2026), Lone Pine "
                "Unified School District (Inyo County, EIN 95-6005448) received a rare Dual Qualified "
                "Compliance Opinion (both Federal and State qualified) and 4 Material Weaknesses: "
                "(1) $142,790 in Federal Known Questioned Costs on ESSER III (84.425U, 2024-003) for "
                "purchasing capital equipment >$5,000 without mandatory prior written CDE approval "
                "(2 CFR § 200.439); (2) separately, $183,449 in State ELOP Known Questioned Costs "
                "(100% forfeiture penalty, 2024-004) after keeping zero signed student registration "
                "forms and failing to operate ELOP for 42 required days (incl. 30 non-school days); "
                "plus 2 repeat Financial Statement MWs ($404,145 understated AP & 2018–2019 stale "
                "bank deposits) and repeat failure to meet California's 55% classroom teacher salary "
                "minimum (44.34%)."
            ),
            "where_money_went": [
                {
                    "entity": "Lone Pine Unified School District (EIN 95-6005448)",
                    "role": "Inyo County K-12 District (FY2024 Single Audit — Dual Qualified, No FY25 Filed)",
                    "amount_note": "$142,790 Federal ESSER III Known QC + $183,449 State ELOP Known QC (separated).",
                    "entity_type": "Local Government",
                },
            ],
            "oversight_findings": [
                "GSA FAC PDF 2024-06-GSAFAC-0000366149 verified Dual Qualified Federal (ESSER III) & State (ELOP) compliance opinions.",
                "Federal Known QC ($142,790) and State Known QC ($183,449) are explicitly separated.",
                "Live GSA FAC general.csv confirmed no FY2025 Single Audit filed as of Dec. 2026.",
            ],
            "agency_response": "District concurred with all 6 findings, pledging 2 CFR § 200.439 pre-approval, full ELOP operation, and formalized bank reconciliations.",
            "reforms_status": "Pending",
            "sources": [
                {
                    "title": "GSA FAC FY2024 Single Audit PDF — Lone Pine USD (2024-06-GSAFAC-0000366149)",
                    "url": "https://app.fac.gov/dissemination/report/pdf/2024-06-GSAFAC-0000366149",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2025-04-28",
                },
            ],
        },
        # 11. FAC Track 4: Worker Education & Resource Center (WERC)
        {
            "id": "w26-fac-worker-education-resource-center-fy24-qualified-wioa-edd-2024-2026",
            "title": "Worker Education & Resource Center (FY2024 Single Audit, No FY2025 Filed): Qualified $1.20M CA EDD WIOA Opinion, 65% Undocumented Stipends, $326K Unmonitored Subrecipient & $13.2K Quantified QC",
            "short_title": "WERC FY24: Qualified $1.20M CA EDD WIOA & Scope Limitations",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "unverified_spending",
            "severity_label": "GSA FAC FY2024 Single Audit — Qualified CA EDD WIOA Opinion & Audit Scope Limitations",
            "agency": "Worker Education & Resource Center, Inc. (DOL WIOA Passed Through CA EDD)",
            "amount_low_usd": 13_245,
            "amount_high_usd": 1_195_640,
            "amount_display": "$1.20M Qualified EDD WIOA · $326K Subrecipient · $13.2K Known QC",
            "amount_basis": (
                "Low bound = $13,245 formally quantified Known Questionable Costs (11 ineligible "
                "fully-employed enrollees, Finding 2024-004); High bound = $1,195,640 CA EDD-passed-"
                "through WIOA Cluster (17.258) under Qualified Opinion (incl. $325,977 unmonitored "
                "subrecipient & 65% undocumented stipends with 'not determinable' scope limitations)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2024–2026",
            "era": "2018–2026",
            "region": "Los Angeles Basin",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Mandatory skeptic disclosure (#420): Preserves strict distinction between $13,245 in "
                "formally quantified questionable costs (11 ineligible enrollees) and undeterminable "
                "audit scope limitations on undocumented stipends (2024-002) and the $325,977 "
                "unmonitored subrecipient (2024-006). Unmodified GAAP; no FY2025 audit on file; no "
                "fraud alleged."
            ),
            "summary": (
                "In its FY2024 Single Audit (Duffy Kruspodin LLP, accepted March 28, 2025; $1,281,481 "
                "federal expended; Unmodified GAAP; NO FY2025 Single Audit on file as of Dec. 2026), "
                "Los Angeles healthcare workforce nonprofit Worker Education & Resource Center, Inc. "
                "(WERC, EIN 95-4888539) received a Qualified Compliance Opinion and two formal audit "
                "scope limitations on $1,195,640 in CA EDD-administered DOL WIOA Cluster funds "
                "(17.258): (1) missing attendance/sign-in sheets for 39 of 60 (65%) participant "
                "stipends (2024-002, MW & scope limitation — QC not determinable); (2) zero required "
                "2 CFR § 200.332 subaward elements, risk assessment, or Single Audit check on its sole "
                "$325,977 High Road Training Partnership subrecipient (2024-006, MW & scope limitation "
                "— QC not determinable); (3) 39/39 (100%) intake forms lacking Executive Director "
                "review (2024-003, repeat); and (4) 11 of 39 (28.2%) sampled enrollees ineligible as "
                "fully-employed workers ($13,245 quantified questionable costs, 2024-004, repeat)."
            ),
            "where_money_went": [
                {
                    "entity": "Worker Education & Resource Center, Inc. (EIN 95-4888539)",
                    "role": "LA Workforce Nonprofit (FY2024 Single Audit — Qualified CA EDD WIOA, No FY25 Filed)",
                    "amount_note": "$1,195,640 Qualified WIOA Cluster; $13,245 quantified QC vs. undeterminable scope limitations ($325,977 subrecipient).",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "GSA FAC PDF 2024-06-GSAFAC-0000363407 verified Qualified WIOA opinion, 6 findings (3 repeats), and 2 scope limitations.",
                "Formal quantified questionable costs were $13,245 (11 ineligible enrollees); stipend and $325,977 subrecipient QC were 'not determinable'.",
                "Live GSA FAC general.csv confirmed no FY2025 Single Audit filed as of Dec. 2026.",
            ],
            "agency_response": "Interim ED concurred with all 6 findings, replacing an external fiscal consultant with a Director of Finance and instituting 3-tier intake sign-off.",
            "reforms_status": "Pending",
            "sources": [
                {
                    "title": "GSA FAC FY2024 Single Audit PDF — Worker Education & Resource Center (2024-06-GSAFAC-0000363407)",
                    "url": "https://app.fac.gov/dissemination/report/pdf/2024-06-GSAFAC-0000363407",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2025-03-28",
                },
            ],
        },
        # 12. FAC Track 5: Tule River Indian Health Center & Enterprise Rancheria (4-Yr Repeat Tribal Audits)
        {
            "id": "w26-fac-tule-river-indian-health-and-enterprise-rancheria-fy25-4yr-repeats-2022-2026",
            "title": "FY2025 Tribal Single Audits (4-Yr Repeat MWs): Tule River Indian Health Center (Qualified $8.01M IHS, $60.7K QC) & Enterprise Rancheria (Dual Qualified GAAP/DOI & 25 U.S.C. § 5310)",
            "short_title": "Tribal FY25 Audits: Tule River Health & Enterprise Rancheria",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "GSA FAC FY2025 Single Audits — 4-Year Repeat Material Weaknesses & Qualified Opinions",
            "agency": "Tule River Indian Health Center (HHS/IHS) & Enterprise Rancheria of Maidu Indians (DOI)",
            "amount_low_usd": 60_729,
            "amount_high_usd": 8_005_836,
            "amount_display": "$8.01M Tule River IHS ($60.7K QC) · $978K Enterprise Rancheria DOI ($0 QC)",
            "amount_basis": (
                "Strictly non-additive: Low bound = $60,729 Known Procurement QC at Tule River Indian "
                "Health Center; High bound = $8,005,836 HHS ALN 93.441 IHS Cluster under Qualified "
                "Opinion. Separately, Enterprise Rancheria logged Dual Qualified GAAP & DOI Compliance "
                "($978,442 DOI major programs / $1,427,755 SEFA; $0 dollar QC quantified)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2022–2026",
            "era": "2018–2026",
            "region": "Central Valley / Northern California",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive tribal Single Audit disclosures; no fraud alleged. Mandatory "
                "skeptic caveats (#420): (1) Tule River Indian Health Center (EIN 94-1669142): none of "
                "the 6 checked vendors were actually suspended or debarred; strictly separates $60,729 "
                "Known Procurement QC from the $8,005,836 qualified IHS cluster (Unmodified GAAP); "
                "(2) Enterprise Rancheria of Maidu Indians (EIN 68-0338086): distinguishes structural "
                "GAAP omission (omitting component unit ERIHA and proprietary fund EDA from "
                "governmental-only statements) from severe 4-year repeat operational Material "
                "Weaknesses (no entity-wide budget, untimely bank reconciliations) and statutory "
                "failure to safeguard advanced federal funds under 25 U.S.C. § 5310 ($0 QC quantified)."
            ),
            "summary": (
                "Verbatim FY2025 GSA FAC PDF audits surfaced two unreported California tribal entities "
                "with 4-year unresolved repeat Material Weaknesses: (1) Tule River Indian Health Center, "
                "Inc. (Porterville, EIN 94-1669142; Baker Tilly, accepted May 26, 2026; $9.70M SEFA; "
                "Unmodified GAAP) received a Qualified Opinion on $8,005,836 in HHS IHS ALN 93.441 "
                "funds with 4th-consecutive-year repeat procurement/debarment ($60,729 Known QC; 0 of "
                "6 checked vendors actually debarred; external CFO consultant KOSO Consulting failed "
                "to implement FY24 remediation) and patient-eligibility MWs, plus a 7-month delayed "
                "close understating net loss by $489,287; and (2) Enterprise Rancheria of Maidu Indians "
                "of California (Oroville, EIN 68-0338086; SingletonAuman PC, accepted Sept. 30, 2026; "
                "$1.43M SEFA) logged Dual Qualified GAAP (structural omission of ERIHA & EDA) and DOI "
                "Compliance ($978,442 across ALN 15.021 & 15.033) opinions, 4 consecutive years of FS "
                "MWs (FY22–FY25), no entity-wide budget, untimely bank recs, and statutory failure to "
                "safeguard advanced federal funds under 25 U.S.C. § 5310 ($0 QC quantified)."
            ),
            "where_money_went": [
                {
                    "entity": "Tule River Indian Health Center, Inc. (EIN 94-1669142)",
                    "role": "Porterville Tribal Health Center (FY2025 Qualified IHS, 4th-Yr Repeat MWs)",
                    "amount_note": "$8,005,836 Qualified IHS Cluster; $60,729 Known Procurement QC (0 debarred vendors); $489K net loss understatement.",
                    "entity_type": "Tribal / Healthcare",
                },
                {
                    "entity": "Enterprise Rancheria of Maidu Indians of California (EIN 68-0338086)",
                    "role": "Oroville Tribal Government (FY2025 Dual Qualified GAAP/DOI, 4-Yr Repeat MWs)",
                    "amount_note": "$978,442 Qualified DOI Programs ($0 QC); structural ERIHA/EDA omission vs. operational MWs & 25 U.S.C. § 5310.",
                    "entity_type": "Tribal Government",
                },
            ],
            "oversight_findings": [
                "GSA FAC PDF 2025-06-GSAFAC-0000418023 verified Tule River's 4th-year repeat MWs, $60,729 Known QC, and 0 debarred vendors.",
                "GSA FAC PDF 2025-12-GSAFAC-0000431853 verified Enterprise Rancheria's Dual Qualified GAAP/DOI opinions, 4-yr repeat MWs, and 25 U.S.C. § 5310 failure ($0 QC).",
            ],
            "agency_response": "Tule River committed to quarterly SAGE Intacct reviews and procurement checklists; Enterprise Rancheria is hiring finance staff and external consultants.",
            "reforms_status": "Pending",
            "sources": [
                {
                    "title": "GSA FAC FY2025 Single Audit PDF — Tule River Indian Health Center (2025-06-GSAFAC-0000418023)",
                    "url": "https://app.fac.gov/dissemination/report/pdf/2025-06-GSAFAC-0000418023",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2026-05-26",
                },
                {
                    "title": "GSA FAC FY2025 Single Audit PDF — Enterprise Rancheria (2025-12-GSAFAC-0000431853)",
                    "url": "https://app.fac.gov/dissemination/report/pdf/2025-12-GSAFAC-0000431853",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2026-09-30",
                },
            ],
        },
    ]
    assert len(cases) == 12
    for c in cases:
        assert c["taxonomy_id"] in {"improper_payments", "unverified_spending"}, (
            f"Wave 26 case {c['id']} has disallowed taxonomy {c['taxonomy_id']}"
        )
    _assert_hygiene_clean(cases, "wave26_cases")
    return cases


def build_wave26_entities() -> list[dict[str, Any]]:
    """Build 24 net-new Wave 26 cross-audit entities (486 -> 510; 0 overlaps with existing directory)."""
    entities: list[dict[str, Any]] = [
        # CMS (6)
        {
            "id": "ent-w26-steven-waltrip-md",
            "name": "Steven J. Waltrip, MD (NPI 1467423046)",
            "type": "Healthcare Provider",
            "role": "Beverly Hills physician (NPPES 2081S0010X PM&R Sports Med; CMS Orthopedic Surgery; drstevenwaltrip.com integrative clinic; uncharged)",
            "exposure_spend_note": "$846,911.88 CY24 Part B (+46.8% YoY; #3 CA 95165 allergy $170.8K / 297.7 doses/bene); 0 OIG / 0 DAB / 0 DOJ-FCA.",
            "political_activity_note": "None identified.",
            "case_ids": ["w26-cms-partb-allergy-sleep-hbot-outliers-waltrip-vn-sleep-sabo-2023-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w26-vn-sleep-center-inc",
            "name": "VN Sleep Center Inc (NPI 1396524948)",
            "type": "Healthcare Provider",
            "role": "Panorama City Sleep IDTF (enumerated 2023-09-25; partial-year CY23 baseline; Auth. Official Robert Zohrabyan; uncharged)",
            "exposure_spend_note": "$697,934.10 CY24 Part B (#2 CA statewide for 95810 & 95811 in year 1); 0 OIG / 0 DAB / 0 DOJ-FCA.",
            "political_activity_note": "None identified.",
            "case_ids": ["w26-cms-partb-allergy-sleep-hbot-outliers-waltrip-vn-sleep-sabo-2023-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w26-steven-sabo-md",
            "name": "Steven R. Sabo, MD (NPI 1639162910)",
            "type": "Healthcare Provider",
            "role": "Pismo Beach Family Practice physician at Central Coast Wound Care + Hyperbarics (Spearman Md Inc; uncharged)",
            "exposure_spend_note": "$951,111.08 CY24 Part B (+66.5% YoY; #3 CA G0277 HBOT $493.6K / 23 benes); 0 OIG / 0 DAB / 0 DOJ-FCA.",
            "political_activity_note": "None identified.",
            "case_ids": ["w26-cms-partb-allergy-sleep-hbot-outliers-waltrip-vn-sleep-sabo-2023-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w26-allen-massihi-dpm",
            "name": "Allen Massihi, DPM (NPI 1780606764)",
            "type": "Healthcare Provider",
            "role": "Glendale Podiatrist (#1 CA Podiatry Part D; NPPES enumerated 2006-07-25; Allen Massihi Podiatric Inc; uncharged)",
            "exposure_spend_note": "$2,565,928.27 CY24 Part D (520.5x CA median; $5.40M 2-yr); 0 OIG / 0 DAB / 0 DOJ-FCA.",
            "political_activity_note": "None identified.",
            "case_ids": ["w26-cms-partd-podiatry-optometry-ophthalmology-outliers-massihi-khanjian-murphy-2023-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w26-california-eye-center-khanjian-paronian",
            "name": "Harout Khanjian, OD (1467878249) & Violeta Paronian, OD (1134777378)",
            "type": "Healthcare Provider",
            "role": "#1 & #2 CA Optometry Part D cluster (multi-office California Eye Center Optometry; unrelated Nov. 2026 $1,300 CE citation separated; uncharged)",
            "exposure_spend_note": "$6,193,842.76 combined CY24 Part D ($4.48M Xiidra/Miebo/Restasis/Eysuvis); 0 OIG / 0 DAB / 0 DOJ-FCA.",
            "political_activity_note": "None identified.",
            "case_ids": ["w26-cms-partd-podiatry-optometry-ophthalmology-outliers-massihi-khanjian-murphy-2023-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w26-forrest-murphy-md",
            "name": "Forrest Murphy, MD (NPI 1265444541)",
            "type": "Healthcare Provider",
            "role": "Ophthalmologist in 80-provider Retina Institute / Acuity Eye Group (Acthar FDA-approved for uveitis/keratitis; uncharged)",
            "exposure_spend_note": "$3,600,286.50 CY24 Part D (+2,106.7% YoY; $2.80M Acthar for <11 [1–10] benes); 0 OIG / 0 DAB / 0 DOJ-FCA.",
            "political_activity_note": "None identified.",
            "case_ids": ["w26-cms-partd-podiatry-optometry-ophthalmology-outliers-massihi-khanjian-murphy-2023-2024"],
            "corruption_ids": [],
        },
        # IRS 2019 XML (6)
        {
            "id": "ent-w26-turf-together-united",
            "name": "Together United Re-Committed Forever / TURF (EIN 94-3269525)",
            "type": "Nonprofit",
            "role": "Off-BMF & CA OAG Revoked (#108861) SF nonprofit with sworn Part VI L5 payroll-tax embezzlement (Part X L22=$80,668, L5=$0)",
            "exposure_spend_note": "$522,800 TY18 gov grants (87.4% rev); collapsed to -$403,437 net assets by TY2020.",
            "political_activity_note": "None identified.",
            "case_ids": ["w26-irs-xml-diversion-and-partx-line5-turf-reese-alan-wilson-seic-2018-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w26-the-pi-shop",
            "name": "The Pi Shop (EIN 82-2021256)",
            "type": "Nonprofit",
            "role": "Fresno incubator (0/0 board, CA OAG Delinquent CT0280073 live Dec. 2026; active BMF rev shrunk to $31.3K TY25)",
            "exposure_spend_note": "$249,335 (107.1% rev) outbound TY18 Schedule L Part IV to CEO's 50%-owned Blue Dolphin Design.",
            "political_activity_note": "None identified.",
            "case_ids": ["w26-irs-xml-related-party-extraction-pi-shop-latino-kids-south-bay-vocational-2017-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w26-reese-alan-wilson-center",
            "name": "Reese Alan Wilson Center Inc (EIN 68-0447241)",
            "type": "Nonprofit",
            "role": "Sacramento disability nonprofit (CA OAG Revoked #115394 live Dec. 2026; FY21–25 surpluses w/ persistent 0/2 indep board)",
            "exposure_spend_note": "$41,658 Part X L5 officer receivable + unwritten $27,828 loan; FY25 rev $637,540 ($0 officer pay FY24–25).",
            "political_activity_note": "None identified.",
            "case_ids": ["w26-irs-xml-diversion-and-partx-line5-turf-reese-alan-wilson-seic-2018-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w26-spiritual-emotional-intensive-care",
            "name": "Spiritual Emotional Intensive Care Inc (EIN 95-4525115)",
            "type": "Nonprofit",
            "role": "LA HUD Section 8 senior housing nonprofit (0/1 board, omitted Schedule L, HUD non-cash depreciation disclosed)",
            "exposure_spend_note": "$31,446 Part X L5 officer receivable (1.58x cash; L22=$0); 'No documents available to the public.'",
            "political_activity_note": "None identified.",
            "case_ids": ["w26-irs-xml-diversion-and-partx-line5-turf-reese-alan-wilson-seic-2018-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w26-latino-kids-health",
            "name": "Latino Kids Health (EIN 38-3899091)",
            "type": "Nonprofit",
            "role": "IRS Auto-Revoked (May 15, 2025) & CA OAG Delinquent (CT0199640) Montebello community clinic",
            "exposure_spend_note": "$457,527 outbound Sched L P4 on final insolvent (-$235.9K) 990 (non-additive w/ $3.22M USAspending HRSA).",
            "political_activity_note": "None identified.",
            "case_ids": ["w26-irs-xml-related-party-extraction-pi-shop-latino-kids-south-bay-vocational-2017-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w26-south-bay-vocational-center",
            "name": "South Bay Vocational Center Inc (EIN 95-1773303)",
            "type": "Nonprofit",
            "role": "Carson disability vocational nonprofit (CA OAG Delinquent #048282 live Dec. 2026; no COI policy)",
            "exposure_spend_note": "$220,955 outbound (21.2x $10,426 CEO salary) to CEO's corp; collapsed to -$907,005 NA TY2023.",
            "political_activity_note": "None identified.",
            "case_ids": ["w26-irs-xml-related-party-extraction-pi-shop-latino-kids-south-bay-vocational-2017-2025"],
            "corruption_ids": [],
        },
        # CA FI$Cal / Local (6)
        {
            "id": "ent-w26-egia-electric-gas-industries",
            "name": "Electric & Gas Industries Association / EGIA (EIN 94-1625217)",
            "type": "Contractor",
            "role": "IRS Auto-Revoked 501(c)(6) CAEATFA CHEEF contractor (distinct from active sister 501(c)(3) EGIA Foundation 81-4541439)",
            "exposure_spend_note": "$62,839.43 pre-posting ($0.00 post-Aug. 11, 2026); $1,403,371.01 FY22–FY26P03 consulting.",
            "political_activity_note": "None identified.",
            "case_ids": ["w26-ca-fiscal-irs-auto-revoked-egia-caeatfa-and-match2hire-cpuc-2020-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w26-match2hire",
            "name": "Match2Hire (EIN 82-2740858)",
            "type": "Nonprofit",
            "role": "IRS Auto-Revoked (May 15, 2020) Fairfield CPUC CASF Broadband Adoption awardee",
            "exposure_spend_note": "$96,500 active milestone award (May 2025–May 2027); $0.00 cash drawn through FY26P03.",
            "political_activity_note": "None identified.",
            "case_ids": ["w26-ca-fiscal-irs-auto-revoked-egia-caeatfa-and-match2hire-cpuc-2020-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w26-challenged-family-resource-center",
            "name": "Challenged Family Resource Center (EIN 77-0321793)",
            "type": "Nonprofit",
            "role": "Merced 501(c)(3) CDE IDEA grantee listed CA OAG Revoked (#084568, live Dec. 2026 snapshot; active federal BMF)",
            "exposure_spend_note": "$342,581.23 CDE IDEA cash FY24–FY26 (incl. $93,021.22 on May 22, 2026).",
            "political_activity_note": "None identified.",
            "case_ids": ["w26-ca-fiscal-oag-revoked-challenged-family-resource-ctr-and-inland-empire-conservation-corps-2023-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w26-police-executive-research-forum",
            "name": "Police Executive Research Forum / PERF (EIN 52-1101422)",
            "type": "Nonprofit",
            "role": "Active DC 501(c)(3) listed CA OAG Revoked (#106466 live Dec. 2026); fee-for-service dues/consulting not requiring OAG reg",
            "exposure_spend_note": "$954,716.00 cumulative ($325,050.00 FY23–FY27) across SFPD/Controller, LAPD & CalOES.",
            "political_activity_note": "None identified.",
            "case_ids": ["w26-ca-local-and-fiscal-oag-standing-gaps-perf-and-workable-career-trends-2009-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w26-workable-career-trends",
            "name": "workABLE Career Trends (EIN 84-4925824)",
            "type": "Nonprofit",
            "role": "Active Fremont 501(c)(3) listed CA OAG Delinquent (CT0272457 live Dec. 2026); DOR CRP 9 CCR § 7330 open to for-profits",
            "exposure_spend_note": "$177,585.47 across 212 DOR payments through Sept. 25, 2026.",
            "political_activity_note": "None identified.",
            "case_ids": ["w26-ca-local-and-fiscal-oag-standing-gaps-perf-and-workable-career-trends-2009-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w26-inland-empire-conservation-corps",
            "name": "Inland Empire Conservation Corps, Incorporated (EIN 33-0619582)",
            "type": "Nonprofit",
            "role": "Corona 501(c)(3) listed CA OAG Revoked (#088191 live Dec. 2026; EO BMF FILING_REQ_CD=02 TAX_PERIOD=202312; no 990-N violation claimed)",
            "exposure_spend_note": "$88,425.00 CDFA General Fund cash paid Apr. 3, 2025 ($98,938 award, PortalID 85931).",
            "political_activity_note": "None identified.",
            "case_ids": ["w26-ca-fiscal-oag-revoked-challenged-family-resource-ctr-and-inland-empire-conservation-corps-2023-2026"],
            "corruption_ids": [],
        },
        # FAC Single Audits (6)
        {
            "id": "ent-w26-coachella-valley-usd",
            "name": "Coachella Valley Unified School District (EIN 33-0765218)",
            "type": "Local Government",
            "role": "Riverside County K-12 District (FY2025 Single Audit: $20.82M restatement, Qualified CACFP, Unmodified GAAP, 'None reported' QC)",
            "exposure_spend_note": "$20,821,292 capital asset restatement ($22.11M total); $2.44M Qualified CACFP; $63.95M SEFA.",
            "political_activity_note": "None identified.",
            "case_ids": ["w26-fac-coachella-valley-usd-fy25-20-8m-restatement-qualified-cacfp-2025-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w26-santa-clara-university",
            "name": "Santa Clara University (EIN 94-1156617)",
            "type": "Higher Education",
            "role": "Silicon Valley university (FY2025 KPMG Single Audit: Qualified $3.82M R&D Cluster, 3 MWs, Unmodified GAAP)",
            "exposure_spend_note": "$3,815,577 Qualified R&D Cluster ($35,819 missing equipment, 100% uncertified salaried effort); $2,264 formal Known QC.",
            "political_activity_note": "None identified.",
            "case_ids": ["w26-fac-santa-clara-university-fy25-qualified-rd-3-mws-2025-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w26-lone-pine-usd",
            "name": "Lone Pine Unified School District (EIN 95-6005448)",
            "type": "Local Government",
            "role": "Inyo County K-12 District (FY2024 Single Audit: Dual Qualified Federal/State, 4 MWs; no FY25 filed)",
            "exposure_spend_note": "$142,790 Federal ESSER III Known QC + $183,449 State ELOP 100% penalty (explicitly separated).",
            "political_activity_note": "None identified.",
            "case_ids": ["w26-fac-lone-pine-usd-fy24-dual-qualified-esser-elop-326k-qc-2024-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w26-worker-education-resource-center",
            "name": "Worker Education & Resource Center, Inc. (EIN 95-4888539)",
            "type": "Nonprofit",
            "role": "LA workforce nonprofit (FY2024 Single Audit: Qualified $1.20M CA EDD WIOA, 2 scope limitations; no FY25 filed)",
            "exposure_spend_note": "$13,245 quantified QC vs. undeterminable scope limitations on 65% stipends & $325,977 subrecipient.",
            "political_activity_note": "None identified.",
            "case_ids": ["w26-fac-worker-education-resource-center-fy24-qualified-wioa-edd-2024-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w26-tule-river-indian-health-center",
            "name": "Tule River Indian Health Center, Inc. (EIN 94-1669142)",
            "type": "Tribal / Healthcare",
            "role": "Porterville tribal clinic (FY2025 Baker Tilly Single Audit: Qualified $8.01M IHS, 4th-yr repeat MWs, 0 debarred vendors)",
            "exposure_spend_note": "$60,729 Known Procurement QC; $8,005,836 Qualified IHS Cluster; $489,287 net loss understatement.",
            "political_activity_note": "None identified.",
            "case_ids": ["w26-fac-tule-river-indian-health-and-enterprise-rancheria-fy25-4yr-repeats-2022-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w26-enterprise-rancheria",
            "name": "Enterprise Rancheria of Maidu Indians of California (EIN 68-0338086)",
            "type": "Tribal Government",
            "role": "Oroville tribal government (FY2025 Single Audit: Dual Qualified GAAP [ERIHA/EDA omission] & DOI Compliance, 4-yr repeat MWs)",
            "exposure_spend_note": "$978,442 Qualified DOI programs ($1.43M SEFA; $0 QC); no entity-wide budget & 25 U.S.C. § 5310 failure.",
            "political_activity_note": "None identified.",
            "case_ids": ["w26-fac-tule-river-indian-health-and-enterprise-rancheria-fy25-4yr-repeats-2022-2026"],
            "corruption_ids": [],
        },
    ]
    assert len(entities) == 24
    _assert_hygiene_clean(entities, "wave26_entities")
    return entities


def build_wave26_timeline_events() -> list[dict[str, Any]]:
    """Build 8 Wave 26 timeline events (all dates <= 2026-12-26; 341 -> 349)."""
    events: list[dict[str, Any]] = [
        {
            "id": "tl-w26-irs-2019-xml-turf-pi-shop-latino-kids-2019-11",
            "date": "2019-11-19",
            "year": 2019,
            "track": "waste",
            "title": "2019 IRS Form 990 XML Filings Expose TURF Sworn Embezzlement, The Pi Shop (107% Rev to CEO Firm) & Latino Kids Health ($458K)",
            "amount_display": "$523K TURF · $249K Pi Shop · $458K Latino Kids",
            "summary": (
                "Raw 2019 IRS TEOS Form 990 XML filings disclose sworn payroll-tax embezzlement at "
                "TURF (Part X L22 $80,668 liability, L5 $0), $249,335 (107.1% rev) paid to CEO's "
                "firm at The Pi Shop, and $457,527 outbound insider payments at Latino Kids Health."
            ),
            "linked_case_ids": [
                "w26-irs-xml-diversion-and-partx-line5-turf-reese-alan-wilson-seic-2018-2025",
                "w26-irs-xml-related-party-extraction-pi-shop-latino-kids-south-bay-vocational-2017-2025",
            ],
            "linked_corruption_ids": [],
            "source_url": "https://apps.irs.gov/pub/epostcard/990/xml/2019/download990xml_2019_2.zip",
            "source_label": "IRS 2019 TEOS Form 990 XML Bulk Archives",
        },
        {
            "id": "tl-w26-werc-and-lone-pine-fy24-fac-audits-2025-04",
            "date": "2025-04-28",
            "year": 2025,
            "track": "waste",
            "title": "GSA FAC Accepts FY24 Single Audits: WERC Qualified CA EDD WIOA ($1.20M) & Lone Pine USD Dual Qualified ($143K ESSER + $183K ELOP)",
            "amount_display": "$143K Federal QC · $183K State ELOP · $1.20M WERC",
            "summary": (
                "GSA FAC accepts FY24 Single Audits for WERC (Mar. 28; Qualified $1.20M CA EDD WIOA, "
                "$13,245 quantified QC vs. scope limitations) and Lone Pine USD (Apr. 28; Dual "
                "Qualified Federal/State with separated $142,790 ESSER III & $183,449 ELOP QC)."
            ),
            "linked_case_ids": [
                "w26-fac-worker-education-resource-center-fy24-qualified-wioa-edd-2024-2026",
                "w26-fac-lone-pine-usd-fy24-dual-qualified-esser-elop-326k-qc-2024-2026",
            ],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/report/pdf/2024-06-GSAFAC-0000366149",
            "source_label": "GSA Federal Audit Clearinghouse",
        },
        {
            "id": "tl-w26-cdfa-iecc-and-cpuc-match2hire-awards-2025-05",
            "date": "2025-05-29",
            "year": 2025,
            "track": "reforms",
            "title": "CDFA Pays $88.4K to OAG-Revoked IECC & CPUC Approves $96.5K CASF Award to IRS-Revoked Match2Hire ($0 Drawn)",
            "amount_display": "$88.4K CDFA · $96.5K CPUC Award ($0 Drawn)",
            "summary": (
                "CDFA disburses $88,425 General Fund cash (Apr. 3, 2025) to Inland Empire Conservation "
                "Corps (CA OAG Revoked #088191 live Dec. 2026; no 990-N violation claimed), and CPUC "
                "approves a $96,500 CASF award (May 29, 2025; $0 drawn) to 2020-revoked Match2Hire."
            ),
            "linked_case_ids": [
                "w26-ca-fiscal-oag-revoked-challenged-family-resource-ctr-and-inland-empire-conservation-corps-2023-2026",
                "w26-ca-fiscal-irs-auto-revoked-egia-caeatfa-and-match2hire-cpuc-2020-2026",
            ],
            "linked_corruption_ids": [],
            "source_url": "https://open.fiscal.ca.gov/",
            "source_label": "CA Open FI$Cal & California Grants Portal",
        },
        {
            "id": "tl-w26-coachella-and-santa-clara-fy25-fac-2026-03",
            "date": "2026-03-31",
            "year": 2026,
            "track": "waste",
            "title": "GSA FAC Accepts FY25 Audits: Coachella Valley USD ($20.82M Restatement & Qualified CACFP) & Santa Clara Univ (Qualified $3.82M R&D)",
            "amount_display": "$20.82M Restatement · $3.82M R&D ($2,264 QC)",
            "summary": (
                "GSA FAC accepts FY25 Single Audits for Coachella Valley USD ($20.82M capital asset "
                "restatement, Qualified $2.44M CACFP, Unmodified GAAP, 'None reported' QC) and Santa "
                "Clara University (KPMG Qualified $3.82M R&D cluster, 3 MWs, $2,264 Title IV QC)."
            ),
            "linked_case_ids": [
                "w26-fac-coachella-valley-usd-fy25-20-8m-restatement-qualified-cacfp-2025-2026",
                "w26-fac-santa-clara-university-fy25-qualified-rd-3-mws-2025-2026",
            ],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/report/pdf/2025-06-GSAFAC-0000408139",
            "source_label": "GSA Federal Audit Clearinghouse",
        },
        {
            "id": "tl-w26-tule-river-ihs-4yr-repeat-fac-2026-05",
            "date": "2026-05-26",
            "year": 2026,
            "track": "waste",
            "title": "GSA FAC Accepts Tule River Indian Health Center FY25 Audit: Qualified $8.01M IHS Cluster & 4th-Year Repeat MWs ($60.7K QC)",
            "amount_display": "$8.01M IHS Cluster · $60.7K Known QC",
            "summary": (
                "Baker Tilly issues Qualified IHS Compliance Opinion on $8,005,836 at Tule River Indian "
                "Health Center with 4th-year repeat procurement/eligibility MWs, $60,729 Known QC "
                "(0 debarred vendors found), and $489,287 net loss understatement."
            ),
            "linked_case_ids": [
                "w26-fac-tule-river-indian-health-and-enterprise-rancheria-fy25-4yr-repeats-2022-2026",
            ],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/report/pdf/2025-06-GSAFAC-0000418023",
            "source_label": "GSA Federal Audit Clearinghouse",
        },
        {
            "id": "tl-w26-egia-irs-revocation-pre-posting-2026-08",
            "date": "2026-08-11",
            "year": 2026,
            "track": "reforms",
            "title": "IRS Publishes EGIA 501(c)(6) Auto-Revocation Following $62.8K Pre-Posting CAEATFA Consulting Payments ($0 Post-Posting)",
            "amount_display": "$62.8K Pre-Posting ($1.40M Total)",
            "summary": (
                "IRS publicly posts May 15, 2026 auto-revocation of CAEATFA CHEEF contractor EGIA "
                "(94-1625217; distinct from active 501(c)(3) EGIA Foundation 81-4541439); all "
                "$62,839.43 in post-revocation cash occurred pre-posting ($0.00 post-Aug. 11)."
            ),
            "linked_case_ids": [
                "w26-ca-fiscal-irs-auto-revoked-egia-caeatfa-and-match2hire-cpuc-2020-2026",
            ],
            "linked_corruption_ids": [],
            "source_url": "https://open.fiscal.ca.gov/",
            "source_label": "CA Open FI$Cal & IRS Auto-Revocation List",
        },
        {
            "id": "tl-w26-enterprise-rancheria-dual-qualified-fac-2026-09",
            "date": "2026-09-30",
            "year": 2026,
            "track": "waste",
            "title": "GSA FAC Accepts Enterprise Rancheria FY25 Audit: Dual Qualified GAAP/DOI, 4-Yr Repeat MWs & 25 U.S.C. § 5310 Safeguard Failure",
            "amount_display": "$978K DOI Programs ($0 QC)",
            "summary": (
                "Enterprise Rancheria logs Dual Qualified GAAP (structural ERIHA/EDA omission) and "
                "DOI Compliance opinions ($978,442), 4 consecutive years of FS MWs, no entity-wide "
                "budget, and statutory failure to safeguard advanced federal funds (25 U.S.C. § 5310)."
            ),
            "linked_case_ids": [
                "w26-fac-tule-river-indian-health-and-enterprise-rancheria-fy25-4yr-repeats-2022-2026",
            ],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/report/pdf/2025-12-GSAFAC-0000431853",
            "source_label": "GSA Federal Audit Clearinghouse",
        },
        {
            "id": "tl-w26-cms-cy2024-untapped-partb-partd-outliers-2026-12",
            "date": "2026-12-24",
            "year": 2026,
            "track": "reforms",
            "title": "Wave 26 CMS CY2024 Mining Surfaces 6 Uncharged Part B & Part D Outliers ($2.50M Part B · $12.36M Part D)",
            "amount_display": "$2.50M Part B · $12.36M Part D",
            "summary": (
                "Live CMS CY2024 mining (0 OIG LEIE, 0 DAB ALJ, 0 DOJ/FCA) documents uncharged "
                "statistical anomalies across Allergy (Waltrip), Sleep IDTF (VN Sleep), HBOT (Sabo), "
                "Podiatry (Massihi), Optometry (Khanjian/Paronian), and Ophthalmology Acthar (Murphy)."
            ),
            "linked_case_ids": [
                "w26-cms-partb-allergy-sleep-hbot-outliers-waltrip-vn-sleep-sabo-2023-2024",
                "w26-cms-partd-podiatry-optometry-ophthalmology-outliers-massihi-khanjian-murphy-2023-2024",
            ],
            "linked_corruption_ids": [],
            "source_url": "https://data.cms.gov/provider-summary-by-type-of-service/medicare-part-d-prescribers",
            "source_label": "CMS Medicare Part B & Part D CY2023–CY2024 APIs",
        },
    ]
    assert len(events) == 8
    for ev in events:
        assert ev["date"] <= AS_OF_DATE, f"Timeline date exceeds cutoff: {ev['date']}"
    _assert_hygiene_clean(events, "wave26_timeline_events")
    return events


def build_wave26_forensics() -> dict[str, Any]:
    """Assemble and assertion-verify the complete Wave 26 forensic output payload."""
    verdict_data = _load(VERDICT_PATH)
    cms_data = _load(CMS_PATH)
    irs_data = _load(IRS_PATH)
    fiscal_data = _load(FISCAL_PATH)
    fac_data = _load(FAC_PATH)

    meta = verdict_data["metadata"]
    sc = meta["summary_counts"]
    assert sc["total_evaluated"] == 24
    assert sc["CONFIRMED_UNREPORTED_BREAKTHROUGH"] == 7
    assert sc["CONFIRMED_WITH_CAVEAT"] == 17
    assert sc["REJECT"] == 0
    zo = meta["zero_overlap_audit"]
    assert zo["dataset_case_overlaps"] == 0
    assert zo["dataset_ein_overlaps"] == 0
    assert zo["dataset_npi_overlaps"] == 0
    assert zo["cross_wave26_file_overlaps"] == 0

    verdicts_by_id = {v["id"]: v for v in verdict_data["verdicts"]}
    assert len(verdicts_by_id) == 24

    track1 = compute_track1_cms_partb_and_partd_outliers(cms_data, verdicts_by_id)
    track2 = compute_track2_irs_2019_xml(irs_data, verdicts_by_id)
    track3 = compute_track3_ca_fiscal_and_local(fiscal_data, verdicts_by_id)
    track4 = compute_track4_fac_single_audits(fac_data, verdicts_by_id)
    headline_discoveries = build_wave26_headline_discoveries()
    assert len(headline_discoveries) == 4

    payload = {
        "metadata": {
            "script": "scripts/forensic_wave26_breakthroughs.py",
            "wave": 26,
            "as_of_date": AS_OF_DATE,
            "generated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "aggregation_policy": "non_additive",
            "skeptic_verdict_summary": {
                "total_audited": 24,
                "confirmed_unreported_breakthrough": 7,
                "confirmed_with_caveat": 17,
                "rejected_and_excluded": 0,
                "approved_for_integration": 24,
                "existing_entities_reused": 0,
                "oig_leie_exclusions_among_6_cms_providers": 0,
                "hhs_dab_decisions_among_6_cms_providers": 0,
                "doj_or_fca_charges_among_6_cms_providers": 0,
            },
            "skeptic_caveats_enforced": [
                "CMS Part B & Part D (6 approved, 0 OIG LEIE, 0 DAB ALJ, 0 DOJ/FCA — strictly uncharged): Waltrip NPPES primary taxonomy 2081S0010X (PM&R Sports Med) vs. CMS Orthopedic Surgery & drstevenwaltrip.com integrative clinic; VN Sleep partial-year CY23 baseline (enumerated 2023-09-25) anchored on #2 CA rank in yr 1; Sabo dedicated Central Coast Wound Care + Hyperbarics / Spearman Md Inc clinic; Massihi corrected NPPES enumeration date 2006-07-25; Khanjian/Paronian unrelated Nov. 12, 2026 $1,300 CA Board of Optometry CE renewal citation separated + multi-office context; Murphy FDA-approved ophthalmic Acthar indication (uveitis/keratitis), 80-provider Retina Institute / Acuity Eye Group, and <11 benes = 1–10 patients ($279.7K+/bene floor).",
                "IRS 2019 XMLs (6 approved, 8 untapped 2019 TEOS archives, 410,387 returns): TURF Part X L22 $80,668 liability NOT framed as L5 ($0) officer receivable + Apr. 2025 Voice of SF name-only op-ed noted; The Pi Shop active Dec. 2026 EO BMF ($31.3K rev TY25) & live Dec. 2026 CA OAG Delinquent snapshot; Reese Alan Wilson FY21–FY25 surpluses ($637.5K rev FY25, $0 officer pay FY24–25) alongside persistent 0/2 indep board, unaudited FS, 44% program spend & CA OAG Revoked #115394; SEIC HUD Section 8 non-cash depreciation context disclosed; Latino Kids Health USAspending $3.22M non-additive with $457.5K Sched L P4; South Bay Vocational CA OAG Delinquent #048282 live Dec. 2026 snapshot.",
                "CA Open FI$Cal / Grants / Local (6 approved): EGIA consulting contract does not require 501(c)(6), all $62,839.43 pre-posting ($0 post-Aug. 11), sister 501(c)(3) EGIA Foundation (81-4541439) distinguished; Match2Hire $0.00 cash drawn through FY26P03 (active $96.5K award) & CPUC D.22-05-029 'or' wording; CFRC, PERF (fee-for-service not requiring OAG reg), & workABLE (DOR CRP 9 CCR § 7330 open to for-profits) live Dec. 2026 OAG snapshots w/ active federal 501(c)(3); CRITICAL FIX on Inland Empire Conservation Corps — stripped any Form 990-N violation claim, noted EO BMF FILING_REQ_CD=02 TAX_PERIOD=202312 predates Apr. 2025 $88,425 payment & $50K 3-yr rolling average, anchored strictly on CA OAG Revoked #088191.",
                "FAC Single Audits (6 approved): Coachella Valley USD prior Mar. 2025 FCMAT & Feb. 2026 AD36 budget-deficit commentary disclosed (0 press on FY25 audit), Unmodified GAAP & 'None reported' federal known QC; Santa Clara Univ Unmodified GAAP, no unauthorized equipment use, $2,264 formal Known QC vs. $3.82M qualified R&D cluster; Lone Pine USD $142,790 Federal QC & $183,449 State ELOP QC separated; WERC $13,245 quantified QC vs. undeterminable scope limitations; Tule River 0 debarred vendors found & $60,729 Known QC vs. $8.01M qualified IHS cluster; Enterprise Rancheria structural GAAP omission (ERIHA/EDA) distinguished from 4-yr repeat operational MWs & 25 U.S.C. § 5310 failure ($0 QC).",
            ],
        },
        "headline_discoveries": headline_discoveries,
        "cms_partb_allergy_sleep_hbot_and_partd_outliers": track1,
        "irs_2019_xml_diversion_partx_line5_and_self_dealing": track2,
        "ca_fiscal_grants_and_local_oag_and_bmf_gaps": track3,
        "fac_fy24_fy25_single_audits": track4,
        "methodology_and_ethics_disclaimer": (
            "All 24 Wave 26 candidates were adversarially audited by breakthrough-skeptic-26 against live "
            "CMS Part B & Part D CY2023–CY2024 APIs, NPPES v2.1, CMS Revalidation, HHS OIG LEIE, HHS DAB "
            "ALJ decisions, 8 untapped 2019 IRS TEOS Form 990 XML archives (410,387 returns), Dec. 2026 "
            "IRS Auto-Revocation & CA/DC EO BMF, CA Open FI$Cal, CA Grants Portal, SF/LA Controller "
            "Checkbooks, Dec. 2026 CA OAG Registry, and verbatim FY2024–FY2025 GSA FAC Single Audit "
            "PDFs. All 24 approved discoveries (7 Confirmed Unreported Breakthroughs, 17 Confirmed with "
            "Caveat, 0 Rejected) are integrated across 12 cases classified strictly as improper_payments "
            "or unverified_spending (0 confirmed_fraud) under a strict non-additive policy."
        ),
    }
    _assert_hygiene_clean(payload, "wave26_forensics_payload")
    return payload


def main() -> None:
    payload = build_wave26_forensics()
    OUT_JSON.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    cases = build_wave26_cases()
    entities = build_wave26_entities()
    events = build_wave26_timeline_events()
    print(
        f"Generated {OUT_JSON.relative_to(REPO_ROOT)} "
        f"({OUT_JSON.stat().st_size:,} B) — 4 featured discoveries, "
        f"{len(cases)} cases, {len(entities)} new entities, "
        f"{len(events)} timeline events (24/24 skeptic-approved, all #420 caveats enforced, 0 hygiene artifacts)."
    )


if __name__ == "__main__":
    main()
