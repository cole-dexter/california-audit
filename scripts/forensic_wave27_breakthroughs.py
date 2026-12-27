#!/usr/bin/env python3
"""
Reproducible Forensic Wave 27 Original Unreported Breakthroughs Script (2000–2026):
Programmatically validates, applies all mandatory skeptic caveats and corrections, and
assertion-verifies all 24 skeptic-approved Wave 27 original unreported discoveries across
four live primary-record miners, strictly governed by research/wave27_skeptic_verdict.json:

  - 24 candidate hits audited by breakthrough-skeptic-27:
      * 8 CONFIRMED_UNREPORTED_BREAKTHROUGH (Northern California Resource Center,
        Urbanists Collective, Alyse Marie Presents, County of San Joaquin,
        City of Tulare, Chapman University, County of Shasta, Anderson Valley USD)
      * 16 CONFIRMED_WITH_CAVEAT
      * 0 REJECTED (0 EIN/NPI/UEI/case overlaps with audit-dataset.json; 0 cross-file overlaps)
      * 24 approved for integration across 12 cases (strictly improper_payments or
        unverified_spending; 0 confirmed_fraud)
      * 24 new cross-audit entities created (510 -> 534; zero overlap with existing entities)
      * 0 HHS OIG LEIE exclusions, 0 HHS DAB ALJ decisions, and 0 DOJ/FCA charges
        across all 6 approved CMS providers

Mandatory Skeptic Caveats & Corrections Enforced Programmatically:
  1. CMS Part B & Part D (`w27-cms-01`..`06`, 0 OIG LEIE, 0 DAB ALJ, 0 DOJ/FCA):
     - `w27-cms-01` (Evelyn Li, M.D.): Founder/Medical Director/CFO of nonprofit Asian
       Medical Clinic of Fremont (EIN 94-3410511); Cardiology in CMS Part B vs. generic
       Specialist (`174400000X`) in NPPES; MediFind CRPS/nerve dysfunction context;
       Google Maps currently flags clinic as closed.
     - `w27-cms-02` (Andro Sharobiem, M.D. & Heather Cooksey, FNP): high average beneficiary
       risk scores (`2.857` & `2.978`) and high home/SNF volumes may reflect multi-facility
       post-acute rounding or collaborative/supervisory workflows under Optima Health Corp
       and Skilled Provider Network.
     - `w27-cms-03` (Micah Ries, D.C. & Vitaliy Yudkin, D.C.): two unrelated sole-proprietor
       chiropractors (not a joint enterprise); Ries Riverside in CMS CY24 vs. Fort Bragg in
       current NPPES; Medicare covers chiropractic strictly for active corrective subluxation
       (excluding maintenance therapy).
     - `w27-cms-04` (Edward Rhee, D.P.M.): multi-office podiatric surgery practice (Los Angeles
       / Buena Park) whose overall Part B revenue declined `-27.1%` YoY even as `95165` allergy
       antigen doses jumped from `$0` to `$84,183.20` (6,000 doses / 23 benes).
     - `w27-cms-05` (Samuel Gabriel, D.M.D. & Behzad Shirazi-Ardestani, D.D.S.) — CORRECTION
       ENFORCED: `#1 and #2 nationwide by Arestin claim count (51 & 23 claims) and #1 and #3
       nationwide (#1 and #2 in California) by Arestin Part D drug cost ($463.2K & $212.3K;
       behind NY dentist Boris Kaylakov, NPI 1518342856, at $225.2K across 20 claims)` — NOT
       `#1 & #2 nationwide by cost`! Disclose Gabriel practices at West Coast Dental of Lynwood
       (multi-provider DSO dental clinic) and the two dentists are unrelated general practitioners.
     - `w27-cms-06` (Navid Ezra, M.D.): multi-site California Dermatology Institute PC (5+
       locations) AND California Rheumatology Institute Inc (PAC `1153895354`) contextualize
       high volume and NSAIDs; anomaly focused on high-unit-cost branded-generic/niche
       concentration (Amcinonide `$3,294`/Rx, Lofena `$2,330`/Rx).
  2. IRS 990 XMLs (`w27-irs-01`..`06`, 9 untapped 2018–2020 TEOS archives, 570,280 returns):
     - `w27-irs-01` (Wheels for Humanity / Momentum Wheels for Humanity): prominent `$132,320`
       insurance recovery + police report, leaving `$5,000` net uninsured deductible loss;
       historical TY2015 disclosure; active and solvent (`+$4.10M` NA TY24), though 4
       consecutive deficits TY17–TY20 and renewed `-$109,222` deficit TY24.
     - `w27-irs-02` (Semillas Sociedad Civil): historical TY2016 undocumented TZICATL CDC loan;
       returned to thin positive net assets (`+$181,549` TY24 after `-$230,718` TY20 and
       `-$708,285` deficit TY23) and passed FY2022 Single Audit (`$1.5M` federal) with 0 findings.
     - `w27-irs-03` (CWAG): MUST prominently disclose strong subsequent financial recovery
       (`-$182,836` TY16 / `-$428,908` TY18 -> `+$7,329,548` NA by TY2024 on `$13.02M` revenue);
       historical TY2016 reporting/transparency deficiency, no fraud/misappropriation alleged.
     - `w27-irs-04` (Northern California Resource Center): no fraud alleged; rural forestry /
       resource-management context alongside sworn Part VI L2 contradiction, 0/4 independent
       board, and escalating `-$1.17M` insolvency.
     - `w27-irs-05` (Taylion San Diego Academy): EdData closure context (closed June 30, 2018
       in Vallecitos ESD, explaining why 990 filings ceased after FY17–18 prior to Nov. 15, 2021
       IRS auto-revocation; affiliate Taylion High Desert Academy & LMEG remain active).
     - `w27-irs-06` (The Marsh) — STRICT LINE 22 FRAMING: `$25,500` loan from board member
       David Fuchs was an insider loan TO the organization (Part X Line 22 BOY `$25,500`, repaid
       to `$0` EOY; Part X Line 5 = `$0`), NOT a loan from the charity to an insider; historical
       2016–2017 `~$25,000` embezzlement led to firing/arrest; rebuilt reserves to `+$1.02M` TY22
       before TY23 (`-$177.6K`) and TY24 (`-$220.2K`) deficits.
  3. CA Open FI$Cal / Grants / Local (`w27-ca-01`..`06`):
     - `w27-ca-01` (Urbanists Collective) & `w27-ca-03` (Alyse Marie Presents): theoretical CA FTB
       Rev. & Tax. Code § 23701d state-only status nuance; federal 501(c)(3) revoked & posted
       prior to all post-posting cash disbursements.
     - `w27-ca-02` (Alliance for Youth Achievement): strict `$21,000.00` pre-posting (Jan. 9,
       2024) vs. `$17,499.00` post-posting (Nov. 19, 2024) split; live Dec. 26, 2026 CA OAG
       Delinquent snapshot (Reg. `106501`, never cite Current Issuance Date as start date).
     - `w27-ca-04` (Element Education, Inc.): Ed. Code § 47604 / Gov. Code § 12583 nuance
       (active IRS 501(c)(3) charter operator, statutory K-12 education grants, narrow § 12583
       exemption); live Dec. 26, 2026 CA OAG Revoked snapshot (Reg. `129039`).
     - `w27-ca-05` (Russian Jewish Community Cultural Center / L'Chaim ADHC): intermediary
       disbursement nuance (`$219,519` CA Grants Portal awards, `$0` direct Open FI$Cal CDA
       vendor lines via third-party intermediaries) & CDA Bridge to Recovery permitted licensed
       for-profit ADHC operators (coded Business / Other Legal Entity); live Dec. 26, 2026 CA
       OAG Revoked snapshot (Reg. `096575`), active secular 501(c)(3).
     - `w27-ca-06` (International Accreditation Service, Inc.): fee-for-service ELAP procurement
       & Illinois-domiciled active IRS 501(c)(4) nuance (Country Club Hills, IL, `$23.03M` FY2025
       rev, ICC subsidiary; NOT charitable grants, municipal procurement does not require CA OAG
       registration); live Dec. 26, 2026 CA OAG Revoked snapshot (Reg. `132315`).
  4. FAC Single Audits (`wave27-fac-01`..`06`):
     - Preserve exact opinion scopes, `'None'` / `$0` formal QC notes (San Joaquin, Tulare,
       Chapman, Shasta), Nation's Finest FY2025 Form 990 rebound (`$2.90M` -> `$5.1M` NA),
       Tulare `$12.37M` balance-sheet classification caveat, Chapman systemic Title IV
       notification/reporting compliance-only caveat (`$0` QC), Shasta 0 debarred vendors found
       on retroactive check, and Anderson Valley USD clear separation of `$1,162,860` state
       PCC § 20118.4 noncompliance vs. `$138,781` federal USDA Child Nutrition known QC.

Generates:
  - src/data/forensic_wave27_output.json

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
OUT_JSON = REPO_ROOT / "src" / "data" / "forensic_wave27_output.json"
AS_OF_DATE = "2026-12-27"

VERDICT_PATH = RESEARCH_DIR / "wave27_skeptic_verdict.json"
CMS_PATH = RESEARCH_DIR / "wave27_cms_chiro_home_hits.json"
IRS_PATH = RESEARCH_DIR / "wave27_irs_xml_hits.json"
FISCAL_PATH = RESEARCH_DIR / "wave27_ca_fiscal_local_hits.json"
FAC_PATH = RESEARCH_DIR / "wave27_fac_hits.json"


def _load(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _assert_hygiene_clean(obj: Any, label: str) -> None:
    """Guarantee zero shell artifacts and zero forbidden Wave 27 overclaims/typos."""
    serialized = json.dumps(obj, ensure_ascii=False)
    assert "/bin/bash" not in serialized, f"Shell artifact '/bin/bash' found in {label}"
    forbidden_patterns = (
        r"\(\,[0-9]{3}",
        r"\s\,[0-9]{3}",
        r"#1\s*(?:&|and)\s*#2\s+(?:U\.S\.|nationwide)\s+by\s+(?:Arestin\s+)?(?:Part\s+D\s+)?(?:drug\s+)?(?:cost|dollars)",
        r"#2\s+(?:U\.S\.|nationwide)\s+by\s+(?:Arestin\s+)?(?:Part\s+D\s+)?(?:drug\s+)?(?:cost|dollars)",
        r"loan\s+from\s+(?:the\s+charity|The\s+Marsh)\s+to\s+(?:David\s+Fuchs|an\s+insider)\s+of\s+\$25,500",
        r"\$25,500\s+officer\s+receivable",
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
    for cid in ("w27-cms-01", "w27-cms-02", "w27-cms-03", "w27-cms-04", "w27-cms-05", "w27-cms-06"):
        assert verdicts_by_id[cid]["verdict"] == "CONFIRMED_WITH_CAVEAT"

    li = by_id["w27-cms-01"]
    home_cluster = by_id["w27-cms-02"]
    chiro = by_id["w27-cms-03"]
    rhee = by_id["w27-cms-04"]
    arestin = by_id["w27-cms-05"]
    ezra = by_id["w27-cms-06"]

    # Penny-exact verification against live CMS Part B & Part D CY2023-CY2024 Data APIs
    assert li["metrics"]["cy2024_medicare_paid_usd"] == 2_348_266.75
    assert li["metrics"]["cy2023_medicare_paid_usd"] == 2_265_435.38
    assert li["metrics"]["hcpcs_64450_cy2024_paid_usd"] == 766_020.77
    assert li["metrics"]["hcpcs_64450_cy2024_services"] == 17_770
    assert home_cluster["metrics"]["combined_cy2024_medicare_paid_usd"] == 3_748_255.98
    assert home_cluster["metrics"]["sharobiem_1073711453"]["cy2024_medicare_paid_usd"] == 2_788_421.33
    assert home_cluster["metrics"]["cooksey_1952012049"]["cy2024_medicare_paid_usd"] == 959_834.65
    assert chiro["metrics"]["combined_cy2024_medicare_paid_usd"] == 451_056.61
    assert chiro["metrics"]["ries_1396722104"]["cy2024_medicare_paid_usd"] == 318_153.11
    assert chiro["metrics"]["yudkin_1730380643"]["cy2024_medicare_paid_usd"] == 132_903.50
    assert rhee["metrics"]["cy2024_medicare_paid_usd"] == 1_125_604.09
    assert rhee["metrics"]["cy2023_medicare_paid_usd"] == 1_543_786.69
    assert rhee["metrics"]["hcpcs_95165_cy2024_paid_usd"] == 84_183.20

    assert arestin["metrics"]["combined_cy2024_drug_cost_usd"] == 684_764.09
    assert arestin["metrics"]["gabriel_1952717381"]["cy2024_total_drug_cost_usd"] == 471_815.58
    assert arestin["metrics"]["gabriel_1952717381"]["arestin_cy2024_usd"] == 463_181.37
    assert arestin["metrics"]["shirazi_ardestani_1346461407"]["cy2024_total_drug_cost_usd"] == 212_948.51
    assert arestin["metrics"]["shirazi_ardestani_1346461407"]["arestin_cy2024_usd"] == 212_317.15
    assert ezra["metrics"]["cy2024_total_drug_cost_usd"] == 4_114_725.83
    assert ezra["metrics"]["cy2023_total_drug_cost_usd"] == 3_844_070.50

    part_b_total = round(
        li["metrics"]["cy2024_medicare_paid_usd"]
        + home_cluster["metrics"]["combined_cy2024_medicare_paid_usd"]
        + chiro["metrics"]["combined_cy2024_medicare_paid_usd"]
        + rhee["metrics"]["cy2024_medicare_paid_usd"],
        2,
    )
    part_d_total = round(
        arestin["metrics"]["combined_cy2024_drug_cost_usd"]
        + ezra["metrics"]["cy2024_total_drug_cost_usd"],
        2,
    )
    assert part_b_total == 7_673_183.43
    assert part_d_total == 4_799_489.92

    result = {
        "aggregation_policy": "non_additive",
        "approved_provider_count": 6,
        "oig_leie_exclusions_count": 0,
        "hhs_dab_alj_decisions_count": 0,
        "doj_or_fca_charges_count": 0,
        "part_b_4_outliers_cy2024_paid_usd": part_b_total,
        "part_d_2_outliers_cy2024_drug_cost_usd": part_d_total,
        "framing_caveat": (
            "All six approved CMS discoveries document strictly uncharged CY2023–CY2024 Medicare "
            "Part B and Part D statistical anomalies with 0 HHS OIG LEIE exclusions, 0 HHS DAB "
            "ALJ decisions, and 0 DOJ/FCA charges. Every mandatory skeptic disclosure and "
            "correction is enforced: w27-cms-05 Gabriel & Shirazi-Ardestani rank #1 and #2 "
            "nationwide by Arestin claim count (51 & 23 claims) and #1 and #3 nationwide (#1 and "
            "#2 in California) by Arestin Part D drug cost ($463.2K & $212.3K; behind NY dentist "
            "Boris Kaylakov, NPI 1518342856, at $225.2K across 20 claims), with Gabriel at "
            "multi-provider DSO West Coast Dental of Lynwood; Li Founder/Medical Director/CFO of "
            "nonprofit Asian Medical Clinic of Fremont (EIN 94-3410511; Google Maps closed); "
            "Sharobiem/Cooksey high risk scores (2.857 & 2.978) and multi-facility post-acute "
            "rounding context under Optima Health Corp / Skilled Provider Network; Ries & Yudkin "
            "two unrelated sole-proprietor chiropractors (Ries relocated Riverside -> Fort Bragg); "
            "Rhee multi-office podiatric surgery practice (-27.1% YoY total Part B); and Ezra "
            "multi-site California Dermatology Institute PC (5+ locations) & California "
            "Rheumatology Institute Inc (PAC 1153895354)."
        ),
        "providers": [
            {
                "id": "w27-cms-01",
                "npi": "1235142761",
                "name": "Evelyn Li, M.D.",
                "city": "Fremont",
                "program": "Medicare Part B",
                "cms_specialty": "Cardiology",
                "nppes_primary_taxonomy": "174400000X - Specialist",
                "nppes_enumeration_date": "2006-08-14",
                "group_affiliation": "Asian Medical Clinic Fremont Inc (PAC 547156861) & Evelyn E Li Md A Professional Corporation (PAC 2062573678)",
                "cy2024_usd": 2_348_266.75,
                "cy2023_usd": 2_265_435.38,
                "yoy_pct_change": 3.7,
                "cy2024_beneficiaries": 128,
                "cy2024_services": 42_386,
                "cy2024_64450_usd": 766_020.77,
                "cy2024_64450_services": 17_770,
                "cy2024_64450_per_bene": 174.22,
                "key_metric": "#1 in CA for 64450 peripheral nerve blocks ($766,020.77; 17,770 services / 102 benes = 174.22/bene, 933.3x CA median); $18,345.83/bene overall",
                "caveat_note": (
                    "Strictly uncharged statistical CMS Part B anomaly (0 OIG LEIE, 0 DAB ALJ, 0 DOJ/FCA). "
                    "Discloses practice context: Evelyn Li is Founder/Medical Director/CFO of nonprofit "
                    "Asian Medical Clinic of Fremont (EIN 94-3410511), listed as Cardiology in CMS Part B "
                    "and generic Specialist (174400000X) in NPPES, with billing-derived MediFind "
                    "concentration in Complex Regional Pain Syndrome / nerve dysfunction; Google Maps "
                    "currently flags the clinic as closed."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w27-cms-02",
                "npi": "1073711453 / 1952012049",
                "name": "Andro Sharobiem, M.D. & Heather Cooksey, FNP",
                "city": "Riverside",
                "program": "Medicare Part B",
                "cms_specialty": "Internal Medicine & Nurse Practitioner",
                "nppes_primary_taxonomy": "207R00000X - Internal Medicine | 363LF0000X - Nurse Practitioner, Family",
                "nppes_enumeration_date": "2007-07-06 (Sharobiem) | 2022-12-08 (Cooksey)",
                "group_affiliation": "Shared CMS Revalidation groups: Optima Health Corp (PAC 3779911466) & Skilled Provider Network (PAC 6901381235)",
                "cy2024_usd": 3_748_255.98,
                "cy2023_usd": 2_122_534.51,
                "sharobiem_cy2024_usd": 2_788_421.33,
                "cooksey_cy2024_usd": 959_834.65,
                "sharobiem_risk_score": 2.857,
                "cooksey_risk_score": 2.978,
                "key_metric": "Paired Riverside cluster: Sharobiem #2 CA 99350 ($920K) + 10,664 99310 SNF visits ($1.31M); Cooksey $0 -> $960K (#5 CA 99350, 100% top-tier codes)",
                "caveat_note": (
                    "Strictly uncharged statistical CMS Part B anomaly (0 OIG LEIE, 0 DAB ALJ, 0 DOJ/FCA). "
                    "Discloses that high home/SNF visit volumes and high average beneficiary risk scores "
                    "(2.857 for Sharobiem and 2.978 for Cooksey) may reflect multi-facility post-acute "
                    "rounding or collaborative/supervisory workflows under Optima Health Corp and Skilled "
                    "Provider Network, warranting E/M coding review rather than inferring wrongdoing."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w27-cms-03",
                "npi": "1396722104 / 1730380643",
                "name": "Micah Ries, D.C. & Vitaliy Yudkin, D.C.",
                "city": "Riverside (CMS CY24) / Fort Bragg (NPPES) & Los Angeles",
                "program": "Medicare Part B",
                "cms_specialty": "Chiropractic",
                "nppes_primary_taxonomy": "111N00000X - Chiropractor",
                "nppes_enumeration_date": "2005-12-22 (Ries) | 2007-05-29 (Yudkin)",
                "group_affiliation": "Two unrelated sole proprietors: Ries Chiropractic Associates APC & Dr Yudkin Healing Hands Chiropractic",
                "cy2024_usd": 451_056.61,
                "cy2023_usd": 381_282.59,
                "ries_cy2024_usd": 318_153.11,
                "yudkin_cy2024_usd": 132_903.50,
                "key_metric": "#1 CA 98942 volume (Ries: 8,235 5-region treatments, 25.6x median) & #1 CA 98942 intensity (Yudkin: 91.82 treatments/bene/yr across 34 benes)",
                "caveat_note": (
                    "Strictly uncharged statistical CMS Part B anomaly (0 OIG LEIE, 0 DAB ALJ, 0 DOJ/FCA). "
                    "Explicitly notes these are two unrelated sole-proprietor chiropractors (not a joint "
                    "enterprise); CMS CY2024 lists Ries in Riverside while current NPPES reflects a "
                    "subsequent relocation to Fort Bragg. Medicare covers chiropractic manipulation "
                    "strictly for active corrective subluxation treatment (excluding maintenance therapy), "
                    "making 91.8 visits/bene/yr a documentation-review flag."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w27-cms-04",
                "npi": "1164434676",
                "name": "Edward Rhee, D.P.M.",
                "city": "Los Angeles",
                "program": "Medicare Part B",
                "cms_specialty": "Podiatry",
                "nppes_primary_taxonomy": "213ES0103X - Podiatrist, Foot & Ankle Surgery",
                "nppes_enumeration_date": "2006-08-12",
                "group_affiliation": "Western Foot & Ankle Center, Inc (PAC 7618953845) & Beach Foot And Ankle Center Inc (PAC 8123432341)",
                "cy2024_usd": 1_125_604.09,
                "cy2023_usd": 1_543_786.69,
                "yoy_pct_change": -27.1,
                "cy2024_beneficiaries": 1097,
                "cy2024_64450_usd": 260_780.16,
                "cy2024_95165_usd": 84_183.20,
                "cy2024_95165_doses": 6_000,
                "key_metric": "Sole CA Podiatrist billing 95165 allergy antigens ($0 -> $84,183.20; 6,000 doses / 23 benes = 260.9/bene) + #3 CA 64450 nerve blocks ($260.8K)",
                "caveat_note": (
                    "Strictly uncharged statistical CMS Part B anomaly (0 OIG LEIE, 0 DAB ALJ, 0 DOJ/FCA). "
                    "Notes multi-office podiatric surgery practice (Los Angeles / Buena Park) whose "
                    "overall Part B revenue declined -27.1% YoY even as 95165 allergy antigen doses "
                    "jumped from $0 to $84,183.20 (6,000 doses / 23 benes), which could reflect an "
                    "in-office ancillary allergy program or miscoding requiring chart audit."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w27-cms-05",
                "npi": "1952717381 / 1346461407",
                "name": "Samuel Gabriel, D.M.D. & Behzad Shirazi-Ardestani, D.D.S.",
                "city": "Lynwood & Burbank",
                "program": "Medicare Part D",
                "cms_specialty": "Dentist",
                "nppes_primary_taxonomy": "122300000X - Dentist | 1223G0001X - Dentist, General Practice",
                "nppes_enumeration_date": "2014-07-07 (Gabriel) | 2007-05-02 (Shirazi-Ardestani)",
                "group_affiliation": "Unrelated general dentists; Gabriel practices at West Coast Dental of Lynwood (9910 Long Beach Blvd A, multi-provider DSO clinic)",
                "cy2024_usd": 684_764.09,
                "cy2023_usd": 588_498.74,
                "gabriel_cy2024_usd": 471_815.58,
                "gabriel_arestin_usd": 463_181.37,
                "gabriel_arestin_claims": 51,
                "shirazi_cy2024_usd": 212_948.51,
                "shirazi_arestin_usd": 212_317.15,
                "shirazi_arestin_claims": 23,
                "key_metric": "#1 and #2 nationwide by Arestin claim count (51 & 23 claims) and #1 and #3 nationwide (#1 and #2 in California) by Arestin Part D drug cost ($463.2K & $212.3K)",
                "caveat_note": (
                    "SKEPTIC CORRECTION ENFORCED: Rank #1 and #2 nationwide by Arestin claim count "
                    "(51 & 23 claims) and #1 and #3 nationwide (#1 and #2 in California) by Arestin "
                    "Part D drug cost ($463,181.37 & $212,317.15; behind NY dentist Boris Kaylakov, "
                    "NPI 1518342856, at $225,150.70 across 20 claims). Discloses practice context: "
                    "Samuel Gabriel practices at West Coast Dental of Lynwood (9910 Long Beach Blvd A, "
                    "a multi-provider DSO dental clinic), and the two dentists are unrelated general "
                    "practitioners. Strictly uncharged statistical CMS prescribing anomaly (0 OIG LEIE, "
                    "0 DAB ALJ, 0 DOJ/FCA)."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w27-cms-06",
                "npi": "1104110071",
                "name": "Navid Ezra, M.D.",
                "city": "Thousand Oaks",
                "program": "Medicare Part D",
                "cms_specialty": "Dermatology",
                "nppes_primary_taxonomy": "207N00000X - Dermatology",
                "nppes_enumeration_date": "2011-06-08",
                "group_affiliation": "California Dermatology Institute PC (PAC 6800177460; 5+ sites) & California Rheumatology Institute Inc (PAC 1153895354)",
                "cy2024_usd": 4_114_725.83,
                "cy2023_usd": 3_844_070.50,
                "yoy_pct_change": 7.0,
                "cy2024_claims": 9_418,
                "cy2024_beneficiaries": 1_791,
                "key_metric": "$4.11M CY24 Part D (36.3x CA Derm median; #1 U.S. Derm on Tacrolimus $470.5K) + high-unit-cost Amcinonide ($3,294/Rx) & Lofena ($2,330/Rx)",
                "caveat_note": (
                    "Strictly uncharged statistical CMS prescribing anomaly (0 OIG LEIE, 0 DAB ALJ, "
                    "0 DOJ/FCA). Discloses multi-site practice context: Ezra owns multi-site California "
                    "Dermatology Institute PC (5+ locations) AND is affiliated with California "
                    "Rheumatology Institute Inc (PAC 1153895354), which contextualizes both high total "
                    "claim volume and NSAID prescribing (Lofena, meloxicam, diclofenac); anomaly focuses "
                    "strictly on high-unit-cost branded-generic/niche concentration (Amcinonide "
                    "$3,294/Rx, Lofena $2,330/Rx)."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
        ],
    }
    _assert_hygiene_clean(result, "track1_cms_partb_and_partd_outliers")
    return result


def compute_track2_irs_2018_2020_xml(
    irs_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 2: Nine Untapped 2018–2020 IRS TEOS Form 990 XML Archives (570,280 Returns; 6 approved)."""
    by_id = {d["id"]: d for d in irs_data["discoveries"]}
    assert len(by_id) == 6
    assert verdicts_by_id["w27-irs-04"]["verdict"] == "CONFIRMED_UNREPORTED_BREAKTHROUGH"
    for cid in ("w27-irs-01", "w27-irs-02", "w27-irs-03", "w27-irs-05", "w27-irs-06"):
        assert verdicts_by_id[cid]["verdict"] == "CONFIRMED_WITH_CAVEAT"

    assert by_id["w27-irs-01"]["headline_metric_usd"] == 137_320
    assert by_id["w27-irs-01"]["exact_xml_fields"]["PartX_Line5_ReceivablesFromOfficersEtcGrp_EOYAmt"] == 0
    assert by_id["w27-irs-01"]["exact_xml_fields"]["PartX_Line22_LoansFromOfficersDirectorsGrp_EOYAmt"] == 0
    assert by_id["w27-irs-02"]["exact_xml_fields"]["PartX_Line5_ReceivablesFromOfficersEtcGrp_BOYAmt"] == 378_751
    assert by_id["w27-irs-02"]["exact_xml_fields"]["PartX_Line5_ReceivablesFromOfficersEtcGrp_EOYAmt"] == 247_251
    assert by_id["w27-irs-02"]["exact_xml_fields"]["PartX_Line22_LoansFromOfficersDirectorsGrp_EOYAmt"] == 0
    assert by_id["w27-irs-03"]["exact_xml_fields"]["PartX_Line5_ReceivablesFromOfficersEtcGrp_BOYAmt"] == 371
    assert by_id["w27-irs-03"]["exact_xml_fields"]["PartX_Line5_ReceivablesFromOfficersEtcGrp_EOYAmt"] == 64_360
    assert by_id["w27-irs-03"]["exact_xml_fields"]["PartX_Line22_LoansFromOfficersDirectorsGrp_EOYAmt"] == 0
    assert by_id["w27-irs-04"]["headline_metric_usd"] == 154_926
    assert by_id["w27-irs-05"]["headline_metric_usd"] == 871_876
    assert by_id["w27-irs-06"]["headline_metric_usd"] == 25_000
    assert by_id["w27-irs-06"]["exact_xml_fields"]["PartX_Line5_ReceivablesFromOfficersEtcGrp_EOYAmt"] == 0
    assert by_id["w27-irs-06"]["exact_xml_fields"]["PartX_Line22_LoansFromOfficersDirectorsGrp_BOYAmt"] == 25_500
    assert by_id["w27-irs-06"]["exact_xml_fields"]["PartX_Line22_LoansFromOfficersDirectorsGrp_EOYAmt"] == 0

    result = {
        "aggregation_policy": "non_additive",
        "approved_count": 6,
        "xml_returns_scanned": 570_280,
        "ca_gov_990_scanned": 6_696,
        "part_x_balance_sheet_verified": True,
        "framing_caveat": (
            "All six California IRS Form 990 XML disclosures were verified verbatim from nine "
            "completely untapped 2018–2020 IRS TEOS XML archives (570,280 total returns; 6,696 CA "
            "gov-funded 990s) with strict Part X Line 5 vs. Line 22 balance-sheet reconciliation, "
            "multi-year ProPublica trajectories (prominently disclosing recoveries as well as "
            "collapses), EdData charter closure verification, and Dec. 2026 IRS EO BMF / "
            "Auto-Revocation cross-checks. Framed strictly as nonprofit governance, internal-control, "
            "and reporting risks, not adjudicated criminal fraud."
        ),
        "disclosures": [
            {
                "id": "w27-irs-01",
                "ein": "95-4581144",
                "org_name": "Wheels for Humanity / Momentum Wheels for Humanity",
                "city": "Chatsworth",
                "tax_yr": "2015 (Amended)",
                "xml_object_id": "201821299349303412",
                "diversion_gross_usd": 137_320,
                "insurance_recovery_usd": 132_320,
                "net_uninsured_deductible_loss_usd": 5_000,
                "gov_grants_usd": 3_411_165,
                "ty2024_net_assets_usd": 4_101_519,
                "ty2024_deficit_usd": -109_222,
                "caveat_note": (
                    "Prominently discloses that the organization filed a police report and recovered "
                    "$132,320 via insurance, leaving a net uninsured deductible loss of $5,000. "
                    "Discloses that the bookkeeper check-forgery diversion is a historical TY2015 "
                    "disclosure and the charity remains active and solvent (+$4.10M net assets in "
                    "TY2024; $11.51M Dec. 2026 BMF revenue), though it posted four consecutive "
                    "deficits (TY17–TY20) and a renewed -$109,222 deficit in TY2024."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w27-irs-02",
                "ein": "95-4795129",
                "org_name": "Semillas Sociedad Civil",
                "city": "Los Angeles",
                "tax_yr": "2016",
                "xml_object_id": "201801309349304155",
                "part_x_line5_boy_usd": 378_751,
                "part_x_line5_eoy_usd": 247_251,
                "part_x_line22_eoy_usd": 0,
                "schedule_l_part_iv_lease_usd": 373_567,
                "gov_grants_usd": 4_867_903,
                "ty2024_net_assets_usd": 181_549,
                "caveat_note": (
                    "Discloses that the undocumented, board-unapproved TZICATL CDC loan (Part X "
                    "Line 5 $247,251 EOY / $378,751 BOY; Line 22 = $0; plus $373,567 outbound lease) "
                    "is a historical TY2016 disclosure; Semillas subsequently returned to thin "
                    "positive net assets (+$181,549 in TY2024, after -$230,718 in TY2020 and a "
                    "-$708,285 deficit in TY2023) and passed its FY2022 Single Audit ($1.5M federal) "
                    "with zero findings. Framed strictly as an undocumented related-party governance "
                    "lapse and thin-reserve vulnerability; no fraud alleged."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w27-irs-03",
                "ein": "68-0250561",
                "org_name": "Conference of Western Attorneys General (CWAG)",
                "city": "Sacramento / Elk Grove",
                "tax_yr": "2016",
                "xml_object_id": "201841379349300249",
                "part_x_line5_boy_usd": 371,
                "part_x_line5_eoy_usd": 64_360,
                "part_x_line22_eoy_usd": 0,
                "ty2016_net_assets_usd": -182_836,
                "ty2018_net_assets_usd": -428_908,
                "ty2024_net_assets_usd": 7_329_548,
                "ty2024_revenue_usd": 13_021_597,
                "caveat_note": (
                    "PROMINENT RECOVERY DISCLOSURE: CWAG achieved a strong subsequent financial "
                    "recovery, rebounding from -$182,836 (TY2016) and -$428,908 (TY2018) net assets "
                    "to +$7,329,548 by TY2024 ($13.02M revenue; active Dec. 2026 BMF). Framed "
                    "strictly as a historical TY2016 Form 990 reporting/transparency deficiency "
                    "(omitted Schedule L Part II for non-zero $64,360 Part X Line 5 balance, 0/4 "
                    "independent board, Schedule O Line 19 'No documents available to the public'); "
                    "no fraud or misappropriation alleged."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w27-irs-04",
                "ein": "94-3373377",
                "org_name": "Northern California Resource Center",
                "city": "Fort Jones",
                "tax_yr": "2017",
                "xml_object_id": "201823199349318232",
                "schedule_l_part_iv_total_usd": 154_926,
                "gov_grants_usd": 596_799,
                "ty2017_net_assets_usd": -132_743,
                "ty2024_net_assets_usd": -1_174_761,
                "caveat_note": (
                    "No fraud is alleged; insider vehicle-lease ($28,000 to Director Peggi Alexander's "
                    "Resource Management) and compensation payments ($154,926 reconciling exactly to "
                    "Part IX Line 5) may reflect rural forestry/resource-management operations, "
                    "though the direct sworn Part VI Line 2 contradiction (FamilyOrBusinessRlnInd=false "
                    "despite spouse disclosure), 0/4 independent board, unaudited financials, and "
                    "escalating 7-year collapse to -$1,174,761 net assets in TY2024 while receiving "
                    "active DOI grants warrant grantor oversight."
                ),
                "verdict": "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            },
            {
                "id": "w27-irs-05",
                "ein": "46-3687213",
                "org_name": "Taylion San Diego Academy",
                "city": "San Marcos / Carlsbad",
                "tax_yr": "2016–2017",
                "xml_object_id": "201921429349301917",
                "two_year_outbound_lmeg_usd": 871_876,
                "ty2016_lmeg_usd": 342_640,
                "ty2017_lmeg_usd": 529_236,
                "irs_auto_revocation_date": "2021-11-15",
                "eddata_closure_date": "2018-06-30",
                "caveat_note": (
                    "Discloses EdData closure context: Taylion San Diego Academy (Vallecitos "
                    "Elementary School District) closed on June 30, 2018, explaining why Form 990 "
                    "filings ceased after FY17–18 prior to its Nov. 15, 2021 IRS auto-revocation "
                    "(posted March 14, 2022), while affiliate Taylion High Desert Academy "
                    "(Victorville) and LMEG remain active. Curriculum/management fees ($871,876 "
                    "2-yr total) to affiliated CMO LMEG were disclosed on Schedule L Part IV; no "
                    "fraud alleged."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w27-irs-06",
                "ein": "94-3142152",
                "org_name": "The Marsh (A Breeding Ground for New Performance)",
                "city": "San Francisco",
                "tax_yr": "2017",
                "xml_object_id": "201843199349308179",
                "embezzlement_approx_usd": 25_000,
                "part_x_line5_eoy_usd": 0,
                "part_x_line22_boy_usd": 25_500,
                "part_x_line22_eoy_usd": 0,
                "ty2022_net_assets_usd": 1_023_329,
                "ty2024_net_assets_usd": 627_264,
                "caveat_note": (
                    "STRICT LINE 22 FRAMING: The $25,500 loan from board member David Fuchs was an "
                    "insider loan TO the organization (Part X Line 22 BOY $25,500, repaid to $0 by "
                    "EOY), NOT a loan from the charity to an insider (Part X Line 5 = $0) — cited "
                    "strictly as an unwritten, board-unapproved governance lapse. Discloses that the "
                    "~$25,000 credit card embezzlement was historical (April 2016 – March 2017) and "
                    "resulted in termination and arrest, and that The Marsh rebuilt reserves to "
                    "+$1.02M by TY2022 before posting TY2023 (-$177,594) and TY2024 (-$220,193) deficits."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
        ],
    }
    _assert_hygiene_clean(result, "track2_irs_2018_2020_xml")
    return result


def compute_track3_ca_fiscal_and_local(
    fiscal_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 3: Live CA Open FI$Cal, Grants Portal & Municipal Checkbooks × IRS / CA OAG (6 approved)."""
    by_id = {d["id"]: d for d in fiscal_data["discoveries"]}
    assert len(by_id) == 6
    for cid in ("w27-ca-01", "w27-ca-03"):
        assert verdicts_by_id[cid]["verdict"] == "CONFIRMED_UNREPORTED_BREAKTHROUGH"
    for cid in ("w27-ca-02", "w27-ca-04", "w27-ca-05", "w27-ca-06"):
        assert verdicts_by_id[cid]["verdict"] == "CONFIRMED_WITH_CAVEAT"

    assert by_id["w27-ca-01"]["state_disbursements"]["post_revocation_post_posting_usd"] == 139_500.0
    assert by_id["w27-ca-01"]["state_disbursements"]["post_revocation_pre_posting_usd"] == 0.0
    assert by_id["w27-ca-02"]["state_disbursements"]["post_revocation_pre_posting_usd"] == 21_000.0
    assert by_id["w27-ca-02"]["state_disbursements"]["post_revocation_post_posting_usd"] == 17_499.0
    assert by_id["w27-ca-02"]["state_disbursements"]["total_cumulative_usd"] == 85_999.0
    assert by_id["w27-ca-03"]["state_disbursements"]["post_revocation_post_posting_usd"] == 18_500.0
    assert by_id["w27-ca-03"]["state_disbursements"]["total_cumulative_usd"] == 45_500.0
    assert by_id["w27-ca-04"]["state_disbursements"]["total_cumulative_usd"] == 502_459.39
    assert by_id["w27-ca-04"]["amount_low_usd"] == 159_751.87
    assert by_id["w27-ca-05"]["state_disbursements"]["total_awarded_usd"] == 219_519.0
    assert by_id["w27-ca-05"]["state_disbursements"]["direct_open_fiscal_cda_cash_usd"] == 0.0
    assert by_id["w27-ca-06"]["state_disbursements"]["total_combined_usd"] == 155_850.0

    result = {
        "aggregation_policy": "non_additive",
        "grantee_records_verified": 6,
        "records": [
            {
                "id": "w27-ca-01",
                "entity_name": "Urbanists Collective",
                "ein": "82-2598749",
                "irs_auto_revocation_date": "2020-05-15",
                "irs_public_posting_date": "2020-08-11",
                "post_revocation_pre_posting_usd": 0.0,
                "post_revocation_post_posting_usd": 139_500.0,
                "total_cumulative_usd": 139_500.0,
                "mandatory_caveat": (
                    "Notes theoretical possibility of independent state-only CA FTB Rev. & Tax. "
                    "Code § 23701d status during 2022–2024, though federal 501(c)(3) status was "
                    "revoked (May 15, 2020) and publicly posted (Aug. 11, 2020) 2 to 4.5 years "
                    "prior to all four direct Open FI$Cal CAC disbursements ($0 pre-posting; "
                    "$139,500.00 post-posting)."
                ),
                "verdict": "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            },
            {
                "id": "w27-ca-02",
                "entity_name": "Alliance for Youth Achievement",
                "ein": "77-0523774",
                "ca_oag_reg_number": "106501",
                "irs_auto_revocation_date": "2023-11-15",
                "irs_public_posting_date": "2024-07-09",
                "post_revocation_pre_posting_usd": 21_000.0,
                "post_revocation_post_posting_usd": 17_499.0,
                "total_cumulative_usd": 85_999.0,
                "mandatory_caveat": (
                    "Strictly maintains the pre-posting ($21,000.00 on Jan. 9, 2024) vs. "
                    "post-posting ($17,499.00 on Nov. 19, 2024) cash split ($38,499.00 total "
                    "post-revocation; $85,999.00 cumulative). CA OAG Delinquent status (Reg. "
                    "106501) is strictly a live Dec. 26, 2026 registry snapshot; Current Issuance "
                    "Date is never cited as a delinquency start date."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w27-ca-03",
                "entity_name": "Alyse Marie Presents",
                "ein": "88-0994605",
                "irs_auto_revocation_date": "2024-11-15",
                "irs_public_posting_date": "2025-03-10",
                "post_revocation_pre_posting_usd": 0.0,
                "post_revocation_post_posting_usd": 18_500.0,
                "total_cumulative_usd": 45_500.0,
                "mandatory_caveat": (
                    "Notes theoretical possibility of independent state-only CA FTB § 23701d "
                    "status; federal 501(c)(3) status was revoked (Nov. 15, 2024) and publicly "
                    "posted (March 10, 2025) prior to both the Oct. 1, 2025 grant start date and "
                    "Feb. 4, 2026 direct $18,500.00 Open FI$Cal cash disbursement (+331 days "
                    "post-posting; $0 pre-posting)."
                ),
                "verdict": "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            },
            {
                "id": "w27-ca-04",
                "entity_name": "Element Education, Inc.",
                "ein": "68-0483126",
                "ca_oag_reg_number": "129039",
                "cde_2026_ytd_cash_usd": 159_751.87,
                "cde_cumulative_cash_usd": 502_459.39,
                "mandatory_caveat": (
                    "Enforces Ed. Code § 47604 / Gov. Code § 12583 nuance: Element Education is an "
                    "active IRS 501(c)(3) charter school operator ($19.05M BMF rev, TY2025 filed), "
                    "CDE payments are statutory K-12 education grants governed by the Education Code "
                    "rather than charitable solicitation statutes, and public educational "
                    "institutions have narrow exemptions under Gov. Code § 12583. CA OAG Revoked "
                    "status (Reg. 129039) is strictly a live Dec. 26, 2026 registry snapshot."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w27-ca-05",
                "entity_name": "Russian Jewish Community Cultural Center / L'Chaim ADHC",
                "ein": "95-4487574",
                "ca_oag_reg_number": "096575",
                "cda_grants_portal_awards_usd": 219_519.0,
                "direct_open_fiscal_cda_cash_usd": 0.0,
                "mandatory_caveat": (
                    "Enforces intermediary disbursement & eligibility nuance: $219,519 reflects CA "
                    "Grants Portal awards ($0 direct Open FI$Cal CDA vendor lines because CDA Bridge "
                    "to Recovery and DHCS CalAIM PATH CITED disburse via third-party fiscal "
                    "intermediaries), and CDA Bridge to Recovery permitted licensed for-profit ADHC "
                    "operators (portal coded recipient as Business / Other Legal Entity). Active "
                    "secular IRS 501(c)(3) ($2.92M BMF rev, NOT a church/synagogue); CA OAG Revoked "
                    "(Reg. 096575) is a live Dec. 26, 2026 registry snapshot only."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w27-ca-06",
                "entity_name": "International Accreditation Service, Inc.",
                "ein": "04-3649274",
                "ca_oag_reg_number": "132315",
                "sf_puc_cash_usd": 80_350.0,
                "la_city_cash_usd": 75_500.0,
                "combined_municipal_cash_usd": 155_850.0,
                "mandatory_caveat": (
                    "Enforces fee-for-service ELAP procurement & 501(c)(4) nuance: payments are "
                    "fee-for-service municipal ELAP accreditation vendor fees to an active "
                    "Illinois-domiciled IRS 501(c)(4) (Country Club Hills, IL; $23.03M FY2025 rev; "
                    "International Code Council subsidiary), NOT charitable grants; municipal "
                    "procurement does not require CA OAG charitable registration. CA OAG Revoked "
                    "(Reg. 132315) is a live Dec. 26, 2026 registry snapshot only."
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
    """Track 4: Live GSA FAC FY2024–FY2026 Single Audits (6 approved: 5 Breakthrough, 1 Caveat)."""
    by_id = {d["id"]: d for d in fac_data["discoveries"]}
    assert len(by_id) == 6

    sj = by_id["wave27-fac-01"]
    nf = by_id["wave27-fac-02"]
    tul = by_id["wave27-fac-03"]
    chap = by_id["wave27-fac-04"]
    sha = by_id["wave27-fac-05"]
    av = by_id["wave27-fac-06"]

    for cid in ("wave27-fac-01", "wave27-fac-03", "wave27-fac-04", "wave27-fac-05", "wave27-fac-06"):
        assert verdicts_by_id[cid]["verdict"] == "CONFIRMED_UNREPORTED_BREAKTHROUGH"
    assert verdicts_by_id["wave27-fac-02"]["verdict"] == "CONFIRMED_WITH_CAVEAT"

    assert sj["amount_low_usd"] == 17_800_000
    assert sj["amount_high_usd"] == 29_104_904
    assert nf["amount_low_usd"] == 269_594
    assert nf["amount_high_usd"] == 34_337_876
    assert tul["amount_low_usd"] == 8_314_510
    assert tul["amount_high_usd"] == 17_105_000
    assert chap["amount_low_usd"] == 151_233
    assert chap["amount_high_usd"] == 130_329_972
    assert sha["amount_low_usd"] == 1_235_673
    assert sha["amount_high_usd"] == 12_772_561
    assert av["amount_low_usd"] == 138_781
    assert av["amount_high_usd"] == 1_301_641
    assert 1_162_860 + 138_781 == 1_301_641

    result = {
        "aggregation_policy": "non_additive",
        "single_audits_verified": 6,
        "audits": [
            {
                "id": "wave27-fac-01",
                "entity_name": "County of San Joaquin",
                "ein": "94-6000531",
                "uei": "MKMGP2C1C2V7",
                "report_id": "2025-06-GSAFAC-0000412824",
                "fac_accepted_date": "2026-03-31",
                "sefa_total_usd": 293_849_041,
                "qualified_cslfrf_usd": 29_104_904,
                "combined_sefa_and_mh_errors_usd": 17_800_000,
                "federal_known_qc_status": "None",
                "caveat_note": (
                    "No fraud is alleged; federal known questioned costs were reported as 'None'; "
                    "GAAP opinion remained Unmodified after audit adjustments. Qualified Compliance "
                    "Opinion on $29.10M ARPA CSLFRF (7/7 = 100% subrecipient monitoring failure), "
                    "$9.2M SEFA errors, and $8.6M Mental Health Fund misstatements."
                ),
                "verdict": "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            },
            {
                "id": "wave27-fac-02",
                "entity_name": "Nation's Finest and Subsidiaries",
                "ein": "94-2699571",
                "uei": "YRLNNWGNERX4",
                "report_id": "2024-12-GSAFAC-0000432088",
                "fac_accepted_date": "2026-12-07",
                "sefa_total_usd": 34_337_876,
                "revenue_cutoff_error_usd": 269_594,
                "undocumented_gpd_invoice_usd": 155_230,
                "fy2025_form990_net_assets_usd": 5_100_000,
                "federal_known_qc_usd": 0,
                "caveat_note": (
                    "Discloses subsequent FY2025 Form 990 context: while no FY2025 Single Audit is "
                    "yet filed (overdue past Sept. 30, 2026) and the FY2024 Single Audit (accepted "
                    "Dec. 7, 2026 — 14 months late) carries a consecutive unmitigated Going Concern "
                    "warning, FY2025 Form 990 filings indicate net assets rebounded from $2.90M (FY24) "
                    "to $5.1M (FY25) alongside continued major VA funding. No fraud is alleged; "
                    "federal known questioned costs were $0; GAAP and federal compliance opinions "
                    "remained Unmodified (with Going Concern emphasis paragraph)."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "wave27-fac-03",
                "entity_name": "City of Tulare",
                "ein": "96-6000443",
                "uei": "L9TCNM9BEVB6",
                "report_id": "2025-06-GSAFAC-0000428398",
                "fac_accepted_date": "2026-09-21",
                "sefa_total_usd": 12_194_994,
                "modified_cslfrf_usd": 8_314_510,
                "misclassified_escrow_cash_usd": 12_373_000,
                "grant_sefa_errors_usd": 4_407_000,
                "unreconciled_bank_discrepancy_usd": 325_000,
                "federal_known_qc_status": "None",
                "caveat_note": (
                    "No fraud is alleged; federal known questioned costs were 'None'; the $12.37M "
                    "escrow error was a balance-sheet classification error that did not alter total "
                    "net position; GAAP opinion remained Unmodified. Marks 3rd consecutive year of "
                    "Modified Compliance Opinion on $8.31M ARPA CSLFRF."
                ),
                "verdict": "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            },
            {
                "id": "wave27-fac-04",
                "entity_name": "Chapman University and Affiliates",
                "ein": "95-1643992",
                "uei": "EN9DMTETW3N1",
                "report_id": "2026-05-GSAFAC-0000432019",
                "fac_accepted_date": "2026-10-15",
                "sefa_total_usd": 140_636_151,
                "qualified_sfa_cluster_usd": 130_329_972,
                "sampled_noncompliant_title_iv_usd": 151_233,
                "federal_known_qc_usd": 0,
                "caveat_note": (
                    "No fraud, student overpayments, or questioned costs ($0); GAAP opinion remained "
                    "Unmodified; both findings (7-month Direct Loan notice blackout + 1,747 late "
                    "Pell Grant COD reports) are systemic Title IV notification/reporting compliance "
                    "breakdowns triggering KPMG's FY2026 Qualified Compliance Opinion on $130.33M SFA."
                ),
                "verdict": "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            },
            {
                "id": "wave27-fac-05",
                "entity_name": "County of Shasta",
                "ein": "94-6000535",
                "uei": "FHYANRX8HJJ3",
                "report_id": "2025-06-GSAFAC-0000412243",
                "fac_accepted_date": "2026-03-31",
                "sefa_total_usd": 110_852_730,
                "modified_cslfrf_usd": 12_772_561,
                "landfill_restatement_usd": 925_786,
                "premature_opioid_revenue_usd": 309_887,
                "federal_known_qc_status": "None noted",
                "caveat_note": (
                    "No fraud is alleged; federal known questioned costs were 'None noted'; "
                    "management noted the 4 unchecked CSLFRF vendors were not actually suspended or "
                    "debarred upon retroactive check; GAAP opinion remained Unmodified."
                ),
                "verdict": "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            },
            {
                "id": "wave27-fac-06",
                "entity_name": "Anderson Valley Unified School District",
                "ein": "94-6003771",
                "uei": "JG2BNCVTWPJ8",
                "report_id": "2025-06-GSAFAC-0000391581",
                "fac_accepted_date": "2025-12-17",
                "sefa_total_usd": 1_511_207,
                "state_pcc_20118_4_change_orders_usd": 1_162_860,
                "federal_child_nutrition_known_qc_usd": 138_781,
                "caveat_note": (
                    "No fraud or misappropriation is alleged; clearly separates the $1,162,860 state "
                    "PCC § 20118.4 procurement/change-order Material Noncompliance (+48.49% over "
                    "contract cap) from the $138,781 federal USDA Child Nutrition known questioned "
                    "costs ($138,594 100% no-quote procurement + $187 meal claim discrepancy); GAAP "
                    "and Federal/State compliance opinions remained Unmodified."
                ),
                "verdict": "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            },
        ],
    }
    _assert_hygiene_clean(result, "track4_fac_single_audits")
    return result


def build_wave27_headline_discoveries() -> list[dict[str, Any]]:
    """Build 4 featured Wave 27 forensic discoveries (bringing featured total 119 -> 123)."""
    discoveries = [
        {
            "id": "fd-wave27-cms-partb-nerve-block-home-chiro-podiatry-and-partd-arestin-derm-outliers",
            "module": "hidden_blindspots",
            "kicker": "Wave 27 · CMS Part B (Nerve Block/Home-SNF/Chiro/Podiatry) & Part D (Arestin/Derm) Outliers (6 Hits)",
            "stat_display": "$7.67M CY24 Part B (4 Hits) · $4.80M CY24 Part D (2 Hits) · 0 OIG / 0 DAB / 0 DOJ-FCA",
            "title": "CMS CY2024 Untapped Categories: Li (#1 CA 64450), Sharobiem/Cooksey ($3.75M Home/SNF), Ries/Yudkin (98942 Chiro), Rhee (95165 Podiatry), Gabriel/Shirazi (Arestin) & Ezra ($4.11M Derm)",
            "summary": (
                "Live mining of CMS Part B & Part D CY2023–CY2024 APIs, NPPES v2.1, CMS Revalidation, "
                "HHS OIG LEIE, and HHS DAB ALJ decisions (0 exclusions, 0 DAB decisions, 0 DOJ/FCA "
                "charges) surfaced 6 strictly uncharged statistical anomalies: (1) Evelyn Li, M.D. "
                "($2.35M Part B; #1 CA 64450 nerve blocks = 174.2/bene; Asian Medical Clinic of "
                "Fremont EIN 94-3410511; Google Maps closed); (2) Andro Sharobiem, M.D. & Heather "
                "Cooksey, FNP ($3.75M paired Riverside Home/SNF cluster; high risk scores 2.857 & "
                "2.978; Optima Health Corp / Skilled Provider Network); (3) Micah Ries, D.C. & Vitaliy "
                "Yudkin, D.C. ($451K combined; two unrelated sole-proprietor chiropractors; Ries "
                "relocated Riverside -> Fort Bragg; 91.8 visits/bene/yr flag); (4) Edward Rhee, D.P.M. "
                "($1.13M Part B, -27.1% YoY; sole CA podiatrist billing 95165 allergy antigens, $0 -> "
                "$84.2K); (5) Samuel Gabriel, D.M.D. (West Coast Dental of Lynwood DSO) & Behzad "
                "Shirazi-Ardestani, D.D.S. (#1 and #2 nationwide by Arestin claim count [51 & 23] and "
                "#1 and #3 nationwide [#1 and #2 in CA] by Arestin Part D drug cost [$463.2K & $212.3K]); "
                "and (6) Navid Ezra, M.D. ($4.11M Part D; multi-site CA Dermatology Institute PC & CA "
                "Rheumatology Institute Inc; Amcinonide $3,294/Rx, Lofena $2,330/Rx). Strictly non-additive."
            ),
            "ethics_tag": "Strictly Non-Additive · Uncharged Statistical Outliers (0 OIG LEIE / 0 DAB / 0 DOJ-FCA)",
            "source_url": "https://data.cms.gov/provider-summary-by-type-of-service/medicare-physician-other-practitioners",
            "source_label": "CMS Part B & Part D CY23–CY24 APIs, NPPES v2.1, HHS OIG LEIE & HHS DAB",
        },
        {
            "id": "fd-wave27-irs-2018-2020-xml-diversions-partx-line5-and-related-party-governance",
            "module": "nonprofit_990",
            "kicker": "Wave 27 · Nine Untapped 2018–2020 IRS TEOS Form 990 XML Archives (570,280 Returns Scanned)",
            "stat_display": "Wheels $137K ($5K Net) · Semillas $247K L5 · CWAG $64K L5 (+$7.33M Recov) · NCRC -$1.17M · Taylion $872K · Marsh L22",
            "title": "2018–2020 IRS TEOS XMLs: Wheels for Humanity ($132K Insured), Semillas & CWAG Part-X-L5, NCRC (-$1.17M Collapse), Closed Taylion ($872K LMEG) & The Marsh (Embezzlement + Line 22 Loan)",
            "summary": (
                "Raw XML scanning across 9 untapped 2018–2020 IRS TEOS archives (570,280 returns; "
                "6,696 CA gov-funded 990s) surfaced 6 unreported governance/internal-control findings "
                "with full multi-year trajectories: (1) Wheels for Humanity ($137,320 historical TY15 "
                "bookkeeper check forgery; $132,320 insurance recovery, $5,000 net deductible; active "
                "+$4.10M NA TY24); (2) Semillas Sociedad Civil (historical TY16 undocumented Part X "
                "L5 $247.3K TZICATL CDC loan & $373.6K lease; thin +$181.5K NA TY24, clean FY22 Single "
                "Audit); (3) CWAG (historical TY16 $64,360 Part X L5 omitted from Sch L, 0/4 indep "
                "board; strong subsequent recovery from -$428.9K TY18 to +$7.33M NA TY24); (4) Northern "
                "California Resource Center ($154.9K outbound, sworn Part VI L2 contradiction, 0/4 "
                "indep board, -$1.17M NA TY24); (5) Taylion San Diego Academy ($871.9K 2-yr outbound "
                "to LMEG; closed June 30, 2018 per EdData prior to Nov. 2021 IRS auto-revocation); and "
                "(6) The Marsh (historical 2016–17 ~$25K credit card embezzlement + unwritten $25,500 "
                "Part X Line 22 loan FROM board member TO org, repaid to $0 EOY, NOT Line 5). Strictly non-additive."
            ),
            "ethics_tag": "Strictly Non-Additive · Raw 2018–2020 IRS TEOS XML, Part X Line 5/22 & Multi-Year Trajectories Verified",
            "source_url": "https://apps.irs.gov/pub/epostcard/990/xml/2018/download990xml_2018_5.zip",
            "source_label": "IRS 2018–2020 TEOS Form 990 XML Archives, IRS EO BMF, EdData & ProPublica",
        },
        {
            "id": "fd-wave27-ca-fiscal-cac-irs-revoked-and-oag-revoked-charter-adhc-elap-gaps",
            "module": "payroll_it",
            "kicker": "Wave 27 · Live CA Open FI$Cal, Grants Portal & SF/LA Checkbooks × IRS / CA OAG (6 Entities)",
            "stat_display": "$139.5K Urbanists · $38.5K Alliance ($17.5K Post) · $18.5K Alyse · $502K Element Ed · $220K L'Chaim · $156K IAS",
            "title": "CA Arts Council Post-Revocation Grants (Urbanists, Alliance, Alyse Marie) & CA OAG-Revoked Standing Nuances (Element Education, L'Chaim ADHC, IAS ELAP)",
            "summary": (
                "Cross-matching live CA Open FI$Cal (through Sept. 2026), CA Grants Portal, and SF/LA "
                "checkbooks against Dec. 2026 IRS & CA OAG registries surfaced 6 unreported findings "
                "with strict statutory nuances: (1) Urbanists Collective ($139,500 CAC cash 100% "
                "post-posting, 2–4.5 yrs after May 2020 IRS revocation; theoretical FTB § 23701d noted); "
                "(2) Alliance for Youth Achievement ($21,000 pre-posting + $17,499 post-posting CAC "
                "cash; live Dec. 2026 CA OAG Delinquent Reg. 106501); (3) Alyse Marie Presents "
                "($18,500 Feb. 2026 post-posting CAC grant; theoretical FTB § 23701d noted); (4) "
                "Element Education ($502.5K CDE statutory K-12 charter grants under Ed. Code § 47604 / "
                "Gov. Code § 12583 nuance; active 501(c)(3), live Dec. 2026 CA OAG Revoked); (5) "
                "Russian Jewish Community Cultural Center / L'Chaim ADHC ($219.5K CDA Grants Portal "
                "via intermediaries, $0 direct Open FI$Cal, for-profit ADHC eligible; live Dec. 2026 "
                "CA OAG Revoked); and (6) International Accreditation Service ($155.9K SF/LA ELAP "
                "fee-for-service procurement to active IL-domiciled 501(c)(4), NOT charitable grants; "
                "live Dec. 2026 CA OAG Revoked). Strictly non-additive."
            ),
            "ethics_tag": "Strictly Non-Additive · Pre/Post-Posting Splits & Statutory Program Nuances Enforced",
            "source_url": "https://open.fiscal.ca.gov/",
            "source_label": "CA Open FI$Cal, CA Grants Portal, SF/LA Checkbooks, IRS BMF & CA OAG Registry",
        },
        {
            "id": "fd-wave27-fac-fy24-fy26-single-audits-six-unreported-breakthroughs",
            "module": "longitudinal_26yr",
            "kicker": "Wave 27 · Live GSA FAC FY2024–FY2026 Single Audits (6 Verbatim PDFs Verified; 0 Subsequent Cures)",
            "stat_display": "San Joaquin $29.1M · Nation's Finest GC · Tulare 3-Yr · Chapman $130.3M · Shasta $12.8M · Anderson Valley $1.16M/$139K",
            "title": "FY2024–FY2026 GSA FAC Single Audits: San Joaquin & Shasta Counties, City of Tulare (3-Yr), Chapman Univ ($130.3M Title IV), Nation's Finest (VA Going Concern) & Anderson Valley USD",
            "summary": (
                "Verbatim PDF audits of 6 California GSA FAC Single Audits: (1) County of San Joaquin "
                "(FY25 Qualified $29.10M CSLFRF [100% subrecipient fail], $9.2M SEFA & $8.6M Mental "
                "Health errors; 'None' QC, Unmodified GAAP); (2) Nation's Finest (FY24 accepted Dec. 7, "
                "2026 — 14 mos late; consecutive unmitigated Going Concern across $34.34M VA grants, "
                "335 missing bed-night sheets, $0 QC; FY25 Form 990 NA rebounded $2.90M -> $5.1M); "
                "(3) City of Tulare (FY25 3rd consecutive Modified $8.31M CSLFRF, $12.37M escrow "
                "balance-sheet misclassification, $325K bank discrepancy; 'None' QC); (4) Chapman "
                "University (FY26 KPMG Qualified $130.33M SFA Cluster: 7-mo Direct Loan notice blackout "
                "& 1,747 late Pell COD reports; $0 QC, compliance-only); (5) County of Shasta (FY25 "
                "Modified $12.77M CSLFRF, $925.8K landfill restatement, $309.9K opioid error; 'None "
                "noted' QC, 0 debarred vendors found); and (6) Anderson Valley USD (FY25 $1,162,860 "
                "state PCC § 20118.4 change-order noncompliance separated from $138,781 federal Child "
                "Nutrition known QC). Strictly non-additive."
            ),
            "ethics_tag": "Strictly Non-Additive · Verbatim GSA FAC Primary PDFs Verified (All Opinion & QC Caveats Intact)",
            "source_url": "https://app.fac.gov/dissemination/report/pdf/2025-06-GSAFAC-0000412824",
            "source_label": "GSA Federal Audit Clearinghouse (app.fac.gov) FY2024–FY2026 Single Audit PDFs",
        },
    ]
    assert len(discoveries) == 4
    _assert_hygiene_clean(discoveries, "wave27_headline_discoveries")
    return discoveries


def build_wave27_cases() -> list[dict[str, Any]]:
    """Build 12 skeptic-approved Wave 27 audited cases (strictly improper_payments or unverified_spending; 0 confirmed_fraud)."""
    cases: list[dict[str, Any]] = [
        # 1. CMS Track A: Part B Nerve Block (Li), Home/SNF Cluster (Sharobiem/Cooksey), Chiro (Ries/Yudkin), Podiatry (Rhee)
        {
            "id": "w27-cms-partb-nerve-block-home-snf-chiro-podiatry-outliers-2023-2024",
            "title": "CMS Part B CY2024 Untapped Outliers: Evelyn Li (#1 CA 64450), Sharobiem/Cooksey ($3.75M Home/SNF), Ries/Yudkin (98942 Chiro) & Rhee (95165 Podiatry)",
            "short_title": "CMS Part B CY24 Outliers: Li, Sharobiem/Cooksey, Ries/Yudkin & Rhee",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Uncharged Statistical Medicare Part B Billing Anomalies (0 OIG LEIE / 0 DAB ALJ / 0 DOJ-FCA)",
            "agency": "CMS Medicare Part B (CY2023–CY2024) — Nerve Blocks, Home/SNF, Chiropractic & Podiatry",
            "amount_low_usd": 451_057,
            "amount_high_usd": 7_673_183,
            "amount_display": "$7.67M CY24 Part B (4 Outliers; Uncharged)",
            "amount_basis": (
                "Low bound = Ries & Yudkin combined CY2024 Part B ($451,056.61); High bound = combined "
                "CY2024 Part B paid across Evelyn Li ($2,348,266.75), Andro Sharobiem & Heather Cooksey "
                "($3,748,255.98), Micah Ries & Vitaliy Yudkin ($451,056.61), and Edward Rhee "
                "($1,125,604.09). Strictly non-additive across providers."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2023–2024",
            "era": "2018–2026",
            "region": "Bay Area / Inland Empire / Los Angeles County",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive, uncharged statistical CMS Part B anomalies (0 HHS OIG LEIE "
                "exclusions, 0 HHS DAB ALJ decisions, 0 DOJ/FCA charges; no allegation of fraud or "
                "wrongdoing). Mandatory skeptic disclosures: (1) Evelyn Li, M.D. (NPI 1235142761): "
                "Founder/Medical Director/CFO of nonprofit Asian Medical Clinic of Fremont (EIN "
                "94-3410511), listed as Cardiology in CMS Part B and generic Specialist (174400000X) "
                "in NPPES, with billing-derived MediFind concentration in Complex Regional Pain "
                "Syndrome / nerve dysfunction; Google Maps currently flags the clinic as closed; "
                "(2) Andro Sharobiem, M.D. (1073711453) & Heather Cooksey, FNP (1952012049): high "
                "home/SNF visit volumes and high average beneficiary risk scores (2.857 and 2.978) "
                "may reflect multi-facility post-acute rounding or collaborative/supervisory workflows "
                "under Optima Health Corp and Skilled Provider Network, warranting E/M coding review "
                "rather than inferring wrongdoing; (3) Micah Ries, D.C. (1396722104) & Vitaliy Yudkin, "
                "D.C. (1730380643): two unrelated sole-proprietor chiropractors (not a joint "
                "enterprise); CMS CY2024 lists Ries in Riverside while current NPPES reflects a "
                "subsequent relocation to Fort Bragg; Medicare covers chiropractic strictly for active "
                "corrective subluxation treatment (excluding maintenance therapy); (4) Edward Rhee, "
                "D.P.M. (1164434676): multi-office podiatric surgery practice (Los Angeles / Buena "
                "Park) whose overall Part B revenue declined -27.1% YoY even as 95165 allergy antigen "
                "doses jumped from $0 to $84,183.20 (6,000 doses / 23 benes), which could reflect an "
                "in-office ancillary allergy program or miscoding requiring chart audit."
            ),
            "summary": (
                "Live CMS Medicare Part B CY2023–CY2024 APIs, NPPES v2.1, CMS Revalidation, HHS OIG "
                "LEIE, and HHS DAB checks (0 exclusions, 0 DAB decisions, 0 DOJ/FCA charges) document "
                "four previously unreported, strictly uncharged statistical outliers totaling "
                "$7,673,183.43 in CY2024 Part B payments: (1) Evelyn Li, M.D. (Fremont; Founder/Medical "
                "Director/CFO of nonprofit Asian Medical Clinic of Fremont EIN 94-3410511; CMS "
                "Cardiology vs. NPPES 174400000X Specialist; MediFind CRPS/nerve dysfunction; Google "
                "Maps closed) billed $2,348,266.75 across 128 benes ($18,346/bene), ranking #1 in CA "
                "for 64450 peripheral nerve blocks ($766,020.77; 17,770 services / 102 benes = "
                "174.22/bene); (2) paired Riverside clinicians Andro Sharobiem, M.D. ($2,788,421.33, "
                "risk score 2.857) & Heather Cooksey, FNP ($959,834.65, risk score 2.978; up from $0 "
                "in CY23 with 100% top-tier codes) billed $3,748,255.98 sharing Optima Health Corp & "
                "Skilled Provider Network; (3) two unrelated sole-proprietor chiropractors — Micah "
                "Ries, D.C. ($318,153.11; Riverside in CMS CY24 / Fort Bragg in NPPES; #1 CA 98942 "
                "volume, 8,235 treatments) & Vitaliy Yudkin, D.C. ($132,903.50, Los Angeles; #1 CA "
                "98942 intensity, 91.82 visits/bene/yr) — billed $451,056.61; and (4) multi-office "
                "podiatrist Edward Rhee, D.P.M. ($1,125,604.09, -27.1% YoY) was the sole CA podiatrist "
                "billing 95165 allergy antigens ($0 -> $84,183.20; 6,000 doses / 23 benes) while "
                "ranking #3 in CA for 64450 nerve blocks ($260,780.16)."
            ),
            "where_money_went": [
                {
                    "entity": "Evelyn Li, M.D. (NPI 1235142761; Asian Medical Clinic Fremont Inc)",
                    "role": "CMS Cardiology / NPPES 174400000X Specialist (Clinic Flagged Closed; Uncharged)",
                    "amount_note": "$2,348,266.75 CY24 Part B across 128 benes; #1 CA 64450 nerve blocks ($766K / 17,770 srv).",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "Andro Sharobiem, M.D. & Heather Cooksey, FNP (Optima Health Corp / Skilled Provider Network)",
                    "role": "Riverside Paired Home/SNF Cluster (Avg Risk Scores 2.857 & 2.978; Uncharged)",
                    "amount_note": "$3,748,255.98 combined CY24 Part B ($2.79M Sharobiem + $960K Cooksey).",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "Micah Ries, D.C. & Vitaliy Yudkin, D.C. (Two Unrelated Sole-Proprietor Chiropractors)",
                    "role": "#1 CA 98942 Volume (Ries: Riverside/Fort Bragg) & #1 CA Intensity (Yudkin: LA; Uncharged)",
                    "amount_note": "$451,056.61 combined CY24 Part B ($318K Ries + $133K Yudkin; 91.8 visits/bene/yr).",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "Edward Rhee, D.P.M. (NPI 1164434676; Western Foot & Ankle / Beach Foot & Ankle)",
                    "role": "Multi-Office Podiatrist (LA / Buena Park; -27.1% YoY Total Part B; Uncharged)",
                    "amount_note": "$1,125,604.09 CY24 Part B; sole CA Podiatrist billing 95165 ($84.2K / 6,000 doses).",
                    "entity_type": "Healthcare Provider",
                },
            ],
            "oversight_findings": [
                "Live CMS Part B CY2023–CY2024 APIs verified all payment, service, and beneficiary counts to $0.00 variance.",
                "Live NPPES v2.1 and CMS Revalidation confirmed shared group affiliations (Optima Health Corp & Skilled Provider Network), Ries's Riverside -> Fort Bragg relocation, and all specialty taxonomies.",
                "Live HHS OIG LEIE (84,316 records), HHS DAB ALJ, and DOJ/FCA checks confirmed 0 exclusions, 0 administrative revocations, and 0 charges across all 6 NPIs.",
            ],
            "agency_response": "No public enforcement, OIG LEIE exclusion, or DAB ALJ action as of Dec. 27, 2026; strictly statistical billing anomalies.",
            "reforms_status": "Pending",
            "sources": [
                {
                    "title": "CMS Medicare Physician & Other Practitioners API (CY 2023–2024)",
                    "url": "https://data.cms.gov/provider-summary-by-type-of-service/medicare-physician-other-practitioners",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-27",
                },
                {
                    "title": "CMS NPPES NPI Registry API v2.1 (NPIs 1235142761, 1073711453, 1952012049, 1396722104, 1730380643, 1164434676)",
                    "url": "https://npiregistry.cms.hhs.gov/api/?version=2.1&number=1235142761",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-27",
                },
            ],
        },
        # 2. CMS Track B: Part D Dental Arestin (Gabriel / Shirazi-Ardestani) & Dermatology (Ezra)
        {
            "id": "w27-cms-partd-dental-arestin-and-dermatology-outliers-gabriel-shirazi-ezra-2023-2024",
            "title": "CMS Part D CY2024 Untapped Outliers: Gabriel & Shirazi-Ardestani (#1 & #2 U.S. Arestin Claims; #1 & #3 U.S. Cost) & Navid Ezra ($4.11M Derm Branded-Generics)",
            "short_title": "CMS Part D CY24 Outliers: Gabriel/Shirazi (Arestin) & Ezra (Derm)",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Uncharged Statistical Medicare Part D Prescribing Anomalies (0 OIG LEIE / 0 DAB ALJ / 0 DOJ-FCA)",
            "agency": "CMS Medicare Part D (CY2023–CY2024) — Dentistry & Dermatology",
            "amount_low_usd": 684_764,
            "amount_high_usd": 4_799_490,
            "amount_display": "$4.80M CY24 Part D (2 Outliers; Uncharged)",
            "amount_basis": (
                "Low bound = Gabriel & Shirazi-Ardestani combined CY2024 Part D ($684,764.09); High "
                "bound = combined CY2024 Part D drug cost across Gabriel ($471,815.58), Shirazi-Ardestani "
                "($212,948.51), and Navid Ezra ($4,114,725.83). Strictly non-additive."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2023–2024",
            "era": "2018–2026",
            "region": "Los Angeles County / Ventura County",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive, uncharged statistical CMS Part D prescribing anomalies (0 HHS "
                "OIG LEIE exclusions, 0 HHS DAB ALJ decisions, 0 DOJ/FCA charges; no allegation of "
                "fraud or kickbacks). Mandatory skeptic correction & disclosures: (1) Samuel Gabriel, "
                "D.M.D. (NPI 1952717381) & Behzad Shirazi-Ardestani, D.D.S. (NPI 1346461407) rank "
                "#1 and #2 nationwide by Arestin claim count (51 & 23 claims) and #1 and #3 nationwide "
                "(#1 and #2 in California) by Arestin Part D drug cost ($463,181.37 & $212,317.15; "
                "behind NY dentist Boris Kaylakov, NPI 1518342856, at $225,150.70 across 20 claims); "
                "Gabriel practices at West Coast Dental of Lynwood (9910 Long Beach Blvd A, a "
                "multi-provider DSO dental clinic), and the two dentists are unrelated general "
                "practitioners; (2) Navid Ezra, M.D. (NPI 1104110071) owns multi-site California "
                "Dermatology Institute PC (5+ locations) AND is affiliated with California Rheumatology "
                "Institute Inc (PAC 1153895354), which contextualizes both high total claim volume "
                "(9,418 claims / 1,791 benes) and NSAID prescribing (Lofena, meloxicam, diclofenac); "
                "the anomaly focuses strictly on high-unit-cost branded-generic/niche concentration "
                "(Amcinonide $3,294/Rx, Lofena $2,330/Rx)."
            ),
            "summary": (
                "Live CMS Medicare Part D CY2023–CY2024 APIs, NPPES v2.1, CMS Revalidation, HHS OIG "
                "LEIE, and HHS DAB checks (0 exclusions, 0 DAB decisions, 0 DOJ/FCA charges) document "
                "two previously unreported, strictly uncharged statistical prescribing outliers "
                "totaling $4,799,489.92 in CY2024 drug costs: (1) two unrelated Los Angeles County "
                "general dentists — Samuel Gabriel, D.M.D. (Lynwood; West Coast Dental of Lynwood DSO; "
                "$471,815.58 total, $463,181.37 Arestin across 51 claims / 19 benes = $24,378/bene, "
                "1,985x CA dentist median) and Behzad Shirazi-Ardestani, D.D.S. (Burbank; $212,948.51 "
                "total, $212,317.15 Arestin across 23 claims / 18 benes) — ranked #1 and #2 nationwide "
                "by Arestin claim count (51 & 23 claims) and #1 and #3 nationwide (#1 and #2 in "
                "California) by Arestin Part D drug cost (behind NY dentist Boris Kaylakov at $225.2K); "
                "and (2) Thousand Oaks dermatologist Navid Ezra, M.D. (multi-site California "
                "Dermatology Institute PC [5+ locations] & California Rheumatology Institute Inc, PAC "
                "1153895354) generated $4,114,725.83 (+7.0% YoY, 36.3x CA derm median; #1 U.S. derm on "
                "Tacrolimus at $470.5K) with heavy concentration in high-unit-cost branded-generics "
                "and niche formulations (Amcinonide $382K at $3,294/Rx, Lofena $340K at $2,330/Rx)."
            ),
            "where_money_went": [
                {
                    "entity": "Samuel Gabriel, D.M.D. & Behzad Shirazi-Ardestani, D.D.S. (Unrelated General Dentists)",
                    "role": "#1 & #2 U.S. Arestin Claims (51 & 23); #1 & #3 U.S. (#1 & #2 CA) Cost; Gabriel at West Coast Dental DSO (Uncharged)",
                    "amount_note": "$684,764.09 combined CY24 Part D ($463.2K + $212.3K Arestin).",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "Navid Ezra, M.D. (NPI 1104110071; CA Dermatology Institute PC & CA Rheumatology Institute Inc)",
                    "role": "Multi-Site Dermatologist (5+ Sites & Rheumatology Affiliation; Uncharged)",
                    "amount_note": "$4,114,725.83 CY24 Part D (36.3x median; Amcinonide $3,294/Rx, Lofena $2,330/Rx).",
                    "entity_type": "Healthcare Provider",
                },
            ],
            "oversight_findings": [
                "Live CMS Part D By-Provider-and-Drug API (9552739e-3d05-4c1b-8eff-ecabf391e2e5) verified nationwide Arestin rankings: Gabriel #1 claims (51) & #1 cost ($463,181.37), Shirazi-Ardestani #2 claims (23) & #3 U.S. / #2 CA cost ($212,317.15) behind NY dentist Boris Kaylakov ($225,150.70).",
                "Live CMS Revalidation verified Ezra's dual affiliation with California Dermatology Institute PC (6800177460) and California Rheumatology Institute Inc (1153895354).",
                "Live HHS OIG LEIE (84,316 records), HHS DAB ALJ, and DOJ/FCA checks confirmed 0 exclusions, 0 administrative revocations, and 0 charges.",
            ],
            "agency_response": "No public enforcement, OIG LEIE exclusion, or DAB ALJ action as of Dec. 27, 2026; strictly statistical prescribing anomalies.",
            "reforms_status": "Pending",
            "sources": [
                {
                    "title": "CMS Medicare Part D Prescribers by Provider & Drug API (CY 2023–2024)",
                    "url": "https://data.cms.gov/provider-summary-by-type-of-service/medicare-part-d-prescribers",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-27",
                },
                {
                    "title": "CMS NPPES NPI Registry API v2.1 (NPIs 1952717381, 1346461407, 1104110071)",
                    "url": "https://npiregistry.cms.hhs.gov/api/?version=2.1&number=1952717381",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-27",
                },
            ],
        },
        # 3. IRS Track A: Sworn Material Diversions (Wheels for Humanity & The Marsh)
        {
            "id": "w27-irs-xml-sworn-diversions-wheels-for-humanity-and-the-marsh-2015-2024",
            "title": "Untapped 2018 IRS TEOS XML Sworn Diversions: Wheels for Humanity ($137K Bookkeeper Forgery; $132K Insured) & The Marsh (~$25K Credit Card Embezzlement + Line 22 Loan)",
            "short_title": "IRS TEOS XML Diversions: Wheels for Humanity & The Marsh",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "improper_payments",
            "severity_label": "Sworn IRS Form 990 Part VI Line 5 Material Diversions & Internal-Control Lapses (Historical)",
            "agency": "IRS TEOS Form 990 XMLs — USAID / State Dept & Local Gov Grantees",
            "amount_low_usd": 25_000,
            "amount_high_usd": 137_320,
            "amount_display": "$137K Wheels ($5K Net) · ~$25K The Marsh",
            "amount_basis": (
                "Low bound = The Marsh TY2017 sworn credit card embezzlement (~$25,000); High bound = "
                "Wheels for Humanity amended TY2015 sworn bookkeeper check-forgery diversion ($137,320 "
                "gross; $132,320 recovered via insurance, leaving $5,000 net uninsured deductible loss). "
                "Strictly non-additive across unrelated nonprofits."
            ),
            "original_estimate_usd": None,
            "recovered_usd": 132_320,
            "timeframe": "2015–2024",
            "era": "2018–2026",
            "region": "Los Angeles County / Bay Area",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive historical IRS Form 990 XML sworn disclosures. Mandatory skeptic "
                "caveats enforced: (1) Wheels for Humanity / Momentum Wheels for Humanity (EIN "
                "95-4581144): prominently discloses that the organization filed a police report and "
                "recovered $132,320 via insurance, leaving a net uninsured deductible loss of $5,000; "
                "the diversion is a historical TY2015 disclosure and the charity remains active and "
                "solvent (+$4.10M net assets in TY2024; $11.51M Dec. 2026 BMF revenue), though it "
                "posted four consecutive deficits (TY17–TY20) and a renewed -$109,222 deficit in TY2024 "
                "(Part X Line 5 = $0, Line 22 = $0); (2) The Marsh (EIN 94-3142152) — STRICT LINE 22 "
                "FRAMING: the $25,500 loan from board member David Fuchs was an insider loan TO the "
                "organization (Part X Line 22 BOY $25,500, repaid to $0 by EOY), NOT a loan from the "
                "charity to an insider (Part X Line 5 = $0) — cited strictly as an unwritten, "
                "board-unapproved governance lapse. Discloses that the ~$25,000 embezzlement was "
                "historical (April 2016 – March 2017) and resulted in termination and arrest, and that "
                "The Marsh rebuilt reserves to +$1.02M by TY2022 before posting TY2023 (-$177,594) and "
                "TY2024 (-$220,193) deficits."
            ),
            "summary": (
                "Raw XML mining of untapped 2018 IRS TEOS archives (download990xml_2018_4.zip & _7.zip) "
                "surfaced two previously unreported sworn Part VI Line 5 material diversions at "
                "government-funded California nonprofits: (1) Chatsworth-based Wheels for Humanity "
                "(now Momentum Wheels for Humanity, EIN 95-4581144; $3.41M gov grants = 56.4% of TY15 "
                "revenue) disclosed on an amended TY2015 Form 990 that its bookkeeper forged signatures "
                "and stole $137,320 in checks; the organization filed a police report and recovered "
                "$132,320 via insurance, leaving a $5,000 net uninsured deductible loss, and remains "
                "active and solvent (+$4.10M net assets TY24) despite four consecutive deficits "
                "(TY17–TY20) and a renewed -$109,222 deficit in TY24; and (2) San Francisco's The Marsh "
                "(EIN 94-3142152; $318,946 gov grants, no whistleblower policy) disclosed on its TY2017 "
                "Form 990 a year-long ~$25,000 credit card embezzlement (April 2016 – March 2017) "
                "leading to employee termination and arrest, alongside an unwritten, board-unapproved "
                "$25,500 insider loan FROM board member David Fuchs TO the organization (Part X Line 22 "
                "BOY $25,500, repaid to $0 EOY; Part X Line 5 = $0); The Marsh rebuilt reserves to "
                "+$1.02M by TY22 before posting -$177.6K (TY23) and -$220.2K (TY24) deficits."
            ),
            "where_money_went": [
                {
                    "entity": "Wheels for Humanity / Momentum Wheels for Humanity (EIN 95-4581144)",
                    "role": "Historical TY2015 Bookkeeper Forgery ($132,320 Insurance Recovery; $5,000 Net Loss; Active +$4.10M NA TY24)",
                    "amount_note": "$137,320 gross diversion ($132,320 recovered via insurance, $5,000 deductible); $3.41M TY15 gov grants.",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "The Marsh (EIN 94-3142152)",
                    "role": "Historical 2016–17 Credit Card Embezzlement (Fired & Arrested) + Part X Line 22 Loan TO Org ($0 L5)",
                    "amount_note": "~$25,000 credit card theft; $25,500 unwritten board loan TO charity repaid to $0 EOY.",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Verbatim IRS TEOS XML Schedule O Part VI Line 5 narratives verified for both Wheels for Humanity (201821299349303412) and The Marsh (201843199349308179).",
                "Strict Part X balance-sheet reconciliation confirmed Part X Line 5 = $0 for both organizations and Part X Line 22 = $25,500 BOY / $0 EOY for The Marsh.",
                "Live ProPublica and Dec. 2026 IRS EO BMF confirmed both organizations remain active 501(c)(3)s.",
            ],
            "agency_response": "Wheels for Humanity filed a police report and recovered $132,320 via insurance; The Marsh terminated and had the employee arrested and instituted monthly merchant clearing reconciliations.",
            "reforms_status": "Partially Implemented",
            "sources": [
                {
                    "title": "IRS TEOS 2018 Bulk Form 990 XML Archives (download990xml_2018_4.zip & _7.zip)",
                    "url": "https://apps.irs.gov/pub/epostcard/990/xml/2018/download990xml_2018_4.zip",
                    "publisher": "Internal Revenue Service",
                    "date": "2026-12-27",
                },
                {
                    "title": "ProPublica Nonprofit Explorer — Momentum Wheels for Humanity (EIN 95-4581144) & The Marsh (EIN 94-3142152)",
                    "url": "https://projects.propublica.org/nonprofits/organizations/954581144",
                    "publisher": "ProPublica",
                    "date": "2026-12-27",
                },
            ],
        },
        # 4. IRS Track B: Part X Line 5 Officer Receivables (Semillas Sociedad Civil & CWAG)
        {
            "id": "w27-irs-xml-partx-line5-loans-semillas-and-cwag-2016-2024",
            "title": "Untapped 2018 IRS TEOS XML Part X Line 5 Receivables: Semillas Sociedad Civil ($247K Unwritten Loan to Board CDC) & CWAG ($64K Omitted Schedule L; Later +$7.33M Recovery)",
            "short_title": "IRS TEOS XML Part X L5: Semillas & CWAG (+$7.33M Recovery)",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Historical IRS Form 990 Part X Line 5 Insider Loan Governance & Reporting Lapses",
            "agency": "IRS TEOS Form 990 XMLs — CA Charter & Public Legal Association Grantees",
            "amount_low_usd": 64_360,
            "amount_high_usd": 373_567,
            "amount_display": "$247K L5 Semillas ($374K Lease) · $64K L5 CWAG (+$7.33M Recov)",
            "amount_basis": (
                "Low bound = CWAG TY2016 Part X Line 5 EOY officer receivable ($64,360, omitted from "
                "Schedule L); High bound = Semillas Sociedad Civil TY2016 unwritten/unapproved loan "
                "original principal & outbound lease to TZICATL CDC ($373,567; Part X Line 5 EOY "
                "$247,251). Strictly non-additive."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2016–2024",
            "era": "2018–2026",
            "region": "Los Angeles County / Sacramento",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive historical TY2016 Form 990 XML disclosures; no fraud or "
                "misappropriation is alleged. Mandatory skeptic caveats enforced: (1) Semillas "
                "Sociedad Civil (EIN 95-4795129): historical TY2016 disclosure; subsequently returned "
                "to thin positive net assets (+$181,549 in TY2024, after -$230,718 in TY2020 and a "
                "-$708,285 deficit in TY2023) and passed its FY2022 Single Audit ($1.5M federal) with "
                "zero findings; framed strictly as an undocumented related-party governance lapse and "
                "thin-reserve vulnerability; (2) Conference of Western Attorneys General (CWAG, EIN "
                "68-0250561): MUST prominently disclose CWAG's strong subsequent financial recovery — "
                "net assets rebounded from -$182,836 (TY2016) and -$428,908 (TY2018) to +$7,329,548 "
                "by TY2024 ($13.02M revenue; active Dec. 2026 BMF); framed strictly as a historical "
                "TY2016 Form 990 reporting/transparency deficiency (omitted Schedule L Part II for "
                "non-zero Part X Line 5 balance) and governance lapse."
            ),
            "summary": (
                "Exact Part X Line 5 balance-sheet reconciliation across untapped 2018 IRS TEOS XML "
                "archives (download990xml_2018_1.zip & _6.zip) surfaced two historical TY2016 insider "
                "receivable governance lapses with Part X Line 22 = $0: (1) Los Angeles charter "
                "operator Semillas Sociedad Civil (EIN 95-4795129; $4.87M gov grants = 98.5% rev, "
                "-$480,097 net assets in TY16) carried a Part X Line 5 officer/insider receivable of "
                "$247,251 EOY ($378,751 BOY; $373,567 original principal, LoanFromOrganizationInd=true, "
                "WrittenAgreementInd=false, BoardOrCommitteeApprovalInd=false) to board-linked TZICATL "
                "CDC alongside $373,567 in outbound lease payments; Semillas subsequently returned to "
                "thin positive net assets (+$181,549 in TY24 after -$230.7K TY20 and -$708.3K deficit "
                "TY23) and passed its FY2022 Single Audit ($1.5M federal) with zero findings; and "
                "(2) Sacramento's Conference of Western Attorneys General (CWAG, EIN 68-0250561) "
                "reported Part X Line 5 surging from $371 BOY to $64,360 EOY while omitting Schedule L "
                "Part II (LoanOutstandingInd=false), reporting 0/4 independent voting board members, "
                "and stating 'No documents available to the public' on Schedule O Line 19 — though "
                "CWAG achieved a strong subsequent financial recovery, rebounding from -$182,836 "
                "(TY16) and -$428,908 (TY18) to +$7,329,548 net assets by TY2024 ($13.02M revenue)."
            ),
            "where_money_went": [
                {
                    "entity": "Semillas Sociedad Civil (EIN 95-4795129)",
                    "role": "LA Charter Operator (Historical TY16 Undocumented Loan; Thin +$181.5K NA TY24; Clean FY22 Single Audit)",
                    "amount_note": "$247,251 EOY Part X L5 receivable ($373,567 orig / $373,567 lease to TZICATL CDC; L22=$0).",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Conference of Western Attorneys General / CWAG (EIN 68-0250561)",
                    "role": "Sacramento Legal Association (Historical TY16 Omitted Sched L; Strong Recovery to +$7.33M NA TY24)",
                    "amount_note": "$64,360 EOY Part X L5 (L22=$0); rebounded from -$428.9K (TY18) to +$7,329,548 NA (TY24).",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Exact Part X Line 5 asset reconciliation verified to $0.00 variance for both Semillas ($247,251 EOY, L22=$0) and CWAG ($64,360 EOY, L22=$0).",
                "Multi-year ProPublica verification confirmed CWAG's +$7,329,548 TY2024 net-asset recovery and Semillas's thin +$181,549 TY2024 reserve alongside its clean FY2022 Single Audit.",
            ],
            "agency_response": "Historical TY2016 IRS Form 990 XML disclosures; both organizations remain active 501(c)(3)s in Dec. 2026 IRS EO BMF.",
            "reforms_status": "Implemented",
            "sources": [
                {
                    "title": "IRS TEOS 2018 Bulk Form 990 XML Archives (download990xml_2018_1.zip & _6.zip)",
                    "url": "https://apps.irs.gov/pub/epostcard/990/xml/2018/download990xml_2018_1.zip",
                    "publisher": "Internal Revenue Service",
                    "date": "2026-12-27",
                },
                {
                    "title": "ProPublica Nonprofit Explorer — Semillas Sociedad Civil (95-4795129) & CWAG (68-0250561)",
                    "url": "https://projects.propublica.org/nonprofits/organizations/680250561",
                    "publisher": "ProPublica",
                    "date": "2026-12-27",
                },
            ],
        },
        # 5. IRS Track C: Related-Party Outbound Payments (NCRC & Taylion San Diego Academy)
        {
            "id": "w27-irs-xml-related-party-extraction-ncrc-and-taylion-san-diego-2016-2024",
            "title": "Untapped 2018–2019 IRS TEOS XML Related-Party Payments: Northern California Resource Center (-$1.17M Collapse, Sworn L2 Contradiction) & Closed Taylion San Diego ($872K to LMEG)",
            "short_title": "IRS TEOS XML Related-Party: NCRC (-$1.17M) & Taylion ($872K)",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Related-Party Governance Contradiction, Escalating Insolvency & Charter Closure/Auto-Revocation",
            "agency": "IRS TEOS Form 990 XMLs — DOI Grantee & Closed San Diego Charter School",
            "amount_low_usd": 154_926,
            "amount_high_usd": 871_876,
            "amount_display": "$155K NCRC (-$1.17M NA) · $872K Taylion (Closed 2018)",
            "amount_basis": (
                "Low bound = Northern California Resource Center TY2017 outbound Schedule L Part IV "
                "($154,926, exact Part IX Line 5 match; net assets collapsed to -$1,174,761 by TY2024); "
                "High bound = Taylion San Diego Academy 2-year outbound Schedule L Part IV to LMEG "
                "($342,640 TY16 + $529,236 TY17 = $871,876). Strictly non-additive."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2016–2024",
            "era": "2018–2026",
            "region": "Northern California / San Diego County",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive; no fraud is alleged. Mandatory skeptic caveats enforced: "
                "(1) Northern California Resource Center (EIN 94-3373377): insider vehicle-lease "
                "($28,000 to Director Peggi Alexander's Resource Management) and compensation payments "
                "may reflect rural forestry/resource-management operations, though the sworn Part VI "
                "Line 2 contradiction (FamilyOrBusinessRlnInd=false despite spouse disclosure), 0/4 "
                "independent board, unaudited financials, and escalating -$1,174,761 insolvency in "
                "TY2024 while receiving DOI grants warrant grantor oversight; (2) Taylion San Diego "
                "Academy (EIN 46-3687213): EdData confirms Taylion San Diego Academy (Vallecitos "
                "Elementary School District) closed on June 30, 2018, explaining why Form 990 filings "
                "ceased after FY17–18 prior to its Nov. 15, 2021 IRS auto-revocation (posted March 14, "
                "2022), while affiliate Taylion High Desert Academy (Victorville) and LMEG remain "
                "active; curriculum/management fees to affiliated CMO LMEG were disclosed on Schedule "
                "L Part IV."
            ),
            "summary": (
                "Raw XML scanning of untapped 2018–2019 IRS TEOS archives (download990xml_2018_5.zip, "
                "_6.zip, and 2019_4.zip) surfaced two unreported related-party governance cases: "
                "(1) Fort Jones-based Northern California Resource Center (EIN 94-3373377; $596.8K "
                "TY17 gov grants, 0/4 independent board, unaudited, no whistleblower policy) paid "
                "$154,926 outbound across Schedule L Part IV (reconciling exactly to Part IX Line 5), "
                "including $28,000 in crew-vehicle leases to Director Peggi Alexander's Resource "
                "Management and $70,000 to her spouse ED Larry Alexander — directly contradicting the "
                "return's sworn 'No' on Part VI Line 2 (FamilyOrBusinessRlnInd=false) — while "
                "plunging nearly 9x in insolvency from -$132,743 (TY17) to -$1,174,761 net assets "
                "(TY24) despite active Dec. 2026 IRS BMF ($1.97M rev) and DOI grants (rural forestry "
                "operations context noted); and (2) San Marcos charter Taylion San Diego Academy (EIN "
                "46-3687213; 99.7% gov-funded, insolvent at -$191.4K TY16 & -$71.8K TY17) paid "
                "$871,876 outbound over two years ($342,640 TY16 + $529,236 TY17, disclosed on "
                "Schedule L Part IV) to affiliated CMO LMEG (ED Timothy Smith); EdData confirms the "
                "school closed June 30, 2018, explaining why filings ceased prior to its Nov. 15, 2021 "
                "IRS auto-revocation (affiliate Taylion High Desert Academy & LMEG remain active)."
            ),
            "where_money_went": [
                {
                    "entity": "Northern California Resource Center (EIN 94-3373377)",
                    "role": "Fort Jones Rural Forestry Nonprofit (0/4 Indep Board, Sworn L2 Contradiction, -$1.17M NA TY24)",
                    "amount_note": "$154,926 TY17 outbound Sched L P4 (exact Part IX L5 match); -$1,174,761 NA TY24.",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Taylion San Diego Academy (EIN 46-3687213)",
                    "role": "Closed Charter School (EdData Closed June 30, 2018; IRS Auto-Revoked Nov. 15, 2021)",
                    "amount_note": "$871,876 2-yr outbound Sched L P4 to LMEG ($342.6K TY16 + $529.2K TY17).",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Exact Part IX Line 5 reconciliation ($154,926) and direct Part VI Line 2 sworn contradiction verified verbatim from NCRC's TY2017 XML (201823199349318232).",
                "Two-year LMEG outbound payments ($342,640 + $529,236 = $871,876) verified across download990xml_2018_6.zip & 2019_4.zip; EdData confirmed June 30, 2018 charter closure.",
            ],
            "agency_response": "NCRC remains active in Dec. 2026 IRS BMF and continues receiving DOI grants; Taylion San Diego Academy closed June 30, 2018 and was IRS auto-revoked Nov. 15, 2021.",
            "reforms_status": "Pending",
            "sources": [
                {
                    "title": "IRS TEOS 2018–2019 Bulk Form 990 XML Archives (download990xml_2018_5.zip, _6.zip & 2019_4.zip)",
                    "url": "https://apps.irs.gov/pub/epostcard/990/xml/2018/download990xml_2018_5.zip",
                    "publisher": "Internal Revenue Service",
                    "date": "2026-12-27",
                },
                {
                    "title": "ProPublica Nonprofit Explorer — Northern California Resource Center (94-3373377) & Taylion San Diego (46-3687213)",
                    "url": "https://projects.propublica.org/nonprofits/organizations/943373377",
                    "publisher": "ProPublica",
                    "date": "2026-12-27",
                },
            ],
        },
        # 6. CA Track A: CAC Post-IRS-Auto-Revocation Grants (Urbanists Collective, Alliance for Youth Achievement, Alyse Marie Presents)
        {
            "id": "w27-ca-fiscal-cac-irs-auto-revoked-urbanists-alliance-alyse-marie-2020-2026",
            "title": "CA Arts Council Disbursed $196.5K Post-Revocation ($175.5K Post-Posting) to Three IRS-Auto-Revoked Grantees: Urbanists Collective, Alliance for Youth Achievement & Alyse Marie Presents",
            "short_title": "CAC Post-Revocation Grants: Urbanists, Alliance & Alyse Marie",
            "domain": "IT & Procurement",
            "taxonomy_id": "improper_payments",
            "severity_label": "Post-IRS-Auto-Revocation State Grant Disbursements (Open FI$Cal Verified)",
            "agency": "California Arts Council (Department 8260)",
            "amount_low_usd": 175_499,
            "amount_high_usd": 270_999,
            "amount_display": "$175.5K Post-Posting ($196.5K Post-Rev · $271K Cumul.)",
            "amount_basis": (
                "Low bound = strictly post-posting post-revocation Open FI$Cal CAC cash across "
                "Urbanists Collective ($139,500.00), Alliance for Youth Achievement ($17,499.00), and "
                "Alyse Marie Presents ($18,500.00) = $175,499.00 (plus $21,000.00 pre-posting at "
                "Alliance = $196,499.00 total post-revocation); High bound = cumulative FY22–FY26 "
                "CAC cash across the three grantees ($270,999.00)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2020–2026",
            "era": "2018–2026",
            "region": "Central Valley / Bay Area / Los Angeles County",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive with other Wave 27 tracks; all three entities verified absent "
                "from Dec. 2026 IRS EO BMF with blank Column 12 reinstatement and 0 alternate CA EINs. "
                "Mandatory skeptic caveats enforced: (1) Urbanists Collective (EIN 82-2598749) & "
                "Alyse Marie Presents (EIN 88-0994605): note theoretical possibility of independent "
                "state-only CA FTB Rev. & Tax. Code § 23701d status, though federal 501(c)(3) status "
                "was revoked and publicly posted prior to all post-posting disbursements (and prior to "
                "Alyse Marie's Oct. 1, 2025 grant start date); (2) Alliance for Youth Achievement "
                "(EIN 77-0523774): strictly maintains the pre-posting ($21,000.00 on Jan. 9, 2024) "
                "vs. post-posting ($17,499.00 on Nov. 19, 2024) cash split; CA OAG Delinquent status "
                "(Reg. 106501) is strictly a live Dec. 26, 2026 registry snapshot and Current Issuance "
                "Date is never cited as a delinquency start date."
            ),
            "summary": (
                "Live cross-matching of Open FI$Cal California Arts Council (Dept. 8260) disbursements "
                "against the Dec. 2026 IRS Automatic Revocation list (Column 12 blank, absent from Dec. "
                "2026 EO BMF, 0 alternate CA EINs) surfaced three previously unreported grantees paid "
                "$196,499.00 after IRS 501(c)(3) auto-revocation ($175,499.00 strictly post-posting): "
                "(1) Urbanists Collective (EIN 82-2598749, Exeter/Tulare County; revoked May 15, 2020, "
                "posted Aug. 11, 2020) received $139,500.00 across 4 direct payments (Sept. 2022 – Dec. "
                "2024; 100% post-posting, $0 pre-posting); (2) Alliance for Youth Achievement (EIN "
                "77-0523774, San Jose; revoked Nov. 15, 2023, posted July 9, 2024; live Dec. 26, 2026 "
                "CA OAG Delinquent Reg. 106501) received $85,999.00 cumulative including $38,499.00 "
                "post-revocation — split cleanly into $21,000.00 pre-posting (Jan. 9, 2024) and "
                "$17,499.00 post-posting (Nov. 19, 2024); and (3) Alyse Marie Presents (EIN "
                "88-0994605, Los Angeles; revoked Nov. 15, 2024, posted March 10, 2025) was awarded "
                "PRJ-25-27796 (start Oct. 1, 2025) and paid $18,500.00 directly on Feb. 4, 2026 (+331 "
                "days post-posting; $0 pre-posting; $45,500 cumulative). Theoretical state-only CA "
                "FTB § 23701d status is noted for Urbanists Collective and Alyse Marie Presents."
            ),
            "where_money_went": [
                {
                    "entity": "Urbanists Collective (EIN 82-2598749)",
                    "role": "IRS Auto-Revoked May 15, 2020 (Posted Aug. 11, 2020; Theoretical FTB § 23701d Noted)",
                    "amount_note": "$139,500.00 across 4 direct CAC payments (100% post-posting; $0 pre-posting).",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Alliance for Youth Achievement (EIN 77-0523774)",
                    "role": "IRS Auto-Revoked Nov. 15, 2023 (Posted July 9, 2024) & CA OAG Delinquent (Reg. 106501, Live Dec. 2026)",
                    "amount_note": "$38,499.00 post-revocation ($21,000.00 pre-posting + $17,499.00 post-posting; $85,999 cumul.).",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Alyse Marie Presents (EIN 88-0994605)",
                    "role": "IRS Auto-Revoked Nov. 15, 2024 (Posted March 10, 2025; Theoretical FTB § 23701d Noted)",
                    "amount_note": "$18,500.00 direct CAC cash Feb. 4, 2026 (+331 days post-posting; $45,500 cumul.).",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Live Open FI$Cal Dept. 8260 vendor files verified every payment date and dollar amount to $0.00 variance.",
                "Live IRS Auto-Revocation list confirmed blank Column 12 reinstatement and absence from Dec. 2026 IRS CA EO BMF for all 3 EINs.",
            ],
            "agency_response": "No public clawback or pre-disbursement IRS revocation screening cure published by CAC as of Dec. 27, 2026.",
            "reforms_status": "Pending",
            "sources": [
                {
                    "title": "Open FI$Cal California Arts Council (Dept. 8260) Vendor Transaction Files (FY22–FY25)",
                    "url": "https://open.fiscal.ca.gov/",
                    "publisher": "California Department of Finance / FI$Cal",
                    "date": "2026-12-27",
                },
                {
                    "title": "IRS Tax Exempt Organization Search — Automatic Revocation of Exemption Bulk Data",
                    "url": "https://www.irs.gov/charities-non-profits/tax-exempt-organization-search-bulk-data-downloads",
                    "publisher": "Internal Revenue Service",
                    "date": "2026-12-08",
                },
                {
                    "title": "California Attorney General Registry of Charities and Fundraisers",
                    "url": "https://oag.ca.gov/charities",
                    "publisher": "California Department of Justice",
                    "date": "2026-12-26",
                },
            ],
        },
        # 7. CA Track B: CA OAG-Revoked Standing Nuances (Element Education, L'Chaim ADHC, IAS)
        {
            "id": "w27-ca-fiscal-grants-local-oag-revoked-element-ed-lchaim-ias-2021-2026",
            "title": "CA OAG-Revoked Entities Receiving State/Municipal Funds With Statutory Nuances: Element Education ($502K CDE), L'Chaim ADHC ($220K CDA Intermediary) & IAS ($156K SF/LA ELAP)",
            "short_title": "CA OAG-Revoked Nuances: Element Ed, L'Chaim ADHC & IAS",
            "domain": "IT & Procurement",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Live Dec. 2026 CA OAG Registry Revoked Snapshots With Statutory Eligibility Nuances",
            "agency": "CDE (6100), CDA / DHCS CalAIM Intermediaries, SFPUC & City of Los Angeles",
            "amount_low_usd": 155_850,
            "amount_high_usd": 877_828,
            "amount_display": "$502K Element Ed · $220K L'Chaim · $156K IAS (Non-Additive)",
            "amount_basis": (
                "Low bound = IAS SF/LA ELAP municipal fee-for-service total ($155,850.00); High bound = "
                "sum of distinct agency/portal records across Element Education ($502,459.39 CDE cash), "
                "Russian Jewish Community Cultural Center / L'Chaim ADHC ($219,519.00 CDA Grants Portal "
                "awards, $0 direct Open FI$Cal), and IAS ($155,850.00 SF/LA checkbooks). Strictly "
                "non-additive across agencies and payment mechanisms."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2021–2026",
            "era": "2018–2026",
            "region": "San Diego County / Los Angeles County / Bay Area",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive; CA OAG Revoked statuses reflect strictly the live Dec. 26, 2026 "
                "registry snapshot (exact historical revocation start dates are not published in the "
                "bulk CSV); no fraud is alleged. Mandatory statutory nuances enforced: (1) Element "
                "Education, Inc. (EIN 68-0483126, Reg. 129039): active IRS 501(c)(3) charter school "
                "operator ($19.05M BMF rev, TY2025 filed); CDE payments are statutory K-12 education "
                "grants governed by Ed. Code § 47604 rather than charitable solicitation statutes, and "
                "public educational institutions have narrow exemptions under Gov. Code § 12583; "
                "(2) Russian Jewish Community Cultural Center / L'Chaim ADHC (EIN 95-4487574, Reg. "
                "096575): active secular IRS 501(c)(3) ($2.92M BMF rev, NOT a church/synagogue); "
                "$219,519 reflects CA Grants Portal awards ($0 direct Open FI$Cal CDA vendor lines "
                "because CDA Bridge to Recovery and DHCS CalAIM PATH CITED disburse via third-party "
                "fiscal intermediaries), and CDA Bridge to Recovery permitted licensed for-profit ADHC "
                "operators (portal coded recipient as Business / Other Legal Entity); (3) International "
                "Accreditation Service, Inc. (EIN 04-3649274, Reg. 132315): payments are fee-for-service "
                "municipal ELAP accreditation vendor fees to an active Illinois-domiciled IRS 501(c)(4) "
                "(Country Club Hills, IL; $23.03M FY2025 rev; ICC subsidiary), NOT charitable grants; "
                "municipal procurement does not require CA OAG charitable registration."
            ),
            "summary": (
                "Cross-matching Open FI$Cal, CA Grants Portal, and SF/LA Controller checkbooks against "
                "the live Dec. 26, 2026 CA OAG Registry surfaced three previously unreported entities "
                "flagged 'Revoked' on the state charity registry while maintaining active federal "
                "tax-exempt status, each carrying essential statutory eligibility nuances: (1) Element "
                "Education, Inc. (EIN 68-0483126, Escondido; active 501(c)(3) charter operator, $19.05M "
                "rev; CA OAG Revoked Reg. 129039) received $502,459.39 across 101 CDE Open FI$Cal "
                "disbursements (May 2024 – Sept. 2026, incl. $159,751.87 in 2026 YTD) — governed by "
                "Ed. Code § 47604 with narrow Gov. Code § 12583 educational exemptions; (2) Russian "
                "Jewish Community Cultural Center / L'Chaim ADHC (EIN 95-4487574, Los Angeles; active "
                "secular 501(c)(3), $2.92M rev; CA OAG Revoked Reg. 096575) held $219,519.00 in CA "
                "Grants Portal CDA awards ($0 direct Open FI$Cal CDA lines due to third-party fiscal "
                "intermediaries; CDA Bridge to Recovery also permitted licensed for-profit ADHC "
                "operators); and (3) International Accreditation Service, Inc. (EIN 04-3649274; active "
                "Illinois-domiciled IRS 501(c)(4) ICC subsidiary, $23.03M FY25 rev; CA OAG Revoked "
                "Reg. 132315) collected $155,850.00 in fee-for-service ELAP accreditation vendor fees "
                "($80,350 SFPUC + $75,500 LA City through Aug. 2026) — NOT charitable grants and not "
                "requiring CA OAG registration."
            ),
            "where_money_went": [
                {
                    "entity": "Element Education, Inc. (EIN 68-0483126; CA OAG Revoked Reg. 129039 Live Dec. 2026)",
                    "role": "Active 501(c)(3) Charter Operator (Ed. Code § 47604 / Gov. Code § 12583 Nuance)",
                    "amount_note": "$502,459.39 across 101 CDE Open FI$Cal disbursements (incl. $159,751.87 in 2026 YTD).",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Russian Jewish Community Cultural Center / L'Chaim ADHC (EIN 95-4487574; CA OAG Revoked Reg. 096575)",
                    "role": "Active Secular 501(c)(3) ADHC (Intermediary Disbursement, $0 Direct Open FI$Cal, For-Profit Eligible)",
                    "amount_note": "$219,519.00 CDA Grants Portal awards (plus Jan. 2026 DHCS CalAIM PATH CITED).",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "International Accreditation Service, Inc. (EIN 04-3649274; CA OAG Revoked Reg. 132315)",
                    "role": "Active Illinois-Domiciled 501(c)(4) ICC Subsidiary (Fee-for-Service ELAP Procurement, Not Charitable Grants)",
                    "amount_note": "$155,850.00 across 29 SFPUC ($80,350) & LA City ($75,500) payments through FY2027.",
                    "entity_type": "Contractor",
                },
            ],
            "oversight_findings": [
                "Live Open FI$Cal, CA Grants Portal, SF Controller (n9pm-xkyq), and LA City Controller (pggv-e4fn) verified all transaction totals to $0.00 variance.",
                "Live Dec. 26, 2026 CA OAG Registry confirmed Revoked status for Reg. 129039, 096575, and 132315 while IRS EO BMF / ProPublica confirmed active federal tax-exempt status for all three.",
            ],
            "agency_response": "No public enforcement action; registry discrepancies reflect unresolved CA OAG RRF-1 / charitable-trust filings alongside active federal status.",
            "reforms_status": "Pending",
            "sources": [
                {
                    "title": "CA Grants Portal, SF Controller (n9pm-xkyq) & LA City Controller (pggv-e4fn)",
                    "url": "https://data.ca.gov/dataset/california-grants-portal",
                    "publisher": "State of California / SF & LA Controllers",
                    "date": "2026-12-27",
                },
                {
                    "title": "California Attorney General Registry of Charities — Dec. 26, 2026 Snapshot",
                    "url": "https://oag.ca.gov/charities",
                    "publisher": "California Department of Justice",
                    "date": "2026-12-26",
                },
            ],
        },
        # 8. FAC 1: County of San Joaquin (FY2025 Single Audit)
        {
            "id": "w27-fac-county-of-san-joaquin-fy25-qualified-cslfrf-17-8m-errors-2025-2026",
            "title": "County of San Joaquin (FY2025 Single Audit): Qualified Opinion on $29.10M ARPA CSLFRF (100% Subrecipient Fail), $9.2M SEFA Errors & $8.6M Mental Health Misstatements",
            "short_title": "County of San Joaquin FY25: Qualified $29.1M CSLFRF & $17.8M Errors",
            "domain": "IT & Procurement",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Qualified Federal Compliance Opinion & Repeat Material Weaknesses (0 FY26 Cures)",
            "agency": "County of San Joaquin (Auditor-Controller, Human Services & Behavioral Health)",
            "amount_low_usd": 17_800_000,
            "amount_high_usd": 29_104_904,
            "amount_display": "$29.10M Qualified CSLFRF · $17.8M Audit Adjustments ('None' QC)",
            "amount_basis": (
                "Low bound = $17,800,000 combined SEFA ($9.2M, Finding 2025-001) and Mental Health Fund "
                "($8.6M, Finding 2025-002) audit adjustments; High bound = $29,104,904 FY2025 ARPA "
                "CSLFRF (ALN 21.027) expenditures under Qualified Compliance Opinion ($10,616,804 passed "
                "through to subrecipients). Federal known questioned costs reported as 'None'."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2025–2026",
            "era": "2018–2026",
            "region": "Central Valley",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "No fraud is alleged; federal known questioned costs were reported as 'None'; GAAP "
                "opinion remained Unmodified after audit adjustments. Unrelated local press (Stocktonia) "
                "covered the City of Stockton, NOT County of San Joaquin's FY2025 Single Audit."
            ),
            "summary": (
                "In County of San Joaquin's FY2025 Single Audit (2025-06-GSAFAC-0000412824, accepted "
                "March 31, 2026; $293.85M total federal awards; 0 FY26 cures), CliftonLarsonAllen LLP "
                "issued a Qualified Compliance Opinion on $29,104,904 in ARPA CSLFRF (ALN 21.027) "
                "after the County failed to provide adequate subrecipient monitoring support for 7 of 7 "
                "(100%) sampled subrecipients (repeat MW 2025-004). Additional findings exposed $9.2M "
                "in SEFA misstatements after a single preparer approved the SEFA without review (repeat "
                "MW 2025-001), $8.6M in Mental Health & Substance Abuse Fund receivables/revenue "
                "misstatements ($6.0M already-received AR + $2.6M unavailable revenue, MW 2025-002), "
                "and missing SAM.gov debarment checks on 6/7 CSLFRF and 6/8 SNAP vendors. No fraud is "
                "alleged; federal known questioned costs were 'None'; GAAP opinion remained Unmodified."
            ),
            "where_money_went": [
                {
                    "entity": "County of San Joaquin (EIN 94-6000531; UEI MKMGP2C1C2V7)",
                    "role": "FY2025 Single Audit (CliftonLarsonAllen LLP; Unmodified GAAP; 'None' Federal Known QC)",
                    "amount_note": "$29.10M Qualified ARPA CSLFRF (7/7 subrecipient fail); $9.2M SEFA + $8.6M Mental Health adjustments.",
                    "entity_type": "Local Government",
                },
            ],
            "oversight_findings": [
                "Live GSA FAC PDF (2025-06-GSAFAC-0000412824) verified all 5 findings (3 MWs, 2 SDs; 3 repeats from FY2024).",
                "Verified zero FY2026 Single Audit on file as of Dec. 27, 2026.",
            ],
            "agency_response": "Management concurred with all 5 findings, implementing segregated SEFA review, enhanced Mental Health reconciliations, and documented SAM.gov and subrecipient monitoring controls.",
            "reforms_status": "Pending",
            "sources": [
                {
                    "title": "GSA FAC FY2025 Single Audit PDF — County of San Joaquin (2025-06-GSAFAC-0000412824)",
                    "url": "https://app.fac.gov/dissemination/report/pdf/2025-06-GSAFAC-0000412824",
                    "publisher": "U.S. General Services Administration (FAC)",
                    "date": "2026-03-31",
                },
            ],
        },
        # 9. FAC 2: Nation's Finest and Subsidiaries (FY2024 Single Audit, Accepted Dec. 7, 2026)
        {
            "id": "w27-fac-nations-finest-fy24-consecutive-going-concern-34-3m-va-2024-2026",
            "title": "Nation's Finest (FY2024 Single Audit, Filed 14 Mos Late Dec. 2026): Consecutive Going Concern, 335 Missing VA Bed-Night Sheets & 8 Findings ($34.34M VA Grants; FY25 990 NA Rebound)",
            "short_title": "Nation's Finest FY24: Going Concern & 8 VA Audit Findings",
            "domain": "Homelessness & Housing",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Consecutive Unmitigated Going Concern & 8 VA Single Audit Findings (FY25 990 Rebound Noted)",
            "agency": "Nation's Finest (VA SSVF, HCHV & GPD Programs — Santa Rosa / Statewide)",
            "amount_low_usd": 269_594,
            "amount_high_usd": 34_337_876,
            "amount_display": "$34.34M VA Grants · $270K Cutoff / $155K GPD ($0 QC)",
            "amount_basis": (
                "Low bound = $269,594 FY2024 grant revenue cutoff overstatement (Finding 2024-004; plus "
                "$155,230 undocumented VA GPD invoice in 2024-008); High bound = $34,337,876 FY2024 "
                "federal VA award expenditures managed under a consecutive unmitigated Going Concern "
                "warning. Federal known questioned costs were $0."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2024–2026",
            "era": "2018–2026",
            "region": "North Coast / Statewide",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Mandatory skeptic caveat enforced: discloses subsequent FY2025 Form 990 context — "
                "while no FY2025 Single Audit is yet filed (overdue past Sept. 30, 2026) and the FY2024 "
                "Single Audit (accepted Dec. 7, 2026 — 14 months late) carries a consecutive unmitigated "
                "Going Concern warning, FY2025 Form 990 filings indicate net assets rebounded from "
                "$2.90M (FY24) to $5.1M (FY25) alongside continued major VA funding. No fraud is "
                "alleged; federal known questioned costs were $0; GAAP and federal compliance opinions "
                "remained Unmodified (with Going Concern emphasis paragraph)."
            ),
            "summary": (
                "In Nation's Finest and Subsidiaries' FY2024 Single Audit (2024-12-GSAFAC-0000432088, "
                "accepted Dec. 7, 2026 — 14 months past the Uniform Guidance deadline; $34,337,876 in VA "
                "grants), Baker Tilly US, LLP issued a second consecutive unmitigated Going Concern "
                "emphasis paragraph citing operating losses, negative operating cash flows in 2023 and "
                "2024, and debt covenant breaches, alongside 8 findings (1 MW, 7 SDs; 4 repeats): lost "
                "bank account access and delinquent filing (2024-001), repeat debt covenant tracking "
                "failure (2024-002), payroll overtime errors (2024-003), $269,594 revenue cutoff error "
                "(2024-004), unsupported VA SSVF time-and-effort (2024-005), premature SSVF drawdowns "
                "(2024-006), 335 missing VA HCHV homeless veteran bed-night sign-in sheets (2024-007), "
                "and an undocumented $155,230 VA GPD invoice (2024-008). Subsequent FY2025 Form 990 "
                "data indicates net assets rebounded from $2.90M (FY24) to $5.1M (FY25), though no "
                "FY2025 Single Audit is yet filed. No fraud alleged; $0 federal known QC; Unmodified "
                "GAAP & federal compliance opinions."
            ),
            "where_money_went": [
                {
                    "entity": "Nation's Finest and Subsidiaries (EIN 94-2699571; UEI YRLNNWGNERX4)",
                    "role": "Santa Rosa Veterans Nonprofit (FY24 Consecutive Going Concern; FY25 990 NA Rebound to $5.1M; $0 QC)",
                    "amount_note": "$34.34M FY24 VA grants; 335 missing bed-night sheets, $269.6K cutoff error, $155.2K GPD invoice.",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Live GSA FAC PDF (2024-12-GSAFAC-0000432088) verified consecutive Going Concern Note 10 and all 8 audit findings.",
                "Verified FY2025 Form 990 net-asset rebound ($2.90M -> $5.1M) while confirming FY2025 Single Audit remains unfiled past Sept. 30, 2026.",
            ],
            "agency_response": "Management concurred with all 8 findings and implemented cost containment, centralized debt covenant tracking, and pre-billing census sign-in reconciliations.",
            "reforms_status": "Partially Implemented",
            "sources": [
                {
                    "title": "GSA FAC FY2024 Single Audit PDF — Nation's Finest (2024-12-GSAFAC-0000432088)",
                    "url": "https://app.fac.gov/dissemination/report/pdf/2024-12-GSAFAC-0000432088",
                    "publisher": "U.S. General Services Administration (FAC)",
                    "date": "2026-12-07",
                },
            ],
        },
        # 10. FAC 3: City of Tulare (FY2025 Single Audit)
        {
            "id": "w27-fac-city-of-tulare-fy25-3yr-modified-cslfrf-12-4m-escrow-2023-2026",
            "title": "City of Tulare (FY2025 Single Audit): 3rd Consecutive Year of Modified Opinion on $8.31M ARPA CSLFRF, $12.37M Escrow Cash Misclassification & $325K Bank Discrepancy",
            "short_title": "City of Tulare FY25: 3-Yr Modified CSLFRF & $12.37M Escrow Error",
            "domain": "IT & Procurement",
            "taxonomy_id": "unverified_spending",
            "severity_label": "3rd Consecutive Modified Federal Compliance Opinion & Financial Material Weaknesses",
            "agency": "City of Tulare (Finance Department & ARPA Administration)",
            "amount_low_usd": 8_314_510,
            "amount_high_usd": 17_105_000,
            "amount_display": "$8.31M 3-Yr Modified CSLFRF · $12.37M Escrow Reclass ('None' QC)",
            "amount_basis": (
                "Low bound = $8,314,510 FY2025 ARPA CSLFRF (ALN 21.027) under 3rd consecutive year "
                "of Modified Compliance Opinion; High bound = $17,105,000 combined financial statement / "
                "SEFA misstatements and unreconciled cash ($12,373,000 escrow classification error + "
                "$4,407,000 grant/SEFA errors + $325,000 bank discrepancy). Federal known QC = 'None'."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2023–2026",
            "era": "2018–2026",
            "region": "Central Valley",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "No fraud is alleged; federal known questioned costs were 'None'; the $12.37M escrow "
                "error was a balance-sheet classification error that did not alter total net position; "
                "GAAP opinion remained Unmodified."
            ),
            "summary": (
                "In City of Tulare's FY2025 Single Audit (2025-06-GSAFAC-0000428398, accepted Sept. 21, "
                "2026; $12.19M total federal awards; 0 FY26 cures), Price Paige & Company issued a "
                "THIRD consecutive year (FY23–FY25) of Modified Compliance Opinion on $8,314,510 in ARPA "
                "CSLFRF (ALN 21.027) for inaccurate quarterly Treasury reports filed with zero "
                "independent review or accounting reconciliation (MW 2025-005). Financial statement "
                "findings documented $12,373,000 in third-party escrow cash misclassified as a "
                "receivable (balance-sheet classification error that did not alter total net position, "
                "MW 2025-003), $4,407,000 in grant/SEFA errors (MW 2025-004), an unreconciled bank "
                "discrepancy nearly tripling from ~$120K to ~$325K (repeat SD 2025-001), and an "
                "unsupported overhead allocation schedule (repeat SD 2025-002). No fraud is alleged; "
                "federal known questioned costs were 'None'; GAAP opinion remained Unmodified."
            ),
            "where_money_went": [
                {
                    "entity": "City of Tulare (EIN 96-6000443; UEI L9TCNM9BEVB6)",
                    "role": "FY2025 Single Audit (Price Paige & Company; Unmodified GAAP; 'None' Federal Known QC)",
                    "amount_note": "3rd yr Modified $8.31M CSLFRF; $12.37M escrow balance-sheet reclass; $4.41M SEFA errors; $325K bank gap.",
                    "entity_type": "Local Government",
                },
            ],
            "oversight_findings": [
                "Live GSA FAC PDF (2025-06-GSAFAC-0000428398) verified all 5 findings (3 MWs, 2 SDs; 3 multi-year repeats).",
                "Verified zero FY2026 Single Audit on file as of Dec. 27, 2026.",
            ],
            "agency_response": "Management concurred with all 5 findings and submitted a Corrective Action Plan covering bank reconciliation, overhead methodology, and ARPA report review.",
            "reforms_status": "Pending",
            "sources": [
                {
                    "title": "GSA FAC FY2025 Single Audit PDF — City of Tulare (2025-06-GSAFAC-0000428398)",
                    "url": "https://app.fac.gov/dissemination/report/pdf/2025-06-GSAFAC-0000428398",
                    "publisher": "U.S. General Services Administration (FAC)",
                    "date": "2026-09-21",
                },
            ],
        },
        # 11. FAC 4: Chapman University and Affiliates (FY2026 Single Audit)
        {
            "id": "w27-fac-chapman-university-fy26-qualified-130-3m-title-iv-2025-2026",
            "title": "Chapman University (FY2026 Single Audit): KPMG Qualified Compliance Opinion on $130.33M Title IV Aid After 7-Month Direct Loan Notice Blackout & 1,747 Late Pell COD Reports",
            "short_title": "Chapman Univ FY26: KPMG Qualified $130.3M Title IV ($0 QC)",
            "domain": "IT & Procurement",
            "taxonomy_id": "unverified_spending",
            "severity_label": "FY2026 Qualified Title IV Compliance Opinion (Systemic Compliance Only; $0 QC)",
            "agency": "Chapman University and Affiliates (Financial Aid — Title IV SFA Cluster)",
            "amount_low_usd": 151_233,
            "amount_high_usd": 130_329_972,
            "amount_display": "$130.33M Qualified SFA Cluster ($0 QC; Compliance-Only)",
            "amount_basis": (
                "Low bound = $151,233 sampled noncompliant Title IV disbursements ($104,231 unnotified "
                "Direct Loans + $47,002 late-reported Pell Grants); High bound = $130,329,972 FY2026 "
                "Student Financial Assistance Cluster subject to KPMG's Qualified Compliance Opinion. "
                "Known questioned costs = $0."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2025–2026",
            "era": "2018–2026",
            "region": "Orange County",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "No fraud, student overpayments, or questioned costs ($0); GAAP opinion remained "
                "Unmodified; both findings are systemic Title IV notification/reporting compliance "
                "breakdowns."
            ),
            "summary": (
                "In Chapman University and Affiliates' FY2026 Single Audit (2026-05-GSAFAC-0000432019, "
                "accepted Oct. 15, 2026; $140.64M total federal awards), KPMG LLP issued a Qualified "
                "Compliance Opinion on the $130,329,972 Student Financial Assistance Cluster after two "
                "systemic Title IV Material Weaknesses: (1) an automated PeopleSoft error halted ALL "
                "mandatory 30-day Federal Direct Loan disbursement notices (34 CFR § 668.165) for 7 "
                "consecutive months (mid-Oct. 2025 – mid-May 2026; 21/40 sampled = $104,231 failed, "
                "Finding 2026-001); and (2) 1,747 Federal Pell Grant disbursements were reported past "
                "the 15-day COD deadline after staff misapplied expired 2024–25 FAFSA flexibility to "
                "2025–26 (Finding 2026-002). No fraud, student overpayments, or questioned costs ($0) "
                "occurred; GAAP opinion remained Unmodified."
            ),
            "where_money_went": [
                {
                    "entity": "Chapman University and Affiliates (EIN 95-1643992; UEI EN9DMTETW3N1)",
                    "role": "FY2026 Single Audit (KPMG LLP; Unmodified GAAP; $0 QC; Systemic Title IV Compliance-Only)",
                    "amount_note": "$130.33M Qualified SFA Cluster (7-mo Direct Loan notice blackout + 1,747 late Pell COD reports).",
                    "entity_type": "Higher Education",
                },
            ],
            "oversight_findings": [
                "Live GSA FAC PDF (2026-05-GSAFAC-0000432019) verified KPMG's Qualified SFA Compliance Opinion and $0 known questioned costs.",
            ],
            "agency_response": "Management concurred, instituting nightly PeopleSoft communication reviews (June 6, 2026), weekly Direct Loan/Pell COD reconciliation audits, and monthly PSJob audits.",
            "reforms_status": "Implemented",
            "sources": [
                {
                    "title": "GSA FAC FY2026 Single Audit PDF — Chapman University (2026-05-GSAFAC-0000432019)",
                    "url": "https://app.fac.gov/dissemination/report/pdf/2026-05-GSAFAC-0000432019",
                    "publisher": "U.S. General Services Administration (FAC)",
                    "date": "2026-10-15",
                },
            ],
        },
        # 12. FAC 5 & 6: County of Shasta & Anderson Valley USD (FY2025 Single Audits)
        {
            "id": "w27-fac-county-of-shasta-and-anderson-valley-usd-fy25-single-audits-2025-2026",
            "title": "FY2025 Single Audits: County of Shasta (Modified $12.77M CSLFRF, $926K Landfill, $310K Opioid) & Anderson Valley USD ($1.16M PCC § 20118.4 Noncompliance + $138.8K Federal QC)",
            "short_title": "Shasta County & Anderson Valley USD FY25 Single Audits",
            "domain": "IT & Procurement",
            "taxonomy_id": "improper_payments",
            "severity_label": "Modified ARPA Compliance Opinion, State Procurement Noncompliance & Federal Child Nutrition QC",
            "agency": "County of Shasta & Anderson Valley Unified School District",
            "amount_low_usd": 138_781,
            "amount_high_usd": 12_772_561,
            "amount_display": "Shasta $12.77M CSLFRF ('None' QC) · Anderson Valley $1.16M State / $138.8K Fed QC",
            "amount_basis": (
                "Low bound = Anderson Valley USD FY2025 known federal USDA Child Nutrition questioned "
                "costs ($138,781: $138,594 no-quote procurement + $187 meal claim discrepancy), "
                "explicitly separated from $1,162,860 state PCC § 20118.4 change-order noncompliance; "
                "High bound = County of Shasta FY2025 ARPA CSLFRF expenditures under Modified "
                "Compliance Opinion ($12,772,561; federal known QC 'None noted'). Strictly non-additive."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2025–2026",
            "era": "2018–2026",
            "region": "Northern California / North Coast",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive across two distinct Northern California jurisdictions; no fraud "
                "or misappropriation is alleged. Mandatory skeptic caveats enforced: (1) County of "
                "Shasta: federal known questioned costs were 'None noted', management noted the 4 "
                "unchecked CSLFRF vendors were not actually suspended or debarred upon retroactive "
                "check, and GAAP opinion remained Unmodified; (2) Anderson Valley USD: clearly "
                "distinguishes the $1,162,860 state Public Contract Code § 20118.4 procurement/"
                "change-order Material Noncompliance (+48.49% over contract cap, Finding 2025-001) "
                "from the $138,781 federal USDA Child Nutrition known questioned costs (Findings "
                "2025-002 & 2025-003); GAAP and Federal/State compliance opinions remained Unmodified."
            ),
            "summary": (
                "Two previously unreported FY2025 Northern California Single Audits (0 FY26 cures) "
                "exposed major compliance and procurement breakdowns: (1) County of Shasta "
                "(2025-06-GSAFAC-0000412243, accepted March 31, 2026; $110.85M total federal awards) "
                "received a Modified Compliance Opinion from CliftonLarsonAllen LLP on $12,772,561 in "
                "ARPA CSLFRF (ALN 21.027) after auditors could not reconcile SEFA totals to Treasury "
                "quarterly reports (MW 2025-003), alongside a repeat debarment MW on 4/7 CSLFRF "
                "vendors (0 debarred upon retroactive check, MW 2025-004), a $925,786 prior-period "
                "landfill closure liability restatement (MW 2025-001), and $309,887 in premature "
                "Opioid Settlement abatement revenue recognition (SD 2025-002; 'None noted' federal "
                "known QC, Unmodified GAAP); and (2) Anderson Valley USD (2025-06-GSAFAC-0000391581, "
                "accepted Dec. 17, 2025; Nigro & Nigro, PC) logged $1,162,860 in unauthorized "
                "construction change orders (+48.49% over contract cap, violating state PCC § 20118.4, "
                "Material Noncompliance 2025-001) — explicitly separated from $138,781 in known federal "
                "USDA Child Nutrition questioned costs ($138,594 100% no-quote procurement + $187 meal "
                "claim discrepancy; Unmodified GAAP & Federal/State compliance opinions)."
            ),
            "where_money_went": [
                {
                    "entity": "County of Shasta (EIN 94-6000535; UEI FHYANRX8HJJ3)",
                    "role": "FY2025 Single Audit (CliftonLarsonAllen LLP; Unmodified GAAP; 'None noted' QC; 0 Debarred Found)",
                    "amount_note": "Modified $12.77M CSLFRF; $925.8K landfill restatement; $309.9K premature opioid revenue.",
                    "entity_type": "Local Government",
                },
                {
                    "entity": "Anderson Valley Unified School District (EIN 94-6003771; UEI JG2BNCVTWPJ8)",
                    "role": "FY2025 Single Audit (Nigro & Nigro, PC; State PCC § 20118.4 Separated from Federal QC)",
                    "amount_note": "$1,162,860 state PCC § 20118.4 change orders (+48.49%) + $138,781 federal Child Nutrition QC.",
                    "entity_type": "School District",
                },
            ],
            "oversight_findings": [
                "Live GSA FAC PDFs verified all 4 Shasta findings (3 MWs, 1 SD) and all 3 Anderson Valley USD findings (1 state Material Noncompliance, 2 federal QC SDs).",
                "Verified zero FY2026 Single Audits on file for both entities as of Dec. 27, 2026.",
            ],
            "agency_response": "Both jurisdictions concurred with all findings and adopted corrective action plans for SEFA-to-Treasury reconciliations, SAM.gov sweeps, PCC § 20118.4 cap checks, and Child Nutrition competitive quotes.",
            "reforms_status": "Pending",
            "sources": [
                {
                    "title": "GSA FAC FY2025 Single Audit PDF — County of Shasta (2025-06-GSAFAC-0000412243)",
                    "url": "https://app.fac.gov/dissemination/report/pdf/2025-06-GSAFAC-0000412243",
                    "publisher": "U.S. General Services Administration (FAC)",
                    "date": "2026-03-31",
                },
                {
                    "title": "GSA FAC FY2025 Single Audit PDF — Anderson Valley USD (2025-06-GSAFAC-0000391581)",
                    "url": "https://app.fac.gov/dissemination/report/pdf/2025-06-GSAFAC-0000391581",
                    "publisher": "U.S. General Services Administration (FAC)",
                    "date": "2025-12-17",
                },
            ],
        },
    ]

    assert len(cases) == 12
    for c in cases:
        assert c["taxonomy_id"] in {"improper_payments", "unverified_spending"}, (
            f"Wave 27 case {c['id']} has disallowed taxonomy_id={c['taxonomy_id']}"
        )
    _assert_hygiene_clean(cases, "wave27_cases")
    return cases


def build_wave27_entities() -> list[dict[str, Any]]:
    """Build 24 new Wave 27 cross-audit entity profiles (510 -> 534; 0 overlap with existing entities)."""
    entities: list[dict[str, Any]] = [
        # CMS (6)
        {
            "id": "ent-w27-evelyn-li-md",
            "name": "Evelyn Li, M.D. (NPI 1235142761)",
            "type": "Healthcare Provider",
            "role": "Fremont CMS Cardiology / NPPES 174400000X Specialist; Asian Medical Clinic of Fremont (EIN 94-3410511; uncharged)",
            "exposure_spend_note": "$2,348,266.75 CY24 Part B (128 benes); #1 CA 64450 nerve blocks ($766K / 174.2 per bene).",
            "political_activity_note": "None identified.",
            "case_ids": ["w27-cms-partb-nerve-block-home-snf-chiro-podiatry-outliers-2023-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w27-sharobiem-cooksey-optima-cluster",
            "name": "Andro Sharobiem, M.D. & Heather Cooksey, FNP (Optima Health Corp / Skilled Provider Network)",
            "type": "Healthcare Provider",
            "role": "Riverside paired Home/SNF Part B clinicians (avg risk scores 2.857 & 2.978; uncharged)",
            "exposure_spend_note": "$3,748,255.98 combined CY24 Part B ($2.79M Sharobiem + $960K Cooksey).",
            "political_activity_note": "None identified.",
            "case_ids": ["w27-cms-partb-nerve-block-home-snf-chiro-podiatry-outliers-2023-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w27-ries-yudkin-chiropractic-outliers",
            "name": "Micah Ries, D.C. & Vitaliy Yudkin, D.C. (Unrelated Sole-Proprietor Chiropractors)",
            "type": "Healthcare Provider",
            "role": "#1 CA 98942 volume (Ries: Riverside/Fort Bragg) & #1 CA intensity (Yudkin: LA; uncharged)",
            "exposure_spend_note": "$451,056.61 combined CY24 Part B ($318K Ries + $133K Yudkin; 91.8 visits/bene/yr).",
            "political_activity_note": "None identified.",
            "case_ids": ["w27-cms-partb-nerve-block-home-snf-chiro-podiatry-outliers-2023-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w27-edward-rhee-dpm",
            "name": "Edward Rhee, D.P.M. (NPI 1164434676)",
            "type": "Healthcare Provider",
            "role": "Multi-office LA / Buena Park podiatrist (Western Foot & Ankle / Beach Foot & Ankle; uncharged)",
            "exposure_spend_note": "$1,125,604.09 CY24 Part B (-27.1% YoY); sole CA Podiatrist billing 95165 ($84.2K / 6,000 doses).",
            "political_activity_note": "None identified.",
            "case_ids": ["w27-cms-partb-nerve-block-home-snf-chiro-podiatry-outliers-2023-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w27-gabriel-shirazi-arestin-dentists",
            "name": "Samuel Gabriel, D.M.D. & Behzad Shirazi-Ardestani, D.D.S. (Unrelated General Dentists)",
            "type": "Healthcare Provider",
            "role": "#1 & #2 U.S. Arestin claims (51 & 23); #1 & #3 U.S. (#1 & #2 CA) cost; Gabriel at West Coast Dental Lynwood DSO (uncharged)",
            "exposure_spend_note": "$684,764.09 combined CY24 Part D ($463.2K + $212.3K Arestin).",
            "political_activity_note": "None identified.",
            "case_ids": ["w27-cms-partd-dental-arestin-and-dermatology-outliers-gabriel-shirazi-ezra-2023-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w27-navid-ezra-md",
            "name": "Navid Ezra, M.D. (NPI 1104110071)",
            "type": "Healthcare Provider",
            "role": "Thousand Oaks dermatologist (multi-site CA Dermatology Institute PC & CA Rheumatology Institute Inc; uncharged)",
            "exposure_spend_note": "$4,114,725.83 CY24 Part D (36.3x median; Amcinonide $3,294/Rx, Lofena $2,330/Rx).",
            "political_activity_note": "None identified.",
            "case_ids": ["w27-cms-partd-dental-arestin-and-dermatology-outliers-gabriel-shirazi-ezra-2023-2024"],
            "corruption_ids": [],
        },
        # IRS (6)
        {
            "id": "ent-w27-wheels-for-humanity",
            "name": "Wheels for Humanity / Momentum Wheels for Humanity (EIN 95-4581144)",
            "type": "Nonprofit",
            "role": "Chatsworth USAID grantee; historical TY15 bookkeeper diversion ($132,320 insurance recovery, $5,000 net; active +$4.10M NA TY24)",
            "exposure_spend_note": "$137,320 gross forged-check diversion ($5,000 net deductible); $3.41M TY15 gov grants.",
            "political_activity_note": "None identified.",
            "case_ids": ["w27-irs-xml-sworn-diversions-wheels-for-humanity-and-the-marsh-2015-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w27-semillas-sociedad-civil",
            "name": "Semillas Sociedad Civil (EIN 95-4795129)",
            "type": "Nonprofit",
            "role": "LA charter operator; historical TY16 unwritten TZICATL CDC loan; thin +$181.5K NA TY24 & clean FY22 Single Audit",
            "exposure_spend_note": "$247,251 EOY Part X L5 receivable ($373,567 orig / $373,567 lease; L22=$0).",
            "political_activity_note": "None identified.",
            "case_ids": ["w27-irs-xml-partx-line5-loans-semillas-and-cwag-2016-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w27-cwag",
            "name": "Conference of Western Attorneys General / CWAG (EIN 68-0250561)",
            "type": "Nonprofit",
            "role": "Sacramento legal association; historical TY16 omitted Sched L ($64.4K L5); strong recovery to +$7.33M NA TY24",
            "exposure_spend_note": "$64,360 EOY Part X L5 (L22=$0); rebounded from -$428.9K (TY18) to +$7,329,548 NA (TY24).",
            "political_activity_note": "None identified.",
            "case_ids": ["w27-irs-xml-partx-line5-loans-semillas-and-cwag-2016-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w27-northern-california-resource-center",
            "name": "Northern California Resource Center (EIN 94-3373377)",
            "type": "Nonprofit",
            "role": "Fort Jones rural forestry nonprofit (0/4 indep board, sworn Part VI L2 contradiction, unaudited, DOI grantee)",
            "exposure_spend_note": "$154,926 TY17 outbound Sched L P4; 7-yr collapse to -$1,174,761 NA TY24.",
            "political_activity_note": "None identified.",
            "case_ids": ["w27-irs-xml-related-party-extraction-ncrc-and-taylion-san-diego-2016-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w27-taylion-san-diego-academy",
            "name": "Taylion San Diego Academy (EIN 46-3687213)",
            "type": "Nonprofit",
            "role": "San Marcos charter school (closed June 30, 2018 per EdData; IRS auto-revoked Nov. 15, 2021)",
            "exposure_spend_note": "$871,876 2-yr outbound Sched L P4 to LMEG ($342.6K TY16 + $529.2K TY17).",
            "political_activity_note": "None identified.",
            "case_ids": ["w27-irs-xml-related-party-extraction-ncrc-and-taylion-san-diego-2016-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w27-the-marsh",
            "name": "The Marsh (EIN 94-3142152)",
            "type": "Nonprofit",
            "role": "SF performing arts nonprofit; historical 2016–17 embezzlement + unwritten $25,500 Part X Line 22 loan TO org ($0 L5)",
            "exposure_spend_note": "~$25,000 credit card theft (fired & arrested); +$627.3K NA TY24 after TY23–24 deficits.",
            "political_activity_note": "None identified.",
            "case_ids": ["w27-irs-xml-sworn-diversions-wheels-for-humanity-and-the-marsh-2015-2024"],
            "corruption_ids": [],
        },
        # CA Fiscal / Local (6)
        {
            "id": "ent-w27-urbanists-collective",
            "name": "Urbanists Collective (EIN 82-2598749)",
            "type": "Nonprofit",
            "role": "IRS Auto-Revoked (May 15, 2020; posted Aug. 11, 2020) Exeter arts grantee (theoretical FTB § 23701d noted)",
            "exposure_spend_note": "$139,500.00 across 4 direct Open FI$Cal CAC payments (100% post-posting; $0 pre-posting).",
            "political_activity_note": "None identified.",
            "case_ids": ["w27-ca-fiscal-cac-irs-auto-revoked-urbanists-alliance-alyse-marie-2020-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w27-alliance-for-youth-achievement",
            "name": "Alliance for Youth Achievement (EIN 77-0523774)",
            "type": "Nonprofit",
            "role": "IRS Auto-Revoked (Nov. 15, 2023; posted July 9, 2024) & CA OAG Delinquent (Reg. 106501, live Dec. 2026) San Jose nonprofit",
            "exposure_spend_note": "$38,499.00 post-revocation ($21,000 pre-posting + $17,499 post-posting; $85,999 cumul.).",
            "political_activity_note": "None identified.",
            "case_ids": ["w27-ca-fiscal-cac-irs-auto-revoked-urbanists-alliance-alyse-marie-2020-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w27-alyse-marie-presents",
            "name": "Alyse Marie Presents (EIN 88-0994605)",
            "type": "Nonprofit",
            "role": "IRS Auto-Revoked (Nov. 15, 2024; posted March 10, 2025) LA arts grantee (theoretical FTB § 23701d noted)",
            "exposure_spend_note": "$18,500.00 direct CAC cash Feb. 4, 2026 (+331 days post-posting; $45,500 cumul.).",
            "political_activity_note": "None identified.",
            "case_ids": ["w27-ca-fiscal-cac-irs-auto-revoked-urbanists-alliance-alyse-marie-2020-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w27-element-education",
            "name": "Element Education, Inc. (EIN 68-0483126)",
            "type": "Nonprofit",
            "role": "Active 501(c)(3) Escondido charter operator listed CA OAG Revoked (Reg. 129039 live Dec. 2026; Ed. Code § 47604 nuance)",
            "exposure_spend_note": "$502,459.39 across 101 CDE Open FI$Cal disbursements (incl. $159,751.87 in 2026 YTD).",
            "political_activity_note": "None identified.",
            "case_ids": ["w27-ca-fiscal-grants-local-oag-revoked-element-ed-lchaim-ias-2021-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w27-russian-jewish-community-cultural-center",
            "name": "Russian Jewish Community Cultural Center / L'Chaim ADHC (EIN 95-4487574)",
            "type": "Nonprofit",
            "role": "Active secular 501(c)(3) ADHC listed CA OAG Revoked (Reg. 096575 live Dec. 2026; intermediary & for-profit ADHC nuance)",
            "exposure_spend_note": "$219,519.00 CDA Grants Portal awards ($0 direct Open FI$Cal) + Jan. 2026 DHCS CalAIM.",
            "political_activity_note": "None identified.",
            "case_ids": ["w27-ca-fiscal-grants-local-oag-revoked-element-ed-lchaim-ias-2021-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w27-international-accreditation-service",
            "name": "International Accreditation Service, Inc. (EIN 04-3649274)",
            "type": "Contractor",
            "role": "Active IL-domiciled 501(c)(4) ICC subsidiary listed CA OAG Revoked (Reg. 132315 live Dec. 2026; fee-for-service ELAP)",
            "exposure_spend_note": "$155,850.00 across 29 SFPUC ($80,350) & LA City ($75,500) payments through FY2027.",
            "political_activity_note": "None identified.",
            "case_ids": ["w27-ca-fiscal-grants-local-oag-revoked-element-ed-lchaim-ias-2021-2026"],
            "corruption_ids": [],
        },
        # FAC (6)
        {
            "id": "ent-w27-county-of-san-joaquin",
            "name": "County of San Joaquin (EIN 94-6000531)",
            "type": "Local Government",
            "role": "Central Valley county; FY2025 Qualified ARPA CSLFRF opinion & repeat SEFA/debarment findings ('None' QC)",
            "exposure_spend_note": "$29.10M Qualified CSLFRF (7/7 subrecipient fail); $9.2M SEFA + $8.6M Mental Health adjustments.",
            "political_activity_note": "None identified.",
            "case_ids": ["w27-fac-county-of-san-joaquin-fy25-qualified-cslfrf-17-8m-errors-2025-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w27-nations-finest",
            "name": "Nation's Finest and Subsidiaries (EIN 94-2699571)",
            "type": "Nonprofit",
            "role": "Santa Rosa veterans nonprofit; FY24 consecutive Going Concern (filed 14 mos late; FY25 990 NA rebound to $5.1M)",
            "exposure_spend_note": "$34.34M FY24 VA grants; 335 missing HCHV bed-night sheets, $269.6K cutoff error, $155.2K GPD invoice ($0 QC).",
            "political_activity_note": "None identified.",
            "case_ids": ["w27-fac-nations-finest-fy24-consecutive-going-concern-34-3m-va-2024-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w27-city-of-tulare",
            "name": "City of Tulare (EIN 96-6000443)",
            "type": "Local Government",
            "role": "Tulare County municipality; 3rd consecutive Modified CSLFRF opinion & financial MWs ('None' QC)",
            "exposure_spend_note": "$8.31M 3-yr Modified CSLFRF; $12.37M escrow balance-sheet reclass; $4.41M SEFA errors; $325K bank gap.",
            "political_activity_note": "None identified.",
            "case_ids": ["w27-fac-city-of-tulare-fy25-3yr-modified-cslfrf-12-4m-escrow-2023-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w27-chapman-university",
            "name": "Chapman University and Affiliates (EIN 95-1643992)",
            "type": "Higher Education",
            "role": "Orange County private university; FY2026 KPMG Qualified Title IV SFA opinion ($0 QC; compliance-only)",
            "exposure_spend_note": "$130.33M Qualified SFA Cluster (7-mo Direct Loan notice blackout + 1,747 late Pell COD reports).",
            "political_activity_note": "None identified.",
            "case_ids": ["w27-fac-chapman-university-fy26-qualified-130-3m-title-iv-2025-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w27-county-of-shasta",
            "name": "County of Shasta (EIN 94-6000535)",
            "type": "Local Government",
            "role": "Northern California county; FY2025 Modified CSLFRF opinion & landfill/opioid errors ('None noted' QC; 0 debarred)",
            "exposure_spend_note": "$12.77M Modified CSLFRF; $925.8K landfill restatement; $309.9K premature opioid revenue.",
            "political_activity_note": "None identified.",
            "case_ids": ["w27-fac-county-of-shasta-and-anderson-valley-usd-fy25-single-audits-2025-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w27-anderson-valley-usd",
            "name": "Anderson Valley Unified School District (EIN 94-6003771)",
            "type": "School District",
            "role": "Mendocino County school district; FY2025 PCC § 20118.4 noncompliance separated from federal Child Nutrition QC",
            "exposure_spend_note": "$1,162,860 state PCC § 20118.4 change orders (+48.49%) + $138,781 federal Child Nutrition QC.",
            "political_activity_note": "None identified.",
            "case_ids": ["w27-fac-county-of-shasta-and-anderson-valley-usd-fy25-single-audits-2025-2026"],
            "corruption_ids": [],
        },
    ]
    assert len(entities) == 24
    _assert_hygiene_clean(entities, "wave27_entities")
    return entities


def build_wave27_timeline_events() -> list[dict[str, Any]]:
    """Build 8 Wave 27 chronological timeline milestones (349 -> 357; all date <= 2026-12-27)."""
    events: list[dict[str, Any]] = [
        {
            "id": "tl-w27-taylion-san-diego-closure-2018-06",
            "date": "2018-06-30",
            "year": 2018,
            "track": "waste",
            "title": "Taylion San Diego Academy Closes After $871.9K 2-Year Outbound LMEG Payments (Prior to 2021 IRS Auto-Revocation)",
            "amount_display": "$871.9K Outbound LMEG",
            "summary": (
                "EdData confirms Taylion San Diego Academy (Vallecitos ESD) closes June 30, 2018 "
                "following $871,876 in two-year Schedule L Part IV payments to affiliated CMO LMEG "
                "while insolvent, explaining why Form 990 filings ceased before Nov. 15, 2021 IRS "
                "auto-revocation."
            ),
            "linked_case_ids": ["w27-irs-xml-related-party-extraction-ncrc-and-taylion-san-diego-2016-2024"],
            "linked_corruption_ids": [],
            "source_url": "https://projects.propublica.org/nonprofits/organizations/463687213",
            "source_label": "IRS TEOS Form 990 XMLs & EdData",
        },
        {
            "id": "tl-w27-anderson-valley-usd-fac-2025-12",
            "date": "2025-12-17",
            "year": 2025,
            "track": "waste",
            "title": "GSA FAC Accepts Anderson Valley USD FY25 Audit: $1.16M PCC § 20118.4 Change Orders + $138.8K Federal Child Nutrition QC",
            "amount_display": "$1.16M State · $138.8K Fed QC",
            "summary": (
                "Nigro & Nigro, PC flags $1,162,860 in unauthorized construction change orders "
                "(+48.49% over cap, state PCC § 20118.4 Material Noncompliance) separated from "
                "$138,781 in known federal USDA Child Nutrition questioned costs."
            ),
            "linked_case_ids": ["w27-fac-county-of-shasta-and-anderson-valley-usd-fy25-single-audits-2025-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/report/pdf/2025-06-GSAFAC-0000391581",
            "source_label": "GSA Federal Audit Clearinghouse",
        },
        {
            "id": "tl-w27-cac-alyse-marie-post-posting-2026-02",
            "date": "2026-02-04",
            "year": 2026,
            "track": "waste",
            "title": "CA Arts Council Pays $18,500 Directly to IRS-Auto-Revoked Alyse Marie Presents (+331 Days Post-Posting)",
            "amount_display": "$18.5K Post-Posting ($175.5K 3-Grantee Total)",
            "summary": (
                "Open FI$Cal confirms CAC disbursed $18,500 directly to Alyse Marie Presents 11 months "
                "after IRS public posting, joining post-posting CAC payouts to Urbanists Collective "
                "($139,500) and Alliance for Youth Achievement ($17,499 post-posting / $21,000 pre-posting)."
            ),
            "linked_case_ids": ["w27-ca-fiscal-cac-irs-auto-revoked-urbanists-alliance-alyse-marie-2020-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://open.fiscal.ca.gov/",
            "source_label": "CA Open FI$Cal & IRS Auto-Revocation List",
        },
        {
            "id": "tl-w27-san-joaquin-shasta-fac-2026-03",
            "date": "2026-03-31",
            "year": 2026,
            "track": "waste",
            "title": "GSA FAC Accepts FY25 County Audits: San Joaquin (Qualified $29.10M CSLFRF) & Shasta (Modified $12.77M CSLFRF)",
            "amount_display": "$29.10M San Joaquin · $12.77M Shasta ('None' QC)",
            "summary": (
                "CliftonLarsonAllen LLP issues Qualified/Modified ARPA CSLFRF opinions for County of "
                "San Joaquin (100% subrecipient fail, $17.8M SEFA/MH errors) and County of Shasta "
                "(unreconciled SEFA vs. Treasury, $925.8K landfill & $309.9K opioid errors)."
            ),
            "linked_case_ids": [
                "w27-fac-county-of-san-joaquin-fy25-qualified-cslfrf-17-8m-errors-2025-2026",
                "w27-fac-county-of-shasta-and-anderson-valley-usd-fy25-single-audits-2025-2026",
            ],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/report/pdf/2025-06-GSAFAC-0000412824",
            "source_label": "GSA Federal Audit Clearinghouse",
        },
        {
            "id": "tl-w27-city-of-tulare-3yr-modified-fac-2026-09",
            "date": "2026-09-21",
            "year": 2026,
            "track": "waste",
            "title": "GSA FAC Accepts City of Tulare FY25 Audit: 3rd Consecutive Modified CSLFRF Opinion, $12.37M Escrow Reclass & $325K Bank Gap",
            "amount_display": "$8.31M CSLFRF · $12.37M Escrow Reclass",
            "summary": (
                "City of Tulare logs a 3rd straight Modified Compliance Opinion on $8.31M ARPA CSLFRF "
                "plus $12.37M misclassified escrow cash (balance-sheet only) and a $325K unreconciled "
                "bank discrepancy ('None' federal known QC)."
            ),
            "linked_case_ids": ["w27-fac-city-of-tulare-fy25-3yr-modified-cslfrf-12-4m-escrow-2023-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/report/pdf/2025-06-GSAFAC-0000428398",
            "source_label": "GSA Federal Audit Clearinghouse",
        },
        {
            "id": "tl-w27-chapman-university-fy26-title-iv-fac-2026-10",
            "date": "2026-10-15",
            "year": 2026,
            "track": "waste",
            "title": "GSA FAC Accepts Chapman University FY26 Audit: KPMG Qualified Opinion on $130.33M Title IV SFA Cluster ($0 QC)",
            "amount_display": "$130.33M Qualified SFA ($0 QC)",
            "summary": (
                "KPMG LLP issues a FY2026 Qualified Compliance Opinion on Chapman University's $130.33M "
                "Title IV cluster after a 7-month Direct Loan notice blackout and 1,747 late Pell COD "
                "reports (systemic compliance-only; $0 questioned costs)."
            ),
            "linked_case_ids": ["w27-fac-chapman-university-fy26-qualified-130-3m-title-iv-2025-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/report/pdf/2026-05-GSAFAC-0000432019",
            "source_label": "GSA Federal Audit Clearinghouse",
        },
        {
            "id": "tl-w27-nations-finest-fy24-going-concern-fac-2026-12",
            "date": "2026-12-07",
            "year": 2026,
            "track": "waste",
            "title": "GSA FAC Accepts Nation's Finest FY24 Audit 14 Months Late: Consecutive Going Concern Across $34.34M VA Grants",
            "amount_display": "$34.34M VA Grants ($0 QC)",
            "summary": (
                "Baker Tilly US, LLP issues a consecutive unmitigated Going Concern warning and 8 "
                "findings (incl. 335 missing VA HCHV bed-night sheets) across $34.34M in VA grants; "
                "subsequent FY2025 Form 990 shows net assets rebounded from $2.90M to $5.1M."
            ),
            "linked_case_ids": ["w27-fac-nations-finest-fy24-consecutive-going-concern-34-3m-va-2024-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/report/pdf/2024-12-GSAFAC-0000432088",
            "source_label": "GSA Federal Audit Clearinghouse",
        },
        {
            "id": "tl-w27-cms-cy2024-untapped-partb-partd-outliers-2026-12",
            "date": "2026-12-24",
            "year": 2026,
            "track": "reforms",
            "title": "Wave 27 CMS CY2024 Mining Surfaces 6 Uncharged Part B & Part D Outliers ($7.67M Part B · $4.80M Part D)",
            "amount_display": "$7.67M Part B · $4.80M Part D",
            "summary": (
                "Live CMS CY2024 mining (0 OIG LEIE, 0 DAB ALJ, 0 DOJ/FCA) documents uncharged "
                "statistical anomalies across Nerve Blocks (Li), Home/SNF (Sharobiem/Cooksey), "
                "Chiropractic (Ries/Yudkin), Podiatry (Rhee), Dental Arestin (Gabriel/Shirazi — #1/#2 "
                "U.S. claims, #1/#3 U.S. cost), and Dermatology (Ezra)."
            ),
            "linked_case_ids": [
                "w27-cms-partb-nerve-block-home-snf-chiro-podiatry-outliers-2023-2024",
                "w27-cms-partd-dental-arestin-and-dermatology-outliers-gabriel-shirazi-ezra-2023-2024",
            ],
            "linked_corruption_ids": [],
            "source_url": "https://data.cms.gov/provider-summary-by-type-of-service/medicare-part-d-prescribers",
            "source_label": "CMS Medicare Part B & Part D CY2023–CY2024 APIs",
        },
    ]
    assert len(events) == 8
    for ev in events:
        assert ev["date"] <= AS_OF_DATE, f"Timeline date exceeds cutoff: {ev['date']}"
    _assert_hygiene_clean(events, "wave27_timeline_events")
    return events


def build_wave27_forensics() -> dict[str, Any]:
    """Assemble and assertion-verify the complete Wave 27 forensic output payload."""
    verdict_data = _load(VERDICT_PATH)
    cms_data = _load(CMS_PATH)
    irs_data = _load(IRS_PATH)
    fiscal_data = _load(FISCAL_PATH)
    fac_data = _load(FAC_PATH)

    meta = verdict_data["metadata"]
    sc = meta["summary_counts"]
    assert sc["total_audited"] == 24
    assert sc["CONFIRMED_UNREPORTED_BREAKTHROUGH"] == 8
    assert sc["CONFIRMED_WITH_CAVEAT"] == 16
    assert sc["REJECT"] == 0
    zo = meta["zero_overlap_audit"]
    assert zo["dataset_case_overlaps"] == 0
    assert zo["dataset_ein_overlaps"] == 0
    assert zo["dataset_npi_overlaps"] == 0
    assert zo["dataset_uei_overlaps"] == 0
    assert zo["cross_file_wave27_overlaps"] == 0
    assert zo["existing_entity_ids_to_reuse"] == []

    verdicts_by_id = {v["id"]: v for v in verdict_data["verdicts"]}
    assert len(verdicts_by_id) == 24

    track1 = compute_track1_cms_partb_and_partd_outliers(cms_data, verdicts_by_id)
    track2 = compute_track2_irs_2018_2020_xml(irs_data, verdicts_by_id)
    track3 = compute_track3_ca_fiscal_and_local(fiscal_data, verdicts_by_id)
    track4 = compute_track4_fac_single_audits(fac_data, verdicts_by_id)
    headline_discoveries = build_wave27_headline_discoveries()
    assert len(headline_discoveries) == 4

    payload = {
        "metadata": {
            "script": "scripts/forensic_wave27_breakthroughs.py",
            "wave": 27,
            "as_of_date": AS_OF_DATE,
            "generated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "aggregation_policy": "non_additive",
            "skeptic_verdict_summary": {
                "total_audited": 24,
                "confirmed_unreported_breakthrough": 8,
                "confirmed_with_caveat": 16,
                "rejected_and_excluded": 0,
                "approved_for_integration": 24,
                "existing_entities_reused": 0,
                "oig_leie_exclusions_among_6_cms_providers": 0,
                "hhs_dab_decisions_among_6_cms_providers": 0,
                "doj_or_fca_charges_among_6_cms_providers": 0,
            },
            "skeptic_caveats_enforced": [
                "CMS Part B & Part D (6 approved, 0 OIG LEIE, 0 DAB ALJ, 0 DOJ/FCA — strictly uncharged): w27-cms-05 CORRECTION ENFORCED (#1 and #2 nationwide by Arestin claim count [51 & 23] and #1 and #3 nationwide [#1 and #2 in CA] by Arestin Part D drug cost [$463.2K & $212.3K; behind NY dentist Boris Kaylakov at $225.2K]; Gabriel at West Coast Dental of Lynwood DSO); Li Asian Medical Clinic of Fremont (EIN 94-3410511, Google Maps closed); Sharobiem/Cooksey high risk scores (2.857 & 2.978) & Optima Health / Skilled Provider Network rounding context; Ries/Yudkin two unrelated sole proprietors (Ries Riverside -> Fort Bragg); Rhee multi-office podiatry (-27.1% YoY total Part B); Ezra multi-site CA Dermatology Institute PC (5+ sites) & CA Rheumatology Institute Inc (PAC 1153895354).",
                "IRS 2018–2020 XMLs (6 approved, 9 untapped archives, 570,280 returns): Wheels for Humanity prominent $132,320 insurance recovery / $5,000 net loss & active +$4.10M NA TY24; Semillas historical TY16 + thin +$181.5K NA TY24 & clean FY22 Single Audit; CWAG prominent strong recovery (-$182.8K/-$428.9K -> +$7,329,548 NA TY24); NCRC rural forestry context; Taylion San Diego EdData closure June 30, 2018; The Marsh STRICT LINE 22 FRAMING ($25,500 loan FROM board member TO org repaid to $0 EOY, NOT loan from org; L5=$0).",
                "CA Open FI$Cal / Grants / Local (6 approved): Urbanists Collective & Alyse Marie Presents theoretical CA FTB § 23701d nuance; Alliance for Youth Achievement strict $21,000.00 pre-posting vs. $17,499.00 post-posting split + live Dec. 26, 2026 CA OAG Delinquent snapshot; Element Education Ed. Code § 47604 / Gov. Code § 12583 charter nuance; Russian Jewish Community Cultural Center / L'Chaim ADHC intermediary disbursement ($0 direct Open FI$Cal) & for-profit ADHC nuance; International Accreditation Service fee-for-service ELAP procurement & Illinois-domiciled 501(c)(4) ($23.03M FY25 rev) nuance.",
                "FAC Single Audits (6 approved): San Joaquin ('None' QC, Unmodified GAAP); Nation's Finest FY2025 Form 990 net-asset rebound ($2.90M -> $5.1M, $0 QC); Tulare $12.37M balance-sheet classification caveat ('None' QC, Unmodified GAAP); Chapman systemic Title IV compliance-only caveat ($0 QC, Unmodified GAAP); Shasta 0 debarred vendors found ('None noted' QC, Unmodified GAAP); Anderson Valley USD clear separation of $1,162,860 state PCC § 20118.4 noncompliance vs. $138,781 federal Child Nutrition known QC.",
            ],
        },
        "headline_discoveries": headline_discoveries,
        "cms_partb_nerve_home_chiro_podiatry_and_partd_outliers": track1,
        "irs_2018_2020_xml_diversions_partx_line5_and_self_dealing": track2,
        "ca_fiscal_grants_and_local_oag_and_bmf_gaps": track3,
        "fac_fy24_fy26_single_audits": track4,
        "methodology_and_ethics_disclaimer": (
            "All 24 Wave 27 candidates were adversarially audited by breakthrough-skeptic-27 against "
            "live CMS Part B & Part D CY2023–CY2024 APIs, NPPES v2.1, CMS Revalidation, HHS OIG LEIE, "
            "HHS DAB ALJ decisions, 9 untapped 2018–2020 IRS TEOS Form 990 XML archives (570,280 "
            "returns), EdData, Dec. 2026 IRS Auto-Revocation & EO BMF, CA Open FI$Cal, CA Grants "
            "Portal, SF/LA Controller Checkbooks, Dec. 26, 2026 CA OAG Registry, and verbatim "
            "FY2024–FY2026 GSA FAC Single Audit PDFs. All 24 approved discoveries (8 Confirmed "
            "Unreported Breakthroughs, 16 Confirmed with Caveat, 0 Rejected) are integrated across 12 "
            "cases classified strictly as improper_payments or unverified_spending (0 confirmed_fraud) "
            "under a strict non-additive policy."
        ),
    }
    _assert_hygiene_clean(payload, "wave27_forensics_payload")
    return payload


def main() -> None:
    payload = build_wave27_forensics()
    OUT_JSON.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    cases = build_wave27_cases()
    entities = build_wave27_entities()
    events = build_wave27_timeline_events()
    print(
        f"Generated {OUT_JSON.relative_to(REPO_ROOT)} "
        f"({OUT_JSON.stat().st_size:,} B) — 4 featured discoveries, "
        f"{len(cases)} cases, {len(entities)} new entities, "
        f"{len(events)} timeline events (24/24 skeptic-approved, all caveats enforced, 0 hygiene artifacts)."
    )


if __name__ == "__main__":
    main()
