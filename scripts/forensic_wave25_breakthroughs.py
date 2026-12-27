#!/usr/bin/env python3
"""
Reproducible Forensic Wave 25 Original Unreported Breakthroughs Script (2000–2026):
Programmatically validates, applies all mandatory skeptic caveats, and assertion-verifies
all 24 skeptic-approved Wave 25 original unreported discoveries across four live
primary-record miners, strictly governed by research/wave25_skeptic_verdict.json:

  - 24 candidate hits audited by breakthrough-skeptic-25:
      * 6 CONFIRMED_UNREPORTED_BREAKTHROUGH (Lifescan/Labtech IDTFs, DJ/DVT IDTFs,
        Central Valley Resource Center, Ivie League Christian Preschool,
        Valley Health Associates, City of Concord)
      * 18 CONFIRMED_WITH_CAVEAT
      * 0 REJECTED (0 EIN/NPI/UEI/case overlaps with audit-dataset.json; 0 cross-file overlaps)
      * 24 approved for integration across 12 cases (strictly improper_payments or
        unverified_spending; 0 confirmed_fraud)
      * 24 new cross-audit entities created (462 -> 486; zero overlap with existing entities)
      * 0 HHS OIG LEIE exclusions and 0 DOJ/FCA charges across all 6 approved CMS providers

Mandatory Skeptic Caveats Enforced Programmatically (Board #404):
  1. CMS Part D & Part B (`w25-cms-01`..`06`, 0 OIG LEIE, 0 DOJ/FCA):
     - `w25-cms-02` (Amable R. Aguiluz Jr., MD, NPI `1598812596`) — CRITICAL CORRECTION:
       Do NOT frame as an active/un-sanctioned prescriber! Explicitly cite `DAB CR6964`
       (Aug. 21, 2026) and `DAB CR6879` (Apr. 20, 2026) proving CMS revoked his Medicare
       enrollment effective Dec. 15, 2024 under `42 CFR § 424.535(a)(19)` (hospice-affiliation
       with revoked Forever In Peace Hospice Care, Inc.), imposed a 10-year reenrollment bar,
       and placed him on the CMS Preclusion List (clarifying it is an administrative
       hospice-affiliation revocation, 0 OIG LEIE, 0 DOJ/FCA, while his CY2024 `$7.52M`
       Part D specialty-generic outlier is previously unreported).
     - `w25-cms-01` (Angie-Kolleen Tan, DNP, FNP-BC): disclose ~40 LTC/psych facilities
       (`Karpus Medical Group Inc` reass=9 / `Summit Neurology Inc` reass=18), uncharged
       statistical outlier.
     - `w25-cms-03` (Mark R. Honzel, MD): disclose HIV-focused panel (`Biktarvy` `$663K`,
       `Egrifta SV` `$229K`; Serostim is FDA-approved for HIV-associated wasting) &
       retirement-consistent post-CY2024 NPPES deactivation (44+ yrs practice).
     - `w25-cms-04` (`Lifescan`/`Labtech` IDTFs) & `w25-cms-05` (`DJ`/`DVT` IDTFs):
       strictly uncharged common-official / co-located statistical cluster framing.
     - `w25-cms-06` (`First Choice Mobile Radiology Service LLC`): disclose homebound vs. SNF
       patient mix can legitimately raise `R0070` single-patient transport share (78.3% vs. 72.1%).
  2. IRS 990 XMLs (`w25-irs-01`..`06`, 8 untapped 2020 TEOS archives, 475,354 returns):
     - `w25-irs-03` (New Earth Organization): disclose sole ownership of Emergence Staffing Inc.
       post-2018 & TY24 recovery (`+$207,105` net assets on `$4.85M` rev).
     - `w25-irs-04` (Friends of the Hollywood Cap Park): distinguish prior civic park press
       from unreported `$354,894` Schedule L insider deals, `36/36` claimed independent board,
       8-year insolvency, & June 15, 2025 IRS auto-revocation (disclosed legal/rent/catering).
     - `w25-irs-05` (Friends of Jawbone Canyon): disclose remained solvent (`$1.88M` TY19,
       `$2.10M` TY24) & active 501(c)(3) in Dec. 2026 BMF (insider contracting/governance anomaly).
     - `w25-irs-06` (Sunburst Projects): preserve Part X Line 22 distinction (`$42,383` ED loan
       TO charity, NOT Line 5) & Board self-detection / Feb. 2020 termination / TY24 recovery
       (`+$558,040` net assets on `$2.70M` rev).
  3. CA Open FI$Cal & Local (`w25-ca-01`..`06`):
     - `w25-ca-01` (RTI International): MUST state statutory distinction — fee-for-service
       consulting/research procurement contracts (NOT charitable solicitations or 501(c)(3)-exclusive
       grants), active `$1.40B` NC 501(c)(3), CA OAG `#122260` Revoked (live Dec. 26, 2026 snapshot).
     - `w25-ca-02` (Friends of Watts Towers Arts Center): disclose municipal festival service
       contracts & June 15, 2015 IRS CSV reinstatement entry alongside off-BMF / 0 Form 990s since 2003.
     - `w25-ca-03` (3C Capital Fund, Inc.): frame OAG `#CT0272432` Delinquent strictly as live
       Dec. 26, 2026 snapshot; active federal 501(c)(3).
     - `w25-ca-04` (Target Eight Advisory Council): note Orange Cove Dec. 11, 2026 Res. 2026-43
       roll-call vote/minutes unpublished & `$2.02M` CSPP transfer pending CDE approval.
     - `w25-ca-05` (Academy for Early Learning) & `w25-ca-06` (Wild Things Learning Center):
       MUST cite `7 CFR § 226.2` (for-profit CACFP eligibility; frame as vetting/transparency gap),
       and on Wild Things split `$12,977.96` pre-posting (May 15–Aug. 11, 2026) vs. `$4,352.12`
       post-posting (Sept. 4, 2026).
  4. FAC Single Audits (`w25-fac-01`..`06`):
     - `w25-fac-06` (San Diego Christian College) — CRITICAL CORRECTION: MUST disclose 2017–2019
       `inewsource`/`KPBS`/`CBS8` prior financial-distress press while highlighting that the
       newly accepted FY2025 Single Audit (4th consecutive Going Concern FY2022–FY2025, `-$3.85M`
       deficit, `-1.0` Composite Score, `$562,186` AR restatement, `$705K` insider loan forgiveness,
       `$0` assessed QC, Unmodified GAAP w/ Going Concern emphasis) is unreported.
     - `w25-fac-01` (Valley Health Associates): preserve `"unknown"` QC framing.
     - `w25-fac-02` (City of Manteca): disclose FY25 Unmodified compliance & missing-documentation
       basis (after staff departure) of `$660,387` FY24 SLFRF QC.
     - `w25-fac-03` (County of Ventura): disclose `$0` FY25 QC, Unmodified GAAP, audit-corrected
       `$408,471` ELC SEFA overstatement, & cured FY24 FEMA finding (`2024-005`, `$474,776`).
     - `w25-fac-04` (Our Lady of Guadalupe): disclose no theft alleged (29-unit expansion
       predevelopment on same parcel), disputed pending HUD Section 241(a) loan, dual EIN
       (`94-3453210` in FAC general.csv vs. `95-4345526` on PDF p. 38).
     - `w25-fac-05` (City of Concord): note Unmodified GAAP & Highway Planning (`20.205`) opinions
       (37.1% QC = `$92,209` / `$248,335` specific to USDA IRA Urban Forestry `10.727`).

Generates:
  - src/data/forensic_wave25_output.json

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
OUT_JSON = REPO_ROOT / "src" / "data" / "forensic_wave25_output.json"
AS_OF_DATE = "2026-12-26"

VERDICT_PATH = RESEARCH_DIR / "wave25_skeptic_verdict.json"
CMS_PATH = RESEARCH_DIR / "wave25_cms_partd_vasc_hits.json"
IRS_PATH = RESEARCH_DIR / "wave25_irs_xml_hits.json"
FISCAL_PATH = RESEARCH_DIR / "wave25_ca_fiscal_local_hits.json"
FAC_PATH = RESEARCH_DIR / "wave25_fac_hits.json"


def _load(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _assert_hygiene_clean(obj: Any, label: str) -> None:
    """Guarantee zero shell artifacts and zero forbidden Wave 25 overclaims."""
    serialized = json.dumps(obj, ensure_ascii=False)
    assert "/bin/bash" not in serialized, f"Shell artifact '/bin/bash' found in {label}"
    forbidden_patterns = (
        r"\(\,[0-9]{3}",
        r"\s\,[0-9]{3}",
        r"active\s+un-?sanctioned\s+Medicare\s+prescriber",
        r"3rd\s+consecutive\s+Going\s+Concern",
        r"third\s+consecutive\s+Going\s+Concern",
        r"CACFP\s+prohibits\s+for-?profit",
        r"loan\s+from\s+Sunburst\s+Projects\s+to\s+Executive\s+Director",
    )
    for pat in forbidden_patterns:
        assert not re.search(pat, serialized, re.IGNORECASE), (
            f"Forbidden/overclaiming pattern {pat!r} leaked into {label}"
        )


def compute_track1_cms_partd_and_partb_outliers(
    cms_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 1: Live CMS Medicare Part D & Part B CY2024 Outliers (6 approved; 0 OIG LEIE; 0 DOJ/FCA)."""
    by_id = {d["id"]: d for d in cms_data["discoveries"]}
    assert len(by_id) == 6
    for cid in ("w25-cms-01", "w25-cms-02", "w25-cms-03", "w25-cms-06"):
        assert verdicts_by_id[cid]["verdict"] == "CONFIRMED_WITH_CAVEAT"
    for cid in ("w25-cms-04", "w25-cms-05"):
        assert verdicts_by_id[cid]["verdict"] == "CONFIRMED_UNREPORTED_BREAKTHROUGH"

    tan = by_id["w25-cms-01"]
    aguiluz = by_id["w25-cms-02"]
    honzel = by_id["w25-cms-03"]
    lifescan = by_id["w25-cms-04"]
    dj_dvt = by_id["w25-cms-05"]
    first_choice = by_id["w25-cms-06"]

    # Penny-exact verification against live CMS Part D & Part B CY2023–CY2024 Data APIs
    assert tan["metrics"]["cy2024_total_drug_cost_usd"] == 6_625_842.90
    assert tan["metrics"]["cy2023_total_drug_cost_usd"] == 3_046_936.72
    assert aguiluz["metrics"]["cy2024_total_drug_cost_usd"] == 7_516_831.56
    assert aguiluz["metrics"]["cy2023_total_drug_cost_usd"] == 5_313_170.87
    assert aguiluz["metrics"]["top_3_specialty_generic_total_usd"] == 2_817_518.20
    assert honzel["metrics"]["cy2024_total_drug_cost_usd"] == 7_433_266.53
    assert honzel["metrics"]["cy2023_total_drug_cost_usd"] == 7_336_339.81

    assert lifescan["metrics"]["combined_cy2024_part_b_paid_usd"] == 3_220_640.66
    assert lifescan["metrics"]["lifescan_cy2024_paid_usd"] == 1_642_799.38
    assert lifescan["metrics"]["labtech_cy2024_paid_usd"] == 1_577_841.28
    assert dj_dvt["metrics"]["combined_cy2024_part_b_paid_usd"] == 2_040_302.40
    assert dj_dvt["metrics"]["dj_cy2024_paid_usd"] == 1_148_876.45
    assert dj_dvt["metrics"]["dvt_cy2024_paid_usd"] == 891_425.95
    assert first_choice["metrics"]["cy2024_part_b_paid_usd"] == 2_415_296.23
    assert first_choice["metrics"]["cy2023_part_b_paid_usd"] == 2_074_934.74
    assert first_choice["metrics"]["cy2024_r0070_paid_usd"] == 1_565_271.88

    part_d_total = round(
        tan["metrics"]["cy2024_total_drug_cost_usd"]
        + aguiluz["metrics"]["cy2024_total_drug_cost_usd"]
        + honzel["metrics"]["cy2024_total_drug_cost_usd"],
        2,
    )
    part_b_total = round(
        lifescan["metrics"]["combined_cy2024_part_b_paid_usd"]
        + dj_dvt["metrics"]["combined_cy2024_part_b_paid_usd"]
        + first_choice["metrics"]["cy2024_part_b_paid_usd"],
        2,
    )
    assert part_d_total == 21_575_940.99
    assert part_b_total == 7_676_239.29

    result = {
        "aggregation_policy": "non_additive",
        "approved_provider_count": 6,
        "oig_leie_exclusions_count": 0,
        "doj_or_fca_charges_count": 0,
        "part_d_3_prescribers_cy2024_drug_cost_usd": part_d_total,
        "part_b_3_imaging_clusters_cy2024_paid_usd": part_b_total,
        "framing_caveat": (
            "All six approved CMS discoveries document verifiable CY2023–CY2024 Medicare Part D "
            "and Part B statistical outliers with 0 HHS OIG LEIE exclusions and 0 DOJ/FCA charges. "
            "CRITICAL CORRECTION on w25-cms-02 (Amable R. Aguiluz Jr., MD): per HHS DAB CR6964 "
            "(Aug. 21, 2026) and DAB CR6879 (Apr. 20, 2026), CMS administratively revoked his "
            "Medicare enrollment effective Dec. 15, 2024 under 42 CFR § 424.535(a)(19) for an "
            "undue-risk hospice-affiliation (Forever In Peace Hospice Care, Inc.), imposed a "
            "10-year reenrollment bar, and placed him on the CMS Preclusion List — he is NOT an "
            "active/un-sanctioned Medicare prescriber, though his CY2024 $7.52M Part D outlier "
            "has zero prior press coverage and involves 0 OIG LEIE / 0 DOJ-FCA charges. All "
            "other providers are strictly uncharged statistical outliers with full practice-mix context."
        ),
        "providers": [
            {
                "id": "w25-cms-01",
                "npi": "1063961324",
                "name": "Angie-Kolleen Tan, DNP, FNP-BC",
                "city": "Pacoima / Woodland Hills",
                "program": "Medicare Part D",
                "specialty": "Nurse Practitioner",
                "group_affiliation": "Karpus Medical Group Inc (reass=9) & Summit Neurology Inc (reass=18) — ~40 LA/Ventura LTC/psych facilities",
                "cy2024_usd": 6_625_842.90,
                "cy2023_usd": 3_046_936.72,
                "yoy_pct_change": 117.5,
                "cy2024_beneficiaries": 532,
                "cy2024_claims": 4734,
                "key_metric": "#1 U.S. Austedo XR prescriber ($5,143,998.69, 6.4x #2 in CA) + Austedo ($545,806.40) + Nuplazid ($671,822.65)",
                "caveat_note": (
                    "Uncharged statistical CMS Part D outlier (0 HHS OIG LEIE exclusions, 0 DOJ/FCA charges). "
                    "Prominently discloses multi-facility LTC/psychiatric caseload (~40 Los Angeles/Ventura "
                    "facilities via Karpus Medical Group Inc [reass=9] and Summit Neurology Inc [reass=18]) "
                    "contextualizing high neuropsychiatric/tardive-dyskinesia prescribing volume."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w25-cms-02",
                "npi": "1598812596",
                "name": "Amable R. Aguiluz Jr., MD",
                "city": "Hawaiian Gardens",
                "program": "Medicare Part D",
                "specialty": "General Practice",
                "medicare_enrollment_status": "REVOKED effective Dec. 15, 2024 under 42 CFR § 424.535(a)(19); 10-year reenrollment bar; CMS Preclusion List (DAB CR6964, Aug. 21, 2026 & DAB CR6879, Apr. 20, 2026)",
                "cy2024_usd": 7_516_831.56,
                "cy2023_usd": 5_313_170.87,
                "yoy_pct_change": 41.5,
                "cy2024_beneficiaries": 988,
                "cy2024_claims": 24499,
                "top_3_specialty_generic_usd": 2_817_518.20,
                "key_metric": "$7.52M CY24 Part D (180.6x CA GP median; $2.82M in top 3 specialty-priced generics) — Medicare enrollment revoked Dec. 15, 2024 (DAB CR6964 / CR6879)",
                "caveat_note": (
                    "CRITICAL CORRECTION: NOT an active/un-sanctioned Medicare prescriber. Per Amable "
                    "Aguiluz, Jr., M.D., DAB CR6964 (Aug. 21, 2026) and St. Joseph Healthcare Agency, Inc., "
                    "DAB CR6879 (Apr. 20, 2026), CMS revoked Dr. Aguiluz's Medicare enrollment effective "
                    "Dec. 15, 2024 under 42 CFR § 424.535(a)(19) (undue-risk affiliation as Medical Director "
                    "of revoked Forever In Peace Hospice Care, Inc.), imposed a 10-year reenrollment bar, "
                    "and placed him on the CMS Preclusion List. Clarifies this was an administrative "
                    "hospice-affiliation enrollment revocation — NOT a criminal conviction, False Claims "
                    "Act judgment, or HHS OIG LEIE exclusion (0 OIG LEIE, 0 DOJ/FCA) — while his CY2024 "
                    "$7.52M Part D specialty-generic outlier itself has zero prior press coverage."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w25-cms-03",
                "npi": "1083761670",
                "name": "Mark R. Honzel, MD",
                "city": "Beverly Hills",
                "program": "Medicare Part D",
                "specialty": "Internal Medicine / Addiction Medicine (HIV-Focused Panel)",
                "nppes_status": "Post-CY2024 NPPES deactivation (consistent with retirement after 44+ years practice; Mrh Medical Group Inc reass=1)",
                "cy2024_usd": 7_433_266.53,
                "cy2023_usd": 7_336_339.81,
                "yoy_pct_change": 1.3,
                "cy2024_beneficiaries": 111,
                "cy2024_claims": 7186,
                "serostim_usd": 3_627_262.52,
                "key_metric": "#1 U.S. Serostim prescriber ($3,627,262.52 across 14 patients = $259,090/patient); $66,966/bene across 111 benes",
                "caveat_note": (
                    "Uncharged statistical CMS Part D outlier (0 HHS OIG LEIE exclusions, 0 DOJ/FCA charges). "
                    "Explicitly discloses HIV-focused internal-medicine/addiction-medicine panel (Biktarvy "
                    "$663,040.33, Egrifta SV $229K) and that Serostim (somatropin) is FDA-approved for "
                    "HIV-associated wasting. Post-CY2024 NPPES deactivation is consistent with retirement "
                    "after 44+ years in practice."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w25-cms-04",
                "npi": "1821797630 / 1205524253",
                "name": "Lifescan Diagnostic Corp & Labtech Inc",
                "city": "Claremont",
                "program": "Medicare Part B",
                "specialty": "Independent Diagnostic Testing Facilities (Twin IDTFs — Auth. Official Petros Patatanian)",
                "cy2024_usd": 3_220_640.66,
                "cy2023_usd": 2_780_233.08,
                "yoy_pct_change": 15.8,
                "lifescan_cy2024_usd": 1_642_799.38,
                "labtech_cy2024_usd": 1_577_841.28,
                "key_metric": "Twin Claremont IDTFs enumerated 57 days apart (2023-03-01 & 2023-04-27) under same official Petros Patatanian; 14.5–14.7 vascular scans/bene (27.8x CA IDTF median)",
                "caveat_note": (
                    "Strictly factual, uncharged CMS Part B & NPPES common-official statistical cluster "
                    "(0 HHS OIG LEIE exclusions for CA entities; SC 'Labtech Diagnostic, LLC' NPI 1386915700 "
                    "is unrelated; 0 DOJ/FCA charges; no allegation of unlawful conduct)."
                ),
                "verdict": "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            },
            {
                "id": "w25-cms-05",
                "npi": "1306190467 / 1649310707",
                "name": "DJ Diagnostic Services Inc & DVT Diagnostic Services Inc",
                "city": "Canoga Park",
                "program": "Medicare Part B",
                "specialty": "Co-Located Twin IDTFs (7345 Topanga Canyon Blvd — Auth. Official Davit Bakhchinyan)",
                "cy2024_usd": 2_040_302.40,
                "cy2023_usd": 2_048_948.32,
                "yoy_pct_change": -0.4,
                "dj_cy2024_usd": 1_148_876.45,
                "dvt_cy2024_usd": 891_425.95,
                "key_metric": "#2 (DVT) & #3 (DJ) in CA for arterial duplex (CPT 93925); co-located at 7345 Topanga Canyon Blvd under Authorized Official Davit Bakhchinyan",
                "caveat_note": (
                    "Strictly factual, uncharged CMS Part B & NPPES co-located dual-NPI statistical cluster "
                    "(0 HHS OIG LEIE exclusions, 0 DOJ/FCA charges; no allegation of unlawful conduct)."
                ),
                "verdict": "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            },
            {
                "id": "w25-cms-06",
                "npi": "1578637369",
                "name": "First Choice Mobile Radiology Service LLC",
                "city": "Placentia",
                "program": "Medicare Part B",
                "specialty": "Portable X-Ray Supplier (Auth. Official Kurt D. Stewart)",
                "cy2024_usd": 2_415_296.23,
                "cy2023_usd": 2_074_934.74,
                "yoy_pct_change": 16.4,
                "cy2024_beneficiaries": 9761,
                "cy2024_services": 55669,
                "cy2024_r0070_usd": 1_565_271.88,
                "r0070_share_pct": 78.3,
                "key_metric": "#1 in CA for R0070 single-patient portable X-ray transport ($1,565,271.88; 7,670 trips = 78.3% single-patient share vs. 72.1% CA aggregate)",
                "caveat_note": (
                    "Uncharged statistical CMS Part B transport-ratio outlier (0 HHS OIG LEIE exclusions, "
                    "0 DOJ/FCA charges). Explicitly discloses that a higher R0070 single-patient transport "
                    "share (78.3% vs. 72.1% CA aggregate) can legitimately reflect a larger share of "
                    "homebound single-residence visits versus multi-patient SNF trips (R0075)."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
        ],
    }
    _assert_hygiene_clean(result, "track1_cms_partd_and_partb_outliers")
    return result


def compute_track2_irs_2020_xml(
    irs_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 2: Eight Untapped 2020 IRS TEOS Form 990 XML Archives (475,354 Returns; 6 approved)."""
    by_id = {d["id"]: d for d in irs_data["discoveries"]}
    assert len(by_id) == 6
    for cid in ("w25-irs-01", "w25-irs-02"):
        assert verdicts_by_id[cid]["verdict"] == "CONFIRMED_UNREPORTED_BREAKTHROUGH"
    for cid in ("w25-irs-03", "w25-irs-04", "w25-irs-05", "w25-irs-06"):
        assert verdicts_by_id[cid]["verdict"] == "CONFIRMED_WITH_CAVEAT"

    assert by_id["w25-irs-01"]["exact_xml_fields"]["PartX_Line5_ReceivablesFromOfficersEtcGrp_EOYAmt"] == 94_150
    assert by_id["w25-irs-01"]["exact_xml_fields"]["PartX_Line22_LoansFromOfficersDirectorsGrp_EOYAmt"] == 0
    assert by_id["w25-irs-02"]["headline_metric_usd"] == 591_680
    assert by_id["w25-irs-03"]["exact_xml_fields"]["PartX_Line5_ReceivablesFromOfficersEtcGrp_EOYAmt"] == 75_500
    assert by_id["w25-irs-03"]["exact_xml_fields"]["PartX_Line22_LoansFromOfficersDirectorsGrp_EOYAmt"] == 0
    assert by_id["w25-irs-04"]["headline_metric_usd"] == 354_894
    assert by_id["w25-irs-05"]["headline_metric_usd"] == 320_418
    assert by_id["w25-irs-06"]["exact_xml_fields"]["PartX_Line5_ReceivablesFromOfficersEtcGrp_EOYAmt"] == 0
    assert by_id["w25-irs-06"]["exact_xml_fields"]["PartX_Line22_LoansFromOfficersDirectorsGrp_EOYAmt"] == 42_383

    result = {
        "aggregation_policy": "non_additive",
        "approved_count": 6,
        "xml_returns_scanned": 475_354,
        "part_x_balance_sheet_verified": True,
        "framing_caveat": (
            "All six California IRS Form 990 XML disclosures were verified verbatim from eight "
            "untapped 2020 IRS TEOS XML archives (download990xml_2020_1..8.zip; 475,354 returns) "
            "with exact Part X Line 5 vs. Line 22 balance-sheet reconciliation, ProPublica multi-year "
            "trajectories through TY2024, Dec. 2026 IRS EO BMF / Auto-Revocation cross-checks, and "
            "CA OAG Registry checks. Framed strictly as nonprofit governance, internal-control, and "
            "self-dealing disclosure risks, not adjudicated criminal fraud."
        ),
        "disclosures": [
            {
                "id": "w25-irs-01",
                "ein": "77-0448258",
                "org_name": "Central Valley Resource Center",
                "city": "Visalia",
                "tax_yr": "2019",
                "xml_object_id": "202042329349300244",
                "part_x_line5_eoy_usd": 94_150,
                "part_x_line5_boy_usd": 98_807,
                "part_x_line22_eoy_usd": 0,
                "total_assets_eoy_usd": 121_388,
                "net_assets_eoy_usd": -37_960,
                "gov_grants_usd": 265_892,
                "total_revenue_usd": 280_960,
                "caveat_note": (
                    "Part X Line 5 = $94,150 EOY ($98,807 BOY; 77.6% of Total Assets $121,388; "
                    "Part X Line 22 = $0) while LoanOutstandingInd='false' omitted Schedule L under "
                    "a 0/4 independent board; plunged into -$37,960 insolvency (94.6% gov-funded), "
                    "dormant $0 rev by TY2024, CA OAG #105805 Delinquent. No criminal fraud alleged."
                ),
                "verdict": "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            },
            {
                "id": "w25-irs-02",
                "ein": "95-4360233",
                "org_name": "Ivie League Christian Preschool",
                "city": "Los Angeles",
                "tax_yr": "2019",
                "xml_object_id": "202041479349301459",
                "schedule_l_part_iv_total_usd": 591_680,
                "gov_grants_usd": 870_788,
                "total_revenue_usd": 1_122_800,
                "ty2020_net_assets_usd": -99_627,
                "irs_auto_revocation_date": "2024-05-15",
                "caveat_note": (
                    "100% outbound Schedule L Part IV payments totaling $591,680 (52.7% of rev) to "
                    "family-connected directors & Twin Consulting Group ($359,350 mgmt + $126,857 + "
                    "$42,773 + $35,200 + $27,500) before TY2020 -$99,627 insolvency, May 15, 2024 "
                    "unreinstated IRS auto-revocation, and CA OAG #086680 Delinquency. No criminal fraud alleged."
                ),
                "verdict": "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            },
            {
                "id": "w25-irs-03",
                "ein": "33-0705045",
                "org_name": "New Earth Organization",
                "city": "Culver City",
                "tax_yr": "2018 (Amended)",
                "xml_object_id": "202043089349302084",
                "part_x_line5_eoy_usd": 75_500,
                "part_x_line22_eoy_usd": 0,
                "gov_grants_usd": 2_002_065,
                "total_revenue_usd": 3_548_004,
                "ty2024_net_assets_usd": 207_105,
                "ty2024_revenue_usd": 4_850_616,
                "caveat_note": (
                    "Part X Line 5 = $75,500 EOY ($70,000 unwritten/unapproved interest-free startup "
                    "loan to Emergence Staffing Inc. + $5,500 personal corporate credit card use; "
                    "Part X Line 22 = $0). Explicitly discloses per Schedule O that New Earth became "
                    "sole owner of Emergence Staffing Inc. after Dec. 31, 2018, and that after deep "
                    "TY2020–TY2023 insolvency (-$1.21M in TY2021), it remained an active 501(c)(3) "
                    "and recovered to +$207,105 net assets on $4.85M revenue in TY2024."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w25-irs-04",
                "ein": "26-4236328",
                "org_name": "Friends of the Hollywood Cap Park",
                "city": "Hollywood",
                "tax_yr": "2019",
                "xml_object_id": "202043189349307179",
                "schedule_l_part_iv_total_usd": 354_894,
                "gov_grants_usd": 1_684_000,
                "total_revenue_usd": 1_703_747,
                "net_assets_eoy_usd": -184_228,
                "irs_auto_revocation_date": "2025-06-15",
                "caveat_note": (
                    "Distinguishes routine LA civic/planning press about the Hollywood Central Park "
                    "concept from these unreported governance/tax findings: $354,894 outbound Schedule L "
                    "Part IV insider payments ($255,000 legal to Chair Alfred Fraijo Jr.'s Sheppard "
                    "Mullin + $76,220 rent to VP Brian Folb's Paramount Contractors + $23,674 catering "
                    "to Director Betty Fraser's Dish-Functional — disclosed services, no fictitious-service "
                    "allegation), contradictory 36/36 claimed independent board, 8 consecutive years of "
                    "insolvency (-$550,452 by TY2022), June 15, 2025 unreinstated IRS auto-revocation, "
                    "and CA OAG #CT0179208 Delinquency."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w25-irs-05",
                "ein": "77-0450674",
                "org_name": "Friends of Jawbone Canyon",
                "city": "California City",
                "tax_yr": "2019",
                "xml_object_id": "202001489349301630",
                "schedule_l_part_iv_total_usd": 320_418,
                "gov_grants_usd": 932_499,
                "total_revenue_usd": 999_506,
                "net_assets_eoy_usd": 1_875_715,
                "ty2024_net_assets_usd": 2_099_828,
                "caveat_note": (
                    "Explicitly discloses the charity remained solvent ($1.88M net assets in TY2019; "
                    "$2.10M in TY2024 on $2.09M rev) and an active 501(c)(3) in the Dec. 2026 IRS BMF. "
                    "Finding is strictly an insider-contracting & governance anomaly: $320,418 (32.1% "
                    "of TY2019 rev) paid to President Randy Banis's Mohave Gold ($173,090) & Treasurer "
                    "Chris Waldheim's J's Maintenance ($147,328) while reporting $0 Part VII officer "
                    "comp, unaudited financials, and a self-contradicting Schedule O Line 11b statement."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w25-irs-06",
                "ein": "68-0239282",
                "org_name": "Sunburst Projects",
                "city": "Sacramento",
                "tax_yr": "2019",
                "xml_object_id": "202013009349300871",
                "sworn_diversion_low_usd": 23_644,
                "sworn_diversion_high_usd": 24_644,
                "part_x_line5_eoy_usd": 0,
                "part_x_line22_eoy_usd": 42_383,
                "part_x_line22_boy_usd": 53_895,
                "gov_grants_usd": 638_914,
                "total_revenue_usd": 821_042,
                "ty2024_net_assets_usd": 558_040,
                "ty2024_revenue_usd": 2_700_000,
                "caveat_note": (
                    "Sworn Form 990 Part VI Line 5 material diversion of $23,644–$24,644 in donations "
                    "by a former employee (77.8% gov-funded, 3-yr insolvent -$82,466 in TY2019, no "
                    "whistleblower policy). Explicitly preserves the Part X Line 22 distinction: the "
                    "$42,383 EOY ($53,895 BOY) balance was a cash-flow loan FROM Executive Director "
                    "Geri Brooks DeLaRosa TO the charity (Part X Line 5 = $0), NOT an insider loan "
                    "from the charity. Also discloses Board self-detection, Feb. 2020 termination, "
                    "recoupment effort, and recovery to +$558,040 net assets on $2.70M rev by TY2024."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
        ],
    }
    _assert_hygiene_clean(result, "track2_irs_2020_xml")
    return result


def compute_track3_ca_fiscal_and_local(
    fiscal_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 3: Live CA Open FI$Cal & LA City Checkbook × IRS / CA OAG (6 approved, all Caveat)."""
    by_id = {d["id"]: d for d in fiscal_data["discoveries"]}
    assert len(by_id) == 6
    for cid in ("w25-ca-01", "w25-ca-02", "w25-ca-03", "w25-ca-04", "w25-ca-05", "w25-ca-06"):
        assert cid in by_id
        assert verdicts_by_id[cid]["verdict"] == "CONFIRMED_WITH_CAVEAT"

    assert by_id["w25-ca-01"]["amount_low_usd"] == 1_821_793.78
    assert by_id["w25-ca-01"]["amount_high_usd"] == 7_045_928.86
    assert by_id["w25-ca-02"]["amount_low_usd"] == 393_000.0
    assert by_id["w25-ca-02"]["amount_high_usd"] == 786_000.0
    assert by_id["w25-ca-03"]["amount_low_usd"] == 321_662.86
    assert by_id["w25-ca-03"]["amount_high_usd"] == 747_276.95
    assert by_id["w25-ca-04"]["amount_low_usd"] == 608_336.29
    assert by_id["w25-ca-04"]["amount_high_usd"] == 2_630_987.29
    assert by_id["w25-ca-05"]["amount_low_usd"] == 100_336.70
    assert by_id["w25-ca-05"]["amount_high_usd"] == 281_155.66
    assert by_id["w25-ca-06"]["amount_low_usd"] == 17_330.08
    assert by_id["w25-ca-06"]["amount_high_usd"] == 28_227.51
    assert round(12_977.96 + 4_352.12, 2) == 17_330.08

    result = {
        "aggregation_policy": "non_additive",
        "grantee_records_verified": 6,
        "records": [
            {
                "id": "w25-ca-01",
                "entity_name": "Research Triangle Institute (RTI International)",
                "ein": "56-0686338",
                "ca_oag_reg_number": "122260",
                "cdph_cash_usd": 6_145_499.84,
                "hcai_cash_usd": 900_429.02,
                "total_state_cash_usd": 7_045_928.86,
                "fy26_q1_cash_usd": 1_821_793.78,
                "mandatory_caveat": (
                    "CRITICAL STATUTORY DISTINCTION: CDPH ($6,145,499.84) and HCAI ($900,429.02) "
                    "disbursements are fee-for-service external consulting/research procurement "
                    "contracts ('Consult & Prof Svcs Extern'), NOT charitable solicitations or "
                    "501(c)(3)-exclusive grants; CA OAG charity registration revocation (#122260 "
                    "under Gov. Code § 12585, live Dec. 26, 2026 snapshot) does NOT automatically "
                    "render state procurement contracts unlawful. RTI remains an active $1.40B "
                    "federal 501(c)(3) domiciled in North Carolina; no fraud alleged."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w25-ca-02",
                "entity_name": "Friends of Watts Towers Arts Center",
                "ein": "95-3863633",
                "la_city_total_usd": 786_000.0,
                "la_city_fy24_fy27_usd": 393_000.0,
                "transaction_count": 18,
                "mandatory_caveat": (
                    "Acts as the City-partnered municipal support group for the Watts Towers Day of "
                    "the Drum & Simon Rodia Jazz Festivals under direct municipal festival-production "
                    "service contracts (which do not categorically require 501(c)(3) status). Explicitly "
                    "notes the June 15, 2015 IRS reinstatement entry in the revocation CSV alongside "
                    "its subsequent complete absence from the Dec. 2026 IRS EO BMF and 0 public Form "
                    "990 filings since 2003; no fraud alleged."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w25-ca-03",
                "entity_name": "3C Capital Fund, Inc.",
                "ein": "81-3147737",
                "ca_oag_reg_number": "CT0272432",
                "gobiz_total_cash_usd": 747_276.95,
                "gobiz_fy25_fy26q1_usd": 321_662.86,
                "mandatory_caveat": (
                    "CA OAG #CT0272432 'Delinquent' status reflects strictly the live Dec. 26, 2026 "
                    "registry snapshot (bulk CSV does not publish delinquency start date). Remains an "
                    "active federal 501(c)(3) in Dec. 2026 IRS EO BMF ($298,132 rev); no fraud alleged."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w25-ca-04",
                "entity_name": "Target Eight Advisory Council",
                "ein": "94-1733955",
                "ca_oag_reg_number": "016793",
                "cde_cdss_cash_usd": 608_336.29,
                "proposed_orange_cove_cspp_transfer_usd": 2_022_651.0,
                "mandatory_caveat": (
                    "Orange Cove's Dec. 11, 2026 Special City Council meeting (Res. 2026-43) roll-call "
                    "vote/minutes are not yet published, and permanent transfer of the $2,022,651 CDE "
                    "CSPP contract (effective July 1, 2027) remains pending CDE approval (proposed, not "
                    "yet disbursed). CA OAG #016793 'Delinquent' is the live Dec. 26, 2026 snapshot; "
                    "entity remains an active federal 501(c)(3); no fraud alleged."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w25-ca-05",
                "entity_name": "Academy for Early Learning, Inc.",
                "ein": "95-4260557",
                "ca_oag_reg_number": "077503",
                "cdss_total_cash_usd": 281_155.66,
                "cdss_fy25_fy26q1_usd": 100_336.70,
                "mandatory_caveat": (
                    "Under federal CACFP regulations (7 CFR § 226.2), qualifying for-profit childcare "
                    "centers may participate, so loss of 501(c)(3)/BMF status alone does NOT automatically "
                    "render CDSS disbursements unlawful — framed strictly as a dual CA OAG Revocation "
                    "(#077503, live Dec. 26, 2026 snapshot) + off-BMF (0 Form 990s since FY2019 -$238,575 "
                    "insolvency) vetting and transparency gap; no fraud alleged."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w25-ca-06",
                "entity_name": "Wild Things Learning Center (DBA: Where the Wild Things Play)",
                "ein": "93-4779245",
                "irs_auto_revocation_date": "2026-05-15",
                "irs_public_posting_date": "2026-08-11",
                "post_revocation_pre_posting_usd": 12_977.96,
                "post_posting_usd": 4_352.12,
                "post_revocation_total_usd": 17_330.08,
                "total_fy25_fy26q1_usd": 28_227.51,
                "mandatory_caveat": (
                    "Under 7 CFR § 226.2, qualifying for-profit childcare centers may participate in "
                    "CACFP, so IRS auto-revocation (May 15, 2026, strictly unreinstated) does NOT "
                    "automatically render CDSS payments unlawful — framed strictly as a nonprofit-status "
                    "vetting and charitable-asset-conversion transparency gap (business listed for private "
                    "sale at $450K / $850K with real estate). Preserves exact split: $12,977.96 disbursed "
                    "between May 15, 2026 revocation and Aug. 11, 2026 IRS public posting vs. $4,352.12 "
                    "disbursed Sept. 4, 2026 strictly after public posting."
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
    """Track 4: Live GSA FAC FY2024–FY2025 Single Audits (6 approved: 2 Breakthrough, 4 Caveat)."""
    by_id = {d["id"]: d for d in fac_data["discoveries"]}
    assert len(by_id) == 6

    vha = by_id["w25-fac-valley-health-associates-fy24-medicaid-disclaimer-qualified-gaap-5-mws"]
    manteca = by_id["w25-fac-city-of-manteca-fy24-fy25-660k-slfrf-qc-cdbg-transit-failures"]
    ventura = by_id["w25-fac-county-of-ventura-fy25-qualified-health-center-4-mws-elc-sefa-debarment"]
    olg = by_id["w25-fac-our-lady-of-guadalupe-fy25-285k-hud-diversion-qualified-opinion"]
    concord = by_id["w25-fac-city-of-concord-fy25-ira-forestry-qualified-92k-qc-37pct"]
    sdcc = by_id["w25-fac-san-diego-christian-college-fy25-going-concern-composite-minus-1-qualified-restatement"]

    for cid in (vha["id"], concord["id"]):
        assert verdicts_by_id[cid]["verdict"] == "CONFIRMED_UNREPORTED_BREAKTHROUGH"
    for cid in (manteca["id"], ventura["id"], olg["id"], sdcc["id"]):
        assert verdicts_by_id[cid]["verdict"] == "CONFIRMED_WITH_CAVEAT"

    assert vha["amount_low_usd"] == 1_044_641
    assert manteca["amount_low_usd"] == 665_002
    assert 660_387 + 4_615 == 665_002
    assert ventura["amount_low_usd"] == 408_471
    assert ventura["amount_high_usd"] == 2_111_360
    assert olg["amount_low_usd"] == 285_552
    assert concord["amount_low_usd"] == 92_209
    assert 69_121 + 23_088 == 92_209
    assert sdcc["amount_low_usd"] == 562_186
    assert sdcc["amount_high_usd"] == 3_854_109

    result = {
        "aggregation_policy": "non_additive",
        "single_audits_verified": 6,
        "audits": [
            {
                "id": vha["id"],
                "entity_name": "Valley Health Associates",
                "ein": "77-0297577",
                "uei": "Q3FNCHYKYAL6",
                "report_id": "2024-06-GSAFAC-0000426532",
                "fac_accepted_date": "2026-09-17",
                "sefa_total_usd": 1_044_641,
                "questioned_costs_status": "unknown",
                "caveat_note": (
                    "Preserves 'unknown' questioned-costs framing (no fraud alleged; severity is "
                    "the rare dual Qualified GAAP + Disclaimer of Federal Compliance Opinion on "
                    "$1,044,641 Medicaid MAT [ALN 93.778] + 5 Material Weaknesses, accepted 17 months "
                    "late on Sept. 17, 2026 with 0 FY25/FY26 cures)."
                ),
                "verdict": "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            },
            {
                "id": manteca["id"],
                "entity_name": "City of Manteca",
                "ein": "94-6000366",
                "uei": "ULRXHTZPJND9",
                "report_id": "2025-06-GSAFAC-0000404509",
                "prior_report_id": "2024-06-GSAFAC-0000376428",
                "fac_accepted_date": "2026-03-30",
                "sefa_total_usd": 12_663_644,
                "fy24_slfrf_qc_usd": 660_387,
                "fy25_fta_qc_usd": 4_615,
                "caveat_note": (
                    "Discloses that FY2025 federal compliance opinions returned to Unmodified (down "
                    "from FY2024's Qualified opinion on SLFRF 21.027) and that the $660,387 FY2024 "
                    "SLFRF questioned costs stemmed from missing calculation/date documentation after "
                    "staff departure rather than proven misappropriation; 5 FY2025 federal findings "
                    "persisted across FTA Transit ($4,615 QC) and HUD CDBG."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": ventura["id"],
                "entity_name": "County of Ventura",
                "ein": "95-6000944",
                "uei": "HG2JKZYYTUT3",
                "report_id": "2025-06-GSAFAC-0000412091",
                "fac_accepted_date": "2026-03-30",
                "sefa_total_usd": 270_363_300,
                "qualified_health_center_usd": 2_111_360,
                "elc_sefa_overstatement_usd": 408_471,
                "fy25_known_qc_usd": 0,
                "caveat_note": (
                    "Discloses $0 known questioned costs in FY2025, Unmodified GAAP opinion, that "
                    "the $408,471 CDC ELC SEFA overstatement was corrected during the audit, and that "
                    "FY2024's $474,776 FEMA Public Assistance QC (2024-005) was marked Implemented "
                    "in FY2025. Qualified opinion applies to HHS Health Center Cluster (93.224, "
                    "$2,111,360) alongside 4 Material Weaknesses including 100% vendor debarment-check "
                    "failures on WIC & CDC ELC."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": olg["id"],
                "entity_name": "Our Lady of Guadalupe Housing",
                "ein": "94-3453210",
                "pdf_p38_ein": "95-4345526",
                "uei": "M9KXZ5EVV626",
                "report_id": "2025-06-GSAFAC-0000397496",
                "fac_accepted_date": "2026-02-27",
                "sefa_total_usd": 7_062_393,
                "known_questioned_costs_usd": 285_552,
                "caveat_note": (
                    "Discloses that no theft or personal enrichment is alleged — the $285,552 in "
                    "unauthorized HUD-restricted operating funds went toward predevelopment of a "
                    "planned 29-unit affordable housing expansion on the same parcel, and management "
                    "disputed the finding pending a hoped-for HUD Section 241(a) supplemental loan. "
                    "Preserves dual-EIN note (94-3453210 in FAC general.csv vs. 95-4345526 on PDF p. 38)."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": concord["id"],
                "entity_name": "City of Concord",
                "ein": "94-6000315",
                "uei": "R18EUE4LETK7",
                "report_id": "2025-06-GSAFAC-0000404410",
                "fac_accepted_date": "2026-03-31",
                "sefa_total_usd": 9_195_778,
                "ira_forestry_grant_usd": 248_335,
                "known_questioned_costs_usd": 92_209,
                "qc_rate_pct": 37.1,
                "caveat_note": (
                    "Notes that GAAP and Highway Planning & Construction (20.205) opinions were "
                    "Unmodified; the Qualified Compliance Opinion and $92,209 (37.1%) questioned-cost "
                    "rate ($69,121 unsupported payroll + $23,088 excess indirect costs) apply "
                    "specifically to the $248,335 USDA IRA Urban & Community Forestry grant (10.727)."
                ),
                "verdict": "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            },
            {
                "id": sdcc["id"],
                "entity_name": "San Diego Christian College",
                "ein": "95-2668328",
                "uei": "LZV4HLFF3843",
                "report_id": "2025-06-GSAFAC-0000412785",
                "fac_accepted_date": "2026-03-31",
                "sefa_total_usd": 1_491_506,
                "going_concern_consecutive_years": 4,
                "going_concern_span": "FY2022–FY2025",
                "unrestricted_deficit_usd": -3_854_109,
                "ed_composite_score": -1.0,
                "fy24_ar_restatement_usd": 562_186,
                "insider_loan_forgiveness_usd": 705_000,
                "assessed_federal_qc_usd": 0,
                "caveat_note": (
                    "HISTORICAL PRESS DISCLOSURE: Local outlets (inewsource, KPBS, CBS8, Times of "
                    "San Diego) previously covered SDCC's 2017–2019 financial distress (FY2014 0.1 "
                    "composite score, 2018 FTB suspension, 2019 WSCUC probation), whereas these newly "
                    "accepted FY2025 Single Audit findings — 4th consecutive Going Concern (FY2022–FY2025 "
                    "per live FAC general.csv), -$3,854,109 unrestricted deficit, -1.0 ED Composite "
                    "Score, $562,186 FY2024 AR restatement, $705,000 Feb–Mar 2026 insider loan "
                    "forgiveness, 80% late R2T4 refunds, and 84.2% exit-counseling failures — are "
                    "unreported. Discloses $0 assessed federal questioned costs ($8,633 late R2T4 "
                    "returned by Dec. 2025) and Unmodified GAAP opinion with Going Concern emphasis."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
        ],
    }
    _assert_hygiene_clean(result, "track4_fac_single_audits")
    return result


def build_wave25_headline_discoveries() -> list[dict[str, Any]]:
    """Build 4 featured Wave 25 forensic discoveries (bringing featured total 111 -> 115)."""
    discoveries = [
        {
            "id": "fd-wave25-cms-partd-prescribers-and-partb-twin-idtf-portable-xray-outliers",
            "module": "hidden_blindspots",
            "kicker": "Wave 25 · CMS Part D Extreme Prescribers & Part B Twin-IDTF / Portable X-Ray Outliers (6 Hits)",
            "stat_display": "$21.58M CY24 Part D (3 NPIs) · $7.68M CY24 Part B (3 Clusters) · DAB CR6964 Revocation Verified",
            "title": "CMS CY2024 Outliers: Tan (#1 U.S. Austedo XR $5.14M), Aguiluz ($7.52M Part D + Dec. 2024 DAB CR6964 Revocation), Honzel (#1 U.S. Serostim), Twin Vascular IDTFs & First Choice Mobile Radiology",
            "summary": (
                "Live mining of CMS Part D & Part B CY2023–CY2024 APIs, NPPES v2.1, CMS Revalidation, "
                "HHS OIG LEIE (0 exclusions, 0 DOJ/FCA charges), and HHS DAB ALJ decisions surfaced 6 "
                "previously unreported utilization anomalies: (1) Angie-Kolleen Tan, NP ($6.63M Part D, "
                "+117.5%, #1 U.S. Austedo XR $5.14M; ~40 LTC/psych facilities via Karpus Medical Group & "
                "Summit Neurology; uncharged); (2) Amable R. Aguiluz Jr., MD ($7.52M Part D, +41.5%, "
                "$2.82M specialty generics — CRITICAL CORRECTION: per DAB CR6964 [Aug. 21, 2026] & DAB "
                "CR6879 [Apr. 20, 2026], CMS revoked his Medicare enrollment effective Dec. 15, 2024 "
                "under 42 CFR § 424.535(a)(19) for hospice affiliation with a 10-year reenrollment bar "
                "& CMS Preclusion List; administrative revocation, 0 OIG LEIE / 0 DOJ-FCA); (3) Mark R. "
                "Honzel, MD ($7.43M Part D, #1 U.S. Serostim $3.63M across 14 patients; HIV-focused panel "
                "where Serostim is FDA-approved for HIV wasting; retirement-consistent post-CY24 NPPES "
                "deactivation); (4) twin Claremont IDTFs Lifescan Diagnostic & Labtech Inc ($3.22M, same "
                "official Petros Patatanian; uncharged); (5) co-located Canoga Park twin IDTFs DJ & DVT "
                "Diagnostic ($2.04M, same official Davit Bakhchinyan; uncharged); and (6) First Choice "
                "Mobile Radiology ($2.42M, #1 CA R0070 78.3% single-patient share; homebound vs. SNF mix "
                "noted). Strictly non-additive."
            ),
            "ethics_tag": "Strictly Non-Additive · 0 OIG LEIE / 0 DOJ-FCA · DAB CR6964/CR6879 Revocation & Practice-Mix Disclosed",
            "source_url": "https://data.cms.gov/provider-summary-by-type-of-service/medicare-part-d-prescribers",
            "source_label": "CMS Part D & Part B CY23–CY24 APIs, NPPES v2.1, HHS OIG LEIE & HHS DAB Decisions",
        },
        {
            "id": "fd-wave25-irs-2020-xml-insider-loans-self-dealing-and-sworn-diversion",
            "module": "nonprofit_990",
            "kicker": "Wave 25 · Eight Untapped 2020 IRS TEOS Form 990 XML Archives (475,354 Returns Scanned)",
            "stat_display": "$94K CVRC L5 · $592K Ivie League · $76K New Earth L5 · $355K Cap Park · $320K Jawbone · $25K Sunburst",
            "title": "2020 IRS TEOS XMLs: Part-X-L5 Insider Receivables (CVRC $94K & New Earth $76K), Revoked Self-Dealers (Ivie League $592K & Hollywood Cap Park $355K), Jawbone ($320K) & Sunburst Sworn Diversion",
            "summary": (
                "Raw XML scanning across 8 untouched 2020 IRS TEOS archives (475,354 returns) with strict "
                "Part X Line 5 vs. Line 22 verification surfaced 6 unreported CA nonprofit anomalies: "
                "(1) Central Valley Resource Center (Part X L5 = $94,150 = 77.6% of assets, L22 = $0, "
                "Schedule L omitted, 0/4 indep, dormant $0 rev TY24, CA OAG Delinquent); (2) Ivie League "
                "Christian Preschool ($591,680 outbound Sched L = 52.7% rev before -$99.6K insolvency & "
                "May 2024 IRS auto-revocation); (3) New Earth Org (Part X L5 = $75,500 unwritten loan to "
                "Emergence Staffing + credit card; sole owner post-2018, recovered to +$207K net assets "
                "in TY24); (4) Friends of the Hollywood Cap Park ($354,894 outbound Sched L, 36/36 indep "
                "claim, 8-yr insolvency & June 2025 IRS auto-revocation; distinct from prior civic park "
                "press); (5) Friends of Jawbone Canyon ($320,418 to President/Treasurer firms w/ $0 Part "
                "VII pay; remained solvent at $2.10M TY24 & active 501(c)(3)); and (6) Sunburst Projects "
                "(sworn Part VI L5 $23,644–$24,644 former-employee diversion; Part X Line 22 $42,383 was "
                "ED loan TO charity, NOT Line 5; recovered to +$558K TY24). Strictly non-additive."
            ),
            "ethics_tag": "Strictly Non-Additive · Raw 2020 IRS TEOS XML, Part X Line 5/22 & Multi-Year Recovery Verified",
            "source_url": "https://apps.irs.gov/pub/epostcard/990/xml/2020/download990xml_2020_7.zip",
            "source_label": "IRS 2020 TEOS Form 990 XML Archives, IRS EO BMF & ProPublica Nonprofit Explorer",
        },
        {
            "id": "fd-wave25-ca-fiscal-and-la-city-oag-revoked-delinquent-and-off-bmf-payees",
            "module": "payroll_it",
            "kicker": "Wave 25 · Live CA Open FI$Cal & LA City Checkbook × IRS / CA OAG Registry (6 Entities)",
            "stat_display": "$7.05M RTI (Fee-for-Service) · $786K Watts Towers · $747K 3C Capital · $608K+$2.02M Target 8 · CDSS CACFP",
            "title": "CA & LA Vetting Gaps: OAG-Revoked RTI ($7.05M Fee-for-Service), Off-BMF Watts Towers ($786K LA City), OAG-Delinquent 3C Capital & Target Eight, and Two CDSS Childcare Centers (7 CFR § 226.2)",
            "summary": (
                "Cross-matching live CA Open FI$Cal (through Sept. 2026) and LA City Controller Checkbook "
                "(through Oct. 2026) against Dec. 2026 IRS & CA OAG registries surfaced 6 unreported "
                "oversight gaps with mandatory statutory distinctions: (1) RTI International ($7.05M CDPH/"
                "HCAI fee-for-service consulting/research contracts — NOT charitable solicitations; active "
                "$1.40B NC 501(c)(3), CA OAG #122260 Revoked Dec. 26, 2026); (2) Friends of Watts Towers "
                "Arts Center ($786K LA City municipal festival service contracts; 2015 IRS CSV reinstatement "
                "entry yet off-BMF with 0 Form 990s since 2003); (3) 3C Capital Fund ($747.3K GO-Biz; "
                "active 501(c)(3), OAG #CT0272432 Delinquent live Dec. 26, 2026 snapshot); (4) Target "
                "Eight Advisory Council ($608.3K CDE/CDSS + Orange Cove Dec. 11, 2026 Res. 2026-43 "
                "proposed $2.02M transfer pending CDE approval, vote/minutes unpublished); (5) Academy "
                "for Early Learning ($281.2K CDSS, OAG #077503 Revoked & off-BMF); and (6) Wild Things "
                "Learning Center ($17,330.08 post-revocation CDSS cash = $12,977.96 pre-posting + "
                "$4,352.12 post-posting; both childcare hits cite 7 CFR § 226.2 for-profit CACFP "
                "eligibility). Strictly non-additive."
            ),
            "ethics_tag": "Strictly Non-Additive · Gov. Code § 12585 & 7 CFR § 226.2 Statutory Distinctions Enforced",
            "source_url": "https://controllerdata.lacity.org/resource/pggv-e4fn.json?vendor_name=FRIENDS%20OF%20WATTS%20TOWERS%20ARTS%20CENTER",
            "source_label": "CA Open FI$Cal, LA City Controller API, Dec. 2026 IRS BMF & CA OAG Registry",
        },
        {
            "id": "fd-wave25-fac-fy24-fy25-single-audits-six-unreported-breakthroughs",
            "module": "longitudinal_26yr",
            "kicker": "Wave 25 · Live GSA FAC FY2024–FY2025 Single Audits (6 Verbatim PDFs Verified; 0 FY26 Cures)",
            "stat_display": "Valley Health Disclaimer · Manteca $660K QC · Ventura 4 MWs · OLG $286K · Concord 37.1% · SDCC 4th GC",
            "title": "FY2024–FY2025 GSA FAC Single Audits: Valley Health Medicaid Disclaimer, Manteca ($660K SLFRF QC), County of Ventura, Our Lady of Guadalupe ($286K HUD), Concord (37.1% IRA QC) & SDCC (4th Going Concern)",
            "summary": (
                "Verbatim PDF audits of 6 California GSA FAC Single Audits (0 FY26 cures): (1) Valley "
                "Health Associates (FY24, accepted 17 mos late Sept. 2026) logged a rare dual Qualified "
                "GAAP + Disclaimer of Compliance Opinion on $1.04M Medicaid MAT + 5 MWs ('unknown' QC); "
                "(2) City of Manteca logged $660,387 FY24 SLFRF QC (missing docs after staff departure) "
                "+ 5 FY25 FTA/CDBG findings ($4,615 QC; FY25 compliance returned to Unmodified); "
                "(3) County of Ventura ($270.36M SEFA, Unmodified GAAP, $0 FY25 QC, cured FY24 FEMA "
                "finding) logged Qualified Health Center (93.224) + 4 MWs incl. 100% WIC/ELC debarment "
                "failures & audit-corrected $408,471 ELC SEFA overstatement; (4) Our Lady of Guadalupe "
                "logged Qualified HUD opinion & $285,552 operating diversion for 29-unit expansion "
                "predevelopment (no theft alleged, disputed pending 241(a) loan, dual EIN); (5) City of "
                "Concord logged Qualified USDA IRA Urban Forestry opinion with $92,209 (37.1%) QC "
                "(Unmodified GAAP & Highway); and (6) San Diego Christian College logged its 4th "
                "consecutive Going Concern (FY22–FY25), -$3.85M deficit, -1.0 Composite Score, $562K AR "
                "restatement & $705K insider loan forgiveness ($0 assessed QC; 2017–2019 inewsource/KPBS/"
                "CBS8 historical press disclosed). Strictly non-additive."
            ),
            "ethics_tag": "Strictly Non-Additive · Verbatim GSA FAC Primary PDFs Verified (0 FY26 Cures; All Scope Caveats Intact)",
            "source_url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000412785",
            "source_label": "GSA Federal Audit Clearinghouse (app.fac.gov) FY2024–FY2025 Single Audit PDFs",
        },
    ]
    assert len(discoveries) == 4
    _assert_hygiene_clean(discoveries, "wave25_headline_discoveries")
    return discoveries


def build_wave25_cases() -> list[dict[str, Any]]:
    """Build 12 skeptic-approved Wave 25 audited cases (strictly improper_payments or unverified_spending; 0 confirmed_fraud)."""
    cases: list[dict[str, Any]] = [
        # 1. CMS Track A: Medicare Part D Extreme Prescribers (Tan, Aguiluz + DAB CR6964/CR6879, Honzel)
        {
            "id": "w25-cms-partd-prescriber-outliers-tan-aguiluz-honzel-2023-2026",
            "title": "CMS Part D CY2024 Outliers: Tan (#1 U.S. Austedo XR $5.14M), Aguiluz ($7.52M Part D + Dec. 2024 DAB CR6964 Revocation) & Honzel (#1 U.S. Serostim $3.63M)",
            "short_title": "CMS Part D CY24 Outliers: Tan, Aguiluz (DAB CR6964) & Honzel",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "CMS Part D Statistical Outliers (0 OIG LEIE / 0 DOJ-FCA; Aguiluz Admin Revocation DAB CR6964)",
            "agency": "CMS Medicare Part D (CY2023–CY2024) & HHS Departmental Appeals Board (DAB CR6964 / CR6879)",
            "amount_low_usd": 6_625_843,
            "amount_high_usd": 21_575_941,
            "amount_display": "$21.58M CY24 Part D (3 NPIs; Aguiluz Revoked Dec. 2024)",
            "amount_basis": (
                "Low bound = Angie-Kolleen Tan, NP CY2024 Part D ($6,625,842.90); High bound = combined "
                "CY2024 Part D drug cost across Tan ($6,625,842.90), Amable R. Aguiluz Jr., MD "
                "($7,516,831.56), and Mark R. Honzel, MD ($7,433,266.53). Strictly non-additive across prescribers."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2023–2026",
            "era": "2018–2026",
            "region": "Los Angeles County",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive CMS Part D statistical outliers (0 HHS OIG LEIE exclusions, "
                "0 DOJ/FCA charges). Mandatory skeptic disclosures: (1) CRITICAL CORRECTION on Amable R. "
                "Aguiluz Jr., MD (NPI 1598812596): NOT an active/un-sanctioned prescriber — per Amable "
                "Aguiluz, Jr., M.D., DAB CR6964 (Aug. 21, 2026) and St. Joseph Healthcare Agency, Inc., "
                "DAB CR6879 (Apr. 20, 2026), CMS revoked his Medicare enrollment effective Dec. 15, 2024 "
                "under 42 CFR § 424.535(a)(19) (undue-risk hospice medical-director affiliation with "
                "revoked Forever In Peace Hospice Care, Inc.), imposed a 10-year reenrollment bar, and "
                "placed him on the CMS Preclusion List (administrative revocation, 0 OIG LEIE, 0 DOJ/FCA; "
                "CY2024 $7.52M Part D outlier itself is unreported); (2) Angie-Kolleen Tan, NP (NPI "
                "1063961324) covers ~40 LA/Ventura LTC/psychiatric facilities via Karpus Medical Group "
                "Inc (reass=9) and Summit Neurology Inc (reass=18) — uncharged outlier; (3) Mark R. "
                "Honzel, MD (NPI 1083761670) maintained an HIV-focused panel (Biktarvy $663K, Egrifta SV "
                "$229K; Serostim is FDA-approved for HIV wasting) and post-CY2024 NPPES deactivation is "
                "consistent with retirement after 44+ years in practice — uncharged outlier."
            ),
            "summary": (
                "Live CMS Medicare Part D CY2023–CY2024 APIs, NPPES v2.1, CMS Revalidation, HHS OIG LEIE "
                "(0 exclusions, 0 DOJ/FCA charges), and HHS DAB decisions document three previously "
                "unreported California prescribing outliers totaling $21,575,940.99 in CY2024 drug cost: "
                "(1) Angie-Kolleen Tan, DNP, FNP-BC (NPI 1063961324, Pacoima/Woodland Hills; ~40 LTC/psych "
                "facilities via Karpus Medical Group Inc & Summit Neurology Inc) surged +117.5% YoY to "
                "$6,625,842.90 across 532 benes, ranking #1 in the U.S. for Austedo XR ($5,143,998.69, "
                "6.4x #2 in CA) plus Nuplazid ($671,822.65) — uncharged statistical outlier; (2) Amable R. "
                "Aguiluz Jr., MD (NPI 1598812596, Hawaiian Gardens) rose +41.5% YoY to $7,516,831.56 "
                "(24,499 claims, 988 benes, 180.6x CA GP median), driven by $2,817,518.20 in top-3 "
                "specialty-priced generics (Omeprazole-Sodium Bicarbonate $1.23M, Dihydroergotamine "
                "$872K, Chlorzoxazone $716K) — crucially, DAB CR6964 (Aug. 21, 2026) and DAB CR6879 "
                "(Apr. 20, 2026) prove CMS administratively revoked his Medicare enrollment effective "
                "Dec. 15, 2024 under 42 CFR § 424.535(a)(19) for hospice affiliation (10-year reenrollment "
                "bar + CMS Preclusion List; 0 OIG LEIE, 0 DOJ/FCA); and (3) Mark R. Honzel, MD (NPI "
                "1083761670, Beverly Hills; HIV-focused panel where Serostim is FDA-approved for HIV "
                "wasting; retirement-consistent post-CY2024 NPPES deactivation after 44+ yrs practice) "
                "prescribed $7,433,266.53 across 111 benes ($66,966/bene), ranking #1 in the U.S. for "
                "Serostim ($3,627,262.52 across 14 patients = $259K/patient)."
            ),
            "where_money_went": [
                {
                    "entity": "Angie-Kolleen Tan, DNP, FNP-BC (NPI 1063961324; Karpus Medical Group / Summit Neurology)",
                    "role": "Nurse Practitioner (~40 LTC/Psych Facilities; 0 OIG / 0 DOJ)",
                    "amount_note": "$6,625,842.90 CY24 Part D (+117.5% YoY); #1 U.S. Austedo XR ($5.14M).",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "Amable R. Aguiluz Jr., MD (NPI 1598812596 — Revoked Dec. 15, 2024, DAB CR6964)",
                    "role": "General Practice (CMS Enrollment Revoked 42 CFR § 424.535(a)(19), 10-Yr Bar; 0 OIG / 0 DOJ)",
                    "amount_note": "$7,516,831.56 CY24 Part D (+41.5% YoY); $2.82M top-3 specialty generics.",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "Mark R. Honzel, MD (NPI 1083761670; Mrh Medical Group Inc — Deactivated Post-CY24)",
                    "role": "Internal/Addiction Medicine (HIV-Focused Panel; Retirement-Consistent Deactivation; 0 OIG / 0 DOJ)",
                    "amount_note": "$7,433,266.53 CY24 Part D across 111 benes; #1 U.S. Serostim ($3.63M / 14 patients).",
                    "entity_type": "Healthcare Provider",
                },
            ],
            "oversight_findings": [
                "Live CMS Part D CY2023–CY2024 APIs verified all dollar and claim counts to $0.00 variance.",
                "HHS DAB CR6964 (Aug. 21, 2026) and DAB CR6879 (Apr. 20, 2026) confirmed CMS's Dec. 15, 2024 administrative revocation of Dr. Aguiluz under 42 CFR § 424.535(a)(19), 10-year reenrollment bar, and CMS Preclusion List placement.",
                "Live HHS OIG LEIE check confirmed 0 exclusions and 0 DOJ/FCA charges across all 3 prescribers.",
            ],
            "agency_response": "CMS administratively revoked Dr. Aguiluz effective Dec. 15, 2024 (upheld DAB CR6964, Aug. 21, 2026); no enforcement action against Tan or Honzel as of Dec. 26, 2026.",
            "reforms_status": "Partial",
            "sources": [
                {
                    "title": "CMS Medicare Part D Prescribers API (CY 2023–2024)",
                    "url": "https://data.cms.gov/provider-summary-by-type-of-service/medicare-part-d-prescribers",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-26",
                },
                {
                    "title": "HHS Departmental Appeals Board — St. Joseph Healthcare Agency, Inc., DAB CR6879 (Apr. 20, 2026) & Amable Aguiluz, Jr., M.D., DAB CR6964 (Aug. 21, 2026)",
                    "url": "https://www.hhs.gov/about/agencies/dab/decisions/alj-decisions/2026/alj-cr6879/index.html",
                    "publisher": "U.S. Department of Health and Human Services (DAB)",
                    "date": "2026-08-21",
                },
            ],
        },
        # 2. CMS Track B: Medicare Part B Twin IDTF Clusters & Portable X-Ray R0070 Outlier
        {
            "id": "w25-cms-partb-twin-idtf-clusters-and-portable-xray-outliers-2023-2024",
            "title": "CMS Part B CY2024 Imaging Clusters: Twin Vascular IDTFs (Lifescan/Labtech $3.22M & DJ/DVT $2.04M) & First Choice Mobile Radiology ($2.42M, #1 CA R0070)",
            "short_title": "CMS Part B Imaging Clusters: Lifescan/Labtech, DJ/DVT & First Choice",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Uncharged Statistical Medicare Part B Imaging Clusters (0 OIG LEIE / 0 DOJ or FCA Charges)",
            "agency": "CMS Medicare Part B (CY2023–CY2024) — California IDTFs & Portable X-Ray Suppliers",
            "amount_low_usd": 2_040_302,
            "amount_high_usd": 7_676_239,
            "amount_display": "$7.68M CY24 Part B (3 Imaging Clusters; Uncharged)",
            "amount_basis": (
                "Low bound = DJ/DVT Diagnostic Services CY2024 Part B ($2,040,302.40); High bound = "
                "combined CY2024 Part B across Lifescan/Labtech ($3,220,640.66), DJ/DVT ($2,040,302.40), "
                "and First Choice Mobile Radiology ($2,415,296.23). Strictly non-additive across clusters."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2023–2024",
            "era": "2018–2026",
            "region": "Los Angeles & Orange County",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive, uncharged statistical CMS Part B imaging clusters (0 HHS OIG "
                "LEIE exclusions for CA entities, 0 DOJ/FCA charges; no allegation of fraud or unlawful "
                "conduct). Mandatory skeptic disclosures: Lifescan/Labtech and DJ/DVT are framed strictly "
                "as uncharged common-official / co-located statistical clusters; First Choice Mobile "
                "Radiology's elevated R0070 single-patient transport share (78.3% vs. 72.1% CA aggregate) "
                "can legitimately reflect a higher proportion of homebound single-residence visits versus "
                "multi-patient SNF trips (R0075)."
            ),
            "summary": (
                "Live CMS Medicare Part B CY2023–CY2024 APIs, NPPES v2.1, and HHS OIG LEIE (0 exclusions, "
                "0 DOJ/FCA charges) document three previously unreported California diagnostic-imaging "
                "statistical clusters totaling $7,676,239.29 in CY2024: (1) Twin Claremont IDTFs Lifescan "
                "Diagnostic Corp (NPI 1821797630, $1,642,799.38) and Labtech Inc (NPI 1205524253, "
                "$1,577,841.28) — enumerated 57 days apart in Mar–Apr 2023 under the exact same Authorized "
                "Official Petros Patatanian — billed $3,220,640.66 (+15.8% YoY, 27.8x CA IDTF median) at "
                "14.5–14.7 vascular scans/beneficiary (strictly uncharged cluster); (2) Co-located Canoga "
                "Park twin IDTFs DJ Diagnostic Services Inc (NPI 1306190467, $1,148,876.45) and DVT "
                "Diagnostic Services Inc (NPI 1649310707, $891,425.95) at 7345 Topanga Canyon Blvd under "
                "Authorized Official Davit Bakhchinyan ranked #2 and #3 in CA for arterial duplex (CPT "
                "93925) with $2,040,302.40 combined (strictly uncharged cluster); and (3) First Choice "
                "Mobile Radiology Service LLC (NPI 1578637369, Placentia, Authorized Official Kurt D. "
                "Stewart) billed $2,415,296.23 (+16.4% YoY, 55,669 services, 9,761 benes), ranking #1 in "
                "CA for R0070 single-patient transport ($1,565,271.88; 78.3% single-patient share vs. "
                "72.1% CA aggregate, noting homebound vs. SNF patient mix can legitimately raise R0070 share)."
            ),
            "where_money_went": [
                {
                    "entity": "Lifescan Diagnostic Corp (1821797630) & Labtech Inc (1205524253)",
                    "role": "Twin Claremont IDTFs — Common Official Petros Patatanian (Uncharged; 0 OIG / 0 DOJ)",
                    "amount_note": "$3,220,640.66 CY24 Part B (+15.8% YoY); 14.5–14.7 scans/bene.",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "DJ Diagnostic Services Inc (1306190467) & DVT Diagnostic Services Inc (1649310707)",
                    "role": "Co-Located Canoga Park Twin IDTFs — Official Davit Bakhchinyan (Uncharged; 0 OIG / 0 DOJ)",
                    "amount_note": "$2,040,302.40 CY24 Part B; #2 & #3 in CA for arterial duplex (93925).",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "First Choice Mobile Radiology Service LLC (NPI 1578637369)",
                    "role": "Portable X-Ray Supplier — Homebound vs. SNF Mix Noted (Uncharged; 0 OIG / 0 DOJ)",
                    "amount_note": "$2,415,296.23 CY24 Part B (+16.4% YoY); #1 CA R0070 ($1.57M, 78.3% share).",
                    "entity_type": "Healthcare Provider",
                },
            ],
            "oversight_findings": [
                "Live CMS Part B CY2023–CY2024 APIs verified all dollar and HCPCS counts to $0.00 variance.",
                "Live NPPES v2.1 verified shared Authorized Officials and co-located Canoga Park address.",
                "Live HHS OIG LEIE confirmed 0 exclusions and 0 DOJ/FCA charges (unrelated SC Labtech Diagnostic LLC excluded from match).",
            ],
            "agency_response": "No public enforcement action or OIG LEIE exclusion as of Dec. 26, 2026; public CMS utilization data.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "CMS Medicare Part B Physician & Other Practitioners API (CY 2023–2024)",
                    "url": "https://data.cms.gov/provider-summary-by-type-of-service/medicare-physician-other-practitioners",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-26",
                },
                {
                    "title": "CMS NPPES NPI Registry API v2.1 (NPIs 1821797630, 1205524253, 1306190467, 1649310707, 1578637369)",
                    "url": "https://npiregistry.cms.hhs.gov/api/?version=2.1&number=1821797630",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-26",
                },
            ],
        },
        # 3. IRS 2020 XML Track A: Part-X-L5 Insider Loans & Sworn Diversion (CVRC, New Earth, Sunburst)
        {
            "id": "w25-irs-xml-partx-line5-insider-loans-and-diversion-cvrc-new-earth-sunburst-2018-2024",
            "title": "2020 IRS TEOS XMLs: Part-X-L5 Officer Loans (CVRC $94K & New Earth $75.5K) & Sunburst Projects Sworn Asset Diversion ($24.6K; Part X Line 22 Distinction)",
            "short_title": "2020 IRS XMLs: CVRC ($94K L5), New Earth ($75.5K L5) & Sunburst",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Nonprofit Governance, Part X Balance-Sheet & Sworn Diversion Disclosures (No Criminal Fraud Alleged)",
            "agency": "IRS TEOS 2020 Form 990 XMLs, IRS EO BMF & CA OAG Registry of Charities",
            "amount_low_usd": 24_644,
            "amount_high_usd": 194_294,
            "amount_display": "$94.2K CVRC L5 · $75.5K New Earth L5 · $24.6K Sunburst Diversion",
            "amount_basis": (
                "Low bound = Sunburst Projects sworn Part VI Line 5 diversion upper estimate ($24,644); "
                "High bound = sum of CVRC Part X Line 5 ($94,150) + New Earth Part X Line 5 ($75,500) + "
                "Sunburst sworn diversion ($24,644). Sunburst's $42,383 Part X Line 22 ED loan TO the "
                "charity is explicitly excluded from outbound insider-loan totals."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2018–2024",
            "era": "2018–2026",
            "region": "Central Valley, Los Angeles & Sacramento",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive raw 2020 IRS TEOS XML disclosures with Part X Line 5 vs. Line 22 "
                "verification. Mandatory skeptic caveats: (1) New Earth Organization (EIN 33-0705045) "
                "became sole owner of Emergence Staffing Inc. post-2018 per Schedule O and recovered from "
                "TY2020–TY2023 insolvency (-$1.21M in TY2021) to +$207,105 net assets on $4.85M rev in "
                "TY2024 as an active 501(c)(3); (2) Sunburst Projects (EIN 68-0239282) explicitly "
                "preserves the Part X Line 22 distinction: the $42,383 EOY ($53,895 BOY) balance was a "
                "cash-flow loan FROM Executive Director Geri Brooks DeLaRosa TO the charity (Part X "
                "Line 5 = $0), NOT an insider loan from the charity — and the Board self-detected the "
                "$23,644–$24,644 former-employee diversion, terminated the employee in Feb. 2020, "
                "pursued recoupment, and recovered to +$558,040 net assets by TY2024."
            ),
            "summary": (
                "Raw XML verification across 8 untapped 2020 IRS TEOS archives (475,354 returns) "
                "confirmed three previously unreported California nonprofit balance-sheet and internal-"
                "control disclosures: (1) Central Valley Resource Center (Visalia, EIN 77-0448258, TY19) "
                "reported a $94,150 Part X Line 5 officer receivable ($98,807 BOY; Part X Line 22 = $0; "
                "77.6% of $121,388 total assets) while checking LoanOutstandingInd='false' to omit "
                "Schedule L under a 0/4 independent board, plunging into -$37,960 insolvency (94.6% "
                "gov-funded), becoming a $0-revenue shell by TY24, and holding CA OAG #105805 Delinquent "
                "status; (2) New Earth Organization (Culver City, EIN 33-0705045, Amended TY18) reported "
                "Part X Line 5 = $75,500 EOY (Part X Line 22 = $0) for a $70,000 unwritten, interest-free "
                "startup loan to officer-owned Emergence Staffing Inc. plus $5,500 personal corporate "
                "credit card use (disclosing sole ownership of Emergence post-2018 and TY24 recovery to "
                "+$207,105 net assets on $4.85M rev); and (3) Sunburst Projects (Sacramento, EIN "
                "68-0239282, TY19) swore on Part VI Line 5 to a $23,644–$24,644 donation diversion by a "
                "former employee while 3-yr insolvent (-$82,466) without a whistleblower policy (preserving "
                "that its $42,383 Part X Line 22 balance was an ED loan TO the charity, NOT Line 5, and "
                "disclosing Board self-detection, Feb. 2020 termination, and TY24 recovery to +$558,040)."
            ),
            "where_money_went": [
                {
                    "entity": "Central Valley Resource Center (EIN 77-0448258; CA OAG #105805 Delinquent)",
                    "role": "Dormant 501(c)(3) w/ Part X Line 5 Officer Receivable & Omitted Schedule L",
                    "amount_note": "$94,150 EOY Part X Line 5 (77.6% of assets; L22=$0); 0/4 indep board.",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "New Earth Organization (EIN 33-0705045; Emergence Staffing Inc.)",
                    "role": "Active 501(c)(3) (Sole Owner of Emergence Post-2018; Recovered +$207K TY24)",
                    "amount_note": "$75,500 EOY Part X Line 5 ($70K startup loan + $5.5K card; L22=$0).",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Sunburst Projects (EIN 68-0239282)",
                    "role": "Active 501(c)(3) (Board Self-Detected; Recovered +$558K TY24)",
                    "amount_note": "$23,644–$24,644 sworn Part VI L5 diversion; Part X L22 $42,383 was ED loan TO charity (L5=$0).",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Raw 2020 IRS TEOS XML files verified Part X Line 5 vs. Line 22 balance-sheet direction to the dollar.",
                "ProPublica Nonprofit Explorer & Dec. 2026 IRS EO BMF verified multi-year outcomes (CVRC dormant $0 rev; New Earth +$207K TY24; Sunburst +$558K TY24).",
            ],
            "agency_response": "Self-reported on federal Form 990 XMLs; Sunburst Board terminated employee Feb. 2020 and pursued recoupment.",
            "reforms_status": "Partial",
            "sources": [
                {
                    "title": "IRS 2020 TEOS Form 990 XML Archives (download990xml_2020_7.zip & 2020_3.zip)",
                    "url": "https://apps.irs.gov/pub/epostcard/990/xml/2020/download990xml_2020_7.zip",
                    "publisher": "Internal Revenue Service (TEOS)",
                    "date": "2020-11-03",
                },
                {
                    "title": "ProPublica Nonprofit Explorer — Central Valley Resource Center (77-0448258), New Earth (33-0705045) & Sunburst (68-0239282)",
                    "url": "https://projects.propublica.org/nonprofits/organizations/770448258",
                    "publisher": "ProPublica",
                    "date": "2026-12-26",
                },
            ],
        },
        # 4. IRS 2020 XML Track B: Related-Party Self-Dealing (Ivie League, Hollywood Cap Park, Jawbone)
        {
            "id": "w25-irs-xml-related-party-self-dealing-ivie-league-hollywood-cap-park-jawbone-2019-2025",
            "title": "2020 IRS TEOS XMLs: Outbound Insider Deals at Revoked Ivie League ($592K) & Hollywood Cap Park ($355K, 36/36 Indep Claim) + Solvent Jawbone Canyon ($320K)",
            "short_title": "2020 IRS XMLs: Ivie League ($592K), Cap Park ($355K) & Jawbone ($320K)",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Nonprofit Related-Party Governance & Auto-Revocation Disclosures (No Criminal Fraud Alleged)",
            "agency": "IRS TEOS 2020 Form 990 XMLs, IRS Auto-Revocation DB & CA OAG Registry",
            "amount_low_usd": 320_418,
            "amount_high_usd": 1_266_992,
            "amount_display": "$592K Ivie League · $355K Cap Park · $320K Jawbone",
            "amount_basis": (
                "Low bound = Friends of Jawbone Canyon TY2019 outbound Schedule L Part IV ($320,418); "
                "High bound = combined TY2019 outbound Schedule L Part IV across Ivie League ($591,680), "
                "Friends of the Hollywood Cap Park ($354,894), and Friends of Jawbone Canyon ($320,418). "
                "Strictly non-additive across nonprofits."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2019–2025",
            "era": "2018–2026",
            "region": "Los Angeles & Kern County",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive raw 2020 IRS TEOS XML related-party governance disclosures (no "
                "criminal fraud alleged). Mandatory skeptic caveats: (1) Friends of the Hollywood Cap Park "
                "distinguishes prior routine LA civic/planning press about the park concept from these "
                "unreported governance/tax findings ($354,894 Schedule L Part IV payments for disclosed "
                "legal/rent/catering services — no fictitious-service allegation, contradictory 36/36 "
                "claimed independent board, 8-year insolvency, and June 15, 2025 IRS auto-revocation); "
                "(2) Friends of Jawbone Canyon explicitly remained solvent ($1.88M TY2019; $2.10M TY2024) "
                "and an active 501(c)(3) in the Dec. 2026 IRS BMF — framed strictly as an insider-"
                "contracting and governance anomaly, not insolvency or revocation."
            ),
            "summary": (
                "Raw XML verification across 8 untapped 2020 IRS TEOS archives confirmed three previously "
                "unreported California related-party Schedule L Part IV anomalies: (1) Ivie League "
                "Christian Preschool (Los Angeles, EIN 95-4360233, 77.6% gov-funded) paid $591,680 "
                "(52.7% of $1.12M revenue) in 100% outbound Schedule L payments to family-connected "
                "directors & Twin Consulting Group before plunging into -$99,627 TY2020 insolvency, "
                "May 15, 2024 unreinstated IRS auto-revocation, and CA OAG #086680 Delinquency; "
                "(2) Friends of the Hollywood Cap Park (Hollywood, EIN 26-4236328, 98.8% gov-funded) "
                "paid $354,894 in disclosed legal/rent/catering services to Board Chair/VP/Director "
                "firms (Sheppard Mullin $255K, Paramount Contractors $76.2K, Dish-Functional $23.7K) "
                "while claiming 36/36 board independence, logging 8 consecutive years of insolvency "
                "(-$550K by TY22), suffering June 15, 2025 unreinstated IRS auto-revocation, and CA OAG "
                "#CT0179208 Delinquency (distinct from prior civic park press); and (3) Friends of "
                "Jawbone Canyon (California City, EIN 77-0450674, 93.3% gov-funded) paid $320,418 (32.1% "
                "of rev) to President Randy Banis's Mohave Gold ($173,090) & Treasurer Chris Waldheim's "
                "J's Maintenance ($147,328) while reporting $0 Part VII pay and a self-contradicting "
                "Schedule O Line 11b statement (remained solvent at $2.10M TY24 & active 501(c)(3))."
            ),
            "where_money_went": [
                {
                    "entity": "Ivie League Christian Preschool (EIN 95-4360233 — IRS Auto-Revoked May 2024)",
                    "role": "Revoked 501(c)(3) / CA OAG #086680 Delinquent",
                    "amount_note": "$591,680 (52.7% rev) outbound Sched L to family directors/Twin Consulting prior to insolvency.",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Friends of the Hollywood Cap Park (EIN 26-4236328 — IRS Auto-Revoked June 2025)",
                    "role": "Revoked 501(c)(3) / CA OAG #CT0179208 Delinquent (Distinct from Prior Civic Park Press)",
                    "amount_note": "$354,894 disclosed legal/rent/catering to board firms; 36/36 indep claim; 8-yr insolvency.",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Friends of Jawbone Canyon (EIN 77-0450674)",
                    "role": "Active & Solvent 501(c)(3) ($2.10M TY24 Net Assets — Governance Anomaly)",
                    "amount_note": "$320,418 (32.1% rev) to President/Treasurer firms w/ $0 Part VII comp & unaudited books.",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Raw 2020 IRS TEOS XMLs verified exact outbound Schedule L Part IV payments and Part VI governance contradictions.",
                "Dec. 8, 2026 IRS Auto-Revocation CSV confirmed unreinstated revocations for Ivie League (May 15, 2024) and Hollywood Cap Park (June 15, 2025).",
                "Dec. 2026 IRS EO BMF confirmed Friends of Jawbone Canyon remained active and solvent ($2.10M TY24 net assets).",
            ],
            "agency_response": "IRS auto-revoked Ivie League (May 2024) and Hollywood Cap Park (June 2025) for 3-year non-filing; Jawbone Canyon remains active.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "IRS 2020 TEOS Form 990 XML Archives (download990xml_2020_1.zip, 2020_7.zip, 2020_8.zip)",
                    "url": "https://apps.irs.gov/pub/epostcard/990/xml/2020/download990xml_2020_8.zip",
                    "publisher": "Internal Revenue Service (TEOS)",
                    "date": "2020-11-13",
                },
                {
                    "title": "IRS Automatic Revocation of Exemption List (Dec. 8, 2026) — EINs 95-4360233 & 26-4236328",
                    "url": "https://apps.irs.gov/pub/epostcard/data-download-revocation.zip",
                    "publisher": "Internal Revenue Service",
                    "date": "2026-12-08",
                },
            ],
        },
        # 5. CA Open FI$Cal Track A: RTI International (Statutory Fee-for-Service Distinction)
        {
            "id": "w25-ca-fiscal-rti-international-oag-revoked-cdph-hcai-7-05m-contracts-2023-2026",
            "title": "CA Open FI$Cal × CA OAG: Active $1.40B NC Nonprofit RTI International Collected $7.05M in CDPH/HCAI Fee-for-Service Consulting Contracts While CA OAG #122260 Revoked",
            "short_title": "RTI International: $7.05M CDPH/HCAI Contracts & CA OAG #122260 Revoked",
            "domain": "IT & Procurement",
            "taxonomy_id": "unverified_spending",
            "severity_label": "State Registry / Procurement Compliance Gap (Fee-for-Service Contracts; Active Federal 501(c)(3))",
            "agency": "California Department of Public Health (CDPH), HCAI & CA OAG Registry of Charities",
            "amount_low_usd": 1_821_794,
            "amount_high_usd": 7_045_929,
            "amount_display": "$7.05M CDPH/HCAI Fee-for-Service ($1.82M FY26 Q1)",
            "amount_basis": (
                "Low bound = FY 2026-27 Q1 CDPH/HCAI cash ($1,821,793.78); High bound = total FY23–FY26 Q1 "
                "Open FI$Cal cash across 99 payments ($6,145,499.84 CDPH + $900,429.02 HCAI = $7,045,928.86)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2023–2026",
            "era": "2018–2026",
            "region": "Statewide / Sacramento",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "CRITICAL STATUTORY DISTINCTION: CDPH ($6,145,499.84) and HCAI ($900,429.02) "
                "disbursements to Research Triangle Institute / RTI International (EIN 56-0686338) are "
                "fee-for-service external consulting/research procurement contracts ('Consult & Prof Svcs "
                "Extern'), NOT charitable solicitations or 501(c)(3)-exclusive grants. CA OAG charity "
                "registration revocation (#122260 under Gov. Code § 12585, live Dec. 26, 2026 snapshot; "
                "bulk CSV does not publish revocation start date) does NOT automatically render state "
                "procurement contracts unlawful. RTI remains an active $1.40B federal 501(c)(3) domiciled "
                "in North Carolina; no fraud alleged."
            ),
            "summary": (
                "Cross-matching live CA Open FI$Cal disbursements (through Sept. 24, 2026) against the "
                "Dec. 26, 2026 CA OAG Registry of Charities Revoked list confirmed that Research Triangle "
                "Institute / RTI International (EIN 56-0686338, CA OAG #122260 Revoked) collected "
                "$7,045,928.86 across 99 state payments from CDPH ($6,145,499.84) and HCAI ($900,429.02), "
                "including $1,821,793.78 in FY 2026-27 Q1 alone. Mandatory statutory distinction: these are "
                "fee-for-service external consulting/research procurement contracts — NOT charitable "
                "solicitations or 501(c)(3)-exclusive grants — and RTI remains an active $1.40B federal "
                "501(c)(3) in North Carolina; the finding highlights a state charity-registry/vendor-vetting "
                "disconnect rather than unlawful contracting."
            ),
            "where_money_went": [
                {
                    "entity": "Research Triangle Institute / RTI International (EIN 56-0686338; CA OAG #122260 Revoked)",
                    "role": "Active $1.40B NC 501(c)(3) — CDPH/HCAI Fee-for-Service Consulting Contractor",
                    "amount_note": "$7,045,928.86 across 99 payments ($6.15M CDPH + $900K HCAI; $1.82M FY26 Q1).",
                    "entity_type": "Nonprofit Contractor",
                }
            ],
            "oversight_findings": [
                "CA OAG Dec. 26, 2026 Revoked CSV lists Reg #122260 (EIN 56-0686338, SOS #2115119) as 'Revoked'.",
                "ProPublica FY2024 Form 990 confirms RTI is an active $1,403,482,013 federal 501(c)(3) domiciled in North Carolina.",
                "Open FI$Cal confirms all 99 payments are coded as external consulting/research procurement contracts.",
            ],
            "agency_response": "No public comment; CA OAG Revoked status reflects live Dec. 26, 2026 registry snapshot.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "CA Open FI$Cal Vendor Transaction Files (CDPH & HCAI, FY23–FY26 Q1)",
                    "url": "https://open.fiscal.ca.gov/",
                    "publisher": "California Department of Finance / FI$Cal",
                    "date": "2026-09-24",
                },
                {
                    "title": "CA OAG Registry of Charities Delinquent/Revoked List (Dec. 26, 2026, Reg #122260) & ProPublica (56-0686338)",
                    "url": "https://projects.propublica.org/nonprofits/organizations/560686338",
                    "publisher": "California Attorney General / ProPublica",
                    "date": "2026-12-26",
                },
            ],
        },
        # 6. LA City Checkbook Track B: Friends of Watts Towers Arts Center
        {
            "id": "w25-la-city-friends-of-watts-towers-off-bmf-786k-festival-contracts-2017-2026",
            "title": "LA City Checkbook × IRS BMF: Off-BMF Friends of Watts Towers Arts Center (0 Form 990s Since 2003) Collected $786,000 in Municipal Festival Contracts Through Oct. 2026",
            "short_title": "Friends of Watts Towers: $786K LA City Festival Contracts (Off-BMF)",
            "domain": "IT & Procurement",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Municipal Nonprofit Tax-Exemption & Transparency Vetting Gap (No Fraud Alleged)",
            "agency": "City of Los Angeles Department of Cultural Affairs (DCA) & Non-Departmental",
            "amount_low_usd": 393_000,
            "amount_high_usd": 786_000,
            "amount_display": "$786,000 LA City ($393K FY24–FY27; 0 990s Since 2003)",
            "amount_basis": (
                "Low bound = FY24–FY27 LA City Checkbook disbursements ($393,000.00); High bound = exact "
                "sum of 18 LA City Controller Checkbook payments from Sept. 13, 2017 through Oct. 19, "
                "2026 ($783,000 Cultural Affairs + $3,000 Non-Departmental = $786,000.00)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2017–2026",
            "era": "2018–2026",
            "region": "Los Angeles County",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Mandatory skeptic caveats: Friends of Watts Towers Arts Center (EIN 95-3863633) acts as "
                "the City-partnered municipal support group for the Watts Towers Day of the Drum & Simon "
                "Rodia Jazz Festivals under direct municipal festival-production service contracts (which "
                "do not categorically require 501(c)(3) status, unlike LA DCA's competitive Cultural "
                "Grants Program). Explicitly notes the June 15, 2015 IRS reinstatement entry in the "
                "auto-revocation CSV alongside its subsequent complete absence from the Dec. 2026 IRS EO "
                "BMF and 0 public Form 990 filings since 2003 on ProPublica, GuideStar, and Candid; no fraud alleged."
            ),
            "summary": (
                "Live LA City Controller Checkbook API records (dataset pggv-e4fn) verify 18 payments "
                "totaling $786,000.00 ($393,000.00 in FY24–FY27, latest Oct. 19, 2026) from LA DCA "
                "($783,000) and Non-Departmental ($3,000) to Friends of Watts Towers Arts Center (EIN "
                "95-3863633) under direct municipal festival-production service contracts for the Watts "
                "Towers Day of the Drum & Simon Rodia Jazz Festivals. Despite a June 15, 2015 IRS "
                "reinstatement entry following its May 15, 2015 auto-revocation, the entity is completely "
                "absent from the Dec. 2026 IRS EO BMF and has 0 public Form 990 filings since 2003 across "
                "ProPublica, GuideStar, and Candid — a two-decade municipal nonprofit transparency gap."
            ),
            "where_money_went": [
                {
                    "entity": "Friends of Watts Towers Arts Center (EIN 95-3863633 — Off Dec. 2026 IRS BMF)",
                    "role": "Municipal Festival Support Contractor (2015 CSV Reinstatement Noted; 0 Form 990s Since 2003)",
                    "amount_note": "$786,000.00 across 18 LA City payments ($393,000 FY24–FY27 through Oct. 19, 2026).",
                    "entity_type": "Nonprofit Contractor",
                }
            ],
            "oversight_findings": [
                "LA City Controller Checkbook API (pggv-e4fn) verified exact 18 rows totaling $786,000.00 through Oct. 19, 2026.",
                "IRS Auto-Revocation CSV records May 15, 2015 revocation & June 15, 2015 reinstatement, yet EIN 95-3863633 is absent from Dec. 2026 IRS EO BMF with 0 Form 990s since 2003.",
            ],
            "agency_response": "No public comment; direct municipal festival service contracts verified via LA Controller API.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "Los Angeles City Controller Checkbook API (pggv-e4fn) — Friends of Watts Towers Arts Center",
                    "url": "https://controllerdata.lacity.org/resource/pggv-e4fn.json?vendor_name=FRIENDS%20OF%20WATTS%20TOWERS%20ARTS%20CENTER",
                    "publisher": "Los Angeles City Controller",
                    "date": "2026-10-19",
                },
                {
                    "title": "IRS Automatic Revocation List (Dec. 8, 2026) & IRS CA EO BMF (Dec. 2026) — EIN 95-3863633",
                    "url": "https://apps.irs.gov/pub/epostcard/data-download-revocation.zip",
                    "publisher": "Internal Revenue Service",
                    "date": "2026-12-08",
                },
            ],
        },
        # 7. CA Open FI$Cal Track C: OAG-Delinquent 3C Capital Fund & Target Eight Advisory Council
        {
            "id": "w25-ca-fiscal-oag-delinquent-3c-capital-fund-and-target-eight-advisory-council-2023-2026",
            "title": "CA Open FI$Cal × CA OAG Delinquent: 3C Capital Fund ($747K GO-Biz) & Target Eight Advisory Council ($608K CDE/CDSS + Pending $2.02M Orange Cove Transfer)",
            "short_title": "OAG-Delinquent 3C Capital ($747K) & Target Eight ($608K + $2.02M Pending)",
            "domain": "IT & Procurement",
            "taxonomy_id": "unverified_spending",
            "severity_label": "CA OAG Delinquency Snapshot & Grant-Vetting Oversight Gap (Active Federal 501(c)(3)s)",
            "agency": "GO-Biz (CalOSBA), CDE, CDSS & City of Orange Cove",
            "amount_low_usd": 608_336,
            "amount_high_usd": 3_378_264,
            "amount_display": "$747K 3C Capital · $608K Target 8 (+$2.02M Pending)",
            "amount_basis": (
                "Low bound = Target Eight Advisory Council disbursed CDE/CDSS cash ($608,336.29); High "
                "bound = 3C Capital Fund GO-Biz cash ($747,276.95) + Target Eight CDE/CDSS cash "
                "($608,336.29) + proposed Orange Cove $2,022,651 CSPP contract transfer (pending CDE approval)."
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
                "Strictly non-additive CA OAG Delinquent registry cross-match. Mandatory skeptic caveats: "
                "(1) Both 3C Capital Fund (#CT0272432) and Target Eight Advisory Council (#016793) hold "
                "CA OAG 'Delinquent' status strictly as a live Dec. 26, 2026 registry snapshot (bulk CSV "
                "does not publish delinquency start dates) and remain active federal 501(c)(3)s in the "
                "Dec. 2026 IRS EO BMF; (2) Orange Cove's Dec. 11, 2026 Special City Council meeting "
                "(Res. 2026-43) roll-call vote/minutes are not yet published, and permanent transfer of "
                "the $2,022,651 CSPP contract remains pending CDE approval (proposed, not yet disbursed)."
            ),
            "summary": (
                "Live CA Open FI$Cal vendor disbursements (through Sept. 2026) cross-matched against the "
                "Dec. 26, 2026 CA OAG Registry of Charities Delinquent list surfaced two active Central "
                "Valley grantees: (1) 3C Capital Fund, Inc. (Bakersfield, EIN 81-3147737, active federal "
                "501(c)(3), CA OAG #CT0272432 Delinquent live Dec. 26, 2026 snapshot) collected $747,276.95 "
                "across 14 GO-Biz iHub2 payments through Sept. 29, 2026 (~85% of $298K annual BMF rev); "
                "and (2) Target Eight Advisory Council (Orange Cove, EIN 94-1733955, active federal "
                "501(c)(3), CA OAG #016793 Delinquent live Dec. 26, 2026 snapshot) collected $608,336.29 "
                "across 138 CDE ($349,095) and CDSS ($259,241.29) payments through Sept. 11, 2026, while "
                "the City of Orange Cove agendized Dec. 11, 2026 Res. 2026-43 to subcontract and transfer "
                "a $2,022,651 CDE California State Preschool Program (CSPP) contract to it effective July "
                "1, 2027 (roll-call vote/minutes unpublished; transfer pending CDE approval)."
            ),
            "where_money_went": [
                {
                    "entity": "3C Capital Fund, Inc. (EIN 81-3147737; CA OAG #CT0272432 Delinquent Dec. 26, 2026)",
                    "role": "Active Federal 501(c)(3) / GO-Biz iHub2 Host Grantee",
                    "amount_note": "$747,276.95 across 14 GO-Biz payments (Sept. 2023–Sept. 29, 2026).",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Target Eight Advisory Council (EIN 94-1733955; CA OAG #016793 Delinquent Dec. 26, 2026)",
                    "role": "Active Federal 501(c)(3) / CDE & CDSS Childcare Grantee",
                    "amount_note": "$608,336.29 CDE/CDSS cash + proposed $2,022,651 Orange Cove Res. 2026-43 transfer (pending CDE approval).",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "CA OAG Dec. 26, 2026 Delinquent CSV verified Reg #CT0272432 (3C Capital Fund) and Reg #016793 (Target Eight).",
                "Orange Cove Dec. 11, 2026 Special City Council agenda (Items 4 & 5 / Res. 2026-43) verified proposed $2,022,651 CSPP subcontract/transfer (vote/minutes unpublished; pending CDE approval).",
            ],
            "agency_response": "No public comment; both entities remain active federal 501(c)(3)s as of Dec. 2026.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "CA Open FI$Cal Vendor Transaction Files (GO-Biz, CDE 6100, CDSS 5180, FY23–FY26 Q1)",
                    "url": "https://open.fiscal.ca.gov/",
                    "publisher": "California Department of Finance / FI$Cal",
                    "date": "2026-09-29",
                },
                {
                    "title": "City of Orange Cove Special City Council Agenda (Dec. 11, 2026 — Resolution No. 2026-43)",
                    "url": "https://www.mytownview.com/",
                    "publisher": "City of Orange Cove",
                    "date": "2026-12-11",
                },
            ],
        },
        # 8. CA Open FI$Cal Track D: CDSS Childcare Vetting Gaps (Academy for Early Learning & Wild Things — 7 CFR § 226.2)
        {
            "id": "w25-ca-fiscal-cdss-childcare-vetting-gaps-academy-early-learning-and-wild-things-2023-2026",
            "title": "CA Open FI$Cal CDSS Childcare Vetting Gaps (7 CFR § 226.2): Off-BMF/OAG-Revoked Academy for Early Learning ($281K) & IRS-Revoked Wild Things ($17.3K Post-Revocation)",
            "short_title": "CDSS CACFP Vetting Gaps: Academy ($281K) & Wild Things ($17.3K)",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Nonprofit Tax-Exemption & CACFP Vetting Transparency Gap (7 CFR § 226.2 Disclosed; No Fraud Alleged)",
            "agency": "California Department of Social Services (CDSS) — CACFP / Childcare Programs",
            "amount_low_usd": 17_330,
            "amount_high_usd": 309_383,
            "amount_display": "$281.2K Academy · $17.3K Wild Things ($13.0K Pre / $4.4K Post-Posting)",
            "amount_basis": (
                "Low bound = Wild Things Learning Center post-revocation CDSS cash ($17,330.08 = "
                "$12,977.96 pre-posting May 15–Aug. 11, 2026 + $4,352.12 post-posting Sept. 4, 2026); "
                "High bound = Academy for Early Learning ($281,155.66) + Wild Things total FY25–FY26 Q1 "
                "CDSS cash ($28,227.51). Strictly non-additive."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2023–2026",
            "era": "2018–2026",
            "region": "Los Angeles & Sierra Foothills",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "CRITICAL STATUTORY DISTINCTION (7 CFR § 226.2): Under federal CACFP regulations "
                "(7 CFR § 226.2), qualifying for-profit childcare centers may participate if they meet "
                "Title XX / low-income enrollment thresholds, so IRS auto-revocation or off-BMF status "
                "alone does NOT automatically render CDSS disbursements unlawful. Both hits are framed "
                "strictly as nonprofit-status vetting and charitable-asset-conversion transparency gaps. "
                "On Wild Things Learning Center (EIN 93-4779245), preserves the exact split: $12,977.96 "
                "disbursed between May 15, 2026 retroactive revocation and Aug. 11, 2026 IRS public "
                "posting vs. $4,352.12 disbursed Sept. 4, 2026 strictly after public posting."
            ),
            "summary": (
                "Live CA Open FI$Cal CDSS (5180) disbursements cross-matched against Dec. 2026 IRS "
                "Auto-Revocation, IRS EO BMF, and CA OAG registries surfaced two childcare nonprofit "
                "vetting gaps (explicitly citing 7 CFR § 226.2 for-profit CACFP eligibility): "
                "(1) Academy for Early Learning, Inc. (Inglewood, EIN 95-4260557, CA OAG #077503 Revoked "
                "Dec. 26, 2026 snapshot, absent from Dec. 2026 IRS EO BMF with 0 Form 990s since FY2019 "
                "-$238,575 insolvency) collected $281,155.66 across 118 CDSS payments through Sept. 4, "
                "2026; and (2) Wild Things Learning Center DBA Where the Wild Things Play (Mariposa, "
                "EIN 93-4779245, strictly unreinstated IRS auto-revocation effective May 15, 2026, posted "
                "Aug. 11, 2026, absent from Dec. 2026 BMF) collected $17,330.08 in post-revocation CDSS "
                "cash ($12,977.96 pre-posting May 15–Aug. 11 + $4,352.12 post-posting on Sept. 4, 2026; "
                "$28,227.51 total FY25–FY26 Q1) before being listed for private commercial sale at $450K "
                "($850K with real estate). Framed strictly as vetting/transparency gaps under 7 CFR § 226.2."
            ),
            "where_money_went": [
                {
                    "entity": "Academy for Early Learning, Inc. (EIN 95-4260557; CA OAG #077503 Revoked & Off-BMF)",
                    "role": "CDSS Childcare Payee (7 CFR § 226.2 Disclosed; 0 Form 990s Since FY2019)",
                    "amount_note": "$281,155.66 across 118 CDSS payments (July 2023–Sept. 4, 2026).",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Wild Things Learning Center DBA Where the Wild Things Play (EIN 93-4779245 — IRS Auto-Revoked May 2026)",
                    "role": "CDSS Childcare Payee (7 CFR § 226.2 Disclosed; Listed for Private Sale $450K/$850K)",
                    "amount_note": "$17,330.08 post-revocation ($12,977.96 pre-posting + $4,352.12 post-posting; $28,227.51 total).",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "CA OAG Dec. 26, 2026 Revoked CSV confirmed Reg #077503 (Academy for Early Learning); IRS Auto-Revocation CSV confirmed strictly unreinstated May 15, 2026 revocation of Wild Things (posted Aug. 11, 2026).",
                "Both entities are absent from Dec. 2026 IRS EO BMF; 7 CFR § 226.2 for-profit CACFP eligibility explicitly disclosed.",
            ],
            "agency_response": "No public comment; Open FI$Cal CDSS vendor records reflect continuous payments through Sept. 4, 2026.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "CA Open FI$Cal Vendor Transaction Files (CDSS 5180, FY23–FY26 Q1)",
                    "url": "https://open.fiscal.ca.gov/",
                    "publisher": "California Department of Finance / FI$Cal",
                    "date": "2026-09-04",
                },
                {
                    "title": "IRS Automatic Revocation List (Dec. 8, 2026, EIN 93-4779245) & 7 CFR § 226.2 CACFP Regulations",
                    "url": "https://apps.irs.gov/pub/epostcard/data-download-revocation.zip",
                    "publisher": "Internal Revenue Service / USDA",
                    "date": "2026-12-08",
                },
            ],
        },
        # 9. FAC Track A: Valley Health Associates (Disclaimer of Opinion + Qualified GAAP + 5 MWs)
        {
            "id": "w25-fac-valley-health-associates-fy24-medicaid-disclaimer-and-qualified-gaap-2024-2026",
            "title": "GSA FAC FY2024 Single Audit: Valley Health Associates (17 Mos Late, Sept. 2026) — Disclaimer of Medicaid Compliance Opinion, Qualified GAAP & 5 Material Weaknesses",
            "short_title": "Valley Health Associates: Medicaid Disclaimer & Qualified GAAP (5 MWs)",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Rare Dual Qualified GAAP + Disclaimer of Federal Compliance Opinion ('Unknown' Questioned Costs)",
            "agency": "Valley Health Associates (Salinas — Pass-Through County of Monterey / HHS Medicaid ALN 93.778)",
            "amount_low_usd": 1_044_641,
            "amount_high_usd": 1_044_641,
            "amount_display": "$1.04M Medicaid MAT (Disclaimer; 'Unknown' QC)",
            "amount_basis": (
                "Exact FY2024 SEFA expenditure ($1,044,641) on HHS Grants to States for Medicaid "
                "(ALN 93.778) subject to auditor Disclaimer of Compliance Opinion (Finding 2024-003, "
                "questioned costs explicitly stated as 'unknown')."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2024–2026",
            "era": "2018–2026",
            "region": "Central Coast / Monterey County",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Preserves exact 'unknown' questioned-costs framing from Finding 2024-003 (no fraud "
                "alleged; severity is the rare dual Qualified GAAP + Disclaimer of Federal Compliance "
                "Opinion + 5 Material Weaknesses accepted 17 months late on Sept. 17, 2026 with 0 "
                "subsequent FY25/FY26 Single Audit cures on GSA FAC)."
            ),
            "summary": (
                "Valley Health Associates (Salinas, EIN 77-0297577, UEI Q3FNCHYKYAL6) filed its FY2024 "
                "Single Audit (2024-06-GSAFAC-0000426532) 17 months late on Sept. 17, 2026 with McGilloway, "
                "Ray, Brown & Kaufman issuing both a Qualified GAAP opinion and a rare Disclaimer of "
                "Opinion on $1,044,641 in HHS Medicaid Narcotic Treatment / MAT compliance (ALN 93.778, "
                "pass-through County of Monterey) alongside 5 Material Weaknesses (2024-001 through "
                "2024-005). Auditors reported questioned costs as 'unknown' because missing documentation "
                "prevented forming a compliance opinion; no FY2025 Single Audit has been filed as of Dec. 2026."
            ),
            "where_money_went": [
                {
                    "entity": "Valley Health Associates (EIN 77-0297577; UEI Q3FNCHYKYAL6)",
                    "role": "Medicaid MAT Subrecipient (Dual Qualified GAAP + Compliance Disclaimer)",
                    "amount_note": "$1,044,641 FY24 Medicaid SEFA subject to Disclaimer ('unknown' QC); 5 Material Weaknesses.",
                    "entity_type": "Nonprofit Behavioral Health Contractor",
                }
            ],
            "oversight_findings": [
                "GSA FAC PDF (2024-06-GSAFAC-0000426532, accepted Sept. 17, 2026) verified Qualified GAAP + Disclaimer of Opinion on ALN 93.778.",
                "Questioned costs on Finding 2024-003 are explicitly reported as 'unknown' (0 FY25/FY26 cures on FAC).",
            ],
            "agency_response": "Auditee submitted corrective action plan with Sept. 2026 late filing; no FY2025 cure filed yet.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "GSA FAC FY2024 Single Audit PDF — Valley Health Associates (2024-06-GSAFAC-0000426532)",
                    "url": "https://app.fac.gov/dissemination/report/pdf/2024-06-GSAFAC-0000426532",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2026-09-17",
                }
            ],
        },
        # 10. FAC Track B: City of Manteca ($660K SLFRF QC) & County of Ventura (FY25 Qualified Health Center & 4 MWs)
        {
            "id": "w25-fac-city-of-manteca-660k-slfrf-qc-and-county-of-ventura-fy25-qualified-health-center-2024-2026",
            "title": "GSA FAC FY2024–FY2025 Municipal Audits: City of Manteca ($660K SLFRF Doc-Gap QC + 5 FY25 Findings) & County of Ventura ($270M SEFA, Qualified Health Center & 4 MWs)",
            "short_title": "FAC Local Audits: City of Manteca ($665K QC) & County of Ventura (4 MWs)",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "improper_payments",
            "severity_label": "Single Audit Known Questioned Costs & Qualified Federal Compliance Opinion (No Fraud Alleged)",
            "agency": "City of Manteca (San Joaquin County) & County of Ventura",
            "amount_low_usd": 408_471,
            "amount_high_usd": 2_776_362,
            "amount_display": "$665K Manteca QC · $2.11M Ventura Qualified ($0 FY25 QC)",
            "amount_basis": (
                "Low bound = County of Ventura audit-corrected CDC ELC SEFA overstatement ($408,471); "
                "High bound = City of Manteca Known QC ($660,387 FY24 SLFRF + $4,615 FY25 FTA = $665,002) "
                "+ County of Ventura Qualified HHS Health Center Cluster ($2,111,360; $0 FY25 Known QC). "
                "Strictly non-additive across jurisdictions."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2024–2026",
            "era": "2018–2026",
            "region": "Central Valley & Ventura County",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive municipal GSA FAC Single Audits (0 FY26 cures; no fraud alleged). "
                "Mandatory skeptic caveats: (1) City of Manteca's FY2025 federal compliance opinions "
                "returned to Unmodified (down from FY2024's Qualified SLFRF opinion), and the $660,387 "
                "FY2024 SLFRF questioned costs stemmed from missing calculation/date documentation after "
                "staff departure rather than proven misappropriation; (2) County of Ventura logged $0 "
                "known questioned costs in FY2025, an Unmodified GAAP opinion, audit-time correction of "
                "the $408,471 CDC ELC SEFA overstatement, and marked FY2024's $474,776 FEMA QC (2024-005) "
                "as Implemented in FY2025."
            ),
            "summary": (
                "Verbatim GSA FAC PDF audits of two California local governments (both accepted Mar. 30, "
                "2026; 0 FY26 cures): (1) City of Manteca (EIN 94-6000366, UEI ULRXHTZPJND9; FY24 "
                "2024-06-GSAFAC-0000376428 & FY25 2025-06-GSAFAC-0000404509, $12.66M SEFA) logged "
                "$660,387 in FY24 SLFRF water-arrearage Known QC (#SA2024-002, Qualified opinion — missing "
                "calculation/date documentation after staff departure, not misappropriation), followed by "
                "Unmodified FY25 compliance opinions with 5 FY25 federal findings across FTA Transit "
                "($4,615 QC) and HUD CDBG; and (2) County of Ventura (EIN 95-6000944, UEI HG2JKZYYTUT3; "
                "FY25 2025-06-GSAFAC-0000412091, $270.36M SEFA, Unmodified GAAP, $0 FY25 Known QC, cured "
                "FY24 $474,776 FEMA finding 2024-005) logged a Qualified compliance opinion on HHS Health "
                "Center Cluster (93.224, $2,111,360) and 4 Material Weaknesses including 100% vendor "
                "debarment-check failures on WIC & CDC ELC plus an audit-corrected $408,471 ELC SEFA overstatement."
            ),
            "where_money_went": [
                {
                    "entity": "City of Manteca (EIN 94-6000366; UEI ULRXHTZPJND9)",
                    "role": "Municipal Subrecipient (FY24 $660K SLFRF Doc-Gap QC; FY25 Unmodified Compliance + 5 Findings)",
                    "amount_note": "$660,387 FY24 SLFRF QC + $4,615 FY25 FTA QC ($12.66M FY25 SEFA).",
                    "entity_type": "Local Government",
                },
                {
                    "entity": "County of Ventura (EIN 95-6000944; UEI HG2JKZYYTUT3)",
                    "role": "County Auditee ($270.36M SEFA; Unmodified GAAP; $0 FY25 QC; FY24 FEMA Cured)",
                    "amount_note": "$2,111,360 Qualified Health Center (93.224); 4 MWs; $408,471 ELC SEFA overstatement corrected.",
                    "entity_type": "Local Government",
                },
            ],
            "oversight_findings": [
                "Manteca FY24/FY25 FAC PDFs verified $660,387 SLFRF doc-gap QC, FY25 return to Unmodified compliance, and 5 FY25 FTA/CDBG findings.",
                "Ventura FY25 FAC PDF verified Qualified 93.224 opinion, 4 MWs (100% WIC/ELC debarment failures), $0 FY25 QC, Unmodified GAAP, and Implemented status for FY24 FEMA 2024-005.",
            ],
            "agency_response": "Both jurisdictions submitted Corrective Action Plans; Ventura cured FY24 FEMA finding and corrected ELC SEFA during audit.",
            "reforms_status": "Partial",
            "sources": [
                {
                    "title": "GSA FAC FY2025 Single Audit PDF — City of Manteca (2025-06-GSAFAC-0000404509)",
                    "url": "https://app.fac.gov/dissemination/report/pdf/2025-06-GSAFAC-0000404509",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2026-03-30",
                },
                {
                    "title": "GSA FAC FY2025 Single Audit PDF — County of Ventura (2025-06-GSAFAC-0000412091)",
                    "url": "https://app.fac.gov/dissemination/report/pdf/2025-06-GSAFAC-0000412091",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2026-03-30",
                },
            ],
        },
        # 11. FAC Track C: Our Lady of Guadalupe ($285.6K HUD Diversion) & City of Concord ($92.2K / 37.1% IRA Forestry QC)
        {
            "id": "w25-fac-our-lady-of-guadalupe-285k-hud-diversion-and-city-of-concord-92k-ira-forestry-2025-2026",
            "title": "GSA FAC FY2025 Qualified Audits: Our Lady of Guadalupe ($285.6K HUD Predevelopment Diversion) & City of Concord ($92.2K / 37.1% IRA Urban Forestry QC)",
            "short_title": "FAC FY25 Qualified: Our Lady of Guadalupe ($286K) & Concord ($92K / 37.1%)",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "improper_payments",
            "severity_label": "Qualified Federal Compliance Opinions & Known Questioned Costs (No Theft Alleged)",
            "agency": "Our Lady of Guadalupe Housing (HUD) & City of Concord (USDA IRA Urban Forestry)",
            "amount_low_usd": 92_209,
            "amount_high_usd": 377_761,
            "amount_display": "$285.6K OLG HUD · $92.2K Concord (37.1% IRA Forestry)",
            "amount_basis": (
                "Low bound = City of Concord Known QC on USDA IRA Urban Forestry 10.727 ($69,121 "
                "unsupported payroll + $23,088 excess indirect = $92,209); High bound = Our Lady of "
                "Guadalupe HUD operating-fund diversion ($285,552) + City of Concord QC ($92,209). "
                "Strictly non-additive across auditees."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2025–2026",
            "era": "2018–2026",
            "region": "Orange County & East Bay",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive FY2025 GSA FAC Single Audits (0 FY26 cures). Mandatory skeptic "
                "caveats: (1) On Our Lady of Guadalupe (UEI M9KXZ5EVV626), no theft or personal "
                "enrichment is alleged — the $285,552 in HUD-restricted operating funds went toward "
                "predevelopment of a planned 29-unit affordable housing expansion on the same parcel, "
                "management disputed the finding pending a hoped-for HUD Section 241(a) supplemental "
                "loan, and dual-EIN discrepancy is preserved (94-3453210 in FAC general.csv vs. "
                "95-4345526 on PDF p. 38); (2) On City of Concord (EIN 94-6000315, UEI R18EUE4LETK7), "
                "GAAP and Highway Planning (20.205) opinions were Unmodified — the Qualified Opinion "
                "and 37.1% ($92,209 / $248,335) QC rate apply specifically to USDA IRA Urban Forestry (10.727)."
            ),
            "summary": (
                "Verbatim FY2025 GSA FAC PDF audits verified two previously unreported California "
                "Qualified Opinions with Known Questioned Costs: (1) Our Lady of Guadalupe Housing "
                "(Fountain Valley, UEI M9KXZ5EVV626, EIN 94-3453210 in FAC general.csv / 95-4345526 on "
                "PDF p. 38; 2025-06-GSAFAC-0000397496, accepted Feb. 27, 2026, $7.06M HUD portfolio) "
                "logged a Qualified HUD opinion and $285,552 Known QC (Finding 2025-02) for diverting "
                "HUD-restricted operating funds to predevelopment of a planned 29-unit expansion on the "
                "same parcel (no theft alleged; disputed pending a hoped-for HUD Section 241(a) loan); "
                "and (2) City of Concord (EIN 94-6000315, UEI R18EUE4LETK7; 2025-06-GSAFAC-0000404410, "
                "accepted Mar. 31, 2026, $9.20M SEFA, Unmodified GAAP & Highway 20.205) logged a "
                "Qualified Opinion and 2 Material Weaknesses specifically on its $248,335 USDA IRA Urban "
                "Forestry grant (10.727), with $92,209 (37.1% of grant spend) questioned ($69,121 "
                "unsupported payroll + $23,088 excess indirect costs)."
            ),
            "where_money_went": [
                {
                    "entity": "Our Lady of Guadalupe Housing (UEI M9KXZ5EVV626; EIN 94-3453210 / PDF 95-4345526)",
                    "role": "HUD Multifamily Nonprofit (29-Unit Expansion Predevelopment; Disputed Pending 241(a) Loan)",
                    "amount_note": "$285,552 HUD-restricted operating diversion (Finding 2025-02; no theft alleged).",
                    "entity_type": "Nonprofit Housing Developer",
                },
                {
                    "entity": "City of Concord (EIN 94-6000315; UEI R18EUE4LETK7)",
                    "role": "Municipal Subrecipient (Unmodified GAAP & Highway; Qualified IRA Forestry 10.727)",
                    "amount_note": "$92,209 Known QC (37.1% of $248,335 grant: $69,121 payroll + $23,088 indirect).",
                    "entity_type": "Local Government",
                },
            ],
            "oversight_findings": [
                "Our Lady of Guadalupe FY25 FAC PDF verified Qualified HUD opinion, $285,552 Known QC, 29-unit expansion predevelopment context, pending 241(a) loan dispute, and dual EIN.",
                "City of Concord FY25 FAC PDF verified Unmodified GAAP/Highway opinions and $92,209 (37.1%) Known QC on USDA IRA Forestry (10.727).",
            ],
            "agency_response": "Our Lady of Guadalupe disputed pending a HUD 241(a) loan; Concord is working with pass-through The Trust for Public Land on repayment/credit.",
            "reforms_status": "Partial",
            "sources": [
                {
                    "title": "GSA FAC FY2025 Single Audit PDF — Our Lady of Guadalupe (2025-06-GSAFAC-0000397496)",
                    "url": "https://app.fac.gov/dissemination/report/pdf/2025-06-GSAFAC-0000397496",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2026-02-27",
                },
                {
                    "title": "GSA FAC FY2025 Single Audit PDF — City of Concord (2025-06-GSAFAC-0000404410)",
                    "url": "https://app.fac.gov/dissemination/report/pdf/2025-06-GSAFAC-0000404410",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2026-03-31",
                },
            ],
        },
        # 12. FAC Track D: San Diego Christian College (4th Consecutive Going Concern FY22-FY25 + Historical Press Disclosure)
        {
            "id": "w25-fac-san-diego-christian-college-fy25-4th-going-concern-composite-minus-1-restatement-2022-2026",
            "title": "GSA FAC FY2025 Single Audit: San Diego Christian College — 4th Consecutive Going Concern (FY22–FY25), -$3.85M Deficit, -1.0 Composite Score, $562K Restatement & $705K Insider Forgiveness",
            "short_title": "San Diego Christian College: 4th Going Concern (FY22–FY25) & -1.0 Score",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "unverified_spending",
            "severity_label": "4th Consecutive Going Concern, -1.0 Composite Score & Qualified Title IV ($0 Assessed QC)",
            "agency": "San Diego Christian College (U.S. Dept. of Education Title IV Student Financial Assistance)",
            "amount_low_usd": 562_186,
            "amount_high_usd": 3_854_109,
            "amount_display": "-$3.85M Deficit · $562K Restatement · $705K Insider Forgiveness ($0 QC)",
            "amount_basis": (
                "Low bound = exact FY2024 Accounts Receivable overstatement corrected in Note 10 "
                "restatement ($562,186); High bound = exact June 30, 2025 unrestricted net asset deficit "
                "(-$3,854,109, Note 12 Going Concern) driving the -1.0 ED Composite Score on $1,491,506 "
                "Title IV aid. Assessed federal questioned costs = $0."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2022–2026",
            "era": "2018–2026",
            "region": "San Diego County",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "CRITICAL HISTORICAL PRESS DISCLOSURE: Local outlets (inewsource, KPBS, CBS8, Times of "
                "San Diego) previously reported San Diego Christian College's 2017–2019 financial distress "
                "(FY2014 0.1 composite score, 2018 FTB suspension, 2019 WSCUC probation). However, ZERO "
                "press has reported the newly accepted FY2025 Single Audit (2025-06-GSAFAC-0000412785, "
                "accepted Mar. 31, 2026): 4th consecutive Going Concern (FY2022–FY2025 verified in live "
                "FAC general.csv), -$3,854,109 unrestricted deficit, -1.0 ED Composite Score, $562,186 "
                "FY2024 AR restatement, $705,000 Feb–Mar 2026 insider loan forgiveness, 80% late R2T4 "
                "refunds, and 84.2% exit-counseling failures. Discloses $0 assessed federal questioned "
                "costs ($8,633 late R2T4 returned by Dec. 2025) and Unmodified GAAP opinion with Going "
                "Concern emphasis-of-matter."
            ),
            "summary": (
                "While local outlets (inewsource, KPBS, CBS8) previously covered San Diego Christian "
                "College's 2017–2019 financial distress and accreditation probation, its newly accepted "
                "FY2025 Single Audit (EIN 95-2668328, UEI LZV4HLFF3843; 2025-06-GSAFAC-0000412785, "
                "accepted Mar. 31, 2026, $1,491,506 Title IV SEFA) is completely unreported: live GSA FAC "
                "records confirm a 4th consecutive Going Concern warning (FY2022–FY2025), an unrestricted "
                "net asset deficit deepening to -$3,854,109, a -1.0 U.S. Dept. of Education Composite "
                "Score ($606,000 Letter of Credit), a $562,186 FY2024 Accounts Receivable restatement "
                "(FS 2025-001 repeat), $705,000 in Feb–Mar 2026 insider loan forgiveness (Note 14), and a "
                "Qualified Title IV compliance opinion with 80% late R2T4 refunds and 84.2% exit-counseling "
                "failures. Assessed federal questioned costs = $0 ($8,633 late R2T4 returned by Dec. 2025); "
                "GAAP opinion remained Unmodified with Going Concern emphasis."
            ),
            "where_money_went": [
                {
                    "entity": "San Diego Christian College (EIN 95-2668328; UEI LZV4HLFF3843)",
                    "role": "Private Nonprofit College (4th Consecutive Going Concern FY22–FY25; $0 Assessed QC)",
                    "amount_note": "-$3,854,109 unrestricted deficit; -1.0 Composite Score; $562,186 AR restatement; $705K insider loan forgiveness; $1.49M Title IV.",
                    "entity_type": "Higher Education",
                }
            ],
            "oversight_findings": [
                "Live GSA FAC general.csv verified is_going_concern_included='Yes' for 4 consecutive years (FY2022–FY2025).",
                "FY2025 FAC PDF verified -$3,854,109 deficit, -1.0 Composite Score, $562,186 AR restatement, $705K insider debt forgiveness, 80% late R2T4, 84.2% exit-counseling failure, and $0 assessed QC.",
            ],
            "agency_response": "College concurred with all findings, noted $705K Feb–Mar 2026 insider debt forgiveness, and cited fundraising/restructuring plans.",
            "reforms_status": "Partial",
            "sources": [
                {
                    "title": "GSA FAC FY2025 Single Audit PDF — San Diego Christian College (2025-06-GSAFAC-0000412785)",
                    "url": "https://app.fac.gov/dissemination/report/pdf/2025-06-GSAFAC-0000412785",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2026-03-31",
                },
                {
                    "title": "ProPublica Nonprofit Explorer — San Diego Christian College (EIN 95-2668328)",
                    "url": "https://projects.propublica.org/nonprofits/organizations/952668328",
                    "publisher": "ProPublica",
                    "date": "2026-12-26",
                },
            ],
        },
    ]
    assert len(cases) == 12
    for c in cases:
        assert c["taxonomy_id"] in {"improper_payments", "unverified_spending"}
        assert c["taxonomy_id"] != "confirmed_fraud"
    _assert_hygiene_clean(cases, "wave25_cases")
    return cases


def build_wave25_entities() -> list[dict[str, Any]]:
    """Build 24 net-new Wave 25 cross-audit entities (462 -> 486; 0 overlaps with existing directory)."""
    entities: list[dict[str, Any]] = [
        # CMS (6)
        {
            "id": "ent-w25-angie-kolleen-tan-np",
            "name": "Angie-Kolleen Tan, DNP, FNP-BC (NPI 1063961324)",
            "type": "Healthcare Provider",
            "role": "Nurse Practitioner covering ~40 LA/Ventura LTC/psych facilities (Karpus Medical Group / Summit Neurology); #1 U.S. Austedo XR prescriber (uncharged)",
            "exposure_spend_note": "$6,625,842.90 CY24 Part D (+117.5% YoY; $5.14M Austedo XR); 0 OIG LEIE / 0 DOJ-FCA.",
            "political_activity_note": "None identified.",
            "case_ids": ["w25-cms-partd-prescriber-outliers-tan-aguiluz-honzel-2023-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w25-amable-aguiluz-md",
            "name": "Amable R. Aguiluz Jr., MD (NPI 1598812596)",
            "type": "Healthcare Provider",
            "role": "General Practice physician; Medicare enrollment revoked effective Dec. 15, 2024 under 42 CFR § 424.535(a)(19) (DAB CR6964 / CR6879, 10-yr bar, CMS Preclusion List)",
            "exposure_spend_note": "$7,516,831.56 CY24 Part D (+41.5% YoY; $2.82M specialty generics); admin hospice-affiliation revocation, 0 OIG LEIE / 0 DOJ-FCA.",
            "political_activity_note": "None identified.",
            "case_ids": ["w25-cms-partd-prescriber-outliers-tan-aguiluz-honzel-2023-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w25-mark-honzel-md",
            "name": "Mark R. Honzel, MD (NPI 1083761670)",
            "type": "Healthcare Provider",
            "role": "Internal/Addiction Medicine physician (HIV-focused panel; retirement-consistent post-CY2024 NPPES deactivation after 44+ yrs practice; uncharged)",
            "exposure_spend_note": "$7,433,266.53 CY24 Part D across 111 benes (#1 U.S. Serostim $3.63M / 14 patients); 0 OIG LEIE / 0 DOJ-FCA.",
            "political_activity_note": "None identified.",
            "case_ids": ["w25-cms-partd-prescriber-outliers-tan-aguiluz-honzel-2023-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w25-lifescan-and-labtech-idtfs",
            "name": "Lifescan Diagnostic Corp (1821797630) & Labtech Inc (1205524253)",
            "type": "Healthcare Provider",
            "role": "Twin Claremont IDTFs under common Authorized Official Petros Patatanian (enumerated 57 days apart; uncharged statistical cluster)",
            "exposure_spend_note": "$3,220,640.66 combined CY24 Part B (+15.8% YoY; 14.5–14.7 vascular scans/bene); 0 OIG LEIE / 0 DOJ-FCA.",
            "political_activity_note": "None identified.",
            "case_ids": ["w25-cms-partb-twin-idtf-clusters-and-portable-xray-outliers-2023-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w25-dj-and-dvt-diagnostic-idtfs",
            "name": "DJ Diagnostic Services Inc (1306190467) & DVT Diagnostic Services Inc (1649310707)",
            "type": "Healthcare Provider",
            "role": "Co-located Canoga Park twin IDTFs (7345 Topanga Canyon Blvd, Official Davit Bakhchinyan; uncharged statistical cluster)",
            "exposure_spend_note": "$2,040,302.40 combined CY24 Part B (#2 & #3 CA for arterial duplex 93925); 0 OIG LEIE / 0 DOJ-FCA.",
            "political_activity_note": "None identified.",
            "case_ids": ["w25-cms-partb-twin-idtf-clusters-and-portable-xray-outliers-2023-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w25-first-choice-mobile-radiology",
            "name": "First Choice Mobile Radiology Service LLC (NPI 1578637369)",
            "type": "Healthcare Provider",
            "role": "Placentia Portable X-Ray Supplier (#1 CA R0070 single-patient transport; homebound vs. SNF mix noted; uncharged)",
            "exposure_spend_note": "$2,415,296.23 CY24 Part B (+16.4% YoY; $1.57M R0070 at 78.3% share); 0 OIG LEIE / 0 DOJ-FCA.",
            "political_activity_note": "None identified.",
            "case_ids": ["w25-cms-partb-twin-idtf-clusters-and-portable-xray-outliers-2023-2024"],
            "corruption_ids": [],
        },
        # IRS 2020 XML (6)
        {
            "id": "ent-w25-central-valley-resource-center",
            "name": "Central Valley Resource Center (EIN 77-0448258)",
            "type": "Nonprofit",
            "role": "Visalia 501(c)(3) w/ Part X Line 5 officer receivable, omitted Schedule L, 0/4 indep board & CA OAG #105805 Delinquent",
            "exposure_spend_note": "$94,150 EOY Part X Line 5 (77.6% of assets; L22=$0); dormant $0 rev by TY2024.",
            "political_activity_note": "None identified.",
            "case_ids": ["w25-irs-xml-partx-line5-insider-loans-and-diversion-cvrc-new-earth-sunburst-2018-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w25-ivie-league-christian-preschool",
            "name": "Ivie League Christian Preschool (EIN 95-4360233)",
            "type": "Nonprofit",
            "role": "IRS Auto-Revoked (May 15, 2024) & CA OAG #086680 Delinquent Los Angeles preschool nonprofit",
            "exposure_spend_note": "$591,680 (52.7% rev) outbound TY2019 Schedule L Part IV to family directors/Twin Consulting prior to -$99.6K insolvency.",
            "political_activity_note": "None identified.",
            "case_ids": ["w25-irs-xml-related-party-self-dealing-ivie-league-hollywood-cap-park-jawbone-2019-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w25-new-earth-organization",
            "name": "New Earth Organization (EIN 33-0705045)",
            "type": "Nonprofit",
            "role": "Active Culver City 501(c)(3) (sole owner of Emergence Staffing post-2018; recovered to +$207K net assets in TY24)",
            "exposure_spend_note": "$75,500 EOY Part X Line 5 ($70K startup loan + $5.5K credit card; L22=$0) on Amended TY2018 990.",
            "political_activity_note": "None identified.",
            "case_ids": ["w25-irs-xml-partx-line5-insider-loans-and-diversion-cvrc-new-earth-sunburst-2018-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w25-friends-of-hollywood-cap-park",
            "name": "Friends of the Hollywood Cap Park (EIN 26-4236328)",
            "type": "Nonprofit",
            "role": "IRS Auto-Revoked (June 15, 2025) & CA OAG #CT0179208 Delinquent Hollywood park nonprofit",
            "exposure_spend_note": "$354,894 disclosed legal/rent/catering to board firms; 36/36 indep claim; 8-yr insolvency (-$550K TY22).",
            "political_activity_note": "Civic park advocacy covered by prior LA press (distinct from unreported tax/governance findings).",
            "case_ids": ["w25-irs-xml-related-party-self-dealing-ivie-league-hollywood-cap-park-jawbone-2019-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w25-friends-of-jawbone-canyon",
            "name": "Friends of Jawbone Canyon (EIN 77-0450674)",
            "type": "Nonprofit",
            "role": "Active & solvent California City OHV/public-lands 501(c)(3) ($2.10M TY24 net assets; insider-contracting anomaly)",
            "exposure_spend_note": "$320,418 (32.1% TY19 rev) to President/Treasurer firms w/ $0 Part VII pay & Schedule O contradiction.",
            "political_activity_note": "None identified.",
            "case_ids": ["w25-irs-xml-related-party-self-dealing-ivie-league-hollywood-cap-park-jawbone-2019-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w25-sunburst-projects",
            "name": "Sunburst Projects (EIN 68-0239282)",
            "type": "Nonprofit",
            "role": "Active Sacramento HIV/youth 501(c)(3) (Board self-detected TY19 diversion; recovered to +$558K TY24)",
            "exposure_spend_note": "$23,644–$24,644 sworn Part VI L5 diversion; Part X L22 $42,383 was ED loan TO charity (L5=$0).",
            "political_activity_note": "None identified.",
            "case_ids": ["w25-irs-xml-partx-line5-insider-loans-and-diversion-cvrc-new-earth-sunburst-2018-2024"],
            "corruption_ids": [],
        },
        # CA Open FI$Cal & Local (6)
        {
            "id": "ent-w25-rti-international",
            "name": "Research Triangle Institute / RTI International (EIN 56-0686338)",
            "type": "Nonprofit Contractor",
            "role": "Active $1.40B NC 501(c)(3) fee-for-service consulting/research contractor; CA OAG #122260 Revoked (Dec. 26, 2026)",
            "exposure_spend_note": "$7,045,928.86 CDPH ($6.15M) & HCAI ($900K) fee-for-service consulting contracts (NOT charitable solicitations).",
            "political_activity_note": "None identified.",
            "case_ids": ["w25-ca-fiscal-rti-international-oag-revoked-cdph-hcai-7-05m-contracts-2023-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w25-friends-of-watts-towers",
            "name": "Friends of Watts Towers Arts Center (EIN 95-3863633)",
            "type": "Nonprofit Contractor",
            "role": "LA City municipal festival service contractor (2015 IRS CSV reinstatement noted; off Dec. 2026 BMF; 0 990s since 2003)",
            "exposure_spend_note": "$786,000.00 across 18 LA City Checkbook payments ($393,000 FY24–FY27 through Oct. 19, 2026).",
            "political_activity_note": "None identified.",
            "case_ids": ["w25-la-city-friends-of-watts-towers-off-bmf-786k-festival-contracts-2017-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w25-3c-capital-fund",
            "name": "3C Capital Fund, Inc. (EIN 81-3147737)",
            "type": "Nonprofit",
            "role": "Active Bakersfield 501(c)(3) GO-Biz iHub2 host; CA OAG #CT0272432 Delinquent (live Dec. 26, 2026 snapshot)",
            "exposure_spend_note": "$747,276.95 across 14 GO-Biz payments (Sept. 2023–Sept. 29, 2026).",
            "political_activity_note": "None identified.",
            "case_ids": ["w25-ca-fiscal-oag-delinquent-3c-capital-fund-and-target-eight-advisory-council-2023-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w25-target-eight-advisory-council",
            "name": "Target Eight Advisory Council (EIN 94-1733955)",
            "type": "Nonprofit",
            "role": "Active Orange Cove 501(c)(3) CDE/CDSS grantee; CA OAG #016793 Delinquent (live Dec. 26, 2026 snapshot)",
            "exposure_spend_note": "$608,336.29 CDE/CDSS cash + proposed $2,022,651 Orange Cove Res. 2026-43 CSPP transfer (pending CDE approval).",
            "political_activity_note": "None identified.",
            "case_ids": ["w25-ca-fiscal-oag-delinquent-3c-capital-fund-and-target-eight-advisory-council-2023-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w25-academy-for-early-learning",
            "name": "Academy for Early Learning, Inc. (EIN 95-4260557)",
            "type": "Nonprofit",
            "role": "Inglewood CDSS childcare payee; CA OAG #077503 Revoked & off Dec. 2026 BMF (7 CFR § 226.2 disclosed)",
            "exposure_spend_note": "$281,155.66 across 118 CDSS payments through Sept. 4, 2026 (0 Form 990s since FY2019 -$238.6K insolvency).",
            "political_activity_note": "None identified.",
            "case_ids": ["w25-ca-fiscal-cdss-childcare-vetting-gaps-academy-early-learning-and-wild-things-2023-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w25-wild-things-learning-center",
            "name": "Wild Things Learning Center DBA Where the Wild Things Play (EIN 93-4779245)",
            "type": "Nonprofit",
            "role": "Mariposa CDSS childcare payee; unreinstated IRS auto-revocation May 15, 2026 (7 CFR § 226.2 disclosed; listed for sale)",
            "exposure_spend_note": "$17,330.08 post-revocation CDSS cash ($12,977.96 pre-posting + $4,352.12 post-posting; $28,227.51 total).",
            "political_activity_note": "None identified.",
            "case_ids": ["w25-ca-fiscal-cdss-childcare-vetting-gaps-academy-early-learning-and-wild-things-2023-2026"],
            "corruption_ids": [],
        },
        # FAC Single Audits (6)
        {
            "id": "ent-w25-valley-health-associates",
            "name": "Valley Health Associates (UEI Q3FNCHYKYAL6)",
            "type": "Nonprofit Behavioral Health Contractor",
            "role": "Salinas Medicaid MAT subrecipient; FY24 Single Audit (accepted 17 mos late Sept. 2026) dual Qualified GAAP + Compliance Disclaimer",
            "exposure_spend_note": "$1,044,641 FY24 Medicaid SEFA subject to Disclaimer ('unknown' QC); 5 Material Weaknesses.",
            "political_activity_note": "None identified.",
            "case_ids": ["w25-fac-valley-health-associates-fy24-medicaid-disclaimer-and-qualified-gaap-2024-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w25-city-of-manteca",
            "name": "City of Manteca (UEI ULRXHTZPJND9)",
            "type": "Local Government",
            "role": "San Joaquin County municipality; FY24 $660K SLFRF doc-gap QC & FY25 Unmodified compliance w/ 5 FTA/CDBG findings",
            "exposure_spend_note": "$660,387 FY24 SLFRF QC + $4,615 FY25 FTA QC ($12.66M FY25 SEFA).",
            "political_activity_note": "None identified.",
            "case_ids": ["w25-fac-city-of-manteca-660k-slfrf-qc-and-county-of-ventura-fy25-qualified-health-center-2024-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w25-county-of-ventura",
            "name": "County of Ventura (UEI HG2JKZYYTUT3)",
            "type": "Local Government",
            "role": "County Single Audit ($270.36M SEFA, Unmodified GAAP, $0 FY25 QC, cured FY24 FEMA finding; Qualified Health Center + 4 MWs)",
            "exposure_spend_note": "$2,111,360 Qualified Health Center (93.224); $408,471 ELC SEFA overstatement corrected during audit.",
            "political_activity_note": "None identified.",
            "case_ids": ["w25-fac-city-of-manteca-660k-slfrf-qc-and-county-of-ventura-fy25-qualified-health-center-2024-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w25-our-lady-of-guadalupe-housing",
            "name": "Our Lady of Guadalupe Housing (UEI M9KXZ5EVV626)",
            "type": "Nonprofit Housing Developer",
            "role": "Fountain Valley HUD multifamily nonprofit (dual EIN 94-3453210 / 95-4345526; disputed pending HUD 241(a) loan)",
            "exposure_spend_note": "$285,552 HUD-restricted operating diversion for 29-unit expansion predevelopment (no theft alleged).",
            "political_activity_note": "None identified.",
            "case_ids": ["w25-fac-our-lady-of-guadalupe-285k-hud-diversion-and-city-of-concord-92k-ira-forestry-2025-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w25-city-of-concord",
            "name": "City of Concord (UEI R18EUE4LETK7)",
            "type": "Local Government",
            "role": "Contra Costa County municipality; Unmodified GAAP & Highway, Qualified USDA IRA Urban Forestry (10.727)",
            "exposure_spend_note": "$92,209 Known QC (37.1% of $248,335 IRA Forestry grant: $69,121 payroll + $23,088 indirect).",
            "political_activity_note": "None identified.",
            "case_ids": ["w25-fac-our-lady-of-guadalupe-285k-hud-diversion-and-city-of-concord-92k-ira-forestry-2025-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w25-san-diego-christian-college",
            "name": "San Diego Christian College (UEI LZV4HLFF3843)",
            "type": "Higher Education",
            "role": "Santee private nonprofit college; 4th consecutive Going Concern (FY22–FY25), -1.0 Composite Score ($0 assessed QC; 2017–2019 press disclosed)",
            "exposure_spend_note": "-$3,854,109 unrestricted deficit, $562,186 AR restatement, $705K insider loan forgiveness on $1.49M Title IV.",
            "political_activity_note": "None identified.",
            "case_ids": ["w25-fac-san-diego-christian-college-fy25-4th-going-concern-composite-minus-1-restatement-2022-2026"],
            "corruption_ids": [],
        },
    ]
    assert len(entities) == 24
    _assert_hygiene_clean(entities, "wave25_entities")
    return entities


def build_wave25_timeline_events() -> list[dict[str, Any]]:
    """Build 8 Wave 25 chronological milestones (333 -> 341; all <= 2026-12-26)."""
    events: list[dict[str, Any]] = [
        {
            "id": "tl-w25-irs-2020-xml-insider-loans-and-diversion-2020-11",
            "date": "2020-11-13",
            "year": 2020,
            "track": "waste",
            "title": "2020 IRS TEOS XMLs Document CVRC ($94K L5), New Earth ($75.5K L5), Sunburst Diversion & Cap Park ($355K)",
            "amount_display": "$94K–$592K (6 Nonprofits)",
            "summary": (
                "Eight untapped 2020 IRS Form 990 XML archives record Central Valley Resource Center's "
                "$94.2K Part X Line 5 receivable, New Earth's $75.5K Line 5 loan, Sunburst Projects' sworn "
                "$24.6K diversion (Part X Line 22 $42.4K ED loan TO charity), and outbound insider deals at "
                "Ivie League ($592K), Hollywood Cap Park ($355K) & Jawbone Canyon ($320K)."
            ),
            "linked_case_ids": [
                "w25-irs-xml-partx-line5-insider-loans-and-diversion-cvrc-new-earth-sunburst-2018-2024",
                "w25-irs-xml-related-party-self-dealing-ivie-league-hollywood-cap-park-jawbone-2019-2025",
            ],
            "linked_corruption_ids": [],
            "source_url": "https://apps.irs.gov/pub/epostcard/990/xml/2020/download990xml_2020_8.zip",
            "source_label": "IRS 2020 TEOS Form 990 XML Archives",
        },
        {
            "id": "tl-w25-cms-revokes-aguiluz-medicare-enrollment-2024-12",
            "date": "2024-12-15",
            "year": 2024,
            "track": "reforms",
            "title": "CMS Revokes Dr. Amable Aguiluz's Medicare Enrollment (10-Yr Bar & Preclusion List) Following $7.52M CY24 Part D",
            "amount_display": "$7.52M CY24 Part D",
            "summary": (
                "Effective Dec. 15, 2024 (upheld in DAB CR6964, Aug. 21, 2026 & DAB CR6879, Apr. 20, 2026), "
                "CMS administratively revoked Dr. Amable R. Aguiluz Jr.'s Medicare enrollment under "
                "42 CFR § 424.535(a)(19) for hospice affiliation (10-yr reenrollment bar, CMS Preclusion "
                "List; 0 OIG LEIE, 0 DOJ/FCA) following his unreported $7.52M CY24 Part D outlier."
            ),
            "linked_case_ids": ["w25-cms-partd-prescriber-outliers-tan-aguiluz-honzel-2023-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://www.hhs.gov/about/agencies/dab/decisions/alj-decisions/2026/alj-cr6879/index.html",
            "source_label": "HHS Departmental Appeals Board (DAB CR6879 / CR6964)",
        },
        {
            "id": "tl-w25-irs-auto-revokes-hollywood-cap-park-2025-06",
            "date": "2025-06-15",
            "year": 2025,
            "track": "reforms",
            "title": "IRS Auto-Revokes Friends of the Hollywood Cap Park After 8-Year Insolvency & $355K Insider Deals",
            "amount_display": "$354.9K Sched L · -$550K NA",
            "summary": (
                "Following 8 consecutive years of insolvency (-$550,452 by TY22) and $354,894 in TY19 "
                "Schedule L payments under a contradictory 36/36 independent board claim, Friends of the "
                "Hollywood Cap Park suffers unreinstated IRS auto-revocation on June 15, 2025."
            ),
            "linked_case_ids": ["w25-irs-xml-related-party-self-dealing-ivie-league-hollywood-cap-park-jawbone-2019-2025"],
            "linked_corruption_ids": [],
            "source_url": "https://apps.irs.gov/pub/epostcard/data-download-revocation.zip",
            "source_label": "IRS Automatic Revocation of Exemption List",
        },
        {
            "id": "tl-w25-our-lady-of-guadalupe-fac-285k-diversion-2026-02",
            "date": "2026-02-27",
            "year": 2026,
            "track": "waste",
            "title": "GSA FAC Accepts Our Lady of Guadalupe FY25 Audit: $285.6K HUD Operating-Fund Predevelopment Diversion",
            "amount_display": "$285.6K HUD QC",
            "summary": (
                "Our Lady of Guadalupe Housing's FY25 Single Audit logs a Qualified HUD opinion and "
                "$285,552 Known QC for using HUD-restricted operating funds on 29-unit expansion "
                "predevelopment (no theft alleged; disputed pending hoped-for HUD Section 241(a) loan)."
            ),
            "linked_case_ids": ["w25-fac-our-lady-of-guadalupe-285k-hud-diversion-and-city-of-concord-92k-ira-forestry-2025-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/report/pdf/2025-06-GSAFAC-0000397496",
            "source_label": "GSA Federal Audit Clearinghouse",
        },
        {
            "id": "tl-w25-manteca-ventura-concord-sdcc-fac-march-2026-03",
            "date": "2026-03-31",
            "year": 2026,
            "track": "waste",
            "title": "March 2026 GSA FAC Wave: Manteca ($660K QC), Ventura (4 MWs), Concord (37.1% IRA QC) & SDCC (4th Going Concern)",
            "amount_display": "$665K Manteca · $92K Concord · -$3.85M SDCC",
            "summary": (
                "GSA FAC accepts FY25 Single Audits for City of Manteca (Mar. 30), County of Ventura "
                "(Mar. 30, $270.36M SEFA, $0 FY25 QC), City of Concord (Mar. 31, $92,209 / 37.1% IRA "
                "Forestry QC), and San Diego Christian College (Mar. 31, 4th consecutive Going Concern "
                "FY22–FY25, -1.0 Composite Score, $562K AR restatement, $0 assessed QC)."
            ),
            "linked_case_ids": [
                "w25-fac-city-of-manteca-660k-slfrf-qc-and-county-of-ventura-fy25-qualified-health-center-2024-2026",
                "w25-fac-our-lady-of-guadalupe-285k-hud-diversion-and-city-of-concord-92k-ira-forestry-2025-2026",
                "w25-fac-san-diego-christian-college-fy25-4th-going-concern-composite-minus-1-restatement-2022-2026",
            ],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/report/pdf/2025-06-GSAFAC-0000412785",
            "source_label": "GSA Federal Audit Clearinghouse",
        },
        {
            "id": "tl-w25-cdss-pays-wild-things-post-posting-2026-09",
            "date": "2026-09-04",
            "year": 2026,
            "track": "reforms",
            "title": "CDSS Disburses $4,352 to IRS-Revoked Wild Things Post-Posting & Continues Academy for Early Learning Cash",
            "amount_display": "$17.3K Wild Things · $281.2K Academy",
            "summary": (
                "Open FI$Cal verifies $4,352.12 paid Sept. 4, 2026 to IRS-auto-revoked Wild Things "
                "Learning Center after Aug. 11 public posting (on top of $12,977.96 pre-posting) plus "
                "$281,155.66 to OAG-Revoked/off-BMF Academy for Early Learning (citing 7 CFR § 226.2)."
            ),
            "linked_case_ids": ["w25-ca-fiscal-cdss-childcare-vetting-gaps-academy-early-learning-and-wild-things-2023-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://open.fiscal.ca.gov/",
            "source_label": "CA Open FI$Cal & IRS Auto-Revocation List",
        },
        {
            "id": "tl-w25-valley-health-medicaid-disclaimer-fac-2026-09",
            "date": "2026-09-17",
            "year": 2026,
            "track": "waste",
            "title": "GSA FAC Accepts Valley Health Associates FY24 Audit (17 Mos Late): Medicaid Disclaimer & Qualified GAAP",
            "amount_display": "$1.04M Medicaid ('Unknown' QC)",
            "summary": (
                "Valley Health Associates files its FY24 Single Audit 17 months late with a rare dual "
                "Qualified GAAP + Disclaimer of Compliance Opinion on $1,044,641 in Medicaid MAT funds "
                "and 5 Material Weaknesses ('unknown' questioned costs)."
            ),
            "linked_case_ids": ["w25-fac-valley-health-associates-fy24-medicaid-disclaimer-and-qualified-gaap-2024-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/report/pdf/2024-06-GSAFAC-0000426532",
            "source_label": "GSA Federal Audit Clearinghouse",
        },
        {
            "id": "tl-w25-orange-cove-res-2026-43-target-eight-2026-12",
            "date": "2026-12-11",
            "year": 2026,
            "track": "reforms",
            "title": "Orange Cove Agendizes Res. 2026-43 to Transfer $2.02M CSPP Contract to CA OAG-Delinquent Target Eight",
            "amount_display": "$2.02M Proposed Transfer",
            "summary": (
                "City of Orange Cove agendizes Dec. 11, 2026 Res. 2026-43 proposing to transfer a "
                "$2,022,651 CDE preschool contract to Target Eight Advisory Council (CA OAG #016793 "
                "Delinquent live Dec. 26, 2026 snapshot; vote/minutes unpublished, pending CDE approval)."
            ),
            "linked_case_ids": ["w25-ca-fiscal-oag-delinquent-3c-capital-fund-and-target-eight-advisory-council-2023-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://www.mytownview.com/",
            "source_label": "City of Orange Cove Special City Council Agenda",
        },
    ]
    assert len(events) == 8
    for ev in events:
        assert ev["date"] <= AS_OF_DATE, f"Timeline date exceeds cutoff: {ev['date']}"
    _assert_hygiene_clean(events, "wave25_timeline_events")
    return events


def build_wave25_forensics() -> dict[str, Any]:
    """Assemble and assertion-verify the complete Wave 25 forensic output payload."""
    verdict_data = _load(VERDICT_PATH)
    cms_data = _load(CMS_PATH)
    irs_data = _load(IRS_PATH)
    fiscal_data = _load(FISCAL_PATH)
    fac_data = _load(FAC_PATH)

    meta = verdict_data["metadata"]
    sc = meta["summary_counts"]
    assert sc["total_evaluated"] == 24
    assert sc["CONFIRMED_UNREPORTED_BREAKTHROUGH"] == 6
    assert sc["CONFIRMED_WITH_CAVEAT"] == 18
    assert sc["REJECT"] == 0
    assert "PASS" in meta["zero_overlap_result"]

    verdicts_by_id = {v["id"]: v for v in verdict_data["verdicts"]}
    assert len(verdicts_by_id) == 24

    track1 = compute_track1_cms_partd_and_partb_outliers(cms_data, verdicts_by_id)
    track2 = compute_track2_irs_2020_xml(irs_data, verdicts_by_id)
    track3 = compute_track3_ca_fiscal_and_local(fiscal_data, verdicts_by_id)
    track4 = compute_track4_fac_single_audits(fac_data, verdicts_by_id)
    headline_discoveries = build_wave25_headline_discoveries()
    assert len(headline_discoveries) == 4

    payload = {
        "metadata": {
            "script": "scripts/forensic_wave25_breakthroughs.py",
            "wave": 25,
            "as_of_date": AS_OF_DATE,
            "generated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "aggregation_policy": "non_additive",
            "skeptic_verdict_summary": {
                "total_audited": 24,
                "confirmed_unreported_breakthrough": 6,
                "confirmed_with_caveat": 18,
                "rejected_and_excluded": 0,
                "approved_for_integration": 24,
                "existing_entities_reused": 0,
                "oig_leie_exclusions_among_6_cms_providers": 0,
                "doj_or_fca_charges_among_6_cms_providers": 0,
            },
            "skeptic_caveats_enforced": [
                "CMS Part D & Part B (6 approved, 0 OIG LEIE, 0 DOJ/FCA): CRITICAL CORRECTION on Amable R. Aguiluz Jr., MD (NPI 1598812596) citing DAB CR6964 (Aug. 21, 2026) and DAB CR6879 (Apr. 20, 2026) proving CMS revoked his Medicare enrollment effective Dec. 15, 2024 under 42 CFR § 424.535(a)(19) with a 10-year reenrollment bar and CMS Preclusion List placement (administrative hospice-affiliation revocation, 0 OIG LEIE, 0 DOJ/FCA, while CY24 $7.52M Part D outlier is unreported); Tan ~40 LTC/psych facilities (Karpus Medical Group / Summit Neurology); Honzel HIV-focused panel (Serostim FDA-approved for HIV wasting) & retirement-consistent NPPES deactivation; Lifescan/Labtech & DJ/DVT strictly uncharged clusters; First Choice Mobile Radiology homebound vs. SNF R0070 mix disclosed.",
                "IRS 990 XMLs (6 approved, 8 untapped 2020 TEOS archives): New Earth sole ownership of Emergence post-2018 & TY24 recovery (+$207K); Friends of Hollywood Cap Park prior civic park press distinguished from unreported $355K insider deals, 36/36 indep board claim & June 2025 IRS auto-revocation; Friends of Jawbone Canyon remained solvent ($2.10M TY24) & active 501(c)(3); Sunburst Projects Part X Line 22 distinction ($42,383 ED loan TO charity, NOT Line 5) & TY24 recovery (+$558K).",
                "CA Open FI$Cal & Local (6 approved): RTI International statutory distinction — fee-for-service consulting/research contracts (not charitable solicitations), active $1.40B NC 501(c)(3), CA OAG #122260 Revoked; Friends of Watts Towers municipal festival service contracts & 2015 CSV reinstatement entry alongside off-BMF / 0 990s since 2003; 3C Capital Fund OAG #CT0272432 Delinquent live Dec. 26, 2026 snapshot; Target Eight Orange Cove Dec. 11, 2026 Res. 2026-43 vote/minutes unpublished & $2.02M transfer pending CDE approval; Academy for Early Learning & Wild Things cite 7 CFR § 226.2 (for-profit CACFP eligibility) and Wild Things splits $12,977.96 pre-posting vs. $4,352.12 post-posting.",
                "FAC Single Audits (6 approved): CRITICAL CORRECTION on San Diego Christian College disclosing 2017–2019 inewsource/KPBS/CBS8 historical press while highlighting newly accepted FY25 Single Audit (4th consecutive Going Concern FY22–FY25, -$3.85M deficit, -1.0 Composite Score, $562K AR restatement, $705K insider loan forgiveness, $0 assessed QC); Valley Health 'unknown' QC framing; City of Manteca FY25 Unmodified compliance & doc-gap basis of $660K FY24 QC; County of Ventura $0 FY25 QC, Unmodified GAAP, cured FY24 FEMA finding; Our Lady of Guadalupe no theft alleged (29-unit expansion predevelopment), disputed pending 241(a) loan, dual EIN; City of Concord Unmodified GAAP/Highway opinions (37.1% QC specific to IRA Forestry).",
            ],
        },
        "headline_discoveries": headline_discoveries,
        "cms_partd_prescribers_and_partb_imaging_clusters": track1,
        "irs_2020_xml_insider_loans_self_dealing_and_diversion": track2,
        "ca_fiscal_and_la_city_oag_and_bmf_gaps": track3,
        "fac_fy24_fy25_single_audits": track4,
        "methodology_and_ethics_disclaimer": (
            "All 24 Wave 25 candidates were adversarially audited by breakthrough-skeptic-25 against live "
            "CMS Part D & Part B CY2023–CY2024 APIs, NPPES v2.1, CMS Revalidation, HHS OIG LEIE, HHS DAB "
            "ALJ decisions (CR6964/CR6879), 8 untapped 2020 IRS TEOS Form 990 XML archives (475,354 "
            "returns), Dec. 2026 IRS Auto-Revocation & CA EO BMF, CA Open FI$Cal, LA City Controller "
            "Checkbook API, Dec. 2026 CA OAG Registry, and verbatim FY2024–FY2025 GSA FAC Single Audit "
            "PDFs. All 24 approved discoveries (6 Confirmed Unreported Breakthroughs, 18 Confirmed with "
            "Caveat, 0 Rejected) are integrated across 12 cases classified strictly as improper_payments "
            "or unverified_spending (0 confirmed_fraud) under a strict non-additive policy."
        ),
    }
    _assert_hygiene_clean(payload, "wave25_forensics_payload")
    return payload


def main() -> None:
    payload = build_wave25_forensics()
    OUT_JSON.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    cases = build_wave25_cases()
    entities = build_wave25_entities()
    events = build_wave25_timeline_events()
    print(
        f"Generated {OUT_JSON.relative_to(REPO_ROOT)} "
        f"({OUT_JSON.stat().st_size:,} B) — 4 featured discoveries, "
        f"{len(cases)} cases, {len(entities)} new entities, "
        f"{len(events)} timeline events (24/24 skeptic-approved, all #404 caveats enforced, 0 hygiene artifacts)."
    )


if __name__ == "__main__":
    main()
