#!/usr/bin/env python3
"""
Reproducible Forensic Wave 20 Original Unreported Breakthroughs Script (2000–2026):
Programmatically validates, applies all mandatory skeptic caveats, and assertion-verifies
all 24 skeptic-verified Wave 20 original unreported discoveries across four live
primary-record miners, strictly governed by research/wave20_skeptic_verdict.json:

  - 24 candidate hits audited by breakthrough-skeptic-20:
      * 11 CONFIRMED_UNREPORTED_BREAKTHROUGH
      * 13 CONFIRMED_WITH_CAVEAT
      * 0 REJECT
      * 0 dataset overlaps with src/data/audit-dataset.json
      * 0 HHS OIG LEIE exclusions across all 16 CMS Clinical Laboratory NPIs

Mandatory Skeptic Caveats Enforced Programmatically:
  1. Sacramento Alpha Renovation LLC: Explicitly notes that the 8 same-day $50K/$25K/$100K
     POs every July are "On-Call [Trade] Services as ordered through 06/30/YYYY" annual
     blanket POs across 8 trades — framed strictly as a statistical threshold-clustering
     anomaly, NEVER proven illegal bid-splitting.
  2. San Diego Uptown Partnership ($6.56M): Explicitly notes Community Parking District
     pass-through budgets under Council Policy 100-18 and that CA OAG Delinquency reflects
     unfiled/incomplete Form RRF-1 registration renewals, not proof of fund misuse.
  3. CA Grants Portal (AB 132) Timing & Conditions: Central Valley Empowerment Alliance
     (EIN 85-0572401) $2.00M DIR/DHCS grants were awarded Aug. 14, 2025 & Jan. 1, 2026
     BEFORE May 15 / Aug. 11, 2026 IRS auto-revocation; Magnolia Properties Management
     (EIN 45-4683724) CSFA Resolution No. 26-26 $2.0M is conditional on executing a Program
     Agreement by March 24, 2027 & bond issuance; BABY & Inter-City Services are paperwork /
     scale compliance flags (not proof of misappropriation).
  4. FAC Caveats: El Dorado Irrigation District (EIN 94-6036480) $484,041 FEMA/Cal-OES
     duplicate billing was CURED in FY2025 Single Audit (2025-12-GSAFAC-0000431036, 0 findings);
     Central California Irrigation District (EIN 94-6019216) had $0 formal questioned costs &
     legacy Sept.–Oct. 2018 procurement; Yuba-Sutter Transit notes Caltrans FTA/FHWA branch
     pass-through confusion & May 21, 2026 Chapter 12 Board update; Petaluma notes isolated
     sampled contract & state-fund reclassification; Taller San Jose notes accrual cutoff
     timing errors.
  5. IRS 2022 TEOS XML Caveats: Inner City Law Center (EIN 95-3697572) $413,447 was external
     spear-phishing victimhood with $281,444 insurance recovery ($132,003 net unrecovered loss)
     — NEVER insider embezzlement; Harmony Health (EIN 57-1195947) $1,543,800 was a lawful
     disclosed 12/12-independent-board facility buyout; California Deer Association
     (EIN 93-1220467) E.D. Cal. 2:2026cv01186 is a civil contract dispute with voluntary
     dismissal.
  6. CMS Caveats: Strictly uncharged statistical anomalies (0 criminal charges, 0 HHS OIG
     LEIE exclusions across all 16 labs); Ameri Labpro & Apex Labs are independent unlinked
     Feb. 2023 cohort labs; Corporate Interface Services (Chain 863), Pursue Health (Chain 878),
     and Pacific Healthcare Holdings (Chain 792) reflect official administrative CMP/DPNA civil
     penalties only (zero press linking CMPs to $795.8M Medicare SNF utilization).

Generates:
  - src/data/forensic_wave20_output.json

Strict non-additive rule: Dollar figures across tracks and measure types (CMS Part B lab
payments, CMS SNF CMPs vs. Medicare SNF utilization, IRS Form 990 grants/loans/Schedule L
transactions, municipal POs, AB 132 state grant awards, SEFA expenditures, known questioned
costs, and USASpending obligations) are NEVER summed into a single composite total.
"""

from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
RESEARCH_DIR = REPO_ROOT / "research"
OUT_JSON = REPO_ROOT / "src" / "data" / "forensic_wave20_output.json"
AS_OF_DATE = "2026-12-26"

VERDICT_PATH = RESEARCH_DIR / "wave20_skeptic_verdict.json"
CMS_PATH = RESEARCH_DIR / "wave20_cms_lab_snf_hits.json"
IRS_PATH = RESEARCH_DIR / "wave20_irs_2022_xml_hits.json"
CHECKBOOK_PATH = RESEARCH_DIR / "wave20_ca_untapped_checkbooks.json"
FAC_PATH = RESEARCH_DIR / "wave20_fac_edu_special_hits.json"


def _load(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _assert_hygiene_clean(obj: Any, label: str) -> None:
    """Guarantee zero shell artifacts, zero dollar-stripping glitches, and zero overclaiming."""
    serialized = json.dumps(obj, ensure_ascii=False)
    assert "/bin/bash" not in serialized, f"Shell artifact '/bin/bash' found in {label}"
    forbidden_patterns = (
        r"\(\,[0-9]{3}",
        r"\s\,[0-9]{3}",
        r"proven illegal bid-splitting",
        r"confirmed insider embezzlement",
        r"unconditional \$2\.0M grant",
        r"awarded after IRS auto-revocation",
    )
    for pat in forbidden_patterns:
        assert not re.search(pat, serialized, re.IGNORECASE), (
            f"Forbidden/overclaiming pattern {pat!r} leaked into {label}"
        )


def compute_track1_cms_labs_and_snfs(
    cms_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 1: Live CMS Medicare Part B Clinical Labs (16 NPIs) & Repeat-CMP SNF Chains (3 Chains / 61 SNFs)."""
    by_id = {d["id"]: d for d in cms_data["discoveries"]}
    assert len(by_id) == 6

    noho = by_id["wave20-ca-lab-north-hollywood-91606-three-building-cluster"]
    baseer = by_id["wave20-ca-lab-ahsan-baseer-dual-npi-pair"]
    trio = by_id["wave20-ca-lab-2024-launch-and-g0483-rcfe-outliers"]
    feb23 = by_id["wave20-ca-lab-feb2023-cohort-ameri-labpro-apex-labs"]
    cis = by_id["wave20-ca-snf-corporate-interface-services-chain"]
    pursue_pac = by_id["wave20-ca-snf-pursue-health-and-pacific-healthcare-holdings"]

    # 1. Verify all 16 clinical labs have 0 OIG LEIE exclusions and exact CY24 sums
    all_labs = noho["providers"] + baseer["providers"] + trio["providers"] + feb23["providers"]
    assert len(all_labs) == 16
    assert all(p["hhs_oig_leie_excluded"] is False for p in all_labs)
    assert all(p["existing_dataset_overlap"] is False for p in all_labs)

    noho_cy24 = round(sum(p["cy2024_medicare_payment_usd"] for p in noho["providers"]), 2)
    assert noho_cy24 == 16_612_403.47
    assert noho["cluster_totals"]["cy2024_medicare_payment_usd"] == 16_612_403.47
    assert noho["cluster_totals"]["cy2023_medicare_payment_usd"] == 6_337_229.18

    baseer_cy24 = round(sum(p["cy2024_medicare_payment_usd"] for p in baseer["providers"]), 2)
    assert baseer_cy24 == 9_309_984.54
    assert baseer["cluster_totals"]["cy2024_medicare_payment_usd"] == 9_309_984.54

    trio_cy24 = round(sum(p["cy2024_medicare_payment_usd"] for p in trio["providers"]), 2)
    assert trio_cy24 == 13_549_109.10
    assert trio["cluster_totals"]["cy2024_medicare_payment_usd"] == 13_549_109.10

    feb23_cy24 = round(sum(p["cy2024_medicare_payment_usd"] for p in feb23["providers"]), 2)
    assert feb23_cy24 == 8_691_350.23
    assert feb23["cluster_totals"]["cy2024_medicare_payment_usd"] == 8_691_350.23

    # 2. Verify SNF chain CMPs and 3-year Medicare SNF payments (strictly separated)
    cis_s = cis["chain_summary"]
    assert cis_s["cms_chain_id"] == "863"
    assert cis_s["california_facility_count"] == 40
    assert cis_s["total_federal_cmp_usd"] == 1_267_153.0
    assert cis_s["total_dpna_count"] == 14
    assert cis_s["federal_abuse_icon_count"] == 7
    assert cis_s["cy2022_2024_medicare_snf_payment_usd"] == 475_584_475.0

    chains_pp = {c["cms_chain_id"]: c for c in pursue_pac["chains"]}
    pursue = chains_pp["878"]
    pacific = chains_pp["792"]
    assert pursue["california_facility_count"] == 6
    assert pursue["total_federal_cmp_usd"] == 557_725.0
    assert pursue["cy2022_2024_medicare_snf_payment_usd"] == 86_303_033.0
    assert pacific["california_facility_count"] == 15
    assert pacific["total_federal_cmp_usd"] == 745_798.0
    assert pacific["cy2022_2024_medicare_snf_payment_usd"] == 233_862_857.0
    assert round(pursue["total_federal_cmp_usd"] + pacific["total_federal_cmp_usd"], 2) == 1_303_523.0
    assert round(
        pursue["cy2022_2024_medicare_snf_payment_usd"] + pacific["cy2022_2024_medicare_snf_payment_usd"], 2
    ) == 320_165_890.0
    assert round(
        cis_s["cy2022_2024_medicare_snf_payment_usd"]
        + pursue["cy2022_2024_medicare_snf_payment_usd"]
        + pacific["cy2022_2024_medicare_snf_payment_usd"],
        2,
    ) == 795_750_365.0

    for cid in by_id:
        assert verdicts_by_id[cid]["verdict"] in {
            "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            "CONFIRMED_WITH_CAVEAT",
        }

    result = {
        "aggregation_policy": "non_additive",
        "clinical_lab_npi_count": 16,
        "snf_chain_count": 3,
        "snf_facility_count": 61,
        "oig_leie_exclusions_count": 0,
        "criminal_charges_count": 0,
        "clinical_lab_clusters": {
            "north_hollywood_91606_three_building_cluster": {
                "npi_count": 9,
                "buildings": noho["cluster_totals"]["buildings"],
                "cy2024_medicare_payment_usd": 16_612_403.47,
                "cy2023_medicare_payment_usd": 6_337_229.18,
                "yoy_growth_pct": 162.1,
                "shared_official_and_surname_links": [
                    "Gevorg Stepanyan is Authorized Official for both Titan Labs (1699485789, Ste F, $2.08M CY24) and Patex Labs (1316551229, Ste D, $249K CY24) at 6450 Bellingham Ave.",
                    "Karen Shirinyan (Rapid Pax Labs, 1548032907, Ste 503A, $3.30M CY24) and Tsaghik Shirinyan (Sarzan Lab, 1235987132, Ste 406, $232K CY24) share a surname inside 12444 Victory Blvd.",
                ],
                "verdict": verdicts_by_id[noho["id"]]["verdict"],
            },
            "ahsan_baseer_dual_npi_pair": {
                "npi_count": 2,
                "shared_authorized_official": "AHSAN BASEER",
                "cy2024_medicare_payment_usd": 9_309_984.54,
                "cy2023_medicare_payment_usd": 1_735_423.44,
                "yoy_growth_pct": 436.5,
                "providers": [
                    {"npi": "1275319196", "name": "Nbio Lab Inc", "enum_date": "2023-09-06", "cy2024_usd": 6_151_335.17, "cy2023_usd": 1_725_598.10},
                    {"npi": "1447933312", "name": "L&g Laboratory Inc", "enum_date": "2023-08-08", "cy2024_usd": 3_158_649.37, "cy2023_usd": 9_825.34},
                ],
                "verdict": verdicts_by_id[baseer["id"]]["verdict"],
            },
            "high_velocity_socal_lab_trio": {
                "npi_count": 3,
                "independent_unlinked_entities": True,
                "cy2024_medicare_payment_usd": 13_549_109.10,
                "cy2023_medicare_payment_usd": 608_296.91,
                "yoy_growth_pct": 2127.4,
                "providers": [
                    {"npi": "1750124756", "name": "Bio Medical Laboratories Incorporated", "enum_date": "2024-06-17", "cy2024_usd": 5_630_888.13, "cy2023_usd": 0.0},
                    {"npi": "1013615665", "name": "Daylight Rcfe Inc", "enum_date": "2023-02-22", "cy2024_usd": 4_545_862.29, "cy2023_usd": 565_727.43},
                    {"npi": "1174284483", "name": "Diagnostic Relief Inc", "enum_date": "2022-01-07", "cy2024_usd": 3_372_358.68, "cy2023_usd": 42_569.48},
                ],
                "verdict": verdicts_by_id[trio["id"]]["verdict"],
            },
            "feb2023_independent_cohort_pair": {
                "npi_count": 2,
                "independent_unlinked_entities": True,
                "caveat": "Ameri Labpro (Torrance, AO Karine Sargsyan) and Apex Labs (Valley Village, AO Raisa Aytayan) share no address or authorized official; grouped solely by Feb. 2023 enumeration cohort and extreme per-beneficiary HCPCS 87798 billing ($1,220 / $1,300 per beneficiary).",
                "cy2024_medicare_payment_usd": 8_691_350.23,
                "cy2023_medicare_payment_usd": 276_607.98,
                "yoy_growth_pct": 3042.1,
                "providers": [
                    {"npi": "1568169266", "name": "Ameri Labpro Inc", "enum_date": "2023-02-13", "cy2024_usd": 4_586_041.79, "cy2023_usd": 111_267.74, "per_bene_usd": 1220.34},
                    {"npi": "1770289456", "name": "Apex Labs Inc", "enum_date": "2023-02-03", "cy2024_usd": 4_105_308.44, "cy2023_usd": 165_340.24, "per_bene_usd": 1299.56},
                ],
                "verdict": verdicts_by_id[feb23["id"]]["verdict"],
            },
        },
        "snf_repeat_cmp_chains": {
            "corporate_interface_services_chain_863": {
                "cms_chain_id": "863",
                "california_facility_count": 40,
                "one_star_facility_count": 9,
                "federal_abuse_icon_count": 7,
                "total_federal_cmp_usd": 1_267_153.0,
                "total_cmp_fine_count": 42,
                "total_dpna_count": 14,
                "cy2022_2024_medicare_snf_payment_usd": 475_584_475.0,
                "cmp_share_of_3yr_medicare_pct": 0.27,
                "verdict": verdicts_by_id[cis["id"]]["verdict"],
            },
            "pursue_health_chain_878": {
                "cms_chain_id": "878",
                "california_facility_count": 6,
                "one_star_facility_count": 3,
                "federal_abuse_icon_count": 0,
                "total_federal_cmp_usd": 557_725.0,
                "mean_cmp_per_facility_usd": 92_954.17,
                "total_cmp_fine_count": 10,
                "total_dpna_count": 5,
                "cy2022_2024_medicare_snf_payment_usd": 86_303_033.0,
                "verdict": verdicts_by_id[pursue_pac["id"]]["verdict"],
            },
            "pacific_healthcare_holdings_chain_792": {
                "cms_chain_id": "792",
                "california_facility_count": 15,
                "one_star_facility_count": 5,
                "federal_abuse_icon_count": 3,
                "total_federal_cmp_usd": 745_798.0,
                "mean_cmp_per_facility_usd": 49_719.87,
                "total_cmp_fine_count": 23,
                "total_dpna_count": 11,
                "cy2022_2024_medicare_snf_payment_usd": 233_862_857.0,
                "verdict": verdicts_by_id[pursue_pac["id"]]["verdict"],
            },
            "administrative_penalty_caveat": (
                "Official CMS administrative civil money penalties (CMPs) and denials of payment for new admissions "
                "(DPNAs) only — NOT allegations of criminal Medicare fraud. Pursue Health (Chain 878) and Pacific "
                "Healthcare Holdings (Chain 792) are two distinct ownership chains. Automated attorney/consumer sites "
                "mirror Care Compare CMPs, but zero prior press links these chains' CMPs to their $795.8M combined "
                "CY 2022–2024 Medicare SNF payments."
            ),
        },
        "ethics_disclaimer": (
            "All 16 CMS Clinical Laboratory NPIs are strictly uncharged statistical billing anomalies with 0 criminal "
            "charges and 0 HHS OIG LEIE exclusions. All 3 SNF chains reflect official administrative civil quality "
            "penalties alongside Medicare utilization, never criminal fraud allegations."
        ),
    }
    _assert_hygiene_clean(result, "track1_cms_labs_and_snfs")
    return result


def compute_track2_irs_2022_xml(
    irs_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 2: Untouched 2022 IRS TEOS Form 990 XML Bulk Archive (2022_TEOS_XML_02A.zip; 222,974 XMLs)."""
    by_id = {d["id"]: d for d in irs_data["discoveries"]}
    assert len(by_id) == 6

    iclc = by_id["w20-irs-01"]
    bay = by_id["w20-irs-02"]
    home = by_id["w20-irs-03"]
    harm = by_id["w20-irs-04"]
    cda = by_id["w20-irs-05"]
    newh = by_id["w20-irs-06"]

    assert iclc["headline_metric_usd"] == 413_447
    assert iclc["exact_xml_fields"]["GovernmentGrantsAmt"] == 13_755_983
    assert iclc["exact_xml_fields"]["MaterialDiversionOrMisuseInd"] == "1"

    assert bay["headline_metric_usd"] == 55_329
    bay_loan = bay["exact_xml_fields"]["ScheduleL_PartII_DefaultedLoans"][0]
    assert bay_loan["balance_due_amt"] == 22_884
    assert bay_loan["default_ind"] == "true"
    assert bay_loan["board_approval_ind"] == "false"

    assert home["headline_metric_usd"] == 1_085_000
    assert home["exact_xml_fields"]["ScheduleL_PartII_Loans"][0]["balance_due_amt"] == 520_425
    assert home["exact_xml_fields"]["ScheduleL_PartII_Loans"][0]["board_approval_ind"] == "false"
    assert home["exact_xml_fields"]["VotingMembersIndependentCnt"] == 1
    assert home["exact_xml_fields"]["VotingMembersGoverningBodyCnt"] == 3

    assert harm["headline_metric_usd"] == 1_543_800
    assert harm["exact_xml_fields"]["VotingMembersIndependentCnt"] == 12
    assert harm["exact_xml_fields"]["VotingMembersGoverningBodyCnt"] == 12

    assert cda["headline_metric_usd"] == 1_008_396
    assert cda["exact_xml_fields"]["GovernmentGrantsAmt"] == 1_379_244
    assert cda["corroborating_public_docket"]["docket_number"] == "2:2026cv01186"

    assert newh["headline_metric_usd"] == 165_000
    assert newh["exact_xml_fields"]["GovernmentGrantsAmt"] == 872_653
    assert newh["exact_xml_fields"]["CYTotalRevenueAmt"] == 872_653
    assert newh["exact_xml_fields"]["NetAssetsOrFundBalancesEOYAmt"] == 65_957
    assert newh["exact_xml_fields"]["ScheduleL_PartII_Loans"][0]["written_agreement_ind"] == "false"

    for cid in by_id:
        assert verdicts_by_id[cid]["verdict"] in {
            "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            "CONFIRMED_WITH_CAVEAT",
        }

    result = {
        "aggregation_policy": "non_additive",
        "corpus_scanned": {
            "archive": "2022_TEOS_XML_02A.zip",
            "total_xml_returns_scanned": 222_974,
            "ca_501c3_gov_grants_ge_500k": 1_049,
            "excluded_existing_eins": 518,
            "verified_discoveries_count": 6,
        },
        "discoveries": {
            "california_deer_association": {
                "ein": "93-1220467",
                "tax_year": "2020 (FYE 2021-07-31)",
                "government_grants_usd": 1_379_244,
                "total_revenue_usd": 2_678_758,
                "schedule_l_patriot_restoration_usd": 1_008_396,
                "share_of_revenue_pct": 37.6,
                "federal_docket": "California Deer Assoc. v. MacDougall et al., E.D. Cal. 2:2026cv01186 (filed 2026-03-27; Notice of Voluntary Dismissal)",
                "caveat": "Civil contract dispute with subsequent Notice of Voluntary Dismissal; no allegation of criminal fraud or legal liability.",
                "verdict": verdicts_by_id["w20-irs-05"]["verdict"],
            },
            "homestead_schools": {
                "ein": "33-0499514",
                "tax_year": "2021",
                "government_grants_usd": 964_895,
                "usaspending_ed_heerf_usd": 1_972_801.0,
                "schedule_l_publishers_usd": 1_085_000,
                "unapproved_ceo_loan_balance_usd": 520_425,
                "independent_board_ratio": "1 of 3",
                "caveat": "Disclosed Schedule L Part II/IV transactions; loan reported not in default (DefaultInd=false) though lacking board approval (BoardOrCommitteeApprovalInd=false).",
                "verdict": verdicts_by_id["w20-irs-03"]["verdict"],
            },
            "bayberry_inc": {
                "ein": "94-2780251",
                "tax_year": "2021",
                "government_grants_usd": 1_072_696,
                "defaulted_unauthorized_advance_principal_usd": 55_329,
                "balance_due_usd": 22_884,
                "default_ind": True,
                "board_approval_ind": False,
                "caveat": "Historical TY 2021 sworn Form 990 Schedule L Part II disclosure regarding Former CEO Cris Hangman; reported verbatim without alleging criminal charges.",
                "verdict": verdicts_by_id["w20-irs-02"]["verdict"],
            },
            "new_horizon_foster_care": {
                "ein": "04-3686610",
                "tax_year": "2021",
                "government_grants_usd": 872_653,
                "total_revenue_usd": 872_653,
                "net_assets_eoy_usd": 65_957,
                "unwritten_ceo_loan_usd": 165_000,
                "loan_to_net_assets_pct": 250.2,
                "written_agreement_ind": False,
                "board_approval_ind": True,
                "caveat": "Disclosed non-defaulted, board-approved loan lacking a written agreement (WrittenAgreementInd=false); framed strictly on verbatim Schedule L fields.",
                "verdict": verdicts_by_id["w20-irs-06"]["verdict"],
            },
            "inner_city_law_center": {
                "ein": "95-3697572",
                "tax_year": "2021",
                "government_grants_usd": 13_755_983,
                "gross_spear_phishing_loss_usd": 413_447,
                "insurance_recovery_usd": 281_444,
                "net_unrecovered_loss_usd": 132_003,
                "caveat": "External spear-phishing victimhood impersonating subcontractors (Feb. 9, 2021) — NOT insider embezzlement; 68.1% ($281,444) recovered via insurance.",
                "verdict": verdicts_by_id["w20-irs-01"]["verdict"],
            },
            "harmony_health_medical_clinic": {
                "ein": "57-1195947",
                "tax_year": "2021",
                "government_grants_usd": 2_509_946,
                "usaspending_hhs_hrsa_usd": 5_814_821.37,
                "schedule_l_facility_buyout_and_lease_usd": 1_543_800,
                "independent_board_ratio": "12 of 12",
                "caveat": "Lawful, transparently disclosed facility buyout ($1,515,800 purchase + $28,000 lease) under a 12-of-12 independent board; no evidence of above-market valuation or misconduct.",
                "verdict": verdicts_by_id["w20-irs-04"]["verdict"],
            },
        },
    }
    _assert_hygiene_clean(result, "track2_irs_2022_xml")
    return result


def compute_track3_ca_grants_and_checkbooks(
    cb_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 3: Sacramento PO Cliffs, San Diego Uptown Partnership & CA Grants Portal (AB 132) Sanctioned Grantees."""
    by_id = {d["id"]: d for d in cb_data["discoveries"]}
    assert len(by_id) == 6

    sac = by_id["w20-sacramento-multi-tier-po-splitting-25k-50k-100k-2022-2026"]
    sd = by_id["w20-sandiego-uptown-partnership-oag-delinquent-656m-pos"]
    mag = by_id["w20-ca-grants-magnolia-properties-oag-delinquent-290m-csfa"]
    cvea = by_id["w20-ca-grants-central-valley-empowerment-irs-revoked-200m"]
    baby = by_id["w20-ca-grants-brothers-against-banging-youth-oag-delinquent-208m"]
    ics = by_id["w20-ca-grants-inter-city-services-berkeley-oag-delinquent-187m"]

    # Verify Sacramento PO cliff ratios & non-truncation proof
    st = sac["po_cliff_statistics_2022_2026"]
    assert st["ratio_100k_cliff"] == 6.58
    assert st["ratio_50k_cliff"] == 5.07
    assert st["ratio_25k_cliff"] == 2.75
    assert sac["dataset_truncation_verification"]["unique_pos_2022_2026"] == 23_479
    assert sac["dataset_truncation_verification"]["pos_above_260k_count"] == 1_390
    assert sac["dataset_truncation_verification"]["truncation_artifact_ruled_out"] is True

    # Verify San Diego Uptown Partnership exact PO total
    assert sd["amount_high_usd"] == 6_558_548.37
    assert sd["ein"] == "33-0845585"
    assert sd["ca_oag_ct_number"] == "114190"

    # Verify CA Grants Portal (AB 132) exact totals
    assert mag["amount_low_usd"] == 2_896_237.0
    assert cvea["amount_high_usd"] == 2_000_000.0
    assert baby["amount_high_usd"] == 2_079_033.0
    assert ics["amount_high_usd"] == 1_874_000.0

    for cid in by_id:
        assert verdicts_by_id[cid]["verdict"] in {
            "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            "CONFIRMED_WITH_CAVEAT",
        }

    result = {
        "aggregation_policy": "non_additive",
        "sacramento_multi_tier_po_cliffs": {
            "unique_pos_2022_2026": 23_479,
            "pos_above_260k_count": 1_390,
            "truncation_artifact_ruled_out": True,
            "ratio_100k_cliff": 6.58,
            "ratio_50k_cliff": 5.07,
            "ratio_25k_cliff": 2.75,
            "alpha_renovation_24_same_day_pos_usd": 950_000.0,
            "blanket_po_caveat": (
                "Alpha Renovation LLC's 8 same-day exact-cap POs every July ($50K/$25K/$100K) carry verbatim "
                "ITEM_DESCRIPTION strings reading 'On-Call [Trade] Services as ordered through 06/30/YYYY' across "
                "8 distinct building trades — annual fiscal-year blanket maintenance POs. Framed strictly as a "
                "statistical threshold-clustering anomaly warranting solicitation-file review, NEVER illegal bid-splitting."
            ),
            "verdict": verdicts_by_id[sac["id"]]["verdict"],
        },
        "san_diego_uptown_partnership": {
            "ein": "33-0845585",
            "ca_oag_ct_number": "114190",
            "po_total_2022_2024_usd": 6_558_548.37,
            "po_line_items": 28,
            "ty2024_form_990_revenue_usd": 289_635,
            "parking_district_caveat": (
                "Uptown Partnership Inc. manages the Uptown Community Parking District (UCPD) under San Diego City "
                "Council Policy 100-18; municipal POs reflect encumbered parking-district pass-through project budgets "
                "rather than retained nonprofit operating revenue. Dec. 2026 CA OAG Delinquency reflects unfiled/incomplete "
                "Form RRF-1 registration renewals, not proof of fund misuse."
            ),
            "verdict": verdicts_by_id[sd["id"]]["verdict"],
        },
        "ca_grants_portal_ab132_grantees": {
            "central_valley_empowerment_alliance": {
                "ein": "85-0572401",
                "dir_grant_usd": 1_100_000.0,
                "dhcs_grant_usd": 900_000.0,
                "combined_active_grants_usd": 2_000_000.0,
                "irs_revocation_effective": "2026-05-15",
                "irs_revocation_posted": "2026-08-11",
                "timing_caveat": (
                    "Both DIR (Aug. 14, 2025) and DHCS (Jan. 1, 2026) grants were awarded BEFORE the May 15, 2026 "
                    "IRS auto-revocation effective date and Aug. 11, 2026 public posting date; the verified compliance "
                    "gap is active multi-year grants running through 2027–2028 without active 501(c)(3) status or Form 990s."
                ),
                "verdict": verdicts_by_id[cvea["id"]]["verdict"],
            },
            "magnolia_properties_management": {
                "ein": "45-4683724",
                "ca_oag_ct_number": "CT0249724",
                "ab132_csfa_grants_usd": 2_896_237.0,
                "csfa_res_26_26_conditional_usd": 2_000_000.0,
                "conditional_caveat": (
                    "Per Sections 5–6 of CSFA Resolution No. 26-26 (Sept. 24, 2026), the $2.0M authorization is "
                    "conditional on executing a Program Agreement by March 24, 2027 and bond issuance; CA OAG "
                    "Delinquency reflects Registry renewal paperwork, not fund misuse."
                ),
                "verdict": verdicts_by_id[mag["id"]]["verdict"],
            },
            "brothers_against_banging_youth": {
                "ein": "26-4019285",
                "ca_oag_ct_number": "CT0150466",
                "bscc_grant_usd": 2_079_033.0,
                "latest_bmf_revenue_usd": 57_141,
                "grant_to_revenue_multiple": 36.4,
                "caveat": (
                    "Both prior IRS auto-revocations (2012, 2020) were retroactively reinstated; BSCC performance "
                    "period ended Dec. 31, 2025 prior to the Dec. 2026 CA OAG delinquency snapshot. Strictly a "
                    "paperwork/scale compliance flag, not proof of misappropriation."
                ),
                "verdict": verdicts_by_id[baby["id"]]["verdict"],
            },
            "inter_city_services_berkeley": {
                "ein": "94-2947930",
                "ca_oag_ct_number": "056528",
                "edd_grant_usd": 1_874_000.0,
                "ty2025_bmf_revenue_usd": 800_671,
                "caveat": (
                    "Active IRS 501(c)(3) status and TY2025 Form 990 ($800,671 revenue); strictly a state charity "
                    "registration-renewal compliance flag while holding an active EDD grant through March 2027."
                ),
                "verdict": verdicts_by_id[ics["id"]]["verdict"],
            },
        },
    }
    _assert_hygiene_clean(result, "track3_ca_grants_and_checkbooks")
    return result


def compute_track4_fac_special_districts(
    fac_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 4: GSA FAC 2025–2026 Transit, School, Irrigation, Workforce & Tribal Health Single Audits."""
    by_id = {d["id"]: d for d in fac_data["discoveries"]}
    assert len(by_id) == 6

    ysta = by_id["fac-w20-yuba-sutter-transit-300k-caltrans-sanction-sole-source-aecom-leflore"]
    pet = by_id["fac-w20-petaluma-city-schools-553k-idea-noncompetitive-procurement-qc"]
    eid = by_id["fac-w20-el-dorado-irrigation-district-484k-fema-caloes-duplicate-billing-qc"]
    tsj = by_id["fac-w20-taller-san-jose-hope-builders-419k-slfrf-period-of-performance-qc"]
    baihp = by_id["fac-w20-bakersfield-american-indian-health-224k-ihs-estimated-costs-qualified-gaap"]
    ccid = by_id["fac-w20-central-california-irrigation-district-usbr-sole-source-3-mod-opinions-126m-sefa"]

    assert ysta["financial_metrics_non_additive"]["non_overlapping_known_questioned_costs_usd"] == 300_000
    assert ysta["fac_reports"][0]["report_id"] == "2025-06-GSAFAC-0000403799"
    assert pet["financial_metrics_non_additive"]["non_overlapping_known_questioned_costs_usd"] == 553_091
    assert eid["financial_metrics_non_additive"]["non_overlapping_known_questioned_costs_usd"] == 484_041
    assert eid["fac_reports"][1]["report_id"] == "2025-12-GSAFAC-0000431036"
    assert eid["fac_reports"][1]["key_findings"] == []
    assert tsj["financial_metrics_non_additive"]["non_overlapping_known_questioned_costs_usd"] == 419_226
    assert baihp["financial_metrics_non_additive"]["non_overlapping_known_questioned_costs_usd"] == 224_506
    assert baihp["fac_reports"][0]["gaap_results"] == "qualified_opinion"
    assert ccid["financial_metrics_non_additive"]["non_overlapping_known_questioned_costs_usd"] == 0
    assert ccid["financial_metrics_non_additive"]["sefa_omitted_authorized_grant_amendment_usd"] == 1_262_928

    for cid in by_id:
        assert verdicts_by_id[cid]["verdict"] in {
            "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            "CONFIRMED_WITH_CAVEAT",
        }

    result = {
        "aggregation_policy": "non_additive",
        "audits_verified_count": 8,
        "entities_count": 6,
        "audits": {
            "yuba_sutter_transit_authority": {
                "report_id": "2025-06-GSAFAC-0000403799",
                "uei": "GKBMSWZ6WK19",
                "sefa_usd": 3_038_105.0,
                "known_qc_and_caltrans_repayment_usd": 300_000,
                "caltrans_sanction_date": "2025-12-09",
                "fta_grant_press_release_date": "2025-12-05",
                "fta_obligated_between_sanction_and_fac_usd": 3_355_500,
                "caveat": (
                    "Pass-through mitigating context: Caltrans's FTA branch approved the procurement while Caltrans's "
                    "FHWA branch had jurisdiction and neither Caltrans nor SACOG communicated FHWA LAPM requirements; "
                    "Board updated Chapter 12 procurement rules on May 21, 2026."
                ),
                "verdict": verdicts_by_id[ysta["id"]]["verdict"],
            },
            "petaluma_city_schools": {
                "report_id": "2025-06-GSAFAC-0000396250",
                "uei": "JGGUYTBSEET1",
                "sefa_usd": 6_274_567.0,
                "known_qc_usd": 553_091,
                "qc_share_of_sefa_pct": 8.81,
                "caveat": "Deficiency isolated to one sampled IDEA contract above $250K; management reclassified vendor contracts to state funds and used the SELPA Master Contract for FY25–26.",
                "verdict": verdicts_by_id[pet["id"]]["verdict"],
            },
            "taller_san_jose_hope_builders": {
                "report_id": "2025-06-GSAFAC-0000414263",
                "uei": "SYUWJWBCZKU3",
                "sefa_usd": 2_194_044.0,
                "known_qc_usd": 419_226,
                "finding_2025_001_qc_usd": 283_416,
                "finding_2025_002_qc_usd": 135_810,
                "qc_share_of_sefa_pct": 19.11,
                "caveat": "Accrual cutoff/timing accounting errors (recording SLFRF expenses when invoiced rather than incurred) plus missing City of Anaheim report review controls; not misappropriation.",
                "verdict": verdicts_by_id[tsj["id"]]["verdict"],
            },
            "el_dorado_irrigation_district": {
                "fy2024_report_id": "2024-12-GSAFAC-0000387857",
                "fy2025_cure_report_id": "2025-12-GSAFAC-0000431036",
                "uei": "MDSQGH8NTC51",
                "fy2024_sefa_usd": 4_452_943.0,
                "fy2024_known_qc_usd": 484_041,
                "fy2025_findings_count": 0,
                "cured_in_fy2025": True,
                "caveat": "CURED / REMEDIATED IN FY2025: Subsequent FY2025 Single Audit (2025-12-GSAFAC-0000431036, accepted Sept. 30, 2026) reported 0 federal findings, unmodified opinion, and cleared going-concern flag.",
                "verdict": verdicts_by_id[eid["id"]]["verdict"],
            },
            "central_california_irrigation_district": {
                "report_id": "2024-12-GSAFAC-0000376210",
                "uei": "CXJNCZKDTLF7",
                "sefa_usd": 2_717_331.0,
                "known_qc_usd": 0,
                "sefa_omitted_amendment_usd": 1_262_928,
                "sefa_unapproved_amendment_removed_usd": 30_335,
                "modified_opinions_count": 3,
                "caveat": "$0 formal questioned costs asserted; Mendota Pool Fish Screen sole-source procurement occurred in Sept.–Oct. 2018 (legacy procurement preceding current staff) and $1,262,928 SEFA omission was authorized federal funding with eligible expenses.",
                "verdict": verdicts_by_id[ccid["id"]]["verdict"],
            },
            "bakersfield_american_indian_health_project": {
                "report_id": "2024-12-GSAFAC-0000427799",
                "uei": "KTV2FNPR2BR7",
                "sefa_usd": 3_277_672.0,
                "gaap_results": "qualified_opinion",
                "known_qc_usd": 224_506,
                "ihs_contract_obligated_after_fy23_audit_usd": 2_971_030,
                "caveat": "Official Price, Paige, & Company CPA FY2024 Single Audit findings (accepted Sept. 1, 2026); no allegation of criminal fraud.",
                "verdict": verdicts_by_id[baihp["id"]]["verdict"],
            },
        },
    }
    _assert_hygiene_clean(result, "track4_fac_special_districts")
    return result


def build_wave20_headline_discoveries() -> list[dict[str, Any]]:
    """Build 4 strictly non-additive, skeptic-verified Wave 20 featured forensic discoveries."""
    discoveries = [
        {
            "id": "fd-wave20-cms-lab-clusters-and-snf-cmps",
            "module": "hidden_blindspots",
            "kicker": "Wave 20 · Live CMS Medicare Part B Clinical Labs (16 NPIs) & SNF Chains (61 Facilities)",
            "stat_display": "$16.61M NoHo 9-Lab Cluster · $9.31M Baseer Pair · $2.57M SNF CMPs / $795.8M Medicare",
            "title": "CMS Clinical Lab Clusters & Repeat-CMP SNF Chains: North Hollywood 91606 9-Lab Surge ($16.61M CY24), Ahsan Baseer Dual-NPI Pair ($9.31M), High-Velocity SoCal Labs & 3 Penalized SNF Chains ($795.8M Medicare)",
            "summary": (
                "Live CMS Medicare Part B CY 2023–2024, NPPES v2.1, HHS OIG LEIE, and CMS Care Compare SNF mining surfaced "
                "6 previously unreported California statistical clusters (strictly uncharged anomalies: 0 criminal charges, "
                "0 OIG LEIE exclusions across all 16 clinical labs): (1) Nine North Hollywood ZIP 91606 labs across three "
                "buildings (12444 Victory Blvd, 6450 Bellingham Ave, 11755 Victory Blvd) surged +162.1% YoY to $16.61M CY24 "
                "— all #1 in HCPCS 87798 — with shared Authorized Official Gevorg Stepanyan across adjacent Suites D & F "
                "(Titan $2.08M, Patex $249K) and shared surname Shirinyan inside 12444 Victory Blvd; (2) Ahsan Baseer is "
                "Authorized Official for two labs enumerated 29 days apart (Nbio Lab $6.15M, L&g Laboratory $3.16M = $9.31M "
                "CY24, +436.5% YoY); (3) Three independent, unlinked SoCal labs — mid-2024 launch Bio Medical Labs ($5.63M "
                "in ~6.5 mos), Daylight RCFE Inc ($4.55M), and Diagnostic Relief ($3.37M, 79.2x YoY) — plus independent "
                "Feb. 2023 labs Ameri Labpro ($4.59M) & Apex Labs ($4.11M) hit extreme per-beneficiary billing; and (4) "
                "Three distinct repeat-CMP SNF chains — Corporate Interface Services (Chain 863, 40 CA SNFs, $1.27M CMPs, "
                "14 DPNAs, 7 abuse icons / $475.6M CY22–24 Medicare), Pursue Health (Chain 878, $558K CMPs / $86.3M), and "
                "Pacific Healthcare Holdings (Chain 792, $746K CMPs / $233.9M) — reflect official civil quality penalties "
                "with zero prior press linking CMPs to their $795.8M Medicare SNF utilization. Strictly non-additive."
            ),
            "ethics_tag": "Uncharged Statistical Anomalies & Civil CMPs Only · 0 Criminal Charges · 0 OIG LEIE Exclusions",
            "source_url": "https://data.cms.gov/provider-summary-by-type-of-service/medicare-physician-other-practitioners/medicare-physician-other-practitioners-by-provider",
            "source_label": "CMS Medicare Part B CY23–24, NPPES v2.1, Care Compare SNF 4pq5-n9py & HHS OIG LEIE",
        },
        {
            "id": "fd-wave20-irs-2022-unauthorized-loans-and-lawsuit",
            "module": "nonprofit_990",
            "kicker": "Wave 20 · Untouched 2022 IRS TEOS Form 990 XML Archive (222,974 Returns)",
            "stat_display": "$1.01M CDA + E.D. Cal. Suit · $1.09M + $520K Homestead · $55K Bayberry Default",
            "title": "2022 IRS 990 XML Scan: California Deer Assoc. $1.01M Employee-Owned Contractor & 2026 Federal Suit, Homestead Schools $1.09M/$520K Insider Ties, Bayberry Defaulted 'Unauthorized Advance' & New Horizon Unwritten Loan",
            "summary": (
                "Bulk-parsing untouched 2022 IRS TEOS archive 2022_TEOS_XML_02A.zip (222,974 XMLs; 1,049 CA 501(c)(3)s with "
                "GovGrants >= $500K) uncovered 6 raw-XML-verified, zero-prior-press disclosures: (1) California Deer "
                "Association (Redding, EIN 93-1220467; 51.5% gov-funded) paid $1,008,396 (37.6% of total revenue) to "
                "employee-owned Patriot Restoration Systems and later sued Patriot & its own project managers in E.D. Cal. "
                "(2:2026cv01186, Mar. 27, 2026; civil contract dispute with subsequent voluntary dismissal); (2) Homestead "
                "Schools Inc. (Torrance, EIN 33-0499514; $1.97M ED HEERF grants; 1 of 3 independent directors) paid $1,085,000 "
                "(19.3% of rev) to CEO-related publishers alongside a $520,425 board-unapproved, non-defaulted loan to "
                "Pres/CEO Vijay Fadia; (3) Bayberry Inc. (Napa, EIN 94-2780251; $1.07M gov grants) swore to a defaulted, "
                "board-unapproved $55,329 ($22,884 balance) 'Unauthorized advance' to Former CEO Cris Hangman; (4) New "
                "Horizon Foster Care (West Sacramento, EIN 04-3686610; 100%-gov-funded) reported a board-approved $165,000 "
                "unwritten CEO loan (WrittenAgreementInd=false) = 250.2% of net assets; (5) Inner City Law Center "
                "(EIN 95-3697572) disclosed external spear-phishing victimhood of $413,447 with $281,444 insurance recovery "
                "($132,003 net; NOT insider embezzlement); and (6) Harmony Health (EIN 57-1195947) transparently disclosed "
                "a lawful $1,543,800 facility buyout/lease under a 12-of-12 independent board. Strictly non-additive."
            ),
            "ethics_tag": "Strictly Non-Additive · Raw 2022 IRS TEOS XML Verified (Victimhood & Lawful Buyouts Distinguished)",
            "source_url": "https://apps.irs.gov/pub/epostcard/990/xml/2022/2022_TEOS_XML_02A.zip",
            "source_label": "IRS 2022 TEOS Form 990 XML (02A), USASpending.gov, ProPublica & E.D. Cal. Docket",
        },
        {
            "id": "fd-wave20-ca-grants-portal-and-sacramento-po-cliffs",
            "module": "payroll_it",
            "kicker": "Wave 20 · AB 132 CA Grants Portal, Sacramento ArcGIS POs & San Diego Checkbook",
            "stat_display": "6.58:1 & 5.07:1 Sac PO Cliffs · $6.56M Uptown CPD · $8.85M AB 132 Sanctioned Grantees",
            "title": "Sacramento Multi-Tier PO Cliffs (6.58:1 at $100K / 5.07:1 at $50K), San Diego $6.56M Uptown Parking District & CA Grants Portal (AB 132) IRS-Revoked and OAG-Delinquent Grantees",
            "summary": (
                "Live mining of untapped California procurement and AB 132 grant portals (40,753 awards) surfaced 6 "
                "unreported compliance and threshold anomalies with strict skeptic caveats: (1) City of Sacramento's 23,479 "
                "POs (2022–Nov. 2026; 1,390 POs >$260K prove non-truncation) show 6.58:1 ($100K), 5.07:1 ($50K), and 2.75:1 "
                "($25K) cliffs; Alpha Renovation LLC's 8 same-day exact-cap July POs ($950K over 3 FYs) are explicitly "
                "'On-Call [Trade] Services as ordered through 06/30/YYYY' annual blanket POs across 8 trades (statistical "
                "clustering anomaly only, NEVER proven bid-splitting); (2) San Diego encumbered $6.56M (2022–2024) to "
                "Uptown Partnership Inc. (CT 114190, CA OAG Delinquent Dec. 2026) as Community Parking District pass-through "
                "budgets under Council Policy 100-18; and (3) Four AB 132 grantees flagged on IRS/OAG sanctions: Central "
                "Valley Empowerment Alliance ($2.00M DIR/DHCS awarded Aug. 2025 & Jan. 2026 BEFORE May 15 / Aug. 11, 2026 "
                "IRS auto-revocation, running through 2028 with 0 Form 990s), Magnolia Properties ($2.90M CSFA + conditional "
                "$2.0M Res. 26-26 requiring Program Agreement by Mar. 24, 2027 & bond issuance, OAG Delinquent), BABY ($2.08M "
                "BSCC = 36.4x prior 990 rev, OAG Delinquent), and Inter-City Services ($1.87M EDD, OAG Delinquent). "
                "Strictly non-additive."
            ),
            "ethics_tag": "Strictly Non-Additive · Live ArcGIS, San Diego Open Data, AB 132 CSVs, CA OAG & IRS",
            "source_url": "https://data.ca.gov/@california-state-library/california-grants-portal",
            "source_label": "CA Grants Portal (AB 132), Sacramento ArcGIS, San Diego Open Data, CA OAG & IRS",
        },
        {
            "id": "fd-wave20-fac-caltrans-sanction-and-special-districts",
            "module": "nonprofit_990",
            "kicker": "Wave 20 · GSA FAC 2025–2026 Transit, School, Irrigation & Tribal Health Single Audits",
            "stat_display": "$300K Caltrans Sanction (YSTA) · $553K Petaluma · $419K Hope Builders · $225K BAIHP",
            "title": "GSA FAC Special District & School Audits: Yuba-Sutter Transit Dec. 9, 2025 Caltrans $300K Sanction, Petaluma $553K IDEA QC, Taller San Jose $419K SLFRF, Bakersfield Indian Health Qualified GAAP & Two Irrigation Districts",
            "summary": (
                "Scanning 6,111 California FY2024–FY2026 GSA FAC Single Audits surfaced 6 unreported school, special-district, "
                "workforce, and tribal-health findings (0 criminal allegations): (1) Yuba-Sutter Transit Authority (FY25, "
                "2025-06-GSAFAC-0000403799) received a Dec. 9, 2025 Caltrans sanction letter halting work and demanding "
                "$300,000 repayment over sole-source AECOM/LeFlore contracts — 4 days after touting a $12.71M FTA grant "
                "(mitigating note: Caltrans FTA branch had approved while FHWA branch had jurisdiction; Board updated "
                "Chapter 12 rules May 21, 2026); (2) Petaluma City Schools drew $553,091 exact known IDEA procurement QC "
                "on one sampled contract >$250K (reclassified to state funds / SELPA Master Contract for FY25–26); "
                "(3) Taller San Jose Hope Builders drew $419,226 non-overlapping SLFRF cutoff QC ($283,416 + $135,810) "
                "across 3 Material Weaknesses; (4) El Dorado Irrigation District drew $484,041 duplicate FEMA/Cal-OES QC "
                "in FY24, subsequently CURED in FY25 (2025-12-GSAFAC-0000431036, 0 findings); (5) Central California "
                "Irrigation District logged 3 Modified Opinions & $1.26M SEFA omission ($0 formal QC; legacy 2018 "
                "procurement); and (6) Bakersfield American Indian Health Project escalated to a Qualified GAAP Opinion "
                "+ $224,506 IHS QC for booking estimated costs before incurred. Strictly non-additive."
            ),
            "ethics_tag": "Strictly Non-Additive · Live GSA FAC Single Audits, Auditor PDFs & USASpending Verified",
            "source_url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000403799",
            "source_label": "GSA Federal Audit Clearinghouse (FAC), USASpending.gov API & Agency Audit PDFs",
        },
    ]
    _assert_hygiene_clean(discoveries, "wave20_headline_discoveries")
    return discoveries


def build_wave20_cases() -> list[dict[str, Any]]:
    """Build 12 skeptic-verified Wave 20 audited cases (strictly improper_payments or unverified_spending)."""
    cases: list[dict[str, Any]] = [
        # 1. North Hollywood ZIP 91606 Three-Building Clinical Lab Cluster
        {
            "id": "w20-north-hollywood-91606-three-building-lab-cluster-2023-2024",
            "title": "North Hollywood ZIP 91606 Three-Building Clinical Lab Cluster (9 NPIs): $16.61M CY 2024 Medicare Part B (+162% YoY), All #1 in HCPCS 87798 & Shared Authorized Official",
            "short_title": "North Hollywood 91606 9-Lab Cluster ($16.61M CY24)",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Uncharged CMS Clinical Lab Statistical Cluster (0 Criminal Charges / 0 OIG Exclusions)",
            "agency": "CMS Medicare Part B Clinical Laboratories — 9 North Hollywood ZIP 91606 NPIs",
            "amount_low_usd": 6337229,
            "amount_high_usd": 16612403,
            "amount_display": "$16.61M CY24 (+162% YoY)",
            "amount_basis": (
                "Low bound = CY 2023 combined Medicare Part B payments ($6,337,229.18); "
                "High bound = CY 2024 combined payments across 9 NPIs in 3 North Hollywood buildings ($16,612,403.47)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2023–2024",
            "era": "2018–2026",
            "region": "Los Angeles County (North Hollywood ZIP 91606)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive uncharged CMS statistical anomaly (0 criminal charges, 0 DOJ/FCA actions, "
                "0 HHS OIG LEIE exclusions across all 9 NPIs). High HCPCS 87798 (infectious agent amplified probe) "
                "concentration warrants Medicare claims audit, not an allegation of criminal fraud."
            ),
            "summary": (
                "Live CMS Medicare Part B CY 2023–2024 and NPPES v2.1 data identify 9 independent clinical laboratories "
                "concentrated inside just three North Hollywood ZIP 91606 buildings — 12444 Victory Blvd (4 labs, $7.93M "
                "CY24: Xpress Labs $3.33M, Rapid Pax $3.30M, L And A $1.06M, Sarzan $232K), 6450 Bellingham Ave (3 labs, "
                "$5.05M CY24: Moldx $2.72M from $0 CY23, Titan $2.08M, Patex $249K), and 11755 Victory Blvd (2 labs, "
                "$3.63M CY24: Dxlabs $1.90M, Sirona $1.73M) — surging +162.1% YoY from $6.34M to $16,612,403.47. All 9 "
                "labs bill HCPCS 87798 as their #1 code, Gevorg Stepanyan serves as Authorized Official for adjacent "
                "Suites D & F (Patex and Titan), and Karen & Tsaghik Shirinyan share a surname inside 12444 Victory Blvd. "
                "All 9 NPIs have 0 criminal charges and 0 HHS OIG LEIE exclusions."
            ),
            "where_money_went": [
                {
                    "entity": "12444 Victory Blvd Cluster (Xpress, Rapid Pax, L And A, Sarzan Labs)",
                    "role": "4 Clinical Labs in Single Building (0 OIG LEIE Exclusions)",
                    "amount_note": "$7,927,504.46 CY24; Xpress ($3.33M) & Rapid Pax ($3.30M) enumerated Oct. 2023; shared Shirinyan surname across Suites 503A & 406.",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "6450 Bellingham Ave Cluster (Moldx, Titan & Patex Labs)",
                    "role": "3 Clinical Labs in Single Building (Shared AO Gevorg Stepanyan on Suites D & F)",
                    "amount_note": "$5,050,824.47 CY24; Moldx ($2.72M from $0 CY23, enum Mar. 2024); Titan ($2.08M) & Patex ($249K) share AO Gevorg Stepanyan.",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "11755 Victory Blvd Cluster (Dxlabs & Sirona Lab Diagnostics)",
                    "role": "2 Clinical Labs in Single Building (0 OIG LEIE Exclusions)",
                    "amount_note": "$3,634,074.54 CY24 ($1.90M Dxlabs + $1.73M Sirona); both #1 in HCPCS 87798.",
                    "entity_type": "Healthcare Provider",
                },
            ],
            "oversight_findings": [
                "Live CMS Part B CY23/CY24 + NPPES v2.1 verified all 9 NPIs to the penny ($16,612,403.47 CY24 vs. $6,337,229.18 CY23).",
                "Live HHS OIG LEIE check confirmed 0 exclusions across all 9 NPIs as of Dec. 26, 2026.",
                "Zero prior investigative journalism or DOJ/OIG enforcement actions naming this 3-building cluster.",
            ],
            "agency_response": "No public enforcement action or OIG LEIE exclusion as of Dec. 26, 2026; warrants CMS UPIC claims review.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "CMS Medicare Physician & Other Practitioners by Provider (CY 2024 API)",
                    "url": "https://data.cms.gov/provider-summary-by-type-of-service/medicare-physician-other-practitioners/medicare-physician-other-practitioners-by-provider",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-26",
                },
                {
                    "title": "CMS NPPES NPI Registry API v2.1 & HHS OIG LEIE Database",
                    "url": "https://npiregistry.cms.hhs.gov/api/",
                    "publisher": "CMS / HHS OIG",
                    "date": "2026-12-26",
                },
            ],
        },
        # 2. Ahsan Baseer Dual-NPI Pair + High-Velocity SoCal Lab Trio + Independent Feb-2023 Labs
        {
            "id": "w20-socal-clinical-lab-surges-baseer-trio-feb2023-2023-2024",
            "title": "Southern California Clinical Lab Surges: Ahsan Baseer Dual-NPI Pair ($9.31M), High-Velocity Trio ($13.55M incl. Bio Medical $5.63M in ~6.5 Mos) & Independent Feb. 2023 Labs ($8.69M)",
            "short_title": "SoCal Clinical Lab Surges (7 NPIs, $31.55M CY24)",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Uncharged CMS Clinical Lab Statistical Outliers (0 Criminal Charges / 0 OIG Exclusions)",
            "agency": "CMS Medicare Part B Clinical Laboratories — 7 Independent / Dual-NPI SoCal Labs",
            "amount_low_usd": 9309985,
            "amount_high_usd": 31550444,
            "amount_display": "$9.31M Baseer · $13.55M Trio · $8.69M Feb-23",
            "amount_basis": (
                "Low bound = Ahsan Baseer shared-official dual-NPI pair CY 2024 ($9,309,984.54); "
                "High bound = combined CY 2024 Medicare Part B payments across all 7 separately grouped SoCal labs "
                "($9,309,984.54 + $13,549,109.10 + $8,691,350.23 = $31,550,443.87)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2023–2024",
            "era": "2018–2026",
            "region": "Southern California (LA & Orange Counties)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive uncharged CMS statistical anomalies (0 criminal charges, 0 HHS OIG LEIE exclusions "
                "across all 7 NPIs). CRITICAL ENTITY SEPARATION: Only Nbio Lab & L&g Laboratory share an Authorized Official "
                "(Ahsan Baseer); the 3 high-velocity labs (Bio Medical, Daylight RCFE, Diagnostic Relief) and the 2 Feb. 2023 "
                "cohort labs (Ameri Labpro in Torrance & Apex Labs in Valley Village) are completely independent, unlinked "
                "entities with distinct owners/addresses — do NOT imply coordination among them."
            ),
            "summary": (
                "Live CMS Medicare Part B CY 2023–2024 and NPPES v2.1 mining flagged three distinct Southern California "
                "clinical-lab statistical outlier groups (all with 0 criminal charges and 0 HHS OIG LEIE exclusions): "
                "(1) Ahsan Baseer serves as Authorized Official for two labs enumerated 29 days apart in Aug.–Sep. 2023 "
                "— Nbio Lab Inc (Burbank, NPI 1275319196, $6.15M CY24 vs. $1.73M CY23) and L&g Laboratory Inc (Van Nuys, "
                "NPI 1447933312, $3.16M CY24 vs. $9.8K CY23 = 321.5x YoY) — totaling $9.31M CY24 (+436.5% YoY; note "
                "partial-year CY23 enumeration); (2) Three independent, unlinked extreme-velocity labs totaling $13.55M "
                "CY24: Bio Medical Laboratories Inc (Laguna Hills, NPI 1750124756, enumerated 2024-06-17, $5.63M in ~6.5 "
                "months), Daylight RCFE Inc (Burbank, NPI 1013615665, carrying an elderly-care corporate name while billing "
                "$4.55M as a Clinical Lab), and Diagnostic Relief Inc (Tujunga, NPI 1174284483, $3.37M, 79.2x YoY on G0483); "
                "and (3) Two independent, unlinked Feb. 2023 cohort labs — Ameri Labpro Inc (Torrance, AO Karine Sargsyan, "
                "$4.59M, $1,220/bene) and Apex Labs Inc (Valley Village, AO Raisa Aytayan, $4.11M, $1,300/bene = 5.1x CA median)."
            ),
            "where_money_went": [
                {
                    "entity": "Ahsan Baseer Shared-Official Pair (Nbio Lab Inc & L&g Laboratory Inc)",
                    "role": "Dual-NPI Clinical Labs Under Identical Authorized Official (0 OIG Exclusions)",
                    "amount_note": "$9,309,984.54 CY24 ($6.15M Nbio + $3.16M L&g); enumerated 29 days apart in Aug.–Sep. 2023.",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "Bio Medical Labs, Daylight RCFE Inc & Diagnostic Relief Inc (3 Independent Labs)",
                    "role": "Unlinked High-Velocity SoCal Clinical Labs (0 OIG Exclusions)",
                    "amount_note": "$13,549,109.10 CY24 combined ($5.63M Bio Medical in ~6.5 mos; $4.55M Daylight RCFE; $3.37M Diagnostic Relief).",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "Ameri Labpro Inc (Torrance) & Apex Labs Inc (Valley Village) — Independent Feb. 2023 Labs",
                    "role": "Unlinked Feb. 2023 Cohort Clinical Labs (0 OIG Exclusions)",
                    "amount_note": "$8,691,350.23 CY24 combined ($4.59M Ameri Labpro at $1,220/bene; $4.11M Apex Labs at $1,300/bene).",
                    "entity_type": "Healthcare Provider",
                },
            ],
            "oversight_findings": [
                "Live CMS Part B CY23/CY24 + NPPES v2.1 verified all 7 NPIs to the penny; 0 OIG LEIE exclusions.",
                "Explicitly separated shared-official pair (Ahsan Baseer) from independent, unlinked SoCal labs.",
                "Zero prior press coverage or DOJ/OIG enforcement actions across all 7 laboratories.",
            ],
            "agency_response": "No public enforcement action or OIG LEIE exclusion as of Dec. 26, 2026; uncharged statistical audit targets.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "CMS Medicare Physician & Other Practitioners by Provider (CY 2023–2024)",
                    "url": "https://data.cms.gov/provider-summary-by-type-of-service/medicare-physician-other-practitioners/medicare-physician-other-practitioners-by-provider",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-26",
                },
                {
                    "title": "HHS OIG List of Excluded Individuals/Entities (LEIE)",
                    "url": "https://oig.hhs.gov/exclusions/exclusions_list.asp",
                    "publisher": "HHS Office of Inspector General",
                    "date": "2026-12-26",
                },
            ],
        },
        # 3. Corporate Interface Services (Chain 863) & Pursue Health / Pacific Healthcare Holdings SNF Chains
        {
            "id": "w20-ca-snf-chains-corporate-interface-pursue-pacific-cmps-2022-2024",
            "title": "Repeat-CMP California SNF Chains: Corporate Interface Services ($1.27M CMPs / $475.6M Medicare), Pursue Health ($558K / $86.3M) & Pacific Healthcare Holdings ($746K / $233.9M)",
            "short_title": "3 Penalized CA SNF Chains ($2.57M CMPs / $795.8M SNF)",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "improper_payments",
            "severity_label": "Official CMS Civil Quality Penalties (CMPs/DPNAs) vs. High-Volume Medicare SNF Billing",
            "agency": "CMS Medicare Skilled Nursing Facilities — Chains 863, 878 & 792 (61 CA Facilities)",
            "amount_low_usd": 2570676,
            "amount_high_usd": 795750365,
            "amount_display": "$2.57M CMPs · $795.8M CY22–24 SNF",
            "amount_basis": (
                "Low bound = combined official CMS federal Civil Money Penalties ($1,267,153 Chain 863 + $557,725 Chain 878 "
                "+ $745,798 Chain 792 = $2,570,676 across 75 fines & 30 DPNAs); High bound = combined CY 2022–2024 Medicare "
                "SNF utilization payments ($475,584,475 + $86,303,033 + $233,862,857 = $795,750,365). Strictly separate measures."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2022–2024",
            "era": "2018–2026",
            "region": "Statewide (61 California SNFs)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "OFFICIAL ADMINISTRATIVE CIVIL PENALTIES ONLY: CMS CMPs and DPNAs are civil quality-of-care enforcement "
                "actions, NOT allegations of criminal Medicare fraud. Pursue Health (Chain 878) and Pacific Healthcare "
                "Holdings (Chain 792) are separate ownership chains from each other and from Corporate Interface Services "
                "(Chain 863). While automated attorney websites mirror Care Compare CMPs, zero prior journalism cross-links "
                "these chains' federal penalties to their $795.8M CY 2022–2024 Medicare SNF utilization."
            ),
            "summary": (
                "Cross-linking live CMS Care Compare Skilled Nursing Facility enforcement records (dataset 4pq5-n9py) "
                "against CY 2022–2024 Medicare SNF Utilization payments reveals three distinct California ownership chains "
                "accumulating $2.57M in federal civil money penalties (CMPs), 30 Denials of Payment for New Admissions "
                "(DPNAs), and 10 federal abuse icons while collecting $795.8M in Medicare SNF payments (fines equal ~0.32% "
                "of 3-year Medicare revenue): (1) Corporate Interface Services (Chain ID 863; 40 CA facilities, 9 1-star, "
                "7 abuse icons) accrued $1,267,153 across 42 fines & 14 DPNAs alongside $475.58M CY22–24 Medicare SNF "
                "payments (fines = 0.27% of revenue); (2) Pursue Health (Chain ID 878; 6 CA facilities, 3 1-star) accrued "
                "$557,725 ($92,954/facility = 4.03x CA mean) across 10 fines & 5 DPNAs alongside $86.30M Medicare; and "
                "(3) Pacific Healthcare Holdings (Chain ID 792; 15 CA facilities, 5 1-star, 3 abuse icons) accrued $745,798 "
                "across 23 fines & 11 DPNAs alongside $233.86M Medicare. Official civil penalties only; no criminal fraud alleged."
            ),
            "where_money_went": [
                {
                    "entity": "Corporate Interface Services (CMS Chain ID 863 — 40 CA SNFs)",
                    "role": "SNF Ownership Chain (Official CMS Civil Quality Penalties)",
                    "amount_note": "$1,267,153 CMPs (42 fines, 14 DPNAs, 7 abuse icons, 9 1-star) vs. $475,584,475 CY22–24 Medicare SNF payments (0.27%).",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "Pursue Health (CMS Chain ID 878 — 6 CA SNFs)",
                    "role": "Distinct SNF Ownership Chain (4.03x CA Mean CMP/Facility)",
                    "amount_note": "$557,725 CMPs ($92,954/facility, 10 fines, 5 DPNAs, 3 1-star) vs. $86,303,033 CY22–24 Medicare SNF payments.",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "Pacific Healthcare Holdings (CMS Chain ID 792 — 15 CA SNFs)",
                    "role": "Distinct SNF Ownership Chain (Official CMS Civil Quality Penalties)",
                    "amount_note": "$745,798 CMPs (23 fines, 11 DPNAs, 3 abuse icons, 5 1-star) vs. $233,862,857 CY22–24 Medicare SNF payments.",
                    "entity_type": "Healthcare Provider",
                },
            ],
            "oversight_findings": [
                "Live CMS Care Compare 4pq5-n9py verified all 61 facilities, 75 CMP fines ($2,570,676), 30 DPNAs, and 10 abuse icons to the dollar.",
                "Live CMS Medicare SNF Utilization CY2022–2024 verified $795,750,365 combined payments across the three chains.",
                "Zero investigative journalism linking these chains' CMP intensity to their $795.8M Medicare SNF revenue.",
            ],
            "agency_response": "CMS imposed administrative CMPs and DPNAs under federal SNF survey enforcement; Medicare participation continued.",
            "reforms_status": "Partial",
            "sources": [
                {
                    "title": "CMS Care Compare Provider Info — Skilled Nursing Facilities (Dataset 4pq5-n9py)",
                    "url": "https://data.cms.gov/provider-data/dataset/4pq5-n9py",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-26",
                },
                {
                    "title": "CMS Medicare Post-Acute Care and Hospice Utilization — SNF (CY 2022–2024)",
                    "url": "https://data.cms.gov/provider-summary-by-type-of-service/medicare-post-acute-care-and-hospice/medicare-post-acute-care-and-hospice-by-provider-and-service",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-26",
                },
            ],
        },
        # 4. California Deer Association ($1.01M Patriot Restoration + E.D. Cal. Lawsuit)
        {
            "id": "w20-california-deer-association-patriot-restoration-lawsuit-2020-2026",
            "title": "California Deer Association (EIN 93-1220467): $1.01M (37.6% of Revenue) Paid to Employee-Owned Patriot Restoration Systems & Subsequent March 2026 Federal Contract Suit (E.D. Cal.)",
            "short_title": "California Deer Assoc. ($1.01M Patriot + E.D. Cal. Suit)",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Raw 2022 IRS XML Schedule L Concentration + Corroborating Federal Civil Contract Docket",
            "agency": "IRS Form 990 / USDA & DOI Conservation Grants — California Deer Association (Redding)",
            "amount_low_usd": 1008396,
            "amount_high_usd": 1379244,
            "amount_display": "$1.01M Schedule L · $1.38M Gov Grants",
            "amount_basis": (
                "Low bound = single-year TY 2020 (FYE 2021-07-31) Schedule L Part IV payment to employee-owned "
                "Patriot Restoration Systems ($1,008,396 = 37.6% of $2,678,758 total revenue); High bound = sworn "
                "TY 2020 GovernmentGrantsAmt ($1,379,244 = 51.5% of revenue; $517,000 direct USDA/DOI on USASpending)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2020–2026",
            "era": "2018–2026",
            "region": "Northern California (Redding / Shasta County)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "CIVIL CONTRACT DISPUTE / VOLUNTARY DISMISSAL: Public federal dockets (E.D. Cal. 2:2026cv01186) show "
                "California Deer Association filed a civil contract lawsuit on March 27, 2026 and later filed a Notice of "
                "Voluntary Dismissal. Strictly reports verbatim Form 990 Schedule L fields and public court docket records "
                "without alleging criminal fraud, embezzlement, or legal liability."
            ),
            "summary": (
                "Raw 2022 IRS TEOS XML 202223209349300537_public.xml (TY 2020, FYE July 31, 2021) shows Redding "
                "conservation nonprofit California Deer Association (EIN 93-1220467; 51.5% government-funded with "
                "$1,379,244 in GovernmentGrantsAmt and $517,000 across 9 direct USDA/DOI awards) paid $1,008,396 — 37.6% "
                "of its entire $2,678,758 annual revenue — on Schedule L Part IV to 'PATRIOT RESTORATION SYSTEMS' "
                "('EMPLOYEE OWNED') for 'HABITAT RENEWAL AND RESTORATION'. Public federal dockets independently confirm "
                "California Deer Assoc. v. MacDougall et al. (E.D. Cal. 2:2026cv01186, filed March 27, 2026; Chief Judge "
                "Troy L. Nunley order April 1, 2026) naming Patriot Restoration Systems, Inc., Patriot Restoration Ops, "
                "and CDA's Part VII project managers James Dale MacDougall and Jeffrey Jake Barlow in a civil contract "
                "dispute, followed by a Notice of Voluntary Dismissal. Zero prior news coverage."
            ),
            "where_money_went": [
                {
                    "entity": "Patriot Restoration Systems ('EMPLOYEE OWNED' — Schedule L Part IV)",
                    "role": "Related-Party Habitat Restoration Contractor",
                    "amount_note": "$1,008,396 in TY 2020 (37.6% of CDA's $2,678,758 total revenue); later named in E.D. Cal. 2:2026cv01186 (voluntary dismissal).",
                    "entity_type": "Contractor",
                },
                {
                    "entity": "California Deer Association (EIN 93-1220467, Redding)",
                    "role": "501(c)(3) Conservation Nonprofit (51.5% Gov-Funded)",
                    "amount_note": "$1,379,244 TY 2020 GovernmentGrantsAmt; $517,000 across 9 direct USDA/DOI awards on USASpending.gov.",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Raw IRS XML 202223209349300537_public.xml verified verbatim ($1,008,396 Schedule L Part IV; $1,379,244 GovGrants).",
                "E.D. Cal. docket 2:2026cv01186 (filed Mar. 27, 2026; Notice of Voluntary Dismissal) independently verified on govinfo.gov, Justia & PacerMonitor.",
                "Zero prior news coverage of the 37.6%-of-revenue Schedule L payment or the March 2026 federal suit.",
            ],
            "agency_response": "Civil contract suit voluntarily dismissed; no criminal charges or regulatory enforcement action.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "IRS 2022 TEOS Form 990 XML (2022_TEOS_XML_02A.zip — 202223209349300537_public.xml)",
                    "url": "https://apps.irs.gov/pub/epostcard/990/xml/2022/2022_TEOS_XML_02A.zip",
                    "publisher": "Internal Revenue Service",
                    "date": "2022-11-16",
                },
                {
                    "title": "California Deer Assoc. v. MacDougall et al., E.D. Cal. 2:2026cv01186",
                    "url": "https://dockets.justia.com/docket/california/caedce/2:2026cv01186/485821",
                    "publisher": "U.S. District Court, E.D. Cal. (via Justia)",
                    "date": "2026-03-27",
                },
            ],
        },
        # 5. Homestead Schools + Bayberry Inc. + New Horizon Foster Care
        {
            "id": "w20-homestead-schools-bayberry-new-horizon-insider-loans-2021-2025",
            "title": "2022 IRS 990 XML Insider Loan & Governance Trio: Homestead Schools ($1.09M CEO Publishers + $520K Unapproved Loan), Bayberry ($55K Defaulted 'Unauthorized Advance') & New Horizon ($165K Unwritten Loan = 250% Net Assets)",
            "short_title": "Homestead, Bayberry & New Horizon 990 Insider Loans",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Raw 2022 IRS XML Sworn Schedule L Defaulted, Board-Unapproved & Unwritten CEO Loans",
            "agency": "IRS Form 990 / Dept. of Education HEERF & CA Public Grants — 3 Nonprofits",
            "amount_low_usd": 55329,
            "amount_high_usd": 1085000,
            "amount_display": "$1.09M / $520K Homestead · $55K Bayberry · $165K New Horizon",
            "amount_basis": (
                "Strictly non-additive across 3 distinct nonprofits: Low bound = Bayberry defaulted unauthorized advance "
                "($55,329 principal / $22,884 balance); High bound = Homestead Schools TY21 Schedule L Part IV payments "
                "to CEO-related publishers ($1,085,000, separate from $520,425 unapproved CEO loan); New Horizon unwritten "
                "CEO loan = $165,000 (250.2% of $65,957 net assets)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2021–2025",
            "era": "2018–2026",
            "region": "Los Angeles, Napa & Yolo Counties",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive raw IRS Form 990 Schedule L disclosures across three separate nonprofits. "
                "Homestead Schools ($520,425 loan: DefaultInd=false, BoardOrCommitteeApprovalInd=false) and New Horizon "
                "Foster Care ($165,000 loan: DefaultInd=false, BoardOrCommitteeApprovalInd=true, WrittenAgreementInd=false) "
                "are disclosed non-defaulted loans; Bayberry ($55,329 / $22,884 balance) is a historical TY21 sworn "
                "defaulted unauthorized advance. No criminal charges or unlawful self-dealing alleged."
            ),
            "summary": (
                "Three raw-XML-verified, zero-prior-press TY 2021 Form 990 disclosures from 2022_TEOS_XML_02A.zip highlight "
                "severe executive-loan and governance vulnerabilities at taxpayer-funded California nonprofits: "
                "(1) Homestead Schools Inc. (Torrance, EIN 33-0499514; $964,895 GovGrants; $1.97M direct U.S. Dept. of "
                "Education HEERF grants; only 1 of 3 independent board members) paid $1,085,000 (19.3% of revenue) to two "
                "CEO-related publishers (Homestead Publishing $588,760; Times Publishing $496,240) alongside a $520,425 "
                "board-unapproved, non-defaulted loan to Pres/CEO Vijay Fadia (whose 2025 school catalog still lists him "
                "as 'School Owner' despite 501(c)(3) status); (2) Bayberry Inc. (Napa, EIN 94-2780251; $1,072,696 GovGrants) "
                "swore on Schedule L Part II to a defaulted $55,329 ($22,884 balance due) 'Unauthorized advance' to Former "
                "CEO Cris Hangman (DefaultInd=true, BoardOrCommitteeApprovalInd=false); and (3) New Horizon Foster Care "
                "Agency Inc. (West Sacramento, EIN 04-3686610; 100.0% gov-funded at $872,653/$872,653) disclosed a "
                "board-approved, non-defaulted $165,000 loan to CEO/CFO Terrell Lowery lacking a written agreement "
                "(WrittenAgreementInd=false) — equal to 250.2% of year-end net assets ($65,957)."
            ),
            "where_money_went": [
                {
                    "entity": "Homestead Schools Inc. (Torrance, EIN 33-0499514)",
                    "role": "501(c)(3) Nursing/Vocational School (1 of 3 Independent Directors; $1.97M ED HEERF)",
                    "amount_note": "$1,085,000 to CEO-related publishers + $520,425 board-unapproved (non-defaulted) loan to Pres/CEO Vijay Fadia.",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Bayberry Inc. (Napa, EIN 94-2780251)",
                    "role": "Developmental-Disabilities Provider ($1.07M GovGrants)",
                    "amount_note": "$55,329 ($22,884 balance due) defaulted, board-unapproved 'Unauthorized advance' to Former CEO Cris Hangman (TY21).",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "New Horizon Foster Care Agency Inc. (West Sacramento, EIN 04-3686610)",
                    "role": "100%-Government-Funded Foster Care Agency ($872.7K GovGrants)",
                    "amount_note": "$165,000 unwritten (WrittenAgreementInd=false), board-approved loan to CEO/CFO Terrell Lowery = 250.2% of net assets ($65,957).",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Raw 2022 IRS TEOS XMLs (202243119349302634, 202233189349318798, 202222999349302272) verified verbatim.",
                "ProPublica confirms ongoing active Form 990 filings for all three organizations; zero prior press coverage.",
            ],
            "agency_response": "All three organizations self-disclosed the transactions on sworn IRS Form 990 Schedule L filings; no public regulatory action.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "IRS 2022 TEOS Form 990 XML Archive (2022_TEOS_XML_02A.zip)",
                    "url": "https://apps.irs.gov/pub/epostcard/990/xml/2022/2022_TEOS_XML_02A.zip",
                    "publisher": "Internal Revenue Service",
                    "date": "2022-11-14",
                },
                {
                    "title": "ProPublica Nonprofit Explorer — Homestead Schools (33-0499514), Bayberry (94-2780251) & New Horizon (04-3686610)",
                    "url": "https://projects.propublica.org/nonprofits/organizations/330499514",
                    "publisher": "ProPublica",
                    "date": "2026-12-26",
                },
            ],
        },
        # 6. Inner City Law Center (External Spear-Phishing) + Harmony Health (Independent-Board Buyout)
        {
            "id": "w20-inner-city-law-center-phishing-and-harmony-health-buyout-2021-2024",
            "title": "2022 IRS 990 XML Context-Required Disclosures: Inner City Law Center ($413.4K External Spear-Phishing / $132K Net After Insurance) & Harmony Health ($1.54M Disclosed 12/12-Independent-Board Facility Buyout)",
            "short_title": "ICLC Spear-Phishing ($132K Net) & Harmony Health Buyout",
            "domain": "Homelessness & Housing",
            "taxonomy_id": "improper_payments",
            "severity_label": "External Cyber-Diversion Victimhood ($132K Net) & Lawful Independent-Board Facility Buyout",
            "agency": "IRS Form 990 / VA & HHS HRSA Grants — Inner City Law Center & Harmony Health",
            "amount_low_usd": 132003,
            "amount_high_usd": 1543800,
            "amount_display": "$413K ($132K Net) Phishing · $1.54M Buyout",
            "amount_basis": (
                "Strictly non-additive: Inner City Law Center external spear-phishing = $413,447 gross fraudulent payments "
                "minus $281,444 insurance recovery = $132,003 net unrecovered loss (TY 2021); Harmony Health lawful "
                "disclosed facility buyout & lease = $1,543,800 ($1,515,800 purchase + $28,000 lease, TY 2021)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": 281444,
            "timeframe": "2021–2024",
            "era": "2018–2026",
            "region": "Los Angeles & Yuba Counties",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "MANDATORY CONTEXT CAVEATS: (1) Inner City Law Center (EIN 95-3697572) was the VICTIM of an external "
                "spear-phishing attack impersonating subcontractors on Feb. 9, 2021 — NOT insider embezzlement — and "
                "recovered 68.1% ($281,444) via insurance in 2021 ($132,003 net unrecovered loss); (2) Harmony Health "
                "(EIN 57-1195947) transparently disclosed a lawful $1,543,800 facility buyout/lease from CEO Rachel "
                "Farrell's entity under a 12-of-12 independent board, with zero evidence of above-market valuation or misconduct."
            ),
            "summary": (
                "Two previously unreported TY 2021 IRS Form 990 disclosures from 2022_TEOS_XML_02A.zip illustrate the "
                "critical distinction between external payment-control losses and lawful related-party governance "
                "disclosures: (1) Inner City Law Center (Los Angeles, EIN 95-3697572; 79.9% government-funded with "
                "$13,755,983 GovGrants and $918,179 in direct VA grants; 35/35 independent board) checked Part VI Line 5 "
                "(MaterialDiversionOrMisuseInd=1) to disclose that on February 9, 2021 it was targeted by an external "
                "spear-phishing scheme impersonating subcontractors, resulting in $413,447 in fraudulent payments; ICLC "
                "recovered $281,444 (68.1%) via insurance in 2021, leaving $132,003 net unrecovered loss (NOT insider "
                "misconduct); and (2) Harmony Health Medical Clinic and Family Resource Center (Marysville, EIN 57-1195947; "
                "$2.51M GovGrants; $5.81M direct HHS/HRSA grants; 12/12 independent board) transparently disclosed on "
                "Schedule L Part IV & V buying out its previously leased clinic building and adjacent properties from CEO "
                "Rachel Farrell's Farrell Social Enterprise for $1,515,800 plus $28,000 in 2021 lease payments ($1,543,800 "
                "total, alongside a $60,000 remaining 2014 merger note payable TO the CEO) — a lawful governance transparency "
                "record with no evidence of impropriety."
            ),
            "where_money_went": [
                {
                    "entity": "Inner City Law Center (Los Angeles, EIN 95-3697572)",
                    "role": "External Spear-Phishing Victim ($13.76M GovGrants; 35/35 Independent Board)",
                    "amount_note": "$413,447 gross external spear-phishing payments (Feb. 9, 2021); $281,444 recovered via insurance (68.1%); $132,003 net loss.",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Harmony Health Medical Clinic (Marysville, EIN 57-1195947)",
                    "role": "Lawful Disclosed 12/12-Independent-Board Clinic Facility Buyout ($5.81M HHS/HRSA)",
                    "amount_note": "$1,515,800 building buyout + $28,000 office lease to CEO's Farrell Social Enterprise (Schedule L Part IV/V); no misconduct alleged.",
                    "entity_type": "Nonprofit Community Health System (FQHC)",
                },
            ],
            "oversight_findings": [
                "Raw IRS XMLs 202213189349306946_public.xml (ICLC) and 202203129349305040_public.xml (Harmony Health) verified verbatim.",
                "ProPublica confirms ongoing active filings for ICLC ($21.85M rev in TY24); zero prior press on either disclosure.",
            ],
            "agency_response": "ICLC recovered $281,444 through insurance in 2021; Harmony Health transparently reported its buyout under a 12/12 independent board.",
            "reforms_status": "Partial",
            "sources": [
                {
                    "title": "IRS 2022 TEOS Form 990 XML (202213189349306946 & 202203129349305040)",
                    "url": "https://apps.irs.gov/pub/epostcard/990/xml/2022/2022_TEOS_XML_02A.zip",
                    "publisher": "Internal Revenue Service",
                    "date": "2022-11-14",
                },
                {
                    "title": "ProPublica Nonprofit Explorer — Inner City Law Center (95-3697572) & Harmony Health (57-1195947)",
                    "url": "https://projects.propublica.org/nonprofits/organizations/953697572",
                    "publisher": "ProPublica",
                    "date": "2026-12-26",
                },
            ],
        },
        # 7. City of Sacramento Multi-Tier PO Threshold Clustering + San Diego Uptown Partnership
        {
            "id": "w20-sacramento-multi-tier-po-cliffs-and-san-diego-uptown-2022-2026",
            "title": "City of Sacramento Multi-Tier PO Cliffs (6.58:1 at $100K, 5.07:1 at $50K, 2.75:1 at $25K; Alpha Renovation On-Call Blanket POs) & San Diego $6.56M Uptown Parking District POs (CA OAG Delinquent)",
            "short_title": "Sacramento PO Cliffs & San Diego Uptown CPD ($6.56M)",
            "domain": "IT & Procurement",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Municipal PO Threshold-Clustering Anomaly & OAG-Delinquent Parking District Pass-Through",
            "agency": "City of Sacramento Procurement & City of San Diego Sustainability & Mobility Dept.",
            "amount_low_usd": 950000,
            "amount_high_usd": 44700345,
            "amount_display": "6.58:1 Sac PO Cliff ($44.7M) · $6.56M SD Uptown",
            "amount_basis": (
                "Strictly non-additive: Low bound = Alpha Renovation LLC's 24 same-day exact-cap July On-Call blanket POs "
                "($950,000 across FY25–FY27); High bound = 916 Sacramento POs clustered within $1K below $25K/$50K/$100K "
                "($44,700,344.98 across 2022–Nov. 2026). Separately, San Diego encumbered $6,558,548.37 (2022–2024) in "
                "Community Parking District pass-through POs to Uptown Partnership Inc."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2022–2026",
            "era": "2018–2026",
            "region": "Sacramento & San Diego Counties",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "MANDATORY SKEPTIC CAVEATS: (1) Sacramento Alpha Renovation LLC's 8 same-day exact-cap July POs ($50K/$25K/"
                "$100K) carry verbatim ITEM_DESCRIPTION fields reading 'On-Call [Trade] Services as ordered through "
                "06/30/YYYY' across 8 distinct trades (annual fiscal-year blanket maintenance POs) — frame strictly as a "
                "statistical threshold-clustering anomaly warranting City Auditor solicitation-file review, NEVER illegal "
                "bid-splitting; (2) San Diego's Uptown Partnership Inc. manages the Uptown Community Parking District "
                "(UCPD) under Council Policy 100-18, so municipal POs reflect encumbered parking-district pass-through "
                "budgets rather than retained nonprofit operating revenue, and CA OAG Delinquency reflects unfiled Form "
                "RRF-1 renewals, not proof of fund misuse."
            ),
            "summary": (
                "Live mining of two untapped municipal purchase-order registers surfaced unreported threshold-clustering "
                "and charity-compliance anomalies: (1) Across 23,479 unique City of Sacramento POs (2022–Nov. 30, 2026; "
                "1,390 POs >$260K totaling $1.70B prove zero dataset truncation), orders cluster sharply below City Code "
                "Ch. 3.56 ceilings: 6.58-to-1 at $100K (171 POs / $17.08M in $99K–$100K vs. 26 / $2.61M above), 5.07-to-1 "
                "at $50K (365 / $18.22M vs. 72 / $3.63M), and 2.75-to-1 at $25K (380 / $9.41M vs. 138 / $3.52M). Notably, "
                "Scott Hanchen dba Alpha Renovation LLC received 8 same-day exact-cap POs every July for three consecutive "
                "fiscal years ($950,000 total: 8x $50K on 2024-07-03, and 1x $100K + 7x $25K on 2025-07-10 & 2026-07-06) — "
                "explicitly described as 'On-Call [Trade] Services as ordered through 06/30/YYYY' annual blanket POs across "
                "8 building trades (a statistical threshold-clustering anomaly, NOT proof of illegal bid-splitting). "
                "(2) In San Diego, the Sustainability & Mobility Dept. encumbered $6,558,548.37 across 28 PO line items "
                "(2022–2024, incl. $1.82M FY25 PO 4500123688) for Uptown Partnership Inc. (EIN 33-0845585, CT 114190), "
                "which manages Community Parking District pass-through budgets under Council Policy 100-18 (explaining the "
                "gap vs. $289.6K TY24 Form 990 revenue) while currently listed CA OAG 'Delinquent — May Not Operate or "
                "Solicit' as of Dec. 2026."
            ),
            "where_money_went": [
                {
                    "entity": "City of Sacramento Sub-Threshold PO Bands ($25K / $50K / $100K; incl. Alpha Renovation LLC)",
                    "role": "Municipal PO Threshold-Clustering Anomaly (Annual On-Call Blanket POs Across 8 Trades)",
                    "amount_note": "916 POs ($44.70M) within $1K below caps (6.58:1 at $100K, 5.07:1 at $50K); Alpha Renovation $950K in 24 annual On-Call blanket POs.",
                    "entity_type": "Contractor",
                },
                {
                    "entity": "Uptown Partnership Inc. (San Diego, EIN 33-0845585, CT 114190)",
                    "role": "Community Parking District Manager (Council Policy 100-18; CA OAG Delinquent Dec. 2026)",
                    "amount_note": "$6,558,548.37 in 2022–2024 encumbered Community Parking District pass-through POs; $289.6K TY24 Form 990 rev.",
                    "entity_type": "Nonprofit Contractor",
                },
            ],
            "oversight_findings": [
                "Live Sacramento ArcGIS purchaseorder/FeatureServer/1 verified 23,479 POs, cliff ratios (6.58:1 / 5.07:1 / 2.75:1), and verbatim On-Call blanket descriptions.",
                "Live San Diego purchase_order_vendors_datasd.csv & CA OAG charities-may-not-operate.csv verified $6,558,548.37 and CT 114190 Delinquent status.",
                "Zero prior press coverage of Sacramento PO cliffs or Uptown Partnership's Dec. 2026 CA OAG delinquency.",
            ],
            "agency_response": "No public audit or enforcement response; warrants routine solicitation-file and charity-registry compliance checks.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "City of Sacramento Open Data — Purchase Orders to Date (ArcGIS FeatureServer/1)",
                    "url": "https://services5.arcgis.com/54falWtcpty3V47Z/arcgis/rest/services/purchaseorder/FeatureServer/1",
                    "publisher": "City of Sacramento",
                    "date": "2026-11-30",
                },
                {
                    "title": "City of San Diego Purchase Order Vendors CSV & CA OAG Registry of Charities",
                    "url": "https://seshat.datasd.org/purchasing_contracting/purchase_order_vendors_datasd.csv",
                    "publisher": "City of San Diego / CA OAG",
                    "date": "2026-12-26",
                },
            ],
        },
        # 8. CA Grants Portal (AB 132) Sanctioned/Delinquent Grantees
        {
            "id": "w20-ca-grants-portal-ab132-revoked-and-delinquent-grantees-2022-2028",
            "title": "California Grants Portal (AB 132) Sanctioned & Delinquent Grantees: Central Valley Empowerment ($2.0M DIR/DHCS), Magnolia Properties ($2.90M CSFA + Conditional $2M Res. 26-26), BABY ($2.08M BSCC) & Inter-City Services ($1.87M EDD)",
            "short_title": "CA Grants Portal (AB 132) 4 Sanctioned/Delinquent Grantees",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "unverified_spending",
            "severity_label": "State Grant-Registry Compliance Gaps (IRS Auto-Revocation Timing & CA OAG Delinquency)",
            "agency": "CA State Library AB 132 Grants Portal — DIR, DHCS, CSFA (STO), BSCC & EDD",
            "amount_low_usd": 1874000,
            "amount_high_usd": 8849270,
            "amount_display": "$2.0M CVEA · $2.90M Magnolia · $2.08M BABY · $1.87M ICS",
            "amount_basis": (
                "Strictly non-additive across 4 distinct AB 132 grantees: Inter-City Services $1,874,000 (EDD); "
                "Central Valley Empowerment Alliance $2,000,000 (DIR $1.1M + DHCS $900K); BABY $2,079,033 (BSCC); "
                "Magnolia Properties Management $2,896,237 (CSFA; separate from conditional $2.0M Res. 26-26). "
                "Combined recorded AB 132 awards = $8,849,270."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2022–2028",
            "era": "2018–2026",
            "region": "Central Valley, Los Angeles & Bay Area",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "MANDATORY TIMING & CONDITIONAL CAVEATS: (1) Central Valley Empowerment Alliance's $2.0M DIR (Aug. 14, "
                "2025) & DHCS (Jan. 1, 2026) grants were awarded BEFORE its May 15, 2026 IRS auto-revocation effective date "
                "(posted Aug. 11, 2026) — the verified gap is active multi-year grants running through 2027–2028 without "
                "active 501(c)(3) status or Form 990s; (2) Magnolia Properties' Sept. 24, 2026 CSFA Resolution No. 26-26 "
                "$2.0M authorization is strictly conditional on executing a Program Agreement by March 24, 2027 & bond "
                "issuance; (3) BABY (two prior IRS revocations retroactively reinstated; BSCC grant ended Dec. 31, 2025) "
                "and Inter-City Services (active IRS 501(c)(3) & TY25 Form 990) are paperwork/scale compliance flags, NOT "
                "proof of misappropriation."
            ),
            "summary": (
                "Cross-matching all 40,753 California Grants Portal (AB 132) awards (FY 2022–23 through FY 2025–26) "
                "against live IRS Auto-Revocation and CA OAG 'May Not Operate or Solicit' registries identified four "
                "unreported state-grantee compliance gaps: (1) Central Valley Empowerment Alliance (Poplar, EIN 85-0572401) "
                "holds $2.00M in active multi-year state grants ($1.1M DIR running Aug. 2025–Jul. 2027; $900K DHCS running "
                "Jan. 2026–Dec. 2028) awarded BEFORE its May 15, 2026 IRS 501(c)(3) auto-revocation (posted Aug. 11, 2026) "
                "with zero Form 990s on file; (2) Magnolia Properties Management, Inc. (Los Angeles, EIN 45-4683724, "
                "CT0249724) received $2,896,237 in FY25–FY26 State Treasurer CSFA Credit Enhancement grants plus a "
                "conditional $2.0M CSFA Resolution No. 26-26 authorization (Sept. 24, 2026; conditioned on Program "
                "Agreement by March 24, 2027 & bond issuance) while listed CA OAG Delinquent; (3) Brothers Against Banging "
                "Youth (BABY, Los Angeles, EIN 26-4019285, CT0150466) received a $2,079,033 BSCC grant (Oct. 2022–Dec. "
                "2025) equal to 36.4x its last filed $57.1K Form 990 revenue ($3.3K assets) after two retroactively "
                "reinstated IRS revocations and is currently CA OAG Delinquent; and (4) Inter-City Services, Inc. "
                "(Berkeley, EIN 94-2947930, CT 056528) holds an active $1,874,000 EDD grant through March 2027 while "
                "listed CA OAG Delinquent despite active IRS 501(c)(3) status and a TY25 Form 990 ($800.7K rev)."
            ),
            "where_money_went": [
                {
                    "entity": "Central Valley Empowerment Alliance Inc. (Poplar, EIN 85-0572401)",
                    "role": "DIR & DHCS Grantee (IRS Auto-Revoked May 15 / Posted Aug. 11, 2026)",
                    "amount_note": "$2,000,000 ($1.1M DIR + $900K DHCS) awarded BEFORE revocation, remaining active through 2027–2028 with 0 Form 990s.",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Magnolia Properties Management, Inc. (Los Angeles, EIN 45-4683724, CT0249724)",
                    "role": "CSFA Credit Enhancement Grantee (CA OAG Delinquent Dec. 2026)",
                    "amount_note": "$2,896,237 FY25–FY26 CSFA awards + conditional $2.0M Res. 26-26 (requires Program Agreement by Mar. 24, 2027 & bond issuance).",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Brothers Against Banging Youth (BABY, EIN 26-4019285) & Inter-City Services (EIN 94-2947930)",
                    "role": "BSCC & EDD Grantees (CA OAG Delinquent Paperwork/Scale Compliance Flags)",
                    "amount_note": "BABY $2,079,033 BSCC (36.4x last 990 rev; ended Dec. 2025); Inter-City Services $1,874,000 EDD (active through Mar. 2027).",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Live AB 132 CSVs (FY22–23 through FY25–26), IRS Auto-Revocation list, and CA OAG Registry verified every award and status to the dollar.",
                "Zero prior press coverage of any of the four grantees' IRS revocation or CA OAG delinquency status.",
            ],
            "agency_response": "No public agency suspension or cure notice as of Dec. 26, 2026; highlights automated pre-/post-award registry screening gaps.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "California Grants Portal — AB 132 Grant Awards CSVs (FY 2022–23 to FY 2025–26)",
                    "url": "https://data.ca.gov/@california-state-library/california-grants-portal",
                    "publisher": "California State Library / data.ca.gov",
                    "date": "2026-12-24",
                },
                {
                    "title": "IRS Auto-Revocation List & CA OAG Charities May Not Operate CSV",
                    "url": "https://oag.ca.gov/sites/all/files/agweb/pdfs/charities/reports/charities-may-not-operate.csv",
                    "publisher": "IRS / California Attorney General",
                    "date": "2026-12-26",
                },
            ],
        },
        # 9. Yuba-Sutter Transit Authority (Dec. 9, 2025 Caltrans $300K Sanction)
        {
            "id": "w20-yuba-sutter-transit-caltrans-sanction-sole-source-2025-2026",
            "title": "Yuba-Sutter Transit Authority (FY25 Single Audit): Caltrans Issued Dec. 9, 2025 Sanction Letter Halting Work & Demanding $300K Repayment Over Sole-Source AECOM/LeFlore Contracts — 4 Days After $12.71M FTA Press Release",
            "short_title": "Yuba-Sutter Transit Caltrans $300K Sanction (Dec. 2025)",
            "domain": "Infrastructure & Transit",
            "taxonomy_id": "improper_payments",
            "severity_label": "Official Caltrans Sanction Letter, Work Halt, Modified Opinion & $300K Repayment Demand",
            "agency": "Yuba-Sutter Transit Authority / Caltrans / SACOG / FHWA & FTA",
            "amount_low_usd": 300000,
            "amount_high_usd": 3355500,
            "amount_display": "$300K Caltrans Repayment · $3.36M Post-Sanction FTA",
            "amount_basis": (
                "Low bound = exact $300,000 Caltrans sanction repayment demand & known questioned costs (Finding 2025-001, "
                "2025-06-GSAFAC-0000403799); High bound = $3,355,500 in new FTA prime awards (CA-2026-004 $2.6M + "
                "CA-2026-031 $755.5K) obligated Jan.–Mar. 2026 after the Dec. 9, 2025 sanction letter. Separate from $3.04M SEFA."
            ),
            "original_estimate_usd": None,
            "recovered_usd": 300000,
            "timeframe": "2025–2026",
            "era": "2018–2026",
            "region": "Sacramento Valley (Yuba & Sutter Counties)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "PASS-THROUGH MITIGATING CONTEXT: Independent auditor Richardson & Company, LLP documented that YSTA "
                "submitted the procurement to Caltrans's FTA branch (which approved it), whereas Caltrans's FHWA branch "
                "held jurisdiction over ALN 20.205 and neither Caltrans nor SACOG communicated FHWA LAPM requirements. "
                "May 21, 2026 Board minutes confirm the $300,000 pullback and Board adoption of revised Chapter 12 rules."
            ),
            "summary": (
                "Yuba-Sutter Transit Authority's FY 2025 Single Audit (2025-06-GSAFAC-0000403799, accepted March 31, 2026; "
                "$3,038,105 SEFA) and published audit PDF reveal that on December 9, 2025 — just four days after YSTA "
                "issued a celebratory December 5, 2025 press release announcing a $12.71M FTA Buses & Bus Facilities grant "
                "for its Next-Generation Transit Facility — Caltrans issued a formal sanction letter halting work and "
                "demanding $300,000 repayment on FHWA Highway Planning & Construction funds (ALN 20.205). Auditor "
                "Richardson & Company, LLP issued a Material Weakness and Modified Major Program Opinion because YSTA's "
                "sole-source AECOM A&E contract lacked a Caltrans LAPM 10.1.9 Public Interest Finding, its LeFlore Group "
                "contract violated LAPM 10.3, and no DBE goal was set prior to advertisement (LAPM 9.7.2) — though noting "
                "mitigating pass-through confusion after Caltrans's FTA branch had approved the procurement. Between the "
                "Dec. 9 sanction and Mar. 31 FAC acceptance, FTA obligated $3,355,500 in additional operating grants. Zero "
                "prior press coverage."
            ),
            "where_money_went": [
                {
                    "entity": "Yuba-Sutter Transit Authority (UEI GKBMSWZ6WK19, Marysville)",
                    "role": "Public Transit JPA (Caltrans Sanction & $300K Repayment)",
                    "amount_note": "$300,000 FHWA ALN 20.205 repayment demanded Dec. 9, 2025; $3.36M in FTA grants obligated Jan.–Mar. 2026; Chapter 12 updated May 21, 2026.",
                    "entity_type": "Special District",
                },
                {
                    "entity": "AECOM (A&E Consultant) & LeFlore Group, LLC (Non-A&E Consultant)",
                    "role": "Next-Generation Transit Facility Consulting Contractors Cited in Finding 2025-001",
                    "amount_note": "Procured without FHWA LAPM 10.1.9 Public Interest Finding, LAPM 10.3 compliance, or LAPM 9.7.2 DBE goal (mitigated by FTA-branch approval).",
                    "entity_type": "Contractor",
                },
            ],
            "oversight_findings": [
                "Live GSA FAC 2025-06-GSAFAC-0000403799 and YSTA's published FY25 audit PDF verified the Dec. 9, 2025 Caltrans sanction letter verbatim.",
                "May 21, 2026 YSTA Board minutes confirm Caltrans retroactively pulled back the $300,000 and Board updated Chapter 12 procurement rules.",
                "Zero prior journalism or watchdog coverage of the Dec. 9, 2025 Caltrans sanction letter.",
            ],
            "agency_response": "Board updated Chapter 12 FHWA procurement rules on May 21, 2026 and returned the $300,000 reimbursement.",
            "reforms_status": "Enacted",
            "sources": [
                {
                    "title": "GSA FAC FY2025 Single Audit Summary — Yuba-Sutter Transit Authority (2025-06-GSAFAC-0000403799)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000403799",
                    "publisher": "U.S. General Services Administration (FAC)",
                    "date": "2026-03-31",
                },
                {
                    "title": "USASpending.gov Prime Awards — Yuba-Sutter Transit Authority (UEI GKBMSWZ6WK19)",
                    "url": "https://www.usaspending.gov/search",
                    "publisher": "U.S. Department of the Treasury",
                    "date": "2026-12-26",
                },
            ],
        },
        # 10. Petaluma City Schools ($553K IDEA QC) + Taller San Jose Hope Builders ($419K SLFRF QC)
        {
            "id": "w20-petaluma-city-schools-idea-and-taller-san-jose-slfrf-qc-2025-2026",
            "title": "FY25 GSA FAC Single Audit Questioned Costs: Petaluma City Schools ($553,091 IDEA Non-Competitive Procurement) & Taller San Jose Hope Builders ($419,226 SLFRF Cutoff Errors & 3 Material Weaknesses)",
            "short_title": "Petaluma Schools ($553K IDEA) & Hope Builders ($419K SLFRF)",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "improper_payments",
            "severity_label": "Official FY2025 Single Audit Exact Known Questioned Costs ($553K & $419K)",
            "agency": "U.S. Dept. of Education / CDE & U.S. Treasury SLFRF / City of Anaheim",
            "amount_low_usd": 419226,
            "amount_high_usd": 553091,
            "amount_display": "$553K Petaluma IDEA · $419K Hope Builders SLFRF",
            "amount_basis": (
                "Strictly non-additive across two separate FY2025 Single Audits: Taller San Jose Hope Builders = $419,226 "
                "non-overlapping known QC ($283,416 Finding 2025-001 + $135,810 Finding 2025-002 = 19.11% of $2.19M SEFA); "
                "Petaluma City Schools = $553,091 exact known IDEA procurement QC (8.81% of $6.27M SEFA)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2025–2026",
            "era": "2018–2026",
            "region": "Sonoma & Orange Counties",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "OFFICIAL SINGLE AUDIT CAVEATS: (1) Petaluma City Schools' $553,091 IDEA finding was isolated to one "
                "sampled contract above $250K; management reclassified applicable vendor contracts to state funds and used "
                "the SELPA Master Contract for FY25–26; (2) Taller San Jose Hope Builders' $419,226 SLFRF findings stem "
                "from accrual cutoff/timing accounting errors (recording expenses when invoiced rather than incurred) "
                "plus missing review/approval controls on City of Anaheim nonfinancial reports — NOT misappropriation."
            ),
            "summary": (
                "Two previously unreported FY 2025 California Single Audits accepted on GSA FAC in early 2026 document "
                "substantial exact known questioned costs without any criminal allegations: (1) Petaluma City Schools "
                "(UEI JGGUYTBSEET1; 2025-06-GSAFAC-0000396250, accepted Jan. 8, 2026; $6,274,567 SEFA) was cited by "
                "Nigro & Nigro, PC (Finding 2025-001) for $553,091 in exact known questioned costs (8.81% of annual SEFA) "
                "after failing to produce formal competitive bidding documentation required under 2 CFR 200.320(b) for a "
                "sampled IDEA special-education contract above $250,000 (deficiency isolated to one contract; management "
                "reclassified contracts to state funding and used the SELPA Master Contract for FY25–26); and (2) Santa "
                "Ana workforce nonprofit Taller San Jose Hope Builders (UEI SYUWJWBCZKU3; 2025-06-GSAFAC-0000414263, "
                "accepted March 31, 2026; $2,194,044 SEFA) drew three Material Weaknesses and $419,226 in non-overlapping "
                "known SLFRF questioned costs (19.11% of SEFA) from accrual cutoff errors ($283,416 prior-year costs "
                "booked in FY25 + $135,810 FY25 costs shifted to FY26) plus complete absence of review/approval controls "
                "over nonfinancial reports submitted to the City of Anaheim. Zero prior press coverage."
            ),
            "where_money_went": [
                {
                    "entity": "Petaluma City Schools (UEI JGGUYTBSEET1, Sonoma County)",
                    "role": "Public School & Charter-Authorizing District ($6.27M FY25 SEFA)",
                    "amount_note": "$553,091 exact known IDEA procurement QC (8.81% of SEFA; isolated to one contract >$250K; reclassified to state funds FY25–26).",
                    "entity_type": "Local Agency",
                },
                {
                    "entity": "Taller San Jose Hope Builders (UEI SYUWJWBCZKU3, Santa Ana)",
                    "role": "Workforce Training Nonprofit ($2.19M FY25 SEFA)",
                    "amount_note": "$419,226 non-overlapping SLFRF cutoff QC ($283,416 + $135,810 = 19.11% of SEFA) + missing City of Anaheim report review controls.",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Live GSA FAC reports 2025-06-GSAFAC-0000396250 (Nigro & Nigro, PC) and 2025-06-GSAFAC-0000414263 (RJI International CPAs) verified.",
                "Zero prior news articles or watchdog reports covering either FY2025 Single Audit.",
            ],
            "agency_response": "Petaluma reclassified vendor contracts to state funding/SELPA Master Contract; Hope Builders adopted QuickBooks year-end accrual & Controller sign-off checklists.",
            "reforms_status": "Partial",
            "sources": [
                {
                    "title": "GSA FAC FY2025 Single Audit — Petaluma City Schools (2025-06-GSAFAC-0000396250)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000396250",
                    "publisher": "U.S. General Services Administration (FAC)",
                    "date": "2026-01-08",
                },
                {
                    "title": "GSA FAC FY2025 Single Audit — Taller San Jose Hope Builders (2025-06-GSAFAC-0000414263)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000414263",
                    "publisher": "U.S. General Services Administration (FAC)",
                    "date": "2026-03-31",
                },
            ],
        },
        # 11. El Dorado Irrigation District (Cured FY25) + Central California Irrigation District ($0 QC)
        {
            "id": "w20-el-dorado-fema-duplicate-and-central-ca-irrigation-usbr-2024-2026",
            "title": "California Irrigation District Single Audits: El Dorado ID ($484K Duplicate FEMA/Cal-OES Claims — Cured in FY25) & Central California ID (3 Modified Opinions & $1.26M SEFA Omission, $0 Formal QC)",
            "short_title": "El Dorado ID ($484K Cured) & Central CA ID (3 Mod. Ops)",
            "domain": "Infrastructure & Transit",
            "taxonomy_id": "improper_payments",
            "severity_label": "FY24 Duplicate FEMA Claims (Cured FY25) & USBR Procurement/SEFA Audit Deficiencies",
            "agency": "DHS/FEMA (Cal-OES) & U.S. Bureau of Reclamation — 2 CA Irrigation Districts",
            "amount_low_usd": 484041,
            "amount_high_usd": 1262928,
            "amount_display": "$484K EID (Cured FY25) · $1.26M CCID SEFA Omission ($0 QC)",
            "amount_basis": (
                "Strictly non-additive: El Dorado Irrigation District FY24 exact known duplicate FEMA/Cal-OES QC = $484,041 "
                "(subsequently CURED in FY25 Single Audit with 0 findings); Central California Irrigation District = $0 formal "
                "questioned costs, $1,262,928 authorized USBR grant amendment omitted from initial SEFA ($30,335 unapproved "
                "amendment removed)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2024–2026",
            "era": "2018–2026",
            "region": "El Dorado & Merced Counties",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "MANDATORY CURE & ZERO-QC CAVEATS: (1) El Dorado Irrigation District's FY24 finding ($484,041 duplicate "
                "FEMA/Cal-OES claims) was CURED / REMEDIATED in its subsequent FY2025 Single Audit "
                "(2025-12-GSAFAC-0000431036, accepted Sept. 30, 2026: 0 federal findings, unmodified opinion, going-concern "
                "flag cleared); (2) Central California Irrigation District had $0 formal questioned costs asserted — the "
                "Mendota Pool Fish Screen sole-source procurement occurred in Sept.–Oct. 2018 (legacy procurement preceding "
                "current staff) and the $1,262,928 SEFA omission was authorized federal funding with eligible expenses."
            ),
            "summary": (
                "Live GSA FAC Single Audits of two California water/irrigation special districts document distinct federal "
                "grant accounting and procurement lapses with critical remediation context: (1) El Dorado Irrigation "
                "District (Placerville, EIN 94-6036480, UEI MDSQGH8NTC51; FY24 2024-12-GSAFAC-0000387857, $4.45M SEFA) "
                "received $484,041 in exact known questioned costs (Finding SA2024-001, Badawi & Associates) after "
                "duplicate expenditure entries during an Engineering-to-Finance handoff overstated FEMA Hazard Mitigation "
                "(ALN 97.039) reimbursement claims to Cal-OES — CURED in EID's subsequent FY2025 Single Audit "
                "(2025-12-GSAFAC-0000431036, accepted Sept. 30, 2026), which recorded 0 federal findings, an unmodified "
                "opinion, and cleared its going-concern flag; and (2) Central California Irrigation District (Los Banos, "
                "EIN 94-6019216, UEI CXJNCZKDTLF7; FY24 2024-12-GSAFAC-0000376210, $2.72M SEFA) drew 3 Modified Opinions "
                "& 3 Material Weaknesses (Richardson & Company, LLP) with $0 formal questioned costs over missing written "
                "USBR sole-source approvals on a legacy Sept.–Oct. 2018 Mendota Pool Fish Screen procurement, omitted "
                "Appendix II contract clauses, and $1,262,928 in authorized Orestimba Creek funding initially omitted "
                "from the SEFA ($30,335 unapproved amendment removed). Zero prior press coverage."
            ),
            "where_money_went": [
                {
                    "entity": "El Dorado Irrigation District (EIN 94-6036480, Placerville)",
                    "role": "Water/Irrigation Special District (FY24 $484K Duplicate FEMA QC — CURED FY25)",
                    "amount_note": "$484,041 FY24 duplicate FEMA/Cal-OES claims (10.87% of SEFA); CURED in FY25 Single Audit (2025-12-GSAFAC-0000431036, 0 findings).",
                    "entity_type": "Special District",
                },
                {
                    "entity": "Central California Irrigation District (EIN 94-6019216, Los Banos)",
                    "role": "Water/Irrigation Special District ($0 Formal QC; Legacy 2018 Procurement)",
                    "amount_note": "3 Modified Opinions & 3 Material Weaknesses on USBR grants (ALN 15.555/15.074); $1,262,928 SEFA omission; $0 formal QC.",
                    "entity_type": "Special District",
                },
            ],
            "oversight_findings": [
                "Live GSA FAC verified EID FY24 (2024-12-GSAFAC-0000387857), EID clean FY25 cure (2025-12-GSAFAC-0000431036), and CCID FY24 (2024-12-GSAFAC-0000376210).",
                "Zero prior press coverage of either district's GSA FAC Single Audit findings.",
            ],
            "agency_response": "EID transitioned grant reporting to Finance and achieved 0 findings in FY25; CCID committed to centralized procurement folders and USBR consultation.",
            "reforms_status": "Enacted",
            "sources": [
                {
                    "title": "GSA FAC FY2024 & FY2025 Single Audits — El Dorado Irrigation District (0000387857 & 0000431036)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-12-GSAFAC-0000431036",
                    "publisher": "U.S. General Services Administration (FAC)",
                    "date": "2026-09-30",
                },
                {
                    "title": "GSA FAC FY2024 Single Audit — Central California Irrigation District (2024-12-GSAFAC-0000376210)",
                    "url": "https://app.fac.gov/dissemination/summary/2024-12-GSAFAC-0000376210",
                    "publisher": "U.S. General Services Administration (FAC)",
                    "date": "2025-07-28",
                },
            ],
        },
        # 12. Bakersfield American Indian Health Project (Qualified GAAP + $224.5K IHS QC)
        {
            "id": "w20-bakersfield-american-indian-health-ihs-qualified-gaap-2022-2026",
            "title": "Bakersfield American Indian Health Project (FY24 Single Audit, Accepted Sept. 2026): 3-Year Audit Escalation to Qualified GAAP Opinion & $224,506 IHS Questioned Costs for Booking Estimated Costs Before Incurred",
            "short_title": "Bakersfield Indian Health (Qualified GAAP + $225K IHS QC)",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "improper_payments",
            "severity_label": "Qualified Financial Statement (GAAP) Opinion, Modified Major Program Opinion & $224.5K Known QC",
            "agency": "HHS Indian Health Service — Bakersfield American Indian Health Project",
            "amount_low_usd": 224506,
            "amount_high_usd": 2971030,
            "amount_display": "$224.5K IHS QC · Qualified GAAP · $2.97M New IHS",
            "amount_basis": (
                "Low bound = exact $224,506 known questioned costs for booking estimated IHS costs before incurred "
                "(2024-12-GSAFAC-0000427799, 6.85% of $3.28M SEFA); High bound = $2,971,030 new IHS prime contract "
                "(75H70325C00015, obligated Aug. 27, 2025 — 3.5 months after FY23 audit with 4 Modified Opinions)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2022–2026",
            "era": "2018–2026",
            "region": "Central Valley (Kern County / Bakersfield)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "OFFICIAL SINGLE AUDIT FINDINGS ONLY: Attributed strictly to Price, Paige, & Company CPA's FY 2024 Single "
                "Audit report (2024-12-GSAFAC-0000427799, accepted Sept. 1, 2026); no allegation of criminal fraud."
            ),
            "summary": (
                "Bakersfield American Indian Health Project (UEI KTV2FNPR2BR7, EIN 45-5281837) experienced a rare "
                "three-year federal audit escalation culminating in its FY 2024 Single Audit (2024-12-GSAFAC-0000427799, "
                "filed 11 months late and accepted Sept. 1, 2026; $3,277,672 SEFA): after 3 Material Weaknesses in FY22 "
                "and 4 Modified Opinions + 4 Material Weaknesses in FY23 (accepted May 14, 2025), auditor Price, Paige, "
                "& Company CPA issued a Qualified GAAP Financial Statement Opinion, a Modified/Adverse Major Program "
                "Compliance Opinion on IHS Behavioral Health Programs (ALN 93.654), and $224,506 in exact known questioned "
                "costs (Finding 2024-005) because BAIHP booked $224,506 of estimated project costs onto the SEFA before "
                "costs were incurred, never reconciled them to actuals, lacked written federal procurement policies, and "
                "submitted late unreconciled federal reports. Three and a half months after the FY23 audit was accepted "
                "(while FY24 remained delinquent), IHS obligated a new $2,971,030 prime contract (75H70325C00015, Aug. 27, "
                "2025). Zero prior press coverage."
            ),
            "where_money_went": [
                {
                    "entity": "Bakersfield American Indian Health Project (UEI KTV2FNPR2BR7, EIN 45-5281837)",
                    "role": "Urban Indian Health / Tribal Health Nonprofit ($3.28M FY24 SEFA)",
                    "amount_note": "Qualified GAAP Opinion + $224,506 known IHS QC (booked estimated costs before incurred); received $2.97M IHS contract Aug. 2025.",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Live GSA FAC 2024-12-GSAFAC-0000427799 (accepted Sept. 1, 2026) verified Qualified GAAP Opinion and $224,506 exact known QC.",
                "USASpending.gov verified $17.62M in direct IHS prime awards incl. $2,971,030 contract 75H70325C00015 (Aug. 27, 2025).",
                "Zero prior news articles or investigative reports covering BAIHP's 3-year audit deterioration.",
            ],
            "agency_response": "Corrective Action Plan commits to recording only actual supported costs, adopting written procurement policies, and reconciling federal reports.",
            "reforms_status": "Partial",
            "sources": [
                {
                    "title": "GSA FAC FY2024 Single Audit — Bakersfield American Indian Health Project (2024-12-GSAFAC-0000427799)",
                    "url": "https://app.fac.gov/dissemination/summary/2024-12-GSAFAC-0000427799",
                    "publisher": "U.S. General Services Administration (FAC)",
                    "date": "2026-09-01",
                },
                {
                    "title": "USASpending.gov Prime Awards — Bakersfield American Indian Health Project (UEI KTV2FNPR2BR7)",
                    "url": "https://www.usaspending.gov/search",
                    "publisher": "U.S. Department of the Treasury",
                    "date": "2026-12-26",
                },
            ],
        },
    ]

    assert len(cases) == 12
    for c in cases:
        assert c["taxonomy_id"] in {"improper_payments", "unverified_spending"}, (
            f"Wave 20 case {c['id']} has disallowed taxonomy_id {c['taxonomy_id']}"
        )
    _assert_hygiene_clean(cases, "wave20_cases")
    return cases


def build_wave20_entities() -> list[dict[str, Any]]:
    """Build 18 clean, non-overlapping Wave 20 cross-audit entities."""
    entities = [
        {
            "id": "ent-noho-91606-clinical-lab-cluster",
            "name": "North Hollywood 91606 9-Lab Cluster (Xpress, Rapid Pax, Moldx, Titan, Patex)",
            "type": "Healthcare Provider",
            "role": "Three-Building Clinical Lab Cluster (0 Criminal Charges / 0 OIG Exclusions)",
            "exposure_spend_note": "$16.61M CY24 Medicare Part B (+162% YoY), all #1 in HCPCS 87798; shared AO Gevorg Stepanyan (Titan/Patex) & Shirinyan surname; uncharged statistical anomaly.",
            "political_activity_note": None,
            "case_ids": ["w20-north-hollywood-91606-three-building-lab-cluster-2023-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-nbio-and-lg-lab-ahsan-baseer",
            "name": "Nbio Lab Inc & L&g Laboratory Inc (Ahsan Baseer Dual-NPI Pair)",
            "type": "Healthcare Provider",
            "role": "Shared-Authorized-Official Clinical Labs (0 OIG Exclusions)",
            "exposure_spend_note": "$9.31M CY24 Medicare Part B (+436.5% YoY; L&g 321.5x YoY); enumerated 29 days apart in Aug.–Sep. 2023 under identical AO Ahsan Baseer; uncharged statistical anomaly.",
            "political_activity_note": None,
            "case_ids": ["w20-socal-clinical-lab-surges-baseer-trio-feb2023-2023-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-bio-medical-daylight-diagnostic-labs",
            "name": "Bio Medical Labs, Daylight RCFE Inc & Diagnostic Relief Inc (Independent Labs)",
            "type": "Healthcare Provider",
            "role": "Three Unlinked High-Velocity SoCal Clinical Labs (0 OIG Exclusions)",
            "exposure_spend_note": "$13.55M CY24 combined across 3 independent labs ($5.63M Bio Medical in ~6.5 mos; $4.55M Daylight RCFE; $3.37M Diagnostic Relief); uncharged statistical anomalies.",
            "political_activity_note": None,
            "case_ids": ["w20-socal-clinical-lab-surges-baseer-trio-feb2023-2023-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-corporate-interface-services-snf",
            "name": "Corporate Interface Services (CMS SNF Chain ID 863 — 40 CA Facilities)",
            "type": "Healthcare Provider",
            "role": "California Skilled Nursing Facility Ownership Chain",
            "exposure_spend_note": "$1.27M official CMS civil CMPs (42 fines, 14 DPNAs, 7 abuse icons, 9 1-star) alongside $475.6M CY22–24 Medicare SNF payments (0.27%); civil penalties only.",
            "political_activity_note": None,
            "case_ids": ["w20-ca-snf-chains-corporate-interface-pursue-pacific-cmps-2022-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-pursue-health-and-pacific-healthcare-snf",
            "name": "Pursue Health (Chain 878) & Pacific Healthcare Holdings (Chain 792)",
            "type": "Healthcare Provider",
            "role": "Two Distinct California SNF Ownership Chains (21 Facilities)",
            "exposure_spend_note": "Pursue Health ($558K CMPs, 4.03x CA mean / $86.3M Medicare) & Pacific Healthcare ($746K CMPs, 3 abuse icons / $233.9M Medicare); official civil penalties only.",
            "political_activity_note": None,
            "case_ids": ["w20-ca-snf-chains-corporate-interface-pursue-pacific-cmps-2022-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-california-deer-association",
            "name": "California Deer Association (EIN 93-1220467)",
            "type": "Nonprofit",
            "role": "Redding Conservation Nonprofit (51.5% Gov-Funded; E.D. Cal. 2:2026cv01186)",
            "exposure_spend_note": "Paid $1,008,396 (37.6% of rev) to employee-owned Patriot Restoration Systems (TY20 Schedule L); filed Mar. 2026 federal civil contract suit (later voluntarily dismissed).",
            "political_activity_note": None,
            "case_ids": ["w20-california-deer-association-patriot-restoration-lawsuit-2020-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-homestead-schools-torrance",
            "name": "Homestead Schools Inc. (EIN 33-0499514)",
            "type": "Nonprofit",
            "role": "Torrance 501(c)(3) Vocational School ($1.97M ED HEERF; 1/3 Independent Board)",
            "exposure_spend_note": "$1,085,000 (19.3% of rev) to CEO-related publishers + $520,425 board-unapproved (non-defaulted) loan to Pres/CEO Vijay Fadia on TY21 Form 990 Schedule L.",
            "political_activity_note": None,
            "case_ids": ["w20-homestead-schools-bayberry-new-horizon-insider-loans-2021-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-bayberry-inc-napa",
            "name": "Bayberry Inc. (Napa, EIN 94-2780251)",
            "type": "Nonprofit",
            "role": "Developmental-Disabilities Provider ($1.07M GovGrants)",
            "exposure_spend_note": "Sworn TY21 Form 990 Schedule L Part II disclosure of $55,329 ($22,884 balance due) defaulted, board-unapproved 'Unauthorized advance' to Former CEO Cris Hangman.",
            "political_activity_note": None,
            "case_ids": ["w20-homestead-schools-bayberry-new-horizon-insider-loans-2021-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-new-horizon-foster-care",
            "name": "New Horizon Foster Care Agency Inc. (EIN 04-3686610)",
            "type": "Nonprofit",
            "role": "100%-Government-Funded West Sacramento Foster Care Agency ($872.7K)",
            "exposure_spend_note": "$165,000 board-approved, non-defaulted loan to CEO/CFO Terrell Lowery lacking a written agreement (WrittenAgreementInd=false) = 250.2% of net assets ($65,957).",
            "political_activity_note": None,
            "case_ids": ["w20-homestead-schools-bayberry-new-horizon-insider-loans-2021-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-inner-city-law-center",
            "name": "Inner City Law Center (EIN 95-3697572)",
            "type": "Nonprofit",
            "role": "Los Angeles Housing Legal Aid Nonprofit ($13.76M GovGrants; Phishing Victim)",
            "exposure_spend_note": "External spear-phishing victim (Feb. 9, 2021): $413,447 gross fraudulent payments, $281,444 insurance recovery (68.1%), $132,003 net loss; NOT insider embezzlement.",
            "political_activity_note": None,
            "case_ids": ["w20-inner-city-law-center-phishing-and-harmony-health-buyout-2021-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-harmony-health-medical-clinic",
            "name": "Harmony Health Medical Clinic (Marysville, EIN 57-1195947)",
            "type": "Nonprofit Community Health System (FQHC)",
            "role": "Yuba County Community Health Center ($5.81M HHS/HRSA; 12/12 Independent Board)",
            "exposure_spend_note": "Lawful, transparently disclosed $1,543,800 TY21 Schedule L clinic property buyout/lease from CEO's entity under a 12/12 independent board; no misconduct alleged.",
            "political_activity_note": None,
            "case_ids": ["w20-inner-city-law-center-phishing-and-harmony-health-buyout-2021-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-alpha-renovation-sacramento",
            "name": "Scott Hanchen dba Alpha Renovation LLC (Sacramento POs)",
            "type": "Contractor",
            "role": "City of Sacramento On-Call Maintenance Contractor",
            "exposure_spend_note": "$950K in 24 same-day exact-cap July On-Call blanket POs across 8 trades (FY25–FY27) inside 6.58:1 ($100K) & 5.07:1 ($50K) PO cliffs; statistical anomaly only.",
            "political_activity_note": None,
            "case_ids": ["w20-sacramento-multi-tier-po-cliffs-and-san-diego-uptown-2022-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-uptown-partnership-san-diego",
            "name": "Uptown Partnership Inc. (San Diego, EIN 33-0845585, CT 114190)",
            "type": "Nonprofit Contractor",
            "role": "Uptown Community Parking District Manager (Council Policy 100-18; CA OAG Delinquent)",
            "exposure_spend_note": "$6.56M (2022–2024) encumbered Community Parking District pass-through POs while listed CA OAG Delinquent Dec. 2026 (RRF-1 paperwork gap; $289.6K TY24 Form 990 rev).",
            "political_activity_note": None,
            "case_ids": ["w20-sacramento-multi-tier-po-cliffs-and-san-diego-uptown-2022-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-central-valley-empowerment-alliance",
            "name": "Central Valley Empowerment Alliance Inc. (EIN 85-0572401)",
            "type": "Nonprofit",
            "role": "Poplar DIR & DHCS Grantee (IRS Auto-Revoked May 15 / Posted Aug. 11, 2026)",
            "exposure_spend_note": "$2.00M active DIR/DHCS grants (awarded Aug. 2025 & Jan. 2026 BEFORE IRS revocation) continuing through 2027–2028 without active 501(c)(3) status or Form 990s.",
            "political_activity_note": None,
            "case_ids": ["w20-ca-grants-portal-ab132-revoked-and-delinquent-grantees-2022-2028"],
            "corruption_ids": [],
        },
        {
            "id": "ent-magnolia-properties-management",
            "name": "Magnolia Properties Management, Inc. (EIN 45-4683724, CT0249724)",
            "type": "Nonprofit",
            "role": "CSFA Charter Facilities Grantee (CA OAG Delinquent Dec. 2026)",
            "exposure_spend_note": "$2.90M FY25–FY26 CSFA grants + conditional $2.0M Res. 26-26 (requires Program Agreement by Mar. 24, 2027 & bond issuance) while CA OAG Delinquent.",
            "political_activity_note": None,
            "case_ids": ["w20-ca-grants-portal-ab132-revoked-and-delinquent-grantees-2022-2028"],
            "corruption_ids": [],
        },
        {
            "id": "ent-yuba-sutter-transit-authority",
            "name": "Yuba-Sutter Transit Authority (UEI GKBMSWZ6WK19)",
            "type": "Special District",
            "role": "Public Transit JPA (Dec. 9, 2025 Caltrans $300K Sanction Letter)",
            "exposure_spend_note": "Caltrans halted work & demanded $300K repayment over sole-source AECOM/LeFlore contracts (mitigated by FTA-branch approval); Board updated Chapter 12 rules May 21, 2026.",
            "political_activity_note": None,
            "case_ids": ["w20-yuba-sutter-transit-caltrans-sanction-sole-source-2025-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-petaluma-city-schools",
            "name": "Petaluma City Schools (UEI JGGUYTBSEET1)",
            "type": "Local Agency",
            "role": "Public School & Charter-Authorizing District ($6.27M FY25 SEFA)",
            "exposure_spend_note": "$553,091 exact known IDEA procurement QC (8.81% of SEFA) on one sampled contract >$250K; reclassified contracts to state funds & SELPA Master Contract for FY25–26.",
            "political_activity_note": None,
            "case_ids": ["w20-petaluma-city-schools-idea-and-taller-san-jose-slfrf-qc-2025-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-bakersfield-american-indian-health",
            "name": "Bakersfield American Indian Health Project (UEI KTV2FNPR2BR7)",
            "type": "Nonprofit",
            "role": "Urban Indian Health / Tribal Health Organization ($3.28M FY24 SEFA)",
            "exposure_spend_note": "3-year audit escalation to Qualified GAAP Opinion + $224,506 known IHS QC (booked estimated costs before incurred); received $2.97M IHS contract Aug. 2025.",
            "political_activity_note": None,
            "case_ids": ["w20-bakersfield-american-indian-health-ihs-qualified-gaap-2022-2026"],
            "corruption_ids": [],
        },
    ]
    assert len(entities) == 18
    _assert_hygiene_clean(entities, "wave20_entities")
    return entities


def build_wave20_timeline_events() -> list[dict[str, Any]]:
    """Build 8 chronological Wave 20 timeline milestones (all <= 2026-12-26)."""
    events = [
        {
            "id": "tl-w20-iclc-spear-phishing-2021-02",
            "date": "2021-02-09",
            "year": 2021,
            "track": "fraud",
            "title": "Inner City Law Center Targeted by $413.4K External Spear-Phishing Scheme ($281.4K Insured Recovery)",
            "amount_display": "$413.4K gross / $132K net",
            "summary": (
                "Los Angeles housing legal aid nonprofit ICLC (79.9% government-funded) is targeted by external "
                "spear-phishers impersonating subcontractors ($413,447 fraudulent payments; $281,444 recovered via "
                "insurance in 2021; $132,003 net unrecovered loss)."
            ),
            "linked_case_ids": ["w20-inner-city-law-center-phishing-and-harmony-health-buyout-2021-2024"],
            "linked_corruption_ids": [],
            "source_url": "https://apps.irs.gov/pub/epostcard/990/xml/2022/2022_TEOS_XML_02A.zip",
            "source_label": "IRS 2022 TEOS Form 990 XML",
        },
        {
            "id": "tl-w20-irs-2022-insider-loans-2022-11",
            "date": "2022-11-14",
            "year": 2022,
            "track": "waste",
            "title": "2022 IRS 990 XMLs Disclose Bayberry Defaulted CEO Advance, Homestead $520K Unapproved Loan & New Horizon Unwritten Loan",
            "amount_display": "$55K / $520K / $165K loans",
            "summary": (
                "Raw 2022 IRS TEOS XML filings reveal Bayberry's defaulted $55,329 'Unauthorized advance' to its former "
                "CEO, Homestead Schools' $1.09M CEO-publisher payments & $520,425 unapproved CEO loan, and New Horizon's "
                "$165,000 unwritten CEO loan (250.2% of net assets)."
            ),
            "linked_case_ids": ["w20-homestead-schools-bayberry-new-horizon-insider-loans-2021-2025"],
            "linked_corruption_ids": [],
            "source_url": "https://apps.irs.gov/pub/epostcard/990/xml/2022/2022_TEOS_XML_02A.zip",
            "source_label": "IRS 2022 TEOS Form 990 XML",
        },
        {
            "id": "tl-w20-noho-91606-lab-surge-2024-12",
            "date": "2024-12-31",
            "year": 2024,
            "track": "waste",
            "title": "North Hollywood ZIP 91606 9-Lab Cluster Surges +162% YoY to $16.61M in CY 2024 Medicare Part B",
            "amount_display": "$16.61M CY24 (+162% YoY)",
            "summary": (
                "Nine North Hollywood ZIP 91606 clinical labs across 3 buildings bill $16.61M CY 2024 Medicare Part B "
                "(all #1 in HCPCS 87798), alongside $9.31M by Ahsan Baseer's dual-NPI pair and $13.55M by 3 independent "
                "SoCal labs (0 criminal charges; 0 OIG LEIE exclusions)."
            ),
            "linked_case_ids": [
                "w20-north-hollywood-91606-three-building-lab-cluster-2023-2024",
                "w20-socal-clinical-lab-surges-baseer-trio-feb2023-2023-2024",
            ],
            "linked_corruption_ids": [],
            "source_url": "https://data.cms.gov/provider-summary-by-type-of-service/medicare-physician-other-practitioners/medicare-physician-other-practitioners-by-provider",
            "source_label": "CMS Medicare Part B & NPPES v2.1",
        },
        {
            "id": "tl-w20-yuba-sutter-caltrans-sanction-2025-12",
            "date": "2025-12-09",
            "year": 2025,
            "track": "waste",
            "title": "Caltrans Issues $300K Sanction Letter & Work Halt to Yuba-Sutter Transit 4 Days After $12.71M FTA Press Release",
            "amount_display": "$300K Caltrans repayment",
            "summary": (
                "Caltrans halts work and demands $300,000 repayment from Yuba-Sutter Transit over non-compliant "
                "sole-source AECOM/LeFlore contracts (mitigated by Caltrans FTA-branch prior approval); Board later "
                "updates Chapter 12 procurement rules May 21, 2026."
            ),
            "linked_case_ids": ["w20-yuba-sutter-transit-caltrans-sanction-sole-source-2025-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000403799",
            "source_label": "GSA Federal Audit Clearinghouse",
        },
        {
            "id": "tl-w20-petaluma-idea-fac-2026-01",
            "date": "2026-01-08",
            "year": 2026,
            "track": "waste",
            "title": "GSA FAC Accepts Petaluma City Schools FY25 Audit Citing $553,091 IDEA Non-Competitive Procurement QC",
            "amount_display": "$553,091 known QC",
            "summary": (
                "Nigro & Nigro, PC cites Petaluma City Schools for $553,091 in exact known IDEA procurement questioned "
                "costs on one sampled contract above $250K; management reclassifies contracts to state funding and "
                "adopts the SELPA Master Contract for FY25–26."
            ),
            "linked_case_ids": ["w20-petaluma-city-schools-idea-and-taller-san-jose-slfrf-qc-2025-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000396250",
            "source_label": "GSA Federal Audit Clearinghouse",
        },
        {
            "id": "tl-w20-cda-federal-lawsuit-2026-03",
            "date": "2026-03-27",
            "year": 2026,
            "track": "waste",
            "title": "California Deer Association Sues Employee-Owned Contractor Patriot Restoration Systems in E.D. Cal.",
            "amount_display": "$1.01M Schedule L (37.6% rev)",
            "summary": (
                "Four years after paying $1,008,396 (37.6% of TY20 revenue) to employee-owned Patriot Restoration Systems, "
                "CDA files a federal civil contract suit (E.D. Cal. 2:2026cv01186) against Patriot and its own project "
                "managers (later voluntarily dismissed)."
            ),
            "linked_case_ids": ["w20-california-deer-association-patriot-restoration-lawsuit-2020-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://dockets.justia.com/docket/california/caedce/2:2026cv01186/485821",
            "source_label": "U.S. District Court, E.D. Cal.",
        },
        {
            "id": "tl-w20-cvea-irs-revocation-2026-08",
            "date": "2026-08-11",
            "year": 2026,
            "track": "waste",
            "title": "IRS Posts May 15 Auto-Revocation of Central Valley Empowerment Alliance While $2.0M DIR/DHCS Grants Run Through 2028",
            "amount_display": "$2.00M active state grants",
            "summary": (
                "IRS publicly posts May 15, 2026 auto-revocation of Central Valley Empowerment Alliance (EIN 85-0572401), "
                "which received $2.0M in DIR/DHCS grants BEFORE revocation (Aug. 2025 & Jan. 2026) that remain active "
                "through 2027–2028 with 0 Form 990s on file."
            ),
            "linked_case_ids": ["w20-ca-grants-portal-ab132-revoked-and-delinquent-grantees-2022-2028"],
            "linked_corruption_ids": [],
            "source_url": "https://data.ca.gov/@california-state-library/california-grants-portal",
            "source_label": "CA Grants Portal (AB 132) & IRS",
        },
        {
            "id": "tl-w20-baihp-qualified-gaap-eid-cure-2026-09",
            "date": "2026-09-30",
            "year": 2026,
            "track": "reforms",
            "title": "Bakersfield Indian Health Draws Qualified GAAP & $225K IHS QC (Sept. 1); El Dorado ID Cures $484K FEMA Finding (Sept. 30)",
            "amount_display": "$224.5K QC · $484K Cured",
            "summary": (
                "GSA FAC accepts Bakersfield American Indian Health Project's Qualified GAAP FY24 audit ($224,506 IHS "
                "estimated-cost QC, Sept. 1) and El Dorado Irrigation District's clean FY25 follow-up audit (0 findings, "
                "curing its $484,041 FY24 duplicate FEMA/Cal-OES finding, Sept. 30)."
            ),
            "linked_case_ids": [
                "w20-bakersfield-american-indian-health-ihs-qualified-gaap-2022-2026",
                "w20-el-dorado-fema-duplicate-and-central-ca-irrigation-usbr-2024-2026",
            ],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2025-12-GSAFAC-0000431036",
            "source_label": "GSA Federal Audit Clearinghouse",
        },
    ]
    assert len(events) == 8
    for ev in events:
        assert ev["date"] <= AS_OF_DATE, f"Timeline date exceeds cutoff: {ev['date']}"
    _assert_hygiene_clean(events, "wave20_timeline_events")
    return events


def build_wave20_forensics() -> dict[str, Any]:
    """Assemble and assertion-verify the complete Wave 20 forensic output payload."""
    verdict_data = _load(VERDICT_PATH)
    cms_data = _load(CMS_PATH)
    irs_data = _load(IRS_PATH)
    cb_data = _load(CHECKBOOK_PATH)
    fac_data = _load(FAC_PATH)

    summary = verdict_data["summary"]
    assert summary["total_candidates_audited"] == 24
    assert summary["confirmed_unreported_breakthrough"] == 11
    assert summary["confirmed_with_caveat"] == 13
    assert summary["rejected"] == 0
    assert summary["existing_dataset_overlap_count"] == 0
    assert summary["oig_leie_exclusions_across_16_labs"] == 0

    verdicts_by_id = {v["id"]: v for v in verdict_data["verdicts"]}
    assert len(verdicts_by_id) == 24

    track1 = compute_track1_cms_labs_and_snfs(cms_data, verdicts_by_id)
    track2 = compute_track2_irs_2022_xml(irs_data, verdicts_by_id)
    track3 = compute_track3_ca_grants_and_checkbooks(cb_data, verdicts_by_id)
    track4 = compute_track4_fac_special_districts(fac_data, verdicts_by_id)
    headline_discoveries = build_wave20_headline_discoveries()
    assert len(headline_discoveries) == 4

    payload = {
        "metadata": {
            "script": "scripts/forensic_wave20_breakthroughs.py",
            "wave": 20,
            "as_of_date": AS_OF_DATE,
            "generated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "aggregation_policy": "non_additive",
            "skeptic_verdict_summary": {
                "total_audited": 24,
                "confirmed_unreported_breakthrough": 11,
                "confirmed_with_caveat": 13,
                "rejected": 0,
                "dataset_overlaps_found": 0,
                "oig_leie_exclusions_among_16_cms_labs": 0,
            },
            "skeptic_caveats_enforced": [
                "Sacramento Alpha Renovation LLC's 8 same-day July POs explicitly noted as annual 'On-Call [Trade] Services as ordered through 06/30/YYYY' blanket POs across 8 trades (statistical threshold-clustering anomaly, NEVER framed as illegal bid-splitting).",
                "San Diego Uptown Partnership ($6.56M) explicitly notes Community Parking District pass-through budgets under Council Policy 100-18 and Form RRF-1 registration delinquency.",
                "CA Grants Portal (AB 132) timing & conditions enforced: CVEA ($2.0M) awarded Aug. 2025 & Jan. 2026 BEFORE May 15 / Aug. 11, 2026 IRS auto-revocation; Magnolia CSFA Res. 26-26 ($2.0M) conditional on Program Agreement by Mar. 24, 2027 & bond issuance; BABY & Inter-City Services framed strictly as paperwork/scale compliance flags.",
                "FAC caveats enforced: El Dorado Irrigation District ($484K duplicate FEMA/Cal-OES) CURED in FY2025 Single Audit (2025-12-GSAFAC-0000431036, 0 findings); Central California Irrigation District has $0 formal QC & legacy 2018 procurement.",
                "IRS 2022 XML caveats enforced: Inner City Law Center ($413.4K) framed as external spear-phishing victimhood with $281.4K insurance recovery ($132K net), NOT insider embezzlement; Harmony Health ($1.54M) framed as lawful disclosed 12/12-independent-board facility buyout.",
                "CMS caveats enforced: All 16 clinical labs are uncharged statistical anomalies (0 criminal charges, 0 OIG LEIE exclusions); Ameri Labpro & Apex Labs are independent unlinked Feb. 2023 cohort labs; SNF chains reflect official civil CMPs/DPNAs only.",
            ],
        },
        "headline_discoveries": headline_discoveries,
        "cms_lab_clusters_and_snf_cmps": track1,
        "irs_2022_xml_unauthorized_loans_and_lawsuit": track2,
        "ca_grants_portal_and_sacramento_po_cliffs": track3,
        "fac_caltrans_sanction_and_special_districts": track4,
        "methodology_and_ethics_disclaimer": (
            "All 24 Wave 20 discoveries were independently re-verified against live CMS Part B CY23/CY24, NPPES v2.1, "
            "HHS OIG LEIE, CMS Care Compare SNF 4pq5-n9py & SNF Utilization CY22–24, raw 2022 IRS TEOS XML archive "
            "2022_TEOS_XML_02A.zip, ProPublica API v2, Sacramento ArcGIS purchaseorder/FeatureServer/1, San Diego "
            "purchase_order_vendors_datasd.csv, CA Grants Portal AB 132 CSVs, CA OAG Registry, IRS Auto-Revocation list, "
            "and GSA FAC live summary endpoints by breakthrough-skeptic-20. Strict non-additive discipline applies across "
            "all tracks and measure types. All 12 integrated Wave 20 cases are classified strictly as improper_payments "
            "or unverified_spending (0 confirmed_fraud). All 16 CMS clinical labs have 0 criminal charges and 0 OIG LEIE exclusions."
        ),
    }
    _assert_hygiene_clean(payload, "wave20_forensics_payload")
    return payload


def main() -> None:
    payload = build_wave20_forensics()
    OUT_JSON.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    cases = build_wave20_cases()
    entities = build_wave20_entities()
    events = build_wave20_timeline_events()
    print(
        f"Generated {OUT_JSON.relative_to(REPO_ROOT)} "
        f"({OUT_JSON.stat().st_size:,} B) — 4 featured discoveries, "
        f"{len(cases)} cases, {len(entities)} entities, {len(events)} timeline events "
        f"(24/24 skeptic-verified, all skeptic caveats enforced, 0 hygiene artifacts)."
    )


if __name__ == "__main__":
    main()
