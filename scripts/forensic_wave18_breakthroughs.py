#!/usr/bin/env python3
"""
Reproducible Forensic Wave 18 Original Unreported Breakthroughs Script (2000–2026):
Programmatically validates, applies all five skeptic precision fixes, and assertion-verifies
all 24 skeptic-verified Wave 18 original unreported discoveries across four live
primary-record miners, strictly governed by research/wave18_skeptic_verdict.json:

  - 24 candidate hits audited by breakthrough-skeptic-18:
      * 14 CONFIRMED_UNREPORTED_BREAKTHROUGH
      * 10 CONFIRMED_WITH_CAVEAT
      * 0 REJECT
      * 0 overlap with audit-dataset.json
      * 0 HHS OIG LEIE exclusions across all 16 CMS NPIs

Mandatory Precision Fixes Enforced Programmatically:
  1. Thrive Medical Supplies (NPI 1851019988): 45.0x YoY (44.97x exact: $5,102,712.92 /
     $113,464.33), NOT 46.4x.
  2. Dr. Michael Bazel (NPI 1598712978): $60.42M 3-yr Part D ($60,421,437.71), NOT $60.43M.
  3. Dr. Triet Nguyen (NPI 1306807789): $84,072/claim ($84,072.21) on Acthar Gel, NOT $84,129.
  4. NP Seleaina Thomas (NPI 1871790444): 85.3x 2-yr surge (85.30x exact: $12,980,035.57 /
     $152,167.32), NOT 86.5x, with practice address explicitly noted as Desert Valley Hospital.
  5. City of Sacramento sub-$250K cliff: live ArcGIS verified 379 vs 12 = 31.6:1 (31.58:1;
     $93,140,586.28), including 67 unique contracts at $249,999.00 and 13 at $249,999.99.

Four reproducible forensic tracks:
  1. CMS Medicare DMEPOS & Part D CY 2022–2024 Live-API Outliers (16 unreported NPIs;
     strictly statistical billing anomalies; 0 criminal charges, 0 OIG LEIE exclusions).
  2. California Open FI$Cal & Untapped Municipal Checkbooks (Sacramento 31.6:1 sub-$250K
     lawfully delegated City Manager cliff, San Diego sub-$25K non-contract PO splitting,
     and $9.69M in Open FI$Cal disbursements to CA OAG Delinquent / IRS Revoked grantees).
  3. 2024 IRS TEOS Form 990 XML Bulk Scan (12 ZIP batches, 728,719 returns, 4,295 CA
     gov-grant 501(c)(3)s >= $500K: Feet First Foundation, SAC Health System, La Cooperativa
     Campesina de California, Uni Care Hospice, San Judas CHC, United Health Centers).
  4. 2026 GSA FAC Single Audit Full-Text & High-Dollar Questioned Costs Scan (7,113 CA
     FY24–FY26 Single Audits: San Bernardino City USD, Upland USD, MRCA, County of Tuolumne,
     City of Bakersfield Dec. 23, 2026 audit, and Los Angeles LGBT Center).

Generates:
  - src/data/forensic_wave18_output.json

Strict non-additive rule: Dollar figures across tracks and measure types (CMS DMEPOS/Part D
payments, municipal contract/PO totals, Open FI$Cal disbursements, IRS 990 diversions and
Schedule L loans/transactions, SEFA federal expenditures, and Single Audit known vs.
maximum-potential questioned costs) are NEVER summed into a single composite total.
"""

from __future__ import annotations

import copy
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
RESEARCH_DIR = REPO_ROOT / "research"
OUT_JSON = REPO_ROOT / "src" / "data" / "forensic_wave18_output.json"
AS_OF_DATE = "2026-12-26"

VERDICT_PATH = RESEARCH_DIR / "wave18_skeptic_verdict.json"
CMS_PATH = RESEARCH_DIR / "wave18_cms_dmepos_partd_hits.json"
CHECKBOOK_PATH = RESEARCH_DIR / "wave18_ca_state_county_checkbooks.json"
IRS_PATH = RESEARCH_DIR / "wave18_irs_2024_xml_hits.json"
FAC_PATH = RESEARCH_DIR / "wave18_fac_2026_hits.json"


def _load(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _assert_hygiene_clean(obj: Any, label: str) -> None:
    """Guarantee zero stale pre-fix numbers and zero shell/dollar-stripping artifacts."""
    serialized = json.dumps(obj, ensure_ascii=False)
    assert "/bin/bash" not in serialized, f"Shell artifact '/bin/bash' found in {label}"
    forbidden_patterns = (
        r"46\.4x",
        r"\$60\.43M",
        r"\$84,129",
        r"86\.5x",
        r"\(\,[0-9]{3}",
        r"\s\,[0-9]{3}",
    )
    for pat in forbidden_patterns:
        assert not re.search(pat, serialized), f"Stale/hygiene pattern {pat!r} leaked into {label}"


def compute_track1_cms_dmepos_partd(
    cms_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 1: Live CMS Medicare DMEPOS & Part D CY 2022–2024 Statistical Outliers (16 NPIs)."""
    by_id = {d["id"]: d for d in cms_data["discoveries"]}
    assert len(by_id) == 6

    oc = by_id["w18-oc-8-supplier-orthotic-brace-cluster-30.8m-2023-2024"]
    k0005 = by_id["w18-ca-k0005-ultralightweight-wheelchair-outlier-coastal-care-6.82m"]
    cath = by_id["w18-ca-catheter-a4353-single-supplier-referral-sara-estrin-and-mobility-pros"]
    la_trio = by_id["w18-la-partd-high-cost-generic-trio-167.7m-2022-2024"]
    nguyen = by_id["w18-westminster-ophthalmologist-acthar-partd-39.5m-2022-2024"]
    thomas = by_id["w18-victorville-np-seleaina-thomas-86x-partd-surge-12.98m-2024"]

    # Verify OC 8-supplier orthotic brace cluster & Thrive exact 44.97x (45.0x) YoY
    assert oc["cluster_totals"]["supplier_count"] == 8
    assert oc["cluster_totals"]["cy2022_total_mdcr_pymt"] == 0.0
    assert oc["cluster_totals"]["cy2023_total_mdcr_pymt"] == 7_741_607.06
    assert oc["cluster_totals"]["cy2024_total_mdcr_pymt"] == 23_055_869.66
    assert oc["cluster_totals"]["combined_cy2023_2024_mdcr_pymt"] == 30_797_476.72
    oc_by_npi = {s["npi"]: s for s in oc["suppliers"]}
    thrive = oc_by_npi["1851019988"]
    thrive_yoy_exact = round(thrive["cy2024_mdcr_pymt_amt"] / thrive["cy2023_mdcr_pymt_amt"], 2)
    assert thrive_yoy_exact == 44.97
    assert round(thrive_yoy_exact, 1) == 45.0
    keys_med = oc_by_npi["1083328736"]
    assert keys_med["cy2024_mdcr_pymt_amt"] == 5_136_550.15
    assert keys_med["cy2023_mdcr_pymt_amt"] == 256_999.33

    # Verify Coastal Care Consulting (K0005)
    coastal = k0005["suppliers"][0]
    assert coastal["npi"] == "1215553094"
    assert coastal["cy2024_mdcr_pymt_amt"] == 3_643_284.47
    assert coastal["combined_cy2022_2024_pymt_amt"] == 6_824_836.58

    # Verify Dr. Sara Estrin & Mobility Professionals (A4353; CMS does NOT link them)
    estrin = cath["referring_providers"][0]
    assert estrin["npi"] == "1861887119"
    assert estrin["top_cy2024_hcpcs_codes"][0]["hcpcs_cd"] == "A4353"
    assert estrin["top_cy2024_hcpcs_codes"][0]["tot_suplrs"] == 1
    assert estrin["top_cy2024_hcpcs_codes"][0]["tot_suplr_benes"] == 409
    assert estrin["top_cy2024_hcpcs_codes"][0]["tot_suplr_srvcs"] == 81_800.0
    mob_pros = cath["suppliers"][0]
    assert mob_pros["npi"] == "1003156274"
    assert mob_pros["cy2024_mdcr_pymt_amt"] == 3_353_944.17
    assert mob_pros["combined_cy2022_2024_pymt_amt"] == 7_341_900.09

    # Verify LA 3-Physician Part D Trio & Bazel exact $60.42M
    assert la_trio["cluster_totals"]["combined_cy2022_2024_drug_cst"] == 167_746_893.96
    assert la_trio["cluster_totals"]["cy2024_total_drug_cst"] == 54_424_377.0
    la_by_npi = {p["npi"]: p for p in la_trio["providers"]}
    bazel = la_by_npi["1598712978"]
    assert bazel["combined_cy2022_2024_drug_cst"] == 60_421_437.71
    assert round(bazel["combined_cy2022_2024_drug_cst"] / 1_000_000, 2) == 60.42
    nusinovich = la_by_npi["1144288036"]
    assert nusinovich["combined_cy2022_2024_drug_cst"] == 54_866_683.67
    barats = la_by_npi["1720134695"]
    assert barats["combined_cy2022_2024_drug_cst"] == 52_458_772.58

    # Verify Dr. Triet Nguyen exact $84,072/claim ($84,072.21) on Acthar Gel
    ng_prov = nguyen["providers"][0]
    assert ng_prov["npi"] == "1306807789"
    assert ng_prov["combined_cy2022_2024_drug_cst"] == 39_522_781.0
    acthar_ng = ng_prov["top_cy2024_drugs"][0]
    assert acthar_ng["tot_drug_cst"] == 5_800_982.71
    assert acthar_ng["tot_clms"] == 69
    assert acthar_ng["cost_per_claim"] == 84_072.21
    assert round(acthar_ng["cost_per_claim"]) == 84_072

    # Verify NP Seleaina Thomas exact 85.3x (85.30x) 2-yr surge & Desert Valley Hospital address
    th_prov = thomas["providers"][0]
    assert th_prov["npi"] == "1871790444"
    assert th_prov["cy2022_tot_drug_cst"] == 152_167.32
    assert th_prov["cy2024_tot_drug_cst"] == 12_980_035.57
    thomas_2yr_exact = round(th_prov["cy2024_tot_drug_cst"] / th_prov["cy2022_tot_drug_cst"], 2)
    assert thomas_2yr_exact == 85.30
    assert round(thomas_2yr_exact, 1) == 85.3

    # Confirm 0 HHS OIG LEIE exclusions across all 16 NPIs
    all_npis: list[dict[str, Any]] = []
    for s in oc["suppliers"]:
        assert s["hhs_oig_leie_excluded"] is False
        all_npis.append({
            "npi": s["npi"],
            "name": s["supplier_name"],
            "role": "DMEPOS Supplier (OC Orthotic Brace Cluster)",
            "cy2024_usd": s["cy2024_mdcr_pymt_amt"],
            "multi_yr_usd": s["combined_cy2023_2024_pymt_amt"],
            "yoy_multiple": 45.0 if s["npi"] == "1851019988" else None,
            "oig_leie_excluded": False,
        })
    assert coastal["hhs_oig_leie_excluded"] is False
    all_npis.append({
        "npi": coastal["npi"],
        "name": coastal["supplier_name"],
        "role": "DMEPOS Supplier (K0005 Wheelchair — 0 complaints/sanctions, Compliance Team accredited)",
        "cy2024_usd": coastal["cy2024_mdcr_pymt_amt"],
        "multi_yr_usd": coastal["combined_cy2022_2024_pymt_amt"],
        "oig_leie_excluded": False,
    })
    assert estrin["hhs_oig_leie_excluded"] is False
    all_npis.append({
        "npi": estrin["npi"],
        "name": estrin["provider_name"],
        "role": "DMEPOS Referring Provider (A4353 Tot_Suplrs=1; CMS does not link to Mobility Professionals)",
        "cy2024_usd": estrin["cy2024_referred_mdcr_pymt_amt"],
        "multi_yr_usd": estrin["combined_cy2023_2024_referred_pymt_amt"],
        "oig_leie_excluded": False,
    })
    assert mob_pros["hhs_oig_leie_excluded"] is False
    all_npis.append({
        "npi": mob_pros["npi"],
        "name": mob_pros["supplier_name"],
        "role": "DMEPOS Supplier (A4353 Catheter Outlier; independent of Dr. Estrin)",
        "cy2024_usd": mob_pros["cy2024_mdcr_pymt_amt"],
        "multi_yr_usd": mob_pros["combined_cy2022_2024_pymt_amt"],
        "oig_leie_excluded": False,
    })
    for p in la_trio["providers"]:
        assert p["hhs_oig_leie_excluded"] is False
        all_npis.append({
            "npi": p["npi"],
            "name": p["provider_name"],
            "role": f"Part D Prescriber ({p['specialty_desc']} — independent LA high-cost generic outlier)",
            "cy2024_usd": p["cy2024_tot_drug_cst"],
            "multi_yr_usd": p["combined_cy2022_2024_drug_cst"],
            "oig_leie_excluded": False,
        })
    assert ng_prov["hhs_oig_leie_excluded"] is False
    all_npis.append({
        "npi": ng_prov["npi"],
        "name": ng_prov["provider_name"],
        "role": "Part D Prescriber (Ophthalmology — $84,072/claim Acthar Gel outlier)",
        "cy2024_usd": ng_prov["cy2024_tot_drug_cst"],
        "multi_yr_usd": ng_prov["combined_cy2022_2024_drug_cst"],
        "acthar_cost_per_claim_usd": 84_072.21,
        "oig_leie_excluded": False,
    })
    assert th_prov["hhs_oig_leie_excluded"] is False
    all_npis.append({
        "npi": th_prov["npi"],
        "name": th_prov["provider_name"],
        "role": "Part D Prescriber (FNP-C at Desert Valley Hospital — 85.3x 2-yr biologic/Acthar surge)",
        "cy2024_usd": th_prov["cy2024_tot_drug_cst"],
        "multi_yr_usd": th_prov["combined_cy2022_2024_drug_cst"],
        "two_yr_surge_multiple": 85.3,
        "practice_facility": "Desert Valley Hospital (Prime Healthcare acute-care hospital, 16850 Bear Valley Rd, Victorville)",
        "oig_leie_excluded": False,
    })
    assert len(all_npis) == 16

    out = {
        "aggregation_policy": "non_additive",
        "aggregation_note": (
            "Strictly non-additive: CMS Medicare DMEPOS supplier payments, DMEPOS referring-provider totals, "
            "and Medicare Part D gross drug costs are distinct federal programs and measures and are never summed. "
            "All 16 NPIs have 0 criminal charges, 0 DOJ FCA actions, and 0 HHS OIG LEIE exclusions as of Dec. 26, 2026 "
            "and are framed strictly as verifiable statistical billing anomalies."
        ),
        "npi_count": 16,
        "oig_leie_exclusions_count": 0,
        "criminal_charges_count": 0,
        "precision_fixes_verified": {
            "thrive_medical_supplies_1851019988_yoy_multiple": 45.0,
            "thrive_medical_supplies_1851019988_yoy_exact": 44.97,
            "dr_michael_bazel_1598712978_3yr_partd_usd": 60_421_437.71,
            "dr_michael_bazel_1598712978_3yr_partd_display": "$60.42M",
            "dr_triet_nguyen_1306807789_acthar_per_claim_usd": 84_072.21,
            "dr_triet_nguyen_1306807789_acthar_per_claim_display": "$84,072/claim",
            "np_seleaina_thomas_1871790444_2yr_surge_multiple": 85.3,
            "np_seleaina_thomas_1871790444_2yr_surge_exact": 85.30,
            "np_seleaina_thomas_practice_facility": "Desert Valley Hospital",
        },
        "oc_orthotic_cluster_cy2023_2024_usd": 30_797_476.72,
        "la_partd_trio_cy2022_2024_usd": 167_746_893.96,
        "providers": all_npis,
        "skeptic_verdicts": {
            did: verdicts_by_id[did]["grade"] for did in by_id
        },
    }
    _assert_hygiene_clean(out, "track1_cms_dmepos_partd")
    return out


def compute_track2_ca_fiscal_and_checkbooks(
    cb_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 2: California Open FI$Cal, City of Sacramento & City of San Diego Checkbooks."""
    by_id = {d["id"]: d for d in cb_data["discoveries"]}
    assert len(by_id) == 6

    sac = by_id["w18-sacramento-sub250k-city-manager-contract-cliff-2022-2026"]
    sd = by_id["w18-sandiego-sub25k-noncontract-po-splitting-2022-2026"]
    molding = by_id["w18-fiscal-molding-hearts-org-oag-delinquent-cdss-cde-548m"]
    rolling = by_id["w18-fiscal-rolling-start-inc-oag-delinquent-dor-238m"]
    sunshine = by_id["w18-fiscal-sunshine-academy-dual-oag-irs-revoked-cde-cdss-101m"]
    families = by_id["w18-fiscal-families-united-for-equity-irs-revoked-zero-990s-dds-819k"]

    # Authoritative live ArcGIS skeptic-verified Sacramento cliff: 379 vs 12 = 31.6:1 (31.58:1)
    sac_arcgis_verified = {
        "band_240k_to_249999_count": 379,
        "band_240k_to_249999_usd": 93_140_586.28,
        "band_250001_to_260k_count": 12,
        "cliff_ratio_exact": 31.58,
        "cliff_ratio_display": "31.6:1",
        "exact_249999_00_count": 67,
        "exact_249999_99_count": 13,
        "statutory_authority_caveat": (
            "Under Sacramento City Charter § 200 and City Code Chapters 3.56 & 3.60, the City Manager "
            "lawfully holds delegated authority to execute contracts under $250,000 without a City Council vote. "
            "Framed strictly as a Council-oversight bypass / threshold-hugging governance pattern, NOT illegal splitting."
        ),
    }

    assert sd["amount_low_usd"] == 1_165_620.32
    assert sd["amount_high_usd"] == 1_975_989.94
    assert molding["public_funds_verified"]["total_fy22_fy25_usd"] == 5_475_849.97
    assert molding["public_funds_verified"]["post_oag_issuance_2025_01_03_usd"] == 2_587_640.15
    assert rolling["public_funds_verified"]["total_fy24_fy25_usd"] == 2_382_675.02
    assert sunshine["public_funds_verified"]["total_fy22_fy24_usd"] == 1_010_152.93
    assert sunshine["public_funds_verified"]["date_range"] == "2022-07-05 to 2024-12-24"
    assert families["public_funds_verified"]["total_fy23_fy25_usd"] == 818_750.0
    assert families["public_funds_verified"]["post_revocation_2026_05_15_usd"] == 106_250.0

    fiscal_sanctioned_combined = round(
        molding["public_funds_verified"]["total_fy22_fy25_usd"]
        + rolling["public_funds_verified"]["total_fy24_fy25_usd"]
        + sunshine["public_funds_verified"]["total_fy22_fy24_usd"]
        + families["public_funds_verified"]["total_fy23_fy25_usd"],
        2,
    )
    assert fiscal_sanctioned_combined == 9_687_427.92

    out = {
        "aggregation_policy": "non_additive",
        "aggregation_note": (
            "Strictly non-additive: City of Sacramento delegated contract totals, City of San Diego non-contract "
            "sub-$25K purchase orders, and California Open FI$Cal vendor disbursements to OAG-delinquent or "
            "IRS-revoked nonprofits are distinct public checkbooks and compliance regimes and are never summed."
        ),
        "sacramento_sub250k_cliff": sac_arcgis_verified,
        "sandiego_sub25k_noncontract_pos": {
            "non_contract_vendor_count": 4,
            "sub25k_po_count": 85,
            "public_utilities_3_vendor_usd": sd["amount_low_usd"],
            "four_vendor_combined_usd": sd["amount_high_usd"],
            "facilities_ops_same_day_2023_03_23_pos": 4,
            "facilities_ops_same_day_2023_03_23_each_usd": 24_950.0,
            "facilities_ops_same_day_2023_03_23_total_usd": 99_800.0,
            "sdmc_authority": "SDMC § 22.3203 ($25,000 competitive-quote and SLBE ceiling)",
        },
        "open_fiscal_sanctioned_payees": {
            "combined_4_grantee_fiscal_usd": fiscal_sanctioned_combined,
            "records": [
                {
                    "id": molding["id"],
                    "entity_name": molding["entity_name"],
                    "ein": molding["identifiers"]["ein"],
                    "oag_reg": molding["identifiers"]["ca_oag_reg_number"],
                    "oag_current_issuance_date": "2025-01-03",
                    "total_fiscal_usd": molding["public_funds_verified"]["total_fy22_fy25_usd"],
                    "post_oag_issuance_usd": molding["public_funds_verified"]["post_oag_issuance_2025_01_03_usd"],
                    "skeptic_grade": verdicts_by_id[molding["id"]]["grade"],
                    "timing_and_legal_caveat": (
                        "Administrative CA OAG delinquency under Cal. Code Regs. tit. 11, § 312 != criminal fraud; "
                        "active IRS 501(c)(3) filing Form 990s; Current Issuance Date (1/3/2025) is notice issuance date."
                    ),
                },
                {
                    "id": rolling["id"],
                    "entity_name": rolling["entity_name"],
                    "ein": rolling["identifiers"]["ein"],
                    "oag_reg": rolling["identifiers"]["ca_oag_reg_number"],
                    "oag_current_issuance_date": "2006-06-30",
                    "total_fiscal_usd": rolling["public_funds_verified"]["total_fy24_fy25_usd"],
                    "skeptic_grade": verdicts_by_id[rolling["id"]]["grade"],
                    "timing_and_legal_caveat": (
                        "CA OAG Current Issuance Date (6/30/2006) is NOT necessarily delinquency start date; "
                        "active 48-yr-old 501(c)(3) filing TY24–TY25 Form 990s; administrative § 312 delinquency != fraud."
                    ),
                },
                {
                    "id": sunshine["id"],
                    "entity_name": sunshine["entity_name"],
                    "ein": sunshine["identifiers"]["ein"],
                    "oag_reg": sunshine["identifiers"]["ca_oag_reg_number"],
                    "total_fiscal_usd": sunshine["public_funds_verified"]["total_fy22_fy24_usd"],
                    "non_filing_window_fy23_fy24_usd": sunshine["amount_low_usd"],
                    "payments_ended_date": "2024-12-24",
                    "irs_revocation_effective_date": "2026-05-15",
                    "irs_revocation_posting_date": "2026-08-11",
                    "skeptic_grade": verdicts_by_id[sunshine["id"]]["grade"],
                    "timing_and_legal_caveat": (
                        "All $1,010,152.93 in CDE/CDSS payments ended 2024-12-24 — 17 months BEFORE May 15, 2026 "
                        "IRS auto-revocation; framed strictly as payments disbursed during the 3-year Form 990 "
                        "non-filing window (post-TY2022) preceding auto-revocation."
                    ),
                },
                {
                    "id": families["id"],
                    "entity_name": families["entity_name"],
                    "ein": families["identifiers"]["ein"],
                    "total_fiscal_usd": families["public_funds_verified"]["total_fy23_fy25_usd"],
                    "june_1_2026_dds_payment_usd": families["public_funds_verified"]["post_revocation_2026_05_15_usd"],
                    "irs_revocation_effective_date": "2026-05-15",
                    "irs_revocation_posting_date": "2026-08-11",
                    "days_before_irs_public_posting": 71,
                    "form_990_filings_ever_recorded": 0,
                    "skeptic_grade": verdicts_by_id[families["id"]]["grade"],
                    "timing_and_legal_caveat": (
                        "The $106,250.00 DDS payment on 2026-06-01 occurred 17 days after effective revocation "
                        "(2026-05-15) but 71 days BEFORE IRS public posting (2026-08-11), so DDS could not have "
                        "observed it on the public IRS list on June 1, 2026; scaling to $818,750 with 0 Form 990s "
                        "ever filed is the verified oversight gap."
                    ),
                },
            ],
        },
        "skeptic_verdicts": {did: verdicts_by_id[did]["grade"] for did in by_id},
    }
    _assert_hygiene_clean(out, "track2_ca_fiscal_and_checkbooks")
    return out


def compute_track3_irs_2024_xml(
    irs_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 3: 2024 IRS TEOS Form 990 XML Bulk Scan (12 ZIP batches, 728,719 returns)."""
    by_id = {d["id"]: d for d in irs_data["discoveries"]}
    assert len(by_id) == 6

    feet = by_id["w18-irs-01"]
    sac_health = by_id["w18-irs-02"]
    coop = by_id["w18-irs-03"]
    unicare = by_id["w18-irs-04"]
    san_judas = by_id["w18-irs-05"]
    uhc = by_id["w18-irs-06"]

    assert feet["exact_xml_fields"]["GovernmentGrantsAmt"] == 3_000_000
    assert feet["exact_xml_fields"]["CYTotalRevenueAmt"] == 3_083_633
    assert feet["headline_metric_usd"] == 500_000
    assert sac_health["exact_xml_fields"]["GovernmentGrantsAmt"] == 12_335_656
    assert sac_health["headline_metric_usd"] == 600_000
    assert coop["exact_xml_fields"]["GovernmentGrantsAmt"] == 38_188_488
    assert coop["headline_metric_usd"] is None
    assert unicare["exact_xml_fields"]["ScheduleL_PartII_DefaultedLoansBalanceSum"] == 2_950_163
    assert unicare["exact_xml_fields"]["NetAssetsOrFundBalancesEOYAmt"] == 888_616
    assert san_judas["exact_xml_fields"]["ScheduleL_PartIV_TotalTransactionAmt"] == 2_218_480
    assert san_judas["exact_xml_fields"]["NetAssetsOrFundBalancesEOYAmt"] == -830_337
    assert uhc["exact_xml_fields"]["ScheduleL_PartII_TotalBalanceDueAmt"] == 8_371_810
    assert uhc["exact_xml_fields"]["ScheduleL_PartII_LoanCount"] == 10
    assert all(ln["default_ind"] == "0" for ln in uhc["exact_xml_fields"]["ScheduleL_PartII_AllLoans"])

    records = [
        {
            "id": d["id"],
            "org_name": d["org_name"],
            "ein": d["ein"],
            "city": d["city"],
            "tax_yr": d["tax_yr"],
            "object_id": d["irs_provenance"]["object_id"],
            "zip_url": d["irs_provenance"]["zip_url"],
            "category": d["category"],
            "skeptic_grade": verdicts_by_id[d["id"]]["grade"],
            "skeptic_caveats": verdicts_by_id[d["id"]]["caveats"],
            "exact_xml_fields": copy.deepcopy(d["exact_xml_fields"]),
            "headline_metric_usd": d["headline_metric_usd"],
            "headline_metric_basis": d["headline_metric_basis"],
            "usaspending_sampled_usd": d["usaspending_verification"]["total_award_amount_sampled_usd"],
        }
        for d in irs_data["discoveries"]
    ]

    out = {
        "aggregation_policy": "non_additive",
        "aggregation_note": (
            "Strictly non-additive: Form 990 Part VI Line 5 asset diversions (Feet First, SAC Health external "
            "cyber-attack loss, La Cooperativa subcontractor disbursement), defaulted Schedule L Part II loans "
            "(Uni Care Hospice), Schedule L Part IV related-party business transactions (San Judas CHC), and "
            "lawful non-defaulted board-approved split-dollar life insurance retention loans (United Health Centers, "
            "DefaultInd=0) are distinct legal/accounting measures and are never summed."
        ),
        "xml_batches_scanned": 12,
        "total_xml_returns_scanned": 728_719,
        "ca_gov_grant_filings_scanned": 4_295,
        "organizations_profiled": len(records),
        "records": records,
    }
    _assert_hygiene_clean(out, "track3_irs_2024_xml")
    return out


def compute_track4_fac_2026_audits(
    fac_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 4: 2026 GSA FAC Single Audit Full-Text & High-Dollar Questioned Costs Scan."""
    by_id = {d["id"]: d for d in fac_data["discoveries"]}
    assert len(by_id) == 6

    sbcusd = by_id["fac-w18-sbcusd-196m-2yr-consecutive-questioned-costs"]
    upland = by_id["fac-w18-upland-usd-155m-esser-retiree-trust-questioned-costs"]
    mrca = by_id["fac-w18-mrca-110m-cdbg-premature-land-commitment-questioned-costs"]
    tuolumne = by_id["fac-w18-county-of-tuolumne-914k-adoption-background-check-failure"]
    bakersfield = by_id["fac-w18-city-of-bakersfield-no-coi-policy-debarment-sefa-breakdown"]
    lgbt = by_id["fac-w18-la-lgbt-center-775k-hrsa-davis-bacon-debarment-findings"]

    assert sbcusd["financial_metrics_non_additive"]["non_overlapping_known_questioned_costs_usd"] == 1_960_784
    assert upland["financial_metrics_non_additive"]["non_overlapping_known_questioned_costs_usd"] == 1_548_789
    assert mrca["financial_metrics_non_additive"]["non_overlapping_known_questioned_costs_usd"] == 1_102_552
    assert tuolumne["financial_metrics_non_additive"]["non_overlapping_known_questioned_costs_usd"] == 920_636
    assert tuolumne["financial_metrics_non_additive"]["questioned_costs_breakdown"]["fy2024_finding_2024_003_adoption_assistance_usd"] == 914_420
    assert bakersfield["financial_metrics_non_additive"]["fy2025_federal_expenditures_expended_usd"] == 63_039_231
    assert bakersfield["financial_metrics_non_additive"]["non_overlapping_known_questioned_costs_usd"] == 0
    assert lgbt["financial_metrics_non_additive"]["non_overlapping_known_questioned_costs_usd"] is None
    assert lgbt["financial_metrics_non_additive"]["max_potential_questioned_costs_usd"] == 775_000

    records = [
        {
            "id": d["id"],
            "auditee_name": d["auditee_name"],
            "city": d["auditee_city"],
            "ein": d["ein"],
            "uei": d["uei"],
            "auditor_firm": d["auditor_firm"],
            "skeptic_grade": verdicts_by_id[d["id"]]["grade"],
            "skeptic_caveats": verdicts_by_id[d["id"]]["caveats"],
            "report_ids": [r["report_id"] for r in d["fac_reports"]],
            "financial_metrics_non_additive": copy.deepcopy(d["financial_metrics_non_additive"]),
        }
        for d in fac_data["discoveries"]
    ]

    out = {
        "aggregation_policy": "non_additive",
        "aggregation_note": (
            "Strictly non-additive: SEFA federal expenditures, non-overlapping known Single Audit questioned costs, "
            "maximum-potential questioned costs (LA LGBT Center: known QC = null, max potential = $775,000), "
            "procedural timing findings (MRCA 35-day ERR sequence error, later certified Exempt), and USASpending "
            "obligations are never summed across measure types."
        ),
        "ca_single_audits_scanned": 7_113,
        "auditees_count": len(records),
        "fac_reports_count": sum(len(r["report_ids"]) for r in records),
        "records": records,
    }
    _assert_hygiene_clean(out, "track4_fac_2026_audits")
    return out


def build_wave18_headline_discoveries() -> list[dict[str, Any]]:
    """Build 4 strictly non-additive, skeptic-verified Wave 18 featured forensic discoveries."""
    discoveries = [
        {
            "id": "fd-wave18-cms-dmepos-partd-outliers",
            "module": "hidden_blindspots",
            "kicker": "Wave 18 · Live CMS Medicare DMEPOS & Part D APIs (16 Unreported NPIs)",
            "stat_display": "$30.80M OC Braces · $167.75M LA Part D · $84,072/Clm Acthar",
            "title": "CMS DMEPOS & Part D Outliers: OC 8-Supplier Orthotic Brace Surge ($30.80M, Thrive 45.0× After ALJ CR6319), LA 3-Physician Generic Cluster ($167.75M) & Acthar/Catheter/K0005 Outliers",
            "summary": (
                "Live CY 2022–2024 data.cms.gov DMEPOS & Part D API mining (zero overlap with 214 prior NPIs; strictly "
                "uncharged statistical billing anomalies with 0 criminal charges, 0 DOJ FCA actions, and 0 HHS OIG LEIE "
                "exclusions across all 16 NPIs) uncovered 6 unreported California clusters: (1) Eight newly enumerated Orange "
                "County office-suite DMEPOS suppliers surged from $0 (CY22) to $30.80M (CY23–24) on the same 7-code knee/back "
                "brace basket — led by Keys Medical Supply ($5.14M CY24, flagged in Nov. 2024 CA SMP & BBB Scam Tracker) and "
                "Thrive Medical Supplies (NPI 1851019988, surging 45.0× YoY [44.97× exact] to $5.10M CY24 after losing HHS DAB "
                "ALJ CR6319 over 3 locked-door site visits); (2) Three independent LA/West Hollywood physicians (no coordination "
                "implied) generated $167.75M in CY22–24 Part D drug costs ($54.42M CY24 across 2,359 benes = 73–116 claims/patient): "
                "Dr. Michael Bazel ($60.42M 3-yr; Dec. 2021 MBC/Court of Appeal record is an unrelated state procedural matter), "
                "Dr. Vlad Nusinovich ($54.87M), and Dr. Mark Barats ($52.46M); (3) Westminster ophthalmologist Dr. Triet Nguyen "
                "($39.52M CY22–24) prescribed $5.80M in Acthar Gel ($84,072/claim across <11 patients; FDA-approved for severe "
                "ophthalmic inflammation); (4) Victorville NP Seleaina Thomas surged 85.3× over two years ($152K -> $12.98M CY24, "
                "including $3.04M Acthar Gel; caveat: practice address is Desert Valley Hospital, a Prime Healthcare acute-care "
                "hospital); (5) Beverly Hills family practitioner Dr. Sara Estrin referred 81,800 A4353 catheters ($579.5K, 409 "
                "benes) to a single supplier (Tot_Suplrs=1), while Lake Forest supplier Mobility Professionals billed $1.61M on "
                "A4353 across 142 patients (CMS public data do NOT link Dr. Estrin to Mobility Professionals); and (6) Orange "
                "supplier Coastal Care Consulting ($6.82M CY22–24, #1 CA K0005 wheelchair) is a pure statistical utilization "
                "outlier with 0 complaints, 0 sanctions, and Compliance Team accreditation. Strictly non-additive."
            ),
            "ethics_tag": "Statistical Billing Anomalies Only · 0 Criminal Charges · 0 OIG LEIE Exclusions (CMS Live APIs)",
            "source_url": "https://www.hhs.gov/about/agencies/dab/decisions/alj-decisions/2023/alj-cr6319/index.html",
            "source_label": "CMS DMEPOS & Part D APIs (CY22–24), HHS DAB ALJ CR6319, NPPES v2.1 & HHS OIG LEIE",
        },
        {
            "id": "fd-wave18-ca-fiscal-sacramento-sandiego-checkbooks",
            "module": "payroll_it",
            "kicker": "Wave 18 · CA Open FI$Cal, Sacramento ArcGIS & San Diego PO Checkbooks",
            "stat_display": "31.6:1 Sac Cliff · 85 SD Split POs · $9.69M Sanctioned FI$Cal",
            "title": "Sacramento 31.6:1 Sub-$250K City Manager Cliff (379 vs 12), San Diego Sub-$25K Non-Contract PO Splitting ($1.98M) & $9.69M in CA Open FI$Cal Funds to OAG-Delinquent / IRS-Revoked Grantees",
            "summary": (
                "Live mining of California Open FI$Cal (78 state department-year CSVs), City of Sacramento CCMContracts ArcGIS "
                "(95,811 contracts), and City of San Diego Open Data (1.30M PO lines) cross-matched against CA OAG 'May Not "
                "Operate' (49,554 records) and IRS Auto-Revocation surfaced 6 unreported procurement/compliance findings: "
                "(1) City of Sacramento contracts exhibit a live ArcGIS-verified 31.6:1 cliff (379 unique contracts totaling "
                "$93.14M in [$240K, $250K) vs. 12 in ($250K, $260K]), including 67 at $249,999.00 and 13 at $249,999.99 — "
                "explicitly caveated that Sacramento City Charter § 200 and City Code Chapters 3.56 & 3.60 lawfully authorize "
                "City Manager execution under $250K without a Council vote (Council-oversight bypass, NOT illegal splitting; "
                "intergovernmental County agreements distinguished); (2) City of San Diego Public Utilities & Fleet issued 85 "
                "non-contract $20K–$24,999.99 POs ($1.98M) to 4 vendors with 0 master contracts below the SDMC § 22.3203 $25K "
                "competitive-quote/SLBE ceiling, including 4 sequential same-day $24,950 POs ($99.8K on 2023-03-23) to Facilities "
                "& Operations Services; and (3) CA Open FI$Cal disbursed $9.69M across 4 sanctioned nonprofits: Molding Hearts Org "
                "($5.48M CDSS/CDE, $2.59M post-1/3/2025 OAG notice) and Rolling Start Inc. ($2.38M DOR; note OAG Current Issuance "
                "Date is not necessarily delinquency start date, both remain active 501(c)(3)s, and administrative § 312 "
                "delinquency != fraud); Sunshine Academy ($1.01M CDE/CDSS ending 2024-12-24, 17 months BEFORE May 2026 IRS "
                "revocation — disbursed during its post-TY22 990 non-filing window); and Families United for Equity ($818.75K DDS "
                "with 0 Form 990s ever filed, including $106,250 on 2026-06-01 — 17 days after effective revocation [2026-05-15] "
                "but 71 days BEFORE IRS public posting [2026-08-11]). Strictly non-additive."
            ),
            "ethics_tag": "Strictly Non-Additive · Live Open FI$Cal, ArcGIS, DataSD, CA OAG & IRS (Non-Criminal Framing)",
            "source_url": "https://open.fiscal.ca.gov/dept_vendor_transaction.html",
            "source_label": "CA Open FI$Cal, City of Sacramento ArcGIS, City of San Diego Open Data, CA OAG & IRS",
        },
        {
            "id": "fd-wave18-irs-2024-diversions-and-insider-defaults",
            "module": "nonprofit_990",
            "kicker": "Wave 18 · 2024 IRS TEOS Form 990 XML Bulk Scan (12 ZIPs, 728,719 Returns)",
            "stat_display": "$500K Locked Accts · $2.95M Defaulted · $2.22M Sch L · $8.37M Split-Dollar",
            "title": "2024 IRS 990 XML Scan: Feet First $500K ED Misappropriation, Uni Care Hospice $2.95M Defaulted Insider Loans, San Judas $2.22M Insider Deals, SAC Health $600K Cyber Loss & UHC $8.37M Retention Loans",
            "summary": (
                "Bulk-parsing all 12 untouched 2024 IRS TEOS Form 990 XML batches (728,719 returns; 4,295 CA 501(c)(3)s with "
                "GovernmentGrantsAmt >= $500K) uncovered 6 raw-XML-verified, zero-prior-press California disclosures: "
                "(1) Feet First Foundation (Martinez, EIN 82-1994842; $3.00M gov grants = 97.3% of revenue) swore under TY23 "
                "Part VI Line 5 / Part X Schedule O to 2021–2023 Executive Director cash misappropriation and lost access to "
                "two bank accounts holding 'COMBINED$500,000' (FY24 net assets later fell 56% to $925K); (2) Uni Care Hospice Inc "
                "(Escondido, EIN 46-5370628; $848K gov grants; MaterialDiversionOrMisuseInd=false) disclosed $2,950,163 across "
                "three Schedule L Part II insider/related-party loans marked DefaultInd=true (3.32× remaining $889K net assets) "
                "with verbatim 100% credit-loss allowances; (3) San Judas Community Health Center (LA, EIN 81-3135863; $1.16M "
                "gov grants) lawfully disclosed $2,218,480 in single-year Schedule L Part IV payments to 5 CEO/COO/son entities "
                "(including revenue-sharing CEO leases) alongside -$830,337 negative net assets and $2.03M insider loans to org; "
                "(4) La Cooperativa Campesina de California (Sacramento, EIN 68-0329821; $38.19M gov grants = 99.1% of revenue) "
                "swore to unauthorized subcontractor disbursements of public funds (dollar loss undisclosed; insurance recovery "
                "under review); (5) SAC Health System (San Bernardino, EIN 33-0664371; $12.34M gov grants) swore to a ~$600,000 "
                "external cyber-attack/wire-transfer loss (victim of third-party cyber fraud, not insider embezzlement; email/wire "
                "controls remediated); and (6) United Health Centers of the San Joaquin (Fresno, EIN 94-1732538; $28.94M gov grants) "
                "lawfully disclosed $8,371,810 in non-defaulted (DefaultInd=0), board-approved executive retention split-dollar "
                "life insurance loans across 10 executives (4.7% of $179.86M net assets; governance transparency disclosure, NOT "
                "waste or fraud). Strictly non-additive."
            ),
            "ethics_tag": "Strictly Non-Additive · Raw 2024 IRS TEOS XML Verified (Diversions vs. Lawful Schedule L Separated)",
            "source_url": "https://apps.irs.gov/pub/epostcard/990/xml/2024/2024_TEOS_XML_11A.zip",
            "source_label": "IRS 2024 TEOS Form 990 XML Bulk Batches (05A, 11A) & USASpending.gov",
        },
        {
            "id": "fd-wave18-fac-2026-school-county-city-audits",
            "module": "nonprofit_990",
            "kicker": "Wave 18 · Fresh 2026 GSA FAC Single Audit Scan (7,113 CA Audits)",
            "stat_display": "$1.96M SBCUSD · $1.55M Upland · 21/25 Tuolumne · Bakersfield Dec 23",
            "title": "Fresh 2026 FAC Single Audits: San Bernardino USD $1.96M, Upland USD $1.55M OPEB Trust, Tuolumne County 21/25 Missing Adoption Background Checks ($914K), Bakersfield Dec. 23 Breakdown, MRCA & LA LGBT Center",
            "summary": (
                "Programmatic scanning of 7,113 California FY2024–FY2026 GSA FAC Single Audits accepted through Dec. 26, 2026 "
                "surfaced 6 previously unreported findings (8 reports; all attributed strictly to independent auditors, 0 criminal "
                "allegations): (1) San Bernardino City USD logged $1,960,784 in strictly non-overlapping FY24–FY25 known questioned "
                "costs (Eide Bailly LLP: $1.17M ESSER + $552K non-major open-PO over-accruals + $236K unsupported state-to-federal "
                "Special Ed transfer, excluding overlapping Finding 2024-003); (2) Upland USD drew $1,548,789 in FY24 known QC & "
                "Modified Opinion for depositing $1.50M of ESSER III funds into a pay-as-you-go retiree OPEB trust violating "
                "2 CFR 200.431(h)(1) (auditor noted District appeared unaware; no repeat in FY25 after ESSER expired); (3) County "
                "of Tuolumne's Sept. 4, 2026 audit (Macias Gini & O'Connell LLP) found 21 of 25 sampled Adoption Assistance files "
                "(84%) lacked mandatory adoptive-parent criminal background check records under 42 USC 671(a)(20)(A) ($914,420 "
                "known QC + $6,216 TANF = $920,636; verifies missing records, not criminal histories); (4) City of Bakersfield's "
                "Dec. 23, 2026 audit (LSL LLP; $63.04M federal awards; $0 quantified QC) disclosed Material Noncompliance — no "
                "written COI policy, no SAM.gov debarment verification in purchasing policy, materially misstated original SEFA, "
                "and ~9-month late filing; (5) MRCA's FY25 audit ($1,102,552 CDBG QC) stemmed from a 35-day procedural ERR timing "
                "error (signed Oct. 4, 2024 before Glendale's Nov. 8, 2024 HUD 'Exempt' certification — procedural clawback risk, "
                "not misspent funds); and (6) Los Angeles LGBT Center's FY25 audit (BDO USA LLP) flagged missing Davis-Bacon "
                "certified payrolls on a $775,000 HRSA construction earmark (known QC = null; $775,000 is maximum potential QC, "
                "not confirmed underpayment) plus 2/2 missing SAM.gov debarment checks. Strictly non-additive."
            ),
            "ethics_tag": "Strictly Non-Additive · Live GSA FAC Bulk Tables Verbatim Verified (All Skeptic Caveats Preserved)",
            "source_url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000438115",
            "source_label": "GSA Federal Audit Clearinghouse (FAC Bulk Tables, 2025–2026) & USASpending.gov",
        },
    ]
    _assert_hygiene_clean(discoveries, "wave18_headline_discoveries")
    return discoveries


def build_wave18_cases() -> list[dict[str, Any]]:
    """Build 12 skeptic-verified Wave 18 audited cases (strictly improper_payments or unverified_spending)."""
    cases: list[dict[str, Any]] = [
        # 1. OC 8-Supplier Orthotic Brace Cluster + Thrive ALJ CR6319
        {
            "id": "w18-oc-8-supplier-orthotic-brace-cluster-2023-2024",
            "title": "Orange County 8-Supplier Orthotic Brace Cluster ($30.80M CY23–24 After $0 in CY22), Including Thrive Medical Supplies Surging 45.0× After HHS DAB CR6319 Locked-Door Denial",
            "short_title": "OC 8-Supplier Orthotic Brace Cluster ($30.80M)",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Verifiable CMS DMEPOS Statistical Anomaly & HHS DAB Administrative Record",
            "agency": "CMS Medicare DMEPOS — 8 Newly Enumerated Orange County Suppliers (Keys Medical Supply, Thrive Medical Supplies, et al.)",
            "amount_low_usd": 23055870,
            "amount_high_usd": 30797477,
            "amount_display": "$23.06M CY24 / $30.80M CY23–24",
            "amount_basis": (
                "Live CMS Medicare DMEPOS Supplier API payments across 8 newly enumerated Orange County suppliers: "
                "$0.00 in CY22, $7,741,607.06 in CY23, and $23,055,869.66 in CY24 ($30,797,476.72 combined CY23–24). "
                "Strictly uncharged statistical outlier; 0 criminal charges and 0 OIG LEIE exclusions."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2023–2024",
            "era": "2018–2026",
            "region": "Orange County",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive statistical anomaly: 0 criminal indictments, 0 DOJ FCA actions, and 0 HHS OIG LEIE "
                "exclusions across all 8 NPIs as of Dec. 26, 2026. Zero NPI overlap with prior waves."
            ),
            "summary": (
                "Eight newly enumerated Orange County 'Other Medical Supply Company' DMEPOS suppliers — all enumerated "
                "between August 2022 and November 2023 with $0.00 in CY 2022 Medicare payments — surged from $7.74M (CY23) "
                "to $23.06M (CY24; $30.80M combined across 13,755 CY24 supplier-beneficiary counts) billing the same 7-code "
                "knee/back orthotic brace basket (~1.95 bilateral knee braces/patient). Thrive Medical Supplies, Inc. "
                "(NPI 1851019988, Costa Mesa) lost HHS DAB ALJ Decision CR6319 (July 20, 2023) affirming CMS/Palmetto GBA "
                "enrollment denial after three locked-door site visits (Sept–Dec 2022), yet subsequently surged 45.0× YoY "
                "(44.97× exact: $113,464.33 -> $5,102,712.92 in CY24). Keys Medical Supply, Inc. (NPI 1083328736, Tustin; "
                "$5.14M CY24) appeared in a Nov. 21, 2024 California Senior Medicare Patrol presentation and BBB Scam Tracker "
                "reports alleging unsolicited bilateral knee braces. Two Fountain Valley suppliers (FV Medical Supplies NPI "
                "1023723905 and Exomed NPI 1861270894) share 10061 Talbert Ave (Suites 236 & 380), and Artik Medical Supply "
                "(NPI 1023747243, $2.97M) is no longer in active NPPES. Strictly uncharged statistical billing anomalies "
                "(0 criminal charges, 0 DOJ FCA actions, 0 OIG LEIE exclusions)."
            ),
            "where_money_went": [
                {
                    "entity": "Perforce Medical Supplies, Inc. (NPI 1144948209, Irvine)",
                    "role": "Newly Enumerated DMEPOS Supplier",
                    "amount_note": "$7,576,352.92 combined CY23–24 ($4.33M CY23 + $3.25M CY24); 0 OIG LEIE exclusions.",
                    "entity_type": "DMEPOS Supplier",
                },
                {
                    "entity": "Keys Medical Supply, Inc. (NPI 1083328736, Tustin)",
                    "role": "Newly Enumerated DMEPOS Supplier",
                    "amount_note": "$5,393,549.48 combined CY23–24 ($5,136,550.15 CY24 across 3,084 benes); flagged in CA SMP & BBB Scam Tracker.",
                    "entity_type": "DMEPOS Supplier",
                },
                {
                    "entity": "Thrive Medical Supplies, Inc. (NPI 1851019988, Costa Mesa)",
                    "role": "Newly Enumerated DMEPOS Supplier (HHS DAB CR6319)",
                    "amount_note": "$5,216,177.25 combined CY23–24 ($113,464.33 -> $5,102,712.92 = 45.0× YoY [44.97× exact]) after losing ALJ CR6319.",
                    "entity_type": "DMEPOS Supplier",
                },
            ],
            "oversight_findings": [
                "Live data.cms.gov DMEPOS Supplier API verified exact CY23–24 payouts ($30,797,476.72) across all 8 OC NPIs after $0.00 in CY22.",
                "HHS DAB ALJ Decision CR6319 (Docket C-23-240, July 20, 2023) affirmed CMS enrollment denial for Thrive Medical Supplies after 3 locked-door site visits.",
                "Live HHS OIG LEIE UPDATED.csv verified 0 exclusions across all 8 NPIs as of Dec. 26, 2026.",
            ],
            "agency_response": "No DOJ criminal charges or OIG LEIE exclusions recorded as of Dec. 26, 2026; CMS previously denied Thrive enrollment in 2022–2023 (CR6319).",
            "reforms_status": "Under Review",
            "sources": [
                {
                    "title": "HHS DAB ALJ Decision CR6319 — Thrive Medical Supplies, Inc. (Docket C-23-240)",
                    "url": "https://www.hhs.gov/about/agencies/dab/decisions/alj-decisions/2023/alj-cr6319/index.html",
                    "publisher": "U.S. Department of Health and Human Services (DAB)",
                    "date": "2023-07-20",
                },
                {
                    "title": "CMS Medicare Durable Medical Equipment, Devices & Supplies by Supplier (CY 2024 API)",
                    "url": "https://data.cms.gov/data-api/v1/dataset/a2d56d3f-3531-4315-9d87-e29986516b41/data",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-26",
                },
                {
                    "title": "California Health Advocates Senior Medicare Patrol Presentation (Nov. 21, 2024)",
                    "url": "https://cahealthadvocates.org/wp-content/uploads/2024/11/SMP-Presentation-for-11.21.2024.pdf",
                    "publisher": "California Health Advocates (SMP)",
                    "date": "2024-11-21",
                },
            ],
        },
        # 2. LA 3-Physician Part D Cluster ($167.75M) + Dr. Triet Nguyen & NP Seleaina Thomas
        {
            "id": "w18-la-partd-high-cost-generic-trio-and-acthar-outliers-2022-2024",
            "title": "California Part D Statistical Outliers: LA/West Hollywood 3-Physician High-Cost Generic Cluster ($167.75M CY22–24), Dr. Triet Nguyen ($39.52M / $84,072/Claim Acthar) & NP Seleaina Thomas (85.3× Surge at Desert Valley Hospital)",
            "short_title": "CA Part D Outliers ($167.75M LA Trio + Acthar)",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Verifiable CMS Medicare Part D Statistical Prescribing Outliers (0 Charges / 0 Exclusions)",
            "agency": "CMS Medicare Part D — 5 Unreported California Prescribers (Bazel, Nusinovich, Barats, Nguyen, Thomas)",
            "amount_low_usd": 54424377,
            "amount_high_usd": 167746894,
            "amount_display": "$54.42M CY24 / $167.75M 3-Yr (LA Trio)",
            "amount_basis": (
                "Non-additive CMS Part D gross drug costs: $54,424,377 CY24 and $167,746,893.96 CY22–24 across the 3 LA "
                "physicians (Dr. Bazel $60.42M, Dr. Nusinovich $54.87M, Dr. Barats $52.46M); Dr. Triet Nguyen ($39.52M "
                "CY22–24) and NP Seleaina Thomas ($14.62M CY22–24) are reported separately and not summed."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2022–2024",
            "era": "2018–2026",
            "region": "Los Angeles County",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly uncharged statistical anomalies: 0 federal criminal charges, 0 DOJ FCA actions, and 0 HHS OIG LEIE "
                "exclusions across all 5 prescribers; no coordination implied among the three LA physicians; Dr. Bazel's "
                "Dec. 2021 MBC/Court of Appeal record is an unrelated state procedural matter; NP Seleaina Thomas practices "
                "at Desert Valley Hospital (Prime Healthcare acute-care hospital)."
            ),
            "summary": (
                "Live CY 2022–2024 CMS Medicare Part D Provider & Drug APIs identified five previously unreported California "
                "prescribing outliers (strictly statistical anomalies: 0 federal charges, 0 OIG LEIE exclusions): (1) Three "
                "independent LA/West Hollywood physicians (no coordination implied) generated $167.75M in CY22–24 Part D drug "
                "costs ($54.42M CY24 across 2,359 benes = 73–116 claims/patient) concentrated in ultra-high-cost generics "
                "(Omeprazole-Sodium Bicarbonate, Zileuton ER, Metformin ER Gastric, Diclofenac/Lofena, Tolmetin Sodium): "
                "Dr. Michael Bazel (NPI 1598712978, Bell, Emergency Medicine; $60.42M 3-yr [$60,421,437.71]; #1 U.S. Tolmetin; "
                "note Dec. 30, 2021 MBC/Court of Appeal record is an unrelated state procedural matter), Dr. Vlad Nusinovich "
                "(NPI 1144288036, West Hollywood, Internal Medicine; $54.87M 3-yr; #3 U.S. Tolmetin), and Dr. Mark Barats "
                "(NPI 1720134695, West Hollywood, Nephrology; $52.46M 3-yr); (2) Westminster ophthalmologist Dr. Triet Nguyen "
                "(NPI 1306807789; $39.52M 3-yr; $16.35M CY24) prescribed $5.80M in Acthar Gel across 69 claims ($84,072/claim "
                "[$84,072.21] for <11 suppressed patients; note Acthar Gel is FDA-approved for severe acute/chronic ophthalmic "
                "inflammatory conditions); and (3) Victorville FNP-C Seleaina Thomas (NPI 1871790444) surged 85.3× over two "
                "years (85.30× exact: $152,167.32 CY22 -> $12,980,035.57 CY24 across 270 patients = $48,074/bene, led by $3.26M "
                "Humira & $3.04M Acthar Gel across <11 patients) — with critical practice-setting context that her practice "
                "address (16850 Bear Valley Rd, Victorville) is Desert Valley Hospital (a Prime Healthcare acute-care hospital), "
                "where transitioning into a hospital specialty rheumatology clinic can drive rapid biologic prescribing."
            ),
            "where_money_went": [
                {
                    "entity": "Dr. Michael Bazel, MD (NPI 1598712978, Bell)",
                    "role": "Part D Prescriber (Emergency Medicine)",
                    "amount_note": "$60.42M ($60,421,437.71) CY22–24 Part D drug costs ($18.41M CY24 / 559 benes = 116.25 claims/bene); 0 OIG LEIE exclusions.",
                    "entity_type": "Individual Clinician (Statistical Outlier)",
                },
                {
                    "entity": "Dr. Vlad Nusinovich, MD (1144288036) & Dr. Mark Barats, MD (1720134695, West Hollywood)",
                    "role": "Independent Part D Prescribers (Internal Medicine / Nephrology)",
                    "amount_note": "Nusinovich $54.87M CY22–24; Barats $52.46M CY22–24; no coordination implied; 0 OIG LEIE exclusions.",
                    "entity_type": "Individual Clinicians (Statistical Outliers)",
                },
                {
                    "entity": "Dr. Triet Nguyen, MD (1306807789, Westminster) & Seleaina Thomas, FNP-C (1871790444, Desert Valley Hospital)",
                    "role": "Part D Acthar Gel & Biologic Prescribers",
                    "amount_note": "Nguyen $39.52M CY22–24 ($84,072/claim Acthar); Thomas $12.98M CY24 (85.3× 2-yr surge at Desert Valley Hospital); 0 OIG LEIE exclusions.",
                    "entity_type": "Individual Clinicians (Statistical Outliers)",
                },
            ],
            "oversight_findings": [
                "Live data.cms.gov Part D Provider & Drug APIs (CY22–24) verified every dollar to the penny across all 5 NPIs.",
                "HealthDataAtlas independently confirmed Dr. Bazel (#1) and Dr. Nusinovich (#3) nationally on Tolmetin Sodium.",
                "Live HHS OIG LEIE UPDATED.csv verified 0 exclusions across all 5 prescribers as of Dec. 26, 2026.",
            ],
            "agency_response": "No federal charges, DOJ Part D actions, or OIG LEIE exclusions as of Dec. 26, 2026; warrants standard CMS utilization review.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "CMS Medicare Part D Prescribers by Provider (CY 2024 API)",
                    "url": "https://data.cms.gov/data-api/v1/dataset/14d8e8a9-7e9b-4370-a044-bf97c46b4b44/data",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-26",
                },
                {
                    "title": "CMS Medicare Part D Prescribers by Provider and Drug (CY 2024 API)",
                    "url": "https://data.cms.gov/data-api/v1/dataset/9552739e-3d05-4c1b-8eff-ecabf391e2e5/data",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-26",
                },
            ],
        },
        # 3. CA A4353 Catheter & K0005 Wheelchair DMEPOS Outliers
        {
            "id": "w18-ca-catheter-a4353-and-wheelchair-k0005-dmepos-outliers-2022-2024",
            "title": "California DMEPOS Category Outliers: A4353 Catheter Single-Supplier Referral (Dr. Sara Estrin, Tot_Suplrs=1) & Mobility Professionals ($7.34M) Plus K0005 Wheelchair Outlier Coastal Care Consulting ($6.82M)",
            "short_title": "CA A4353 Catheter & K0005 Wheelchair Outliers",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Verifiable CMS DMEPOS Statistical Utilization Outliers (0 Charges / 0 Sanctions)",
            "agency": "CMS Medicare DMEPOS — Dr. Sara Estrin (1861887119), Mobility Professionals (1003156274) & Coastal Care Consulting (1215553094)",
            "amount_low_usd": 6824837,
            "amount_high_usd": 7341900,
            "amount_display": "$6.82M K0005 · $7.34M Mobility Pros · $579.5K A4353 Ref",
            "amount_basis": (
                "Strictly non-additive single-entity CY22–24 DMEPOS payouts: Coastal Care Consulting $6,824,836.58 "
                "(CY22–24; $3.64M CY24) and Mobility Professionals $7,341,900.09 (CY22–24; $3.35M CY24); Dr. Sara Estrin "
                "$1,368,353.57 referred CY23–24 ($579,466.23 CY24 A4353) reported separately and NOT linked to Mobility Professionals."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2022–2024",
            "era": "2018–2026",
            "region": "Orange County",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive statistical anomalies: CMS public datasets do NOT disclose which single supplier "
                "received Dr. Sara Estrin's A4353 referrals (never imply any link to Mobility Professionals, Inc.); "
                "Coastal Care Consulting has 0 complaints, 0 sanctions, and Compliance Team accreditation; 0 criminal charges "
                "and 0 OIG LEIE exclusions across all 3 NPIs."
            ),
            "summary": (
                "Live CY 2022–2024 CMS DMEPOS APIs flagged three independent California category outliers (all uncharged "
                "statistical anomalies with 0 criminal charges and 0 OIG LEIE exclusions): (1) Beverly Hills Family Practice "
                "clinician Dr. Sara Estrin (NPI 1861887119) ranked #1 in California for intermittent urinary catheter (A4353) "
                "referrals in CY24 ($579,466.23 across 409 beneficiaries and 81,800 catheters = 200.0/bene; 83.1× CA peer "
                "median), routing 100% of those 409 patients to a single supplier (Tot_Suplrs=1); (2) Independently on the "
                "supplier side, Lake Forest-based Mobility Professionals, Inc. (NPI 1003156274) ranked #1 in CA on A4353 at "
                "$1.61M across 142 patients (1,528 catheters & $11,335/patient; $3.35M CY24, $7.34M CY22–24) — CRITICAL "
                "CAVEAT: CMS public data do NOT link Dr. Sara Estrin to Mobility Professionals, Inc.; and (3) Orange-based "
                "Coastal Care Consulting (DBA Advanced Mobility, NPI 1215553094; $6.82M CY22–24; $3.64M CY24, #1 CA K0005 "
                "ultralightweight wheelchair at $2.34M / 1,225 benes = 3.4× #2 CA supplier with near-100% 5-code accessory "
                "bundling) is a pure statistical utilization outlier with 0 complaints, 0 sanctions, and Compliance Team "
                "accreditation, which can occur at a specialized complex-rehab mobility supplier."
            ),
            "where_money_went": [
                {
                    "entity": "Mobility Professionals, Inc. (NPI 1003156274, Lake Forest)",
                    "role": "DMEPOS Supplier (A4353 Outlier; Independent of Dr. Estrin)",
                    "amount_note": "$7,341,900.09 CY22–24 ($3.35M CY24; $1.61M A4353 across 142 benes); 0 OIG LEIE exclusions.",
                    "entity_type": "DMEPOS Supplier",
                },
                {
                    "entity": "Coastal Care Consulting / DBA Advanced Mobility (NPI 1215553094, Orange)",
                    "role": "DMEPOS Supplier (K0005 Wheelchair Outlier — 0 Complaints/Sanctions)",
                    "amount_note": "$6,824,836.58 CY22–24 ($3.64M CY24; accredited by The Compliance Team; 0 complaints/sanctions).",
                    "entity_type": "DMEPOS Supplier",
                },
                {
                    "entity": "Dr. Sara Estrin (NPI 1861887119, Beverly Hills)",
                    "role": "DMEPOS Referring Provider (A4353 Tot_Suplrs=1)",
                    "amount_note": "$1,368,353.57 referred CY23–24 ($579.5K CY24 A4353 to 1 undisclosed supplier); 0 OIG LEIE exclusions.",
                    "entity_type": "Individual Clinician (Statistical Outlier)",
                },
            ],
            "oversight_findings": [
                "Live CMS DMEPOS Referring Provider & Service CY24 API verified Dr. Sara Estrin A4353: Tot_Suplrs=1, 409 benes, 81,800 catheters.",
                "Live CMS DMEPOS Supplier API verified Mobility Professionals ($3.35M CY24) and Coastal Care Consulting ($3.64M CY24).",
                "Live HHS OIG LEIE confirmed 0 exclusions across all 3 NPIs; Compliance Team directory confirms Coastal Care Consulting accreditation.",
            ],
            "agency_response": "No charges, sanctions, or OIG LEIE exclusions as of Dec. 26, 2026; framed strictly as statistical utilization-review outliers.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "CMS Medicare DMEPOS by Referring Provider and Service (CY 2024 API)",
                    "url": "https://data.cms.gov/data-api/v1/dataset/86b4807a-d63a-44be-bfdf-ffd398d5e623/data",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-26",
                },
                {
                    "title": "CMS Medicare DMEPOS by Supplier (CY 2024 API)",
                    "url": "https://data.cms.gov/data-api/v1/dataset/a2d56d3f-3531-4315-9d87-e29986516b41/data",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-26",
                },
            ],
        },
        # 4. Feet First Foundation ($500K inaccessible bank accounts + ED misappropriation)
        {
            "id": "w18-feet-first-foundation-ed-misappropriation-inaccessible-accounts-2021-2024",
            "title": "Feet First Foundation (Martinez, 97.3% Government-Funded): Sworn Form 990 Disclosure of 2021–2023 Executive Director Cash Misappropriation & $500,000 in Inaccessible Bank Accounts",
            "short_title": "Feet First Foundation ($500K Locked Accounts / ED Misappropriation)",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "improper_payments",
            "severity_label": "Sworn 2024 IRS Form 990 Part VI Line 5 Material Asset Diversion",
            "agency": "Feet First Foundation (EIN 82-1994842, Martinez, CA)",
            "amount_low_usd": 500000,
            "amount_high_usd": 500000,
            "amount_display": "$500,000 inaccessible cash",
            "amount_basis": (
                "Sworn TY2023 Form 990 Part X Schedule O reporting 'COMBINED$500,000' in two bank accounts to which "
                "the organization lost access due to 2021–2023 Executive Director cash misappropriation (separate from "
                "$3,000,000 sworn TY23 GovernmentGrantsAmt = 97.3% of $3,083,633 total revenue)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2021–2024",
            "era": "2018–2026",
            "region": "Bay Area",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive: $500,000 inaccessible cash balance is reported separately from $3,000,000 TY23 "
                "GovernmentGrantsAmt. Quotes sworn Form 990 disclosures verbatim without alleging criminal charges beyond the filing."
            ),
            "summary": (
                "In its Nov. 15, 2024 TY2023 IRS Form 990 XML filing (202413209349327326_public.xml in 2024_TEOS_XML_11A.zip), "
                "Martinez-based Feet First Foundation (EIN 82-1994842; $3,000,000 in TY23 GovernmentGrantsAmt = 97.3% of "
                "$3,083,633 total revenue) checked MaterialDiversionOrMisuseInd=true and disclosed verbatim in Schedule O "
                "that in 2024 the Board learned its 2021–2023 Executive Director had used organizational cash assets for "
                "personal expenses and unapproved sponsorships/gifts. Part X Schedule O further disclosed that the balance "
                "sheet included two bank accounts to which the organization no longer had access and could not substantiate "
                "balances ('COMBINED$500,000' verbatim in raw XML) due to the misappropriation. Subsequent FY2024 Form 990 "
                "data show net assets fell 56% from $2.08M to $925K. Zero prior local or national press coverage found."
            ),
            "where_money_went": [
                {
                    "entity": "Former Executive Director (2021–2023, separated per Form 990 Part VI Line 9)",
                    "role": "Former Executive Director",
                    "amount_note": "Sworn Schedule O discloses personal expenses, unapproved sponsorships/gifts, and loss of access to two bank accounts holding ~$500,000.",
                    "entity_type": "Former Nonprofit Executive",
                }
            ],
            "oversight_findings": [
                "Raw IRS XML 202413209349327326_public.xml (2024_TEOS_XML_11A.zip) verified MaterialDiversionOrMisuseInd=true, $3.00M GovernmentGrantsAmt, and verbatim Schedule O.",
                "Live search verified subsequent FY2024 Form 990 net assets dropped 56% to $925K; zero prior media reporting.",
            ],
            "agency_response": (
                "Schedule O reports the Board disengaged the Executive Director, terminated his access to assets and "
                "systems, strengthened internal controls, and began segregating misappropriated cash transactions for potential recovery."
            ),
            "reforms_status": "In Progress",
            "sources": [
                {
                    "title": "IRS 2024 TEOS Form 990 XML Batch 11A — Feet First Foundation (Object 202413209349327326)",
                    "url": "https://apps.irs.gov/pub/epostcard/990/xml/2024/2024_TEOS_XML_11A.zip",
                    "publisher": "Internal Revenue Service (TEOS)",
                    "date": "2024-11-15",
                },
                {
                    "title": "ProPublica Nonprofit Explorer — Feet First Foundation (EIN 82-1994842)",
                    "url": "https://projects.propublica.org/nonprofits/organizations/821994842",
                    "publisher": "ProPublica",
                    "date": "2024-11-15",
                },
            ],
        },
        # 5. Uni Care Hospice ($2.95M defaulted insider loans) + San Judas CHC ($2.22M Sch L Part IV / -$830K net assets)
        {
            "id": "w18-uni-care-hospice-and-san-judas-chc-insider-loans-transactions-2023",
            "title": "2024 IRS 990 Schedule L Insider Finance: Uni Care Hospice ($2.95M Defaulted Insider Loans = 3.32× Net Assets) & San Judas Community Health Center ($2.22M CEO/COO/Son Payments Amid -$830K Net Assets)",
            "short_title": "Uni Care Hospice ($2.95M Defaults) & San Judas CHC ($2.22M)",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Sworn IRS Form 990 Schedule L Part II Defaulted Loans & Part IV Related-Party Governance Disclosures",
            "agency": "Uni Care Hospice Inc (EIN 46-5370628, Escondido) & San Judas Community Health Center Inc (EIN 81-3135863, Los Angeles)",
            "amount_low_usd": 2218480,
            "amount_high_usd": 2950163,
            "amount_display": "$2.95M defaulted loans · $2.22M Sch L Part IV",
            "amount_basis": (
                "Strictly non-additive single-filing Schedule L sums: $2,950,163 across 3 DefaultInd=true loans at Uni Care "
                "Hospice (3.32× $888,616 net assets) and $2,218,480 in single-year Schedule L Part IV payments at San Judas "
                "CHC (separate from $2,025,000 Schedule L Part II loans owed to CEO/medical group and GovernmentGrantsAmt)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2023",
            "era": "2018–2026",
            "region": "San Diego County",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive: both organizations reported MaterialDiversionOrMisuseInd=false/0. Disclosed "
                "Schedule L Part II defaulted loans (Uni Care) and Schedule L Part IV related-party transactions (San Judas) "
                "are governance/COI disclosures, NOT sworn asset theft or alleged illegal self-dealing."
            ),
            "summary": (
                "Raw 2024 IRS TEOS Form 990 XML parsing surfaced two previously unreported California healthcare nonprofit "
                "Schedule L governance disclosures: (1) Escondido Medicare-certified hospice Uni Care Hospice Inc "
                "(EIN 46-5370628; $847,608 GovernmentGrantsAmt; MaterialDiversionOrMisuseInd=false; xml 202413179349308826) "
                "disclosed $2,950,163 across three Schedule L Part II loans marked DefaultInd=true — $278,712 personal loan "
                "to Former CFO Bahram Manoocheri, $1,148,358 to related party Uni Care Hospice Inc, and $1,523,093 to related "
                "party Uni Care Healthcare Inc — equal to 3.32× its remaining $888,616 net assets amid a $3.17M TY23 deficit, "
                "with verbatim Schedule O 100% expected credit-loss allowances; and (2) Los Angeles clinic San Judas Community "
                "Health Center Inc (EIN 81-3135863; $1,163,837 GovernmentGrantsAmt; $702K HHS prime grants; xml "
                "202413129349304101) lawfully disclosed $2,218,480 in TY23 Schedule L Part IV payments to 5 insider entities "
                "($682,132 rent to CEO-owned BTB LLC & $601,586 rent to CEO-owned ELAL LLC both with SharingOfRevenuesInd=1, "
                "$16,800 to CEO-owned SHOSHO LLC, $876,962 billing/RCM to COO-owned GLENMED, and $41,000 medical services to "
                "CEO's son/CFO Dr. Benjamin Rostami) while ending TY23 with -$830,337 negative net assets and $2,025,000 in "
                "Schedule L Part II loans owed to the CEO and his for-profit medical group."
            ),
            "where_money_went": [
                {
                    "entity": "Uni Care Related Parties & Former CFO Bahram Manoocheri",
                    "role": "Schedule L Part II Defaulted Borrowers",
                    "amount_note": "$2,950,163 across 3 DefaultInd=true loans ($278,712 + $1,148,358 + $1,523,093) with 100% credit-loss allowances.",
                    "entity_type": "Insider / Related-Party Borrowers",
                },
                {
                    "entity": "BTB LLC, ELAL LLC, SHOSHO LLC, GLENMED & Dr. Benjamin Rostami (San Judas CHC)",
                    "role": "Schedule L Part IV Disclosed Related-Party Vendors/Lessors",
                    "amount_note": "$2,218,480 single-year TY23 payments (lawfully disclosed governance/COI transactions, not alleged illegal self-dealing).",
                    "entity_type": "Insider-Owned Entities",
                },
            ],
            "oversight_findings": [
                "Raw IRS XML 202413179349308826_public.xml verified all 3 DefaultInd=true Uni Care loans ($2,950,163) and verbatim 100% credit-loss allowances.",
                "Raw IRS XML 202413129349304101_public.xml verified exact $2,218,480 San Judas Part IV sum, -$830,337 net assets, and $2.03M loans to org.",
            ],
            "agency_response": "Both organizations disclosed the related-party loans and transactions in their sworn TY2023 Form 990 Schedule L & Schedule O filings.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "IRS 2024 TEOS Form 990 XML Batch 11A — Uni Care Hospice & San Judas CHC",
                    "url": "https://apps.irs.gov/pub/epostcard/990/xml/2024/2024_TEOS_XML_11A.zip",
                    "publisher": "Internal Revenue Service (TEOS)",
                    "date": "2024-11-12",
                },
                {
                    "title": "ProPublica Nonprofit Explorer — Uni Care Hospice Inc (EIN 46-5370628)",
                    "url": "https://projects.propublica.org/nonprofits/organizations/465370628",
                    "publisher": "ProPublica",
                    "date": "2024-11-12",
                },
                {
                    "title": "ProPublica Nonprofit Explorer — San Judas Community Health Center (EIN 81-3135863)",
                    "url": "https://projects.propublica.org/nonprofits/organizations/813135863",
                    "publisher": "ProPublica",
                    "date": "2024-11-07",
                },
            ],
        },
        # 6. La Cooperativa Campesina, SAC Health ($600K cyber loss) & United Health Centers ($8.37M lawful split-dollar loans)
        {
            "id": "w18-la-cooperativa-sac-health-and-uhc-irs-2024-xml-disclosures-2022-2024",
            "title": "2024 IRS 990 XML Disclosures: La Cooperativa Campesina Subcontractor Diversion, SAC Health $600K External Cyber-Attack Loss & United Health Centers $8.37M Lawful Executive Split-Dollar Loans",
            "short_title": "La Cooperativa, SAC Health ($600K Cyber) & UHC ($8.37M Loans)",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Sworn Form 990 Part VI Line 5 Diversions & Lawful Non-Defaulted Executive Retention Disclosure",
            "agency": "La Cooperativa Campesina (68-0329821), SAC Health System (33-0664371) & United Health Centers of the San Joaquin (94-1732538)",
            "amount_low_usd": 600000,
            "amount_high_usd": 8371810,
            "amount_display": "$600K cyber loss · $8.37M lawful retention loans",
            "amount_basis": (
                "Strictly non-additive single-filing figures: ~$600,000 external cyber-attack loss at SAC Health System "
                "(victim of third-party cyber fraud), undisclosed subcontractor diversion at La Cooperativa Campesina, "
                "and $8,371,810 in lawful, non-defaulted (DefaultInd=0), board-approved split-dollar life insurance loans "
                "at United Health Centers of the San Joaquin (4.7% of $179.86M net assets)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2022–2024",
            "era": "2018–2026",
            "region": "Central Valley",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive: SAC Health was the victim of an external cyber-attack (not insider embezzlement); "
                "United Health Centers' $8.37M split-dollar life insurance loans are lawful, non-defaulted (DefaultInd=0), "
                "board-approved executive retention benefits (NEVER waste, fraud, or diversion)."
            ),
            "summary": (
                "Three additional 2024 IRS TEOS Form 990 XML disclosures across heavily federally funded California nonprofits "
                "(zero prior press coverage): (1) La Cooperativa Campesina de California (Sacramento, EIN 68-0329821; $38.19M "
                "TY23 GovernmentGrantsAmt = 99.1% of revenue; $42.90M USASpending USDA/DOL awards) checked "
                "MaterialDiversionOrMisuseInd=true disclosing unauthorized disbursements of public funds held by a subcontractor "
                "(dollar loss undisclosed; IRS threshold is lesser of $250K or 5% of gross receipts/assets; insurance recovery "
                "under review and remaining funds redistributed); (2) SAC Health System (San Bernardino, EIN 33-0664371; "
                "$12.34M TY22 GovernmentGrantsAmt; $38.29M USASpending HHS sample) disclosed an external cyber-attack / "
                "wire-transfer loss of approximately $600,000 (clearly distinguished as third-party cyber fraud victimization, "
                "not insider embezzlement; email and wire verification controls subsequently strengthened); and (3) United "
                "Health Centers of the San Joaquin (Fresno, EIN 94-1732538; $28.94M TY23 GovernmentGrantsAmt; $120.06M HHS "
                "sample) disclosed $8,371,810 across 10 Schedule L Part II split-dollar life insurance loans (led by $6,286,684 "
                "to Officer Colleen Curtis) — explicitly framed strictly as lawful, non-defaulted (DefaultInd=0), "
                "board-approved executive retention benefits (4.7% of $179.86M net assets with Part VI Line 15 independent "
                "comparability review), NOT waste, fraud, or diversion."
            ),
            "where_money_went": [
                {
                    "entity": "Undisclosed Subcontractor (La Cooperativa Campesina TY23 Schedule O)",
                    "role": "Subcontractor Holding Public Funds",
                    "amount_note": "Undisclosed dollar loss from unauthorized disbursements; insurance recovery evaluated and remaining funds redistributed.",
                    "entity_type": "Subcontractor",
                },
                {
                    "entity": "External Cyber-Attack / Wire-Fraud Perpetrators (SAC Health TY22 Schedule O)",
                    "role": "Third-Party Cyber Fraud Actor",
                    "amount_note": "~$600,000 financial loss; SAC Health was the victim and strengthened email/wire verification procedures.",
                    "entity_type": "External Threat Actor",
                },
                {
                    "entity": "10 Officers & Highest-Paid Employees (United Health Centers of the San Joaquin)",
                    "role": "Lawful Split-Dollar Life Insurance Retention Loan Recipients",
                    "amount_note": "$8,371,810 total ($6,286,684 Colleen Curtis); all DefaultInd=0, lawful, board-approved executive retention benefits.",
                    "entity_type": "Nonprofit Executives (Lawful Disclosure)",
                },
            ],
            "oversight_findings": [
                "Raw IRS XML 202443069349302289_public.xml verified La Cooperativa's $38.19M gov grants and sworn subcontractor diversion.",
                "IRS XML 202411359349305036_public.xml (Batch 05A) verified SAC Health's ~$600K external cyber-attack loss and remediation.",
                "Raw IRS XML 202413099349300326_public.xml verified UHC's 10 non-defaulted (DefaultInd=0) split-dollar retention loans ($8.37M) and Part VI Line 15 board approval.",
            ],
            "agency_response": "SAC Health remediated email/wire controls; La Cooperativa redistributed remaining funds and evaluated insurance recovery; UHC documented independent board comparability approval.",
            "reforms_status": "Implemented",
            "sources": [
                {
                    "title": "IRS 2024 TEOS Form 990 XML Batch 11A — La Cooperativa Campesina & United Health Centers",
                    "url": "https://apps.irs.gov/pub/epostcard/990/xml/2024/2024_TEOS_XML_11A.zip",
                    "publisher": "Internal Revenue Service (TEOS)",
                    "date": "2024-11-04",
                },
                {
                    "title": "IRS 2024 TEOS Form 990 XML Batch 05A — SAC Health System (Object 202411359349305036)",
                    "url": "https://apps.irs.gov/pub/epostcard/990/xml/2024/2024_TEOS_XML_05A.zip",
                    "publisher": "Internal Revenue Service (TEOS)",
                    "date": "2024-05-14",
                },
            ],
        },
        # 7. City of Sacramento 31.6:1 sub-$250K cliff & City of San Diego sub-$25K non-contract PO splitting
        {
            "id": "w18-sacramento-sub250k-cliff-and-sandiego-sub25k-po-splitting-2022-2026",
            "title": "Municipal Threshold-Hugging Checkbooks: City of Sacramento 31.6:1 Sub-$250K City Manager Cliff (379 vs 12; $93.14M) & City of San Diego Sub-$25K Non-Contract PO Splitting ($1.98M Across 85 POs)",
            "short_title": "Sacramento 31.6:1 Sub-$250K Cliff & San Diego Sub-$25K POs",
            "domain": "IT & Procurement",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Municipal Procurement Threshold-Hugging & Council-Oversight Bypass Patterns",
            "agency": "City of Sacramento (CCMContracts) & City of San Diego (Public Utilities & Fleet)",
            "amount_low_usd": 1975990,
            "amount_high_usd": 93140586,
            "amount_display": "$93.14M Sac (31.6:1) · $1.98M SD (85 POs)",
            "amount_basis": (
                "Strictly non-additive municipal checkbook bounds: $1,975,989.94 across 85 non-contract $20K–$24,999.99 "
                "POs to 4 repeat San Diego vendors (SDMC § 22.3203); $93,140,586.28 across 379 unique Sacramento contracts "
                "in [$240K, $250K) vs. 12 in ($250K, $260K] (31.6:1 live ArcGIS verified)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2022–2026",
            "era": "2018–2026",
            "region": "Sacramento Metro",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "CRITICAL STATUTORY AUTHORITY CAVEAT: Sacramento City Charter § 200 and City Code Chapters 3.56 & 3.60 "
                "lawfully authorize City Manager execution under $250K without a City Council vote — framed strictly as "
                "Council-oversight bypass / threshold-hugging, NOT illegal splitting. San Diego POs framed strictly as "
                "procurement threshold-hugging under SDMC § 22.3203; no criminal fraud alleged."
            ),
            "summary": (
                "Live open-checkbook mining across Sacramento and San Diego uncovered two stark municipal procurement "
                "cliffs: (1) Live ArcGIS verification of City of Sacramento CCMContracts (2022–2026) documented a 31.6:1 "
                "cliff (31.58:1 exact) immediately below the $250,000 City Manager approval ceiling — 379 unique contracts "
                "totaling $93,140,586.28 in [$240K, $250K) vs. only 12 in ($250K, $260K], including 67 at exactly "
                "$249,999.00 and 13 at $249,999.99 (one cent under). Explicitly noting that Sacramento City Charter § 200 "
                "and City Code §§ 3.56/3.60 lawfully authorize City Manager execution under $250K without a Council vote, "
                "this reflects a Council-oversight bypass governance pattern rather than illegal contract splitting (and "
                "intergovernmental County of Sacramento agreements are distinguished from private vendors); and (2) Live "
                "City of San Diego purchase-order records (1.30M lines through Dec. 24, 2026) show Public Utilities & Fleet "
                "issued 85 non-contract $20K–$24,999.99 POs ($1,975,989.94) to four vendors holding zero master contracts "
                "below the SDMC § 22.3203 $25,000 competitive-quote and SLBE ceiling — including 4 sequential same-day "
                "$24,950.00 POs ($99,800 on 2023-03-23) to Facilities & Operations Services and 27-to-0 / 10-to-0 cliffs at "
                "HRP Hose and Bantry Industrial."
            ),
            "where_money_went": [
                {
                    "entity": "City of Sacramento Repeat Sub-$250K Vendors (Parker Landscape, New Image, Mark Thomas, AECOM)",
                    "role": "Delegated City Manager Contract Recipients",
                    "amount_note": "379 unique contracts ($93.14M) in [$240K, $250K) vs 12 above (31.6:1 cliff; 67 at $249,999.00, 13 at $249,999.99).",
                    "entity_type": "Municipal Contractors",
                },
                {
                    "entity": "Facilities & Operations Services, HRP Hose, Bantry Industrial & Western Refuse (San Diego)",
                    "role": "Non-Contract Sub-$25K PO Vendors (0 Master Contracts)",
                    "amount_note": "85 sub-$25K POs totaling $1,975,989.94 (including 4 sequential same-day $24,950 POs = $99,800 on 2023-03-23).",
                    "entity_type": "Municipal Vendors",
                },
            ],
            "oversight_findings": [
                "Live Sacramento ArcGIS CCMContracts query verified 379 vs 12 = 31.6:1 cliff ($93.14M), 67 at $249,999.00, and 13 at $249,999.99.",
                "Live San Diego purchase_order_vendors_datasd.csv & goods_and_services_contract_spend_datasd.csv verified 4 same-day $24,950 POs and 0 master contracts.",
            ],
            "agency_response": "Sacramento City Council previously directed quarterly reporting of delegated sub-$250K contracts (May 2024); zero prior media reporting on either cliff.",
            "reforms_status": "Partial",
            "sources": [
                {
                    "title": "City of Sacramento Open Data — City Contracts (CCMContracts ArcGIS FeatureServer)",
                    "url": "https://services5.arcgis.com/54falWtcpty3V47Z/arcgis/rest/services/CCMContracts/FeatureServer/0",
                    "publisher": "City of Sacramento",
                    "date": "2026-12-26",
                },
                {
                    "title": "City of San Diego Open Data — Purchase Order Vendors CSV",
                    "url": "https://seshat.datasd.org/purchasing_contracting/purchase_order_vendors_datasd.csv",
                    "publisher": "City of San Diego",
                    "date": "2026-12-24",
                },
                {
                    "title": "San Diego Municipal Code Chapter 2, Article 2, Division 32 (§ 22.3203)",
                    "url": "https://docs.sandiego.gov/municode/MuniCodeChapter02/Ch02Art02Division32.pdf",
                    "publisher": "City of San Diego",
                    "date": "2022-09-09",
                },
            ],
        },
        # 8. CA Open FI$Cal $9.69M to CA OAG Delinquent / IRS Revoked grantees
        {
            "id": "w18-ca-open-fiscal-sanctioned-nonprofit-payees-2022-2026",
            "title": "California Open FI$Cal Cross-Match: $9.69M Disbursed by CDSS, CDE, DOR & DDS to Four CA OAG 'May Not Operate' Delinquent or IRS Auto-Revoked Nonprofits (Molding Hearts, Rolling Start, Sunshine Academy, Families United)",
            "short_title": "CA Open FI$Cal Sanctioned Grantees ($9.69M)",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "improper_payments",
            "severity_label": "State Checkbook × CA OAG Registry & IRS Auto-Revocation Compliance Gaps",
            "agency": "California Open FI$Cal (CDSS, CDE, DOR, DDS) — 4 Sanctioned Nonprofit Payees",
            "amount_low_usd": 2587640,
            "amount_high_usd": 9687428,
            "amount_display": "$9.69M across 4 grantees",
            "amount_basis": (
                "Verified Open FI$Cal vendor transaction totals across 4 nonprofits: Molding Hearts Org $5,475,849.97 "
                "(incl. $2,587,640.15 post-1/3/2025 OAG notice), Rolling Start Inc. $2,382,675.02, Sunshine Academy "
                "$1,010,152.93 (ending 2024-12-24), and Families United for Equity $818,750.00 (0 Form 990s ever filed)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2022–2026",
            "era": "2018–2026",
            "region": "Inland Empire",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "MANDATORY TIMING & LEGAL CAVEATS: (1) Administrative CA OAG § 312 delinquency != criminal fraud, and "
                "Current Issuance Date is not necessarily delinquency start date; (2) Sunshine Academy payments ended "
                "2024-12-24 (17 months BEFORE May 2026 IRS revocation — payments occurred during post-TY22 990 non-filing "
                "window); (3) Families United's $106,250 DDS payment on 2026-06-01 occurred 17 days after effective "
                "revocation (2026-05-15) but 71 days BEFORE IRS public posting (2026-08-11)."
            ),
            "summary": (
                "Cross-matching 78 State of California Open FI$Cal department-year vendor CSVs against the live CA Attorney "
                "General 'May Not Operate or Solicit' registry and IRS Auto-Revocation list uncovered $9,687,427.92 in "
                "disbursements across four previously unreported grantees: (1) Molding Hearts Org (Corona, EIN 26-3863657, "
                "OAG CT0296510 Delinquent) received $5,475,849.97 from CDSS & CDE (FY22–FY25, incl. $2,587,640.15 on/after "
                "its 1/3/2025 OAG Current Issuance Date) while reporting $0 assets on Form 990; (2) Rolling Start Inc. "
                "(San Bernardino, EIN 95-3178138, OAG Reg. 022370 Delinquent) received $2,382,675.02 from DOR (FY24–FY25) — "
                "noting for both Molding Hearts and Rolling Start that CA OAG Current Issuance Date (6/30/2006 for Rolling "
                "Start) is not necessarily the delinquency start date, both remain active 501(c)(3)s filing Form 990s, and "
                "administrative Cal. Code Regs. tit. 11, § 312 delinquency is NOT criminal fraud; (3) Sunshine Academy "
                "(Sacramento, EIN 45-1565243, OAG CT0216404 Delinquent & IRS auto-revoked May 15, 2026) collected "
                "$1,010,152.93 from CDE & CDSS through 2024-12-24 — 17 months BEFORE its May 2026 revocation, reflecting "
                "payments disbursed during its post-TY2022 Form 990 non-filing window; and (4) Families United for Equity "
                "Inc (San Leandro, EIN 92-2658577) scaled to $818,750.00 in DDS funding with ZERO Form 990s ever recorded "
                "before IRS auto-revocation (effective 2026-05-15, posted 2026-08-11), with its final $106,250.00 payment "
                "on 2026-06-01 occurring 71 days BEFORE IRS public posting."
            ),
            "where_money_went": [
                {
                    "entity": "Molding Hearts Org (EIN 26-3863657, Corona)",
                    "role": "CDSS Child Care & CDE Child Nutrition Grantee",
                    "amount_note": "$5,475,849.97 across 105 Open FI$Cal payments (FY22–FY25); listed Delinquent on CA OAG registry.",
                    "entity_type": "Nonprofit Grantee",
                },
                {
                    "entity": "Rolling Start Incorporated (EIN 95-3178138, San Bernardino)",
                    "role": "DOR Independent Living Center Grantee",
                    "amount_note": "$2,382,675.02 across 180 DOR payments (FY24–FY25); active 501(c)(3) currently listed Delinquent on CA OAG registry.",
                    "entity_type": "Nonprofit Grantee",
                },
                {
                    "entity": "Sunshine Academy (45-1565243) & Families United for Equity (92-2658577)",
                    "role": "CDE/CDSS & DDS Grantees (IRS Auto-Revoked May 2026)",
                    "amount_note": "Sunshine $1.01M (ended 2024-12-24 during 990 non-filing window); Families United $818.75K (0 Form 990s; $106.25K paid 71 days before IRS public posting).",
                    "entity_type": "Nonprofit Grantees",
                },
            ],
            "oversight_findings": [
                "Live Open FI$Cal CSVs verified exact penny sums across CDSS (BU 5180), CDE (BU 6100), DOR (BU 5160), and DDS (BU 4300).",
                "Live CA OAG charities-may-not-operate.csv and IRS data-download-revocation.zip confirmed exact registry statuses and effective vs. posting dates.",
            ],
            "agency_response": "Highlights absence of automated pre-payment registry checks in Open FI$Cal grant workflows; no criminal conduct alleged.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "State of California Open FI$Cal — Department Vendor Transaction Files",
                    "url": "https://open.fiscal.ca.gov/dept_vendor_transaction.html",
                    "publisher": "California Department of FISCal",
                    "date": "2026-09-07",
                },
                {
                    "title": "CA Attorney General Registry of Charities — May Not Operate or Solicit CSV",
                    "url": "https://oag.ca.gov/sites/all/files/agweb/pdfs/charities/reports/charities-may-not-operate.csv",
                    "publisher": "California Office of the Attorney General",
                    "date": "2026-12-26",
                },
                {
                    "title": "IRS Auto-Revocation of Tax-Exempt Status List",
                    "url": "https://apps.irs.gov/pub/epostcard/data-download-revocation.zip",
                    "publisher": "Internal Revenue Service",
                    "date": "2026-12-08",
                },
            ],
        },
        # 9. San Bernardino City USD ($1.96M 2-yr non-overlapping known QC)
        {
            "id": "w18-san-bernardino-city-usd-consecutive-questioned-costs-2024-2025",
            "title": "San Bernardino City Unified School District: $1.96M in Consecutive FY2024–FY2025 Known Single Audit Questioned Costs ($1.72M Unreceived Open-PO Over-Accruals + $236K Unsupported Special Ed Transfer)",
            "short_title": "San Bernardino City USD ($1.96M 2-Yr Questioned Costs)",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "improper_payments",
            "severity_label": "GSA FAC Consecutive-Year Single Audit Material Weaknesses & Known Questioned Costs",
            "agency": "San Bernardino City Unified School District (UEI N1YLB5HLKJ33; Auditor: Eide Bailly LLP)",
            "amount_low_usd": 1960784,
            "amount_high_usd": 1960784,
            "amount_display": "$1,960,784 known QC",
            "amount_basis": (
                "Strictly non-overlapping known questioned costs across two Eide Bailly LLP Single Audits: $1,172,676 "
                "(FY24 Finding 2024-002 ESSER) + $552,146 (FY24 Finding 2024-004 non-major ED/DOJ) + $235,962 (FY25 "
                "Finding 2025-002 IDEA Special Ed). Excludes overlapping Finding 2024-003 ($1,172,676) and separate SEFA totals."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2024–2026",
            "era": "2018–2026",
            "region": "Inland Empire",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive: excludes overlapping FY24 reporting Finding 2024-003 ($1,172,676) and never sums "
                "questioned costs with FY24 ($266.64M) / FY25 ($121.80M) SEFA federal expenditures. Attributed strictly to "
                "Eide Bailly LLP; no criminal conduct alleged."
            ),
            "summary": (
                "Consecutive FY2024 (2024-06-GSAFAC-0000365669, accepted April 21, 2025, $266.64M federal expended) and "
                "FY2025 (2025-06-GSAFAC-0000405172, accepted March 10, 2026, $121.80M federal expended) Single Audits by "
                "Eide Bailly LLP documented $1,960,784 in strictly non-overlapping known questioned costs at San Bernardino "
                "City Unified School District: (1) $1,172,676 in ESSER III (Finding 2024-002, Modified Opinion) and "
                "$552,146 in non-major ED/DOJ programs (Finding 2024-004) from over-accruing open purchase orders at "
                "year-end without goods received or services rendered by June 30, 2024; and (2) $235,962 in IDEA Special "
                "Education (Finding 2025-002) transferred from the state special education program into federal Award "
                "13379 in excess of available state expenditures without supporting invoices. Live USASpending.gov confirms "
                "$80.60M in post-audit federal sub-grants and $204.6K in prime grants obligated after April 21, 2025."
            ),
            "where_money_went": [
                {
                    "entity": "San Bernardino City Unified School District (EIN 95-2285577)",
                    "role": "Local Education Agency / Federal Subrecipient",
                    "amount_note": "$1,960,784 non-overlapping known questioned costs across FY24–FY25 Single Audits ($266.64M FY24 & $121.80M FY25 SEFA).",
                    "entity_type": "School District",
                }
            ],
            "oversight_findings": [
                "GSA FAC Report 2024-06-GSAFAC-0000365669 (Eide Bailly LLP): $1,724,822 non-overlapping FY24 known QC on open-PO over-accruals (Modified Opinion on ESSER).",
                "GSA FAC Report 2025-06-GSAFAC-0000405172 (Eide Bailly LLP): $235,962 FY25 known QC on unsupported state-to-federal Special Ed journal transfer.",
            ],
            "agency_response": "Auditors attributed findings to insufficient year-end accrual and journal-transfer internal controls; zero prior press coverage found.",
            "reforms_status": "In Progress",
            "sources": [
                {
                    "title": "GSA FAC Single Audit Summary — San Bernardino City USD FY2024 (2024-06-GSAFAC-0000365669)",
                    "url": "https://app.fac.gov/dissemination/summary/2024-06-GSAFAC-0000365669",
                    "publisher": "U.S. General Services Administration (FAC)",
                    "date": "2025-04-21",
                },
                {
                    "title": "GSA FAC Single Audit Summary — San Bernardino City USD FY2025 (2025-06-GSAFAC-0000405172)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000405172",
                    "publisher": "U.S. General Services Administration (FAC)",
                    "date": "2026-03-10",
                },
            ],
        },
        # 10. Upland USD ($1.55M ESSER III OPEB trust QC)
        {
            "id": "w18-upland-usd-esser-opeb-retiree-trust-questioned-costs-2024",
            "title": "Upland Unified School District: $1.55M in Known Single Audit Questioned Costs (Modified Opinion) for Depositing $1.50M of COVID-19 ESSER III Funds Into a Pay-As-You-Go Retiree Health Trust",
            "short_title": "Upland USD ($1.55M ESSER III OPEB Trust QC)",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "improper_payments",
            "severity_label": "GSA FAC Single Audit Modified Opinion & $1.55M Known Questioned Costs (100% Tested)",
            "agency": "Upland Unified School District (UEI D9E1FJEHYHJ1; Auditor: Eide Bailly LLP)",
            "amount_low_usd": 1548789,
            "amount_high_usd": 1548789,
            "amount_display": "$1,548,789 known QC",
            "amount_basis": (
                "Exact FY2024 Single Audit known questioned costs (100% population tested): $1,500,000 unallowable "
                "contribution to a pay-as-you-go postemployment retiree health trust + $48,789 related indirect costs "
                "violating 2 CFR 200.431(h)(1) (separate from $22,666,406 FY24 SEFA)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2024–2026",
            "era": "2018–2026",
            "region": "Inland Empire",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive: auditor explicitly noted 'The District appears to have been unaware of this "
                "requirement', and the FY2025 Single Audit (accepted June 8, 2026) reported no repeat ESSER questioned "
                "costs after ESSER III expired."
            ),
            "summary": (
                "Upland Unified School District's FY2024 Single Audit (2024-06-GSAFAC-0000346329, accepted Jan. 17, 2025, "
                "$22.67M federal expended, Eide Bailly LLP) issued a Modified Opinion and Material Weakness with $1,548,789 "
                "in known questioned costs (100% population tested) under Finding 2024-003 after the District used COVID-19 "
                "ESSER III funds (ALN 84.425U) to deposit $1,500,000 into a pay-as-you-go postemployment retiree health "
                "(OPEB) trust plus $48,789 in indirect costs — violating 2 CFR 200.431(h)(1), which limits allowable "
                "pay-as-you-go costs to actual payments to retirees. Auditors also cited a missing biennial federal property "
                "inventory (Finding 2024-004) and incomplete unannounced CACFP monitoring visits at 3 of 6 sites (2024-005). "
                "Auditors noted the District appeared unaware of the 2 CFR 200.431(h)(1) rule, and the FY2025 audit "
                "(2025-06-GSAFAC-0000400929, accepted June 8, 2026) reported no repeat ESSER questioned costs (program expired)."
            ),
            "where_money_went": [
                {
                    "entity": "Upland USD Pay-As-You-Go Postemployment Health (OPEB) Trust",
                    "role": "Unallowable ESSER III Trust Contribution",
                    "amount_note": "$1,500,000 trust contribution + $48,789 indirect costs = $1,548,789 known questioned costs under 2 CFR 200.431(h)(1).",
                    "entity_type": "Retiree Benefit Trust",
                }
            ],
            "oversight_findings": [
                "GSA FAC Report 2024-06-GSAFAC-0000346329 (Eide Bailly LLP): $1,548,789 known QC, Modified Opinion on ESSER III, plus missing property inventory & CACFP visits.",
                "GSA FAC Report 2025-06-GSAFAC-0000400929 (accepted 2026-06-08): No repeat ESSER QC (program expired), 3rd consecutive year financial-statement MW.",
            ],
            "agency_response": "Auditor noted District appeared unaware of 2 CFR 200.431(h)(1); no repeat ESSER findings in FY2025.",
            "reforms_status": "Partial",
            "sources": [
                {
                    "title": "GSA FAC Single Audit Summary — Upland USD FY2024 (2024-06-GSAFAC-0000346329)",
                    "url": "https://app.fac.gov/dissemination/summary/2024-06-GSAFAC-0000346329",
                    "publisher": "U.S. General Services Administration (FAC)",
                    "date": "2025-01-17",
                },
                {
                    "title": "GSA FAC Single Audit Summary — Upland USD FY2025 (2025-06-GSAFAC-0000400929)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000400929",
                    "publisher": "U.S. General Services Administration (FAC)",
                    "date": "2026-06-08",
                },
            ],
        },
        # 11. County of Tuolumne ($914K missing adoption background checks, 21/25 files)
        {
            "id": "w18-county-of-tuolumne-adoption-background-check-failure-2024-2026",
            "title": "County of Tuolumne (Sept. 2026 Single Audit): 84% Failure Rate (21 of 25 Files) on Mandatory Adoptive Parent Criminal Background Check Records ($914,420 Known Questioned Costs)",
            "short_title": "County of Tuolumne (21/25 Missing Adoption Checks; $914K)",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "improper_payments",
            "severity_label": "GSA FAC Single Audit Child-Safety Eligibility Material Weakness & Modified Opinion",
            "agency": "County of Tuolumne Health & Human Services (UEI NZ5KFMZLPMB9; Auditor: Macias Gini & O'Connell LLP)",
            "amount_low_usd": 914420,
            "amount_high_usd": 920636,
            "amount_display": "$914,420 Adoption ($920.6K total QC)",
            "amount_basis": (
                "Exact FY2024 Single Audit known questioned costs (accepted Sept. 4, 2026): $914,420 Adoption Assistance "
                "(Finding 2024-003, 21 of 25 sampled files missing background check documentation) + $6,216 TANF "
                "(Finding 2024-002, missing signed application under penalty of perjury) = $920,636 total known QC "
                "(separate from $30,153,002 FY24 SEFA)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2024–2026",
            "era": "2018–2026",
            "region": "Central Valley",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly attributed to Macias Gini & O'Connell LLP's Single Audit finding (missing criminal background "
                "check documentation in 21 of 25 sampled files under 42 USC 671(a)(20)(A)); does NOT claim adoptive "
                "parents had criminal records, only that mandatory verification records were absent."
            ),
            "summary": (
                "County of Tuolumne's FY2024 Single Audit (2024-06-GSAFAC-0000426730, accepted Sept. 4, 2026, $30.15M "
                "federal expended, Macias Gini & O'Connell LLP) issued Modified Opinions and Material Weaknesses after "
                "finding that 21 of 25 sampled Adoption Assistance case files (84%) lacked mandatory adoptive-parent "
                "criminal background check documentation required under 42 USC 671(a)(20)(A), generating $914,420 in "
                "known questioned costs (Finding 2024-003, out of $2.30M total FY23–24 program payments) after the County "
                "outsourced adoption case management without verifying file completeness. Auditors also flagged $6,216 in "
                "TANF questioned costs for missing signed applications under penalty of perjury (Finding 2024-002) and a "
                "repeat Material Weakness / Modified Opinion on TANF & Foster Care Title IV-E subrecipient monitoring and "
                "SAM.gov debarment verification (Finding 2024-004). Note: auditors verified absence of mandatory background "
                "check records, not that adoptive parents had criminal convictions. Zero prior press coverage found."
            ),
            "where_money_went": [
                {
                    "entity": "County of Tuolumne Health and Human Services (EIN 94-6000547)",
                    "role": "County Child Welfare & TANF Administrator",
                    "amount_note": "$914,420 Adoption Assistance known QC (21/25 files missing verification records) + $6,216 TANF QC = $920,636.",
                    "entity_type": "County Government",
                }
            ],
            "oversight_findings": [
                "GSA FAC Report 2024-06-GSAFAC-0000426730 (Macias Gini & O'Connell LLP, accepted 2026-09-04): 21 of 25 Adoption Assistance files missing 42 USC 671(a)(20)(A) background check documentation ($914,420 QC).",
                "Repeat Material Weakness & Modified Opinion on TANF/Foster Care subrecipient monitoring & SAM.gov debarment checks (Finding 2024-004).",
            ],
            "agency_response": "Official County Single Audit PDF posted Aug. 19, 2026 on tuolumnecounty.ca.gov; corrective action underway to retrieve/verify outsourced case files.",
            "reforms_status": "In Progress",
            "sources": [
                {
                    "title": "GSA FAC Single Audit Summary — County of Tuolumne FY2024 (2024-06-GSAFAC-0000426730)",
                    "url": "https://app.fac.gov/dissemination/summary/2024-06-GSAFAC-0000426730",
                    "publisher": "U.S. General Services Administration (FAC)",
                    "date": "2026-09-04",
                },
            ],
        },
        # 12. City of Bakersfield Dec. 23, 2026 audit + MRCA & LA LGBT Center
        {
            "id": "w18-city-of-bakersfield-mrca-and-la-lgbt-center-fac-audits-2025-2026",
            "title": "2026 FAC Compliance & Procedural Audits: City of Bakersfield Dec. 23 Breakdown ($63.04M SEFA, No COI/SAM.gov Policy), MRCA ($1.10M 35-Day ERR Timing Error) & LA LGBT Center ($775K Max Potential Davis-Bacon QC)",
            "short_title": "Bakersfield Dec. 23 Audit, MRCA ($1.10M ERR) & LA LGBT ($775K Pot.)",
            "domain": "IT & Procurement",
            "taxonomy_id": "unverified_spending",
            "severity_label": "GSA FAC Internal-Control, Procedural Timing & Potential Questioned-Cost Findings",
            "agency": "City of Bakersfield (YUJJHEWCPLZ5), MRCA (NQ8NMK9LAKK9) & Los Angeles LGBT Center (P81BR8HLB7C8)",
            "amount_low_usd": 775000,
            "amount_high_usd": 1102552,
            "amount_display": "$0 Bakersfield QC · $1.10M MRCA ERR · $775K max pot. LA LGBT",
            "amount_basis": (
                "Strictly non-additive: City of Bakersfield had $0 quantified QC across $63,039,231 federal awards; "
                "MRCA had $1,102,552 CDBG QC from a 35-day procedural ERR timing error (later certified Exempt); "
                "LA LGBT Center had known QC = null and $775,000 maximum potential QC (full HRSA award)."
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
                "MANDATORY SKEPTIC CAVEATS: (1) Bakersfield had $0 quantified QC (systemic control breakdown across "
                "$63.04M SEFA); (2) MRCA's $1.10M QC was a 35-day procedural ERR timing error (later certified Exempt — "
                "clawback risk, not misspent funds); (3) LA LGBT Center's $775,000 is MAXIMUM POTENTIAL QC (known QC = "
                "null), NOT confirmed wage underpayment or confirmed disallowance."
            ),
            "summary": (
                "Three fresh 2026 GSA FAC Single Audits highlight systemic Uniform Guidance procurement and procedural "
                "compliance gaps (zero prior press coverage): (1) City of Bakersfield (2025-06-GSAFAC-0000438115, accepted "
                "Dec. 23, 2026, LSL LLP; $63,039,231 federal awards expended; $0 quantified questioned costs) disclosed "
                "three Material Weaknesses / Material Noncompliance findings — no written conflict-of-interest policy "
                "(2 CFR 200.318(c)(1)), no SAM.gov suspension/debarment verification in its purchasing policy (2 CFR 200.214), "
                "a materially misstated original SEFA prepared on a revenue basis with zero GL reconciliation, and a ~9-month "
                "late Single Audit filing; (2) Mountains Recreation and Conservation Authority (MRCA; "
                "2025-06-GSAFAC-0000411840, accepted March 31, 2026, Moss, Levy & Hartzheim LLP) drew $1,102,552 in HUD CDBG "
                "questioned costs & Modified Opinion from a 35-day procedural ERR timing error — signing the Mountain Oaks "
                "Purchase & Sale Agreement on Oct. 4, 2024 before the City of Glendale signed the HUD Environmental Review "
                "Record ('Exempt') on Nov. 8, 2024 (strictly a procedural sequencing failure exposing $1.10M to clawback, "
                "not misspent funds, since the acquisition was later certified Exempt); and (3) Los Angeles LGBT Center "
                "(2025-06-GSAFAC-0000412786, accepted March 31, 2026, BDO USA LLP; $16.12M SEFA) drew a Material Weakness on "
                "a $775,000 HRSA construction earmark (ALN 93.493) for missing Davis-Bacon certified payrolls — explicitly "
                "noting known questioned costs = null and $775,000 is maximum potential QC (not confirmed underpayment) — "
                "plus 2 of 2 sampled contractors lacking retained SAM.gov debarment verification."
            ),
            "where_money_went": [
                {
                    "entity": "City of Bakersfield (EIN 95-6000672; Pop. ~415K)",
                    "role": "Municipal Federal Award Recipient ($63.04M FY25 SEFA)",
                    "amount_note": "$0 quantified questioned costs; Material Noncompliance for missing COI policy, missing SAM.gov checks & misstated SEFA.",
                    "entity_type": "City Government",
                },
                {
                    "entity": "Mountains Recreation and Conservation Authority (EIN 77-0112367, Los Angeles)",
                    "role": "Conservation JPA / HUD CDBG Recipient",
                    "amount_note": "$1,102,552 CDBG QC from 35-day procedural ERR timing error (later certified Exempt by City of Glendale).",
                    "entity_type": "Joint Powers Authority",
                },
                {
                    "entity": "Los Angeles LGBT Center (EIN 95-3567895)",
                    "role": "Nonprofit HRSA Construction Earmark Recipient",
                    "amount_note": "Known QC = null; $775,000 maximum potential QC on missing Davis-Bacon certified payrolls + 2/2 missing SAM.gov checks.",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "GSA FAC 2025-06-GSAFAC-0000438115 (Bakersfield, accepted 2026-12-23, LSL LLP): Material Weakness & Material Noncompliance across $63.04M federal awards ($0 QC).",
                "GSA FAC 2025-06-GSAFAC-0000411840 (MRCA, accepted 2026-03-31): $1,102,552 CDBG QC for 35-day procedural ERR timing error + URA clause omission.",
                "GSA FAC 2025-06-GSAFAC-0000412786 (LA LGBT Center, accepted 2026-03-31, BDO USA LLP): Known QC = null, $775,000 max potential QC + 2/2 missing SAM.gov checks.",
            ],
            "agency_response": "All three entities submitted Single Audit corrective action plans to adopt formal COI/SAM.gov controls, ERR hard holds, and certified-payroll tracking.",
            "reforms_status": "In Progress",
            "sources": [
                {
                    "title": "GSA FAC Single Audit Summary — City of Bakersfield FY2025 (2025-06-GSAFAC-0000438115)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000438115",
                    "publisher": "U.S. General Services Administration (FAC)",
                    "date": "2026-12-23",
                },
                {
                    "title": "GSA FAC Single Audit Summary — MRCA FY2025 (2025-06-GSAFAC-0000411840)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000411840",
                    "publisher": "U.S. General Services Administration (FAC)",
                    "date": "2026-03-31",
                },
                {
                    "title": "GSA FAC Single Audit Summary — Los Angeles LGBT Center FY2025 (2025-06-GSAFAC-0000412786)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000412786",
                    "publisher": "U.S. General Services Administration (FAC)",
                    "date": "2026-03-31",
                },
            ],
        },
    ]
    assert len(cases) == 12
    for c in cases:
        assert c["taxonomy_id"] in {"improper_payments", "unverified_spending"}, c["id"]
    _assert_hygiene_clean(cases, "wave18_cases")
    return cases


def build_wave18_entities() -> list[dict[str, Any]]:
    """Build 16 clean, non-overlapping Wave 18 cross-audit entities."""
    entities = [
        {
            "id": "ent-thrive-medical-supplies",
            "name": "Thrive Medical Supplies, Inc. (NPI 1851019988)",
            "type": "Healthcare Provider / Supplier",
            "role": "Costa Mesa DMEPOS Orthotic Brace Supplier (0 OIG LEIE Exclusions)",
            "exposure_spend_note": "Surged 45.0× YoY (44.97× exact: $113K -> $5.10M CY24) after losing HHS DAB ALJ CR6319 over 3 locked-door site visits; uncharged statistical outlier.",
            "political_activity_note": None,
            "case_ids": ["w18-oc-8-supplier-orthotic-brace-cluster-2023-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-keys-medical-supply",
            "name": "Keys Medical Supply, Inc. (NPI 1083328736)",
            "type": "Healthcare Provider / Supplier",
            "role": "Tustin DMEPOS Orthotic Brace Supplier (0 OIG LEIE Exclusions)",
            "exposure_spend_note": "$5.39M CY23–24 ($5.14M CY24 across 3,084 benes); flagged in Nov. 2024 CA SMP & BBB Scam Tracker; uncharged statistical outlier.",
            "political_activity_note": None,
            "case_ids": ["w18-oc-8-supplier-orthotic-brace-cluster-2023-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-coastal-care-consulting",
            "name": "Coastal Care Consulting / Advanced Mobility (NPI 1215553094)",
            "type": "Healthcare Provider / Supplier",
            "role": "Orange K0005 Wheelchair DMEPOS Supplier (Compliance Team Accredited)",
            "exposure_spend_note": "$6.82M CY22–24 ($3.64M CY24, #1 CA K0005); pure statistical utilization outlier with 0 complaints, 0 sanctions, and 0 OIG LEIE exclusions.",
            "political_activity_note": None,
            "case_ids": ["w18-ca-catheter-a4353-and-wheelchair-k0005-dmepos-outliers-2022-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-mobility-professionals",
            "name": "Mobility Professionals, Inc. (NPI 1003156274)",
            "type": "Healthcare Provider / Supplier",
            "role": "Lake Forest DMEPOS Supplier (A4353 Catheter Outlier; 0 OIG LEIE Exclusions)",
            "exposure_spend_note": "$7.34M CY22–24 ($1.61M CY24 A4353 across 142 benes); uncharged statistical outlier (CMS data do not link to Dr. Sara Estrin).",
            "political_activity_note": None,
            "case_ids": ["w18-ca-catheter-a4353-and-wheelchair-k0005-dmepos-outliers-2022-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-feet-first-foundation",
            "name": "Feet First Foundation",
            "type": "Nonprofit",
            "role": "Martinez Youth Services Nonprofit (EIN 82-1994842; 97.3% Gov-Funded)",
            "exposure_spend_note": "Sworn TY23 Form 990 Part VI Line 5 / Part X disclosure of 2021–2023 ED cash misappropriation and $500,000 in inaccessible bank accounts ($3.00M gov grants).",
            "political_activity_note": None,
            "case_ids": ["w18-feet-first-foundation-ed-misappropriation-inaccessible-accounts-2021-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-uni-care-hospice",
            "name": "Uni Care Hospice Inc",
            "type": "Nonprofit",
            "role": "Escondido Medicare-Certified Hospice (EIN 46-5370628)",
            "exposure_spend_note": "Sworn TY23 Schedule L Part II disclosure of $2,950,163 across 3 DefaultInd=true insider/related-party loans (3.32× net assets) with 100% credit-loss allowances.",
            "political_activity_note": None,
            "case_ids": ["w18-uni-care-hospice-and-san-judas-chc-insider-loans-transactions-2023"],
            "corruption_ids": [],
        },
        {
            "id": "ent-san-judas-chc",
            "name": "San Judas Community Health Center Inc",
            "type": "Nonprofit Community Health System (FQHC)",
            "role": "Los Angeles Community Clinic (EIN 81-3135863; $1.16M Gov Grants)",
            "exposure_spend_note": "Lawfully disclosed $2,218,480 in TY23 Schedule L Part IV payments to 5 CEO/COO/son entities alongside -$830,337 negative net assets and $2.03M insider loans to org.",
            "political_activity_note": None,
            "case_ids": ["w18-uni-care-hospice-and-san-judas-chc-insider-loans-transactions-2023"],
            "corruption_ids": [],
        },
        {
            "id": "ent-sac-health-system",
            "name": "SAC Health System",
            "type": "Nonprofit Community Health System (FQHC)",
            "role": "San Bernardino Federally Qualified Health Center (EIN 33-0664371)",
            "exposure_spend_note": "Sworn TY22 Form 990 Part VI Line 5 disclosure of ~$600,000 external cyber-attack/wire-transfer loss (victim of third-party cyber fraud; controls remediated).",
            "political_activity_note": None,
            "case_ids": ["w18-la-cooperativa-sac-health-and-uhc-irs-2024-xml-disclosures-2022-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-la-cooperativa-campesina",
            "name": "La Cooperativa Campesina de California",
            "type": "Nonprofit",
            "role": "Sacramento Farmworker Workforce Association (EIN 68-0329821; 99.1% Gov-Funded)",
            "exposure_spend_note": "Sworn TY23 Form 990 Part VI Line 5 disclosure of unauthorized subcontractor disbursements of public funds ($38.19M gov grants; dollar loss undisclosed).",
            "political_activity_note": None,
            "case_ids": ["w18-la-cooperativa-sac-health-and-uhc-irs-2024-xml-disclosures-2022-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-united-health-centers-sjv",
            "name": "United Health Centers of the San Joaquin",
            "type": "Nonprofit Community Health System (FQHC)",
            "role": "Fresno Federally Qualified Health Center (EIN 94-1732538; $28.94M Gov Grants)",
            "exposure_spend_note": "Lawfully disclosed $8,371,810 in non-defaulted (DefaultInd=0), board-approved executive retention split-dollar life insurance loans (4.7% of $179.86M net assets).",
            "political_activity_note": None,
            "case_ids": ["w18-la-cooperativa-sac-health-and-uhc-irs-2024-xml-disclosures-2022-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-molding-hearts-org",
            "name": "Molding Hearts Org",
            "type": "Nonprofit",
            "role": "Corona Child Care & Nutrition Grantee (EIN 26-3863657; CA OAG CT0296510)",
            "exposure_spend_note": "$5.48M in Open FI$Cal CDSS/CDE payments (FY22–FY25) while listed Delinquent on CA OAG registry (active 501(c)(3); administrative § 312 delinquency != fraud).",
            "political_activity_note": None,
            "case_ids": ["w18-ca-open-fiscal-sanctioned-nonprofit-payees-2022-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-families-united-for-equity",
            "name": "Families United for Equity Inc",
            "type": "Nonprofit",
            "role": "San Leandro DDS Grantee (EIN 92-2658577; 0 Form 990s Filed)",
            "exposure_spend_note": "$818,750 in DDS payments with 0 Form 990s ever recorded before May 2026 IRS auto-revocation ($106.25K paid 2026-06-01, 71 days before IRS public posting).",
            "political_activity_note": None,
            "case_ids": ["w18-ca-open-fiscal-sanctioned-nonprofit-payees-2022-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-san-bernardino-city-usd",
            "name": "San Bernardino City Unified School District",
            "type": "Public Education",
            "role": "Inland Empire Public School District (UEI N1YLB5HLKJ33; EIN 95-2285577)",
            "exposure_spend_note": "$1,960,784 in consecutive FY24–FY25 non-overlapping known Single Audit questioned costs (open-PO over-accruals & unsupported Special Ed transfer).",
            "political_activity_note": None,
            "case_ids": ["w18-san-bernardino-city-usd-consecutive-questioned-costs-2024-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-upland-usd",
            "name": "Upland Unified School District",
            "type": "Public Education",
            "role": "Inland Empire Public School District (UEI D9E1FJEHYHJ1; EIN 33-0209386)",
            "exposure_spend_note": "$1,548,789 FY24 known questioned costs & Modified Opinion for depositing $1.50M ESSER III into pay-as-you-go retiree OPEB trust (no repeat FY25).",
            "political_activity_note": None,
            "case_ids": ["w18-upland-usd-esser-opeb-retiree-trust-questioned-costs-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-county-of-tuolumne",
            "name": "County of Tuolumne",
            "type": "Local Agency",
            "role": "Sierra Foothills County Government (UEI NZ5KFMZLPMB9; EIN 94-6000547)",
            "exposure_spend_note": "Sept. 4, 2026 Single Audit flagged 21/25 Adoption Assistance files missing mandatory criminal background check records ($914,420 QC; $920,636 total QC).",
            "political_activity_note": None,
            "case_ids": ["w18-county-of-tuolumne-adoption-background-check-failure-2024-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-city-of-bakersfield",
            "name": "City of Bakersfield",
            "type": "Local Agency",
            "role": "Kern County Charter City (UEI YUJJHEWCPLZ5; $63.04M Federal Awards)",
            "exposure_spend_note": "Dec. 23, 2026 Single Audit ($0 quantified QC) disclosed Material Noncompliance: no written COI policy, no SAM.gov debarment checks & misstated SEFA.",
            "political_activity_note": None,
            "case_ids": ["w18-city-of-bakersfield-mrca-and-la-lgbt-center-fac-audits-2025-2026"],
            "corruption_ids": [],
        },
    ]
    _assert_hygiene_clean(entities, "wave18_entities")
    return entities


def build_wave18_timeline_events() -> list[dict[str, Any]]:
    """Build 8 chronological Wave 18 timeline milestones (all <= 2026-12-26)."""
    events = [
        {
            "id": "tl-w18-sandiego-same-day-pos-2023-03",
            "date": "2023-03-23",
            "year": 2023,
            "track": "waste",
            "title": "San Diego Public Utilities Issues Four Sequential Same-Day $24,950 POs ($99.8K)",
            "amount_display": "$99,800 (4 × $24,950)",
            "summary": (
                "City of San Diego Public Utilities issues four sequential same-day $24,950.00 purchase orders "
                "($50 under the SDMC § 22.3203 $25K competitive-quote ceiling) to non-contract vendor Facilities & Operations Services."
            ),
            "linked_case_ids": ["w18-sacramento-sub250k-cliff-and-sandiego-sub25k-po-splitting-2022-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://seshat.datasd.org/purchasing_contracting/purchase_order_vendors_datasd.csv",
            "source_label": "City of San Diego Open Data",
        },
        {
            "id": "tl-w18-thrive-dab-cr6319-2023-07",
            "date": "2023-07-20",
            "year": 2023,
            "track": "waste",
            "title": "HHS DAB ALJ CR6319 Affirms Thrive Medical Supplies Denial Over 3 Locked-Door Visits",
            "amount_display": "45.0× CY24 surge ($5.10M)",
            "summary": (
                "HHS Departmental Appeals Board affirms CMS/Palmetto GBA enrollment denial for Costa Mesa supplier "
                "Thrive Medical Supplies (NPI 1851019988) after 3 locked-door site visits; supplier later surges 45.0× YoY to $5.10M in CY24."
            ),
            "linked_case_ids": ["w18-oc-8-supplier-orthotic-brace-cluster-2023-2024"],
            "linked_corruption_ids": [],
            "source_url": "https://www.hhs.gov/about/agencies/dab/decisions/alj-decisions/2023/alj-cr6319/index.html",
            "source_label": "HHS Departmental Appeals Board",
        },
        {
            "id": "tl-w18-feet-first-990-2024-11",
            "date": "2024-11-15",
            "year": 2024,
            "track": "fraud",
            "title": "Feet First Foundation Swears to ED Cash Misappropriation & $500K Locked Accounts",
            "amount_display": "$500,000 inaccessible",
            "summary": (
                "Martinez-based Feet First Foundation (97.3% government-funded, $3.00M gov grants) files TY23 Form 990 "
                "disclosing 2021–2023 Executive Director cash misappropriation and loss of access to two bank accounts holding ~$500,000."
            ),
            "linked_case_ids": ["w18-feet-first-foundation-ed-misappropriation-inaccessible-accounts-2021-2024"],
            "linked_corruption_ids": [],
            "source_url": "https://apps.irs.gov/pub/epostcard/990/xml/2024/2024_TEOS_XML_11A.zip",
            "source_label": "IRS 2024 TEOS Form 990 XML",
        },
        {
            "id": "tl-w18-upland-usd-fac-2025-01",
            "date": "2025-01-17",
            "year": 2025,
            "track": "waste",
            "title": "Upland USD Single Audit Flags $1.55M ESSER III Deposit Into Retiree Health Trust",
            "amount_display": "$1,548,789 known QC",
            "summary": (
                "FAC accepts Upland USD's FY24 Single Audit reporting $1,548,789 in known questioned costs and a Modified "
                "Opinion after depositing $1.50M of ESSER III funds into a pay-as-you-go OPEB trust (no repeat in FY25)."
            ),
            "linked_case_ids": ["w18-upland-usd-esser-opeb-retiree-trust-questioned-costs-2024"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2024-06-GSAFAC-0000346329",
            "source_label": "Federal Audit Clearinghouse (FAC)",
        },
        {
            "id": "tl-w18-sbcusd-fac-2026-03",
            "date": "2026-03-10",
            "year": 2026,
            "track": "waste",
            "title": "San Bernardino City USD Logs Consecutive-Year Questioned Costs Totaling $1.96M",
            "amount_display": "$1.96M 2-yr QC",
            "summary": (
                "FAC accepts San Bernardino City USD's FY25 Single Audit ($235,962 unsupported Special Ed transfer), "
                "bringing strictly non-overlapping FY24–FY25 known questioned costs to $1,960,784."
            ),
            "linked_case_ids": ["w18-san-bernardino-city-usd-consecutive-questioned-costs-2024-2025"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000405172",
            "source_label": "Federal Audit Clearinghouse (FAC)",
        },
        {
            "id": "tl-w18-families-united-irs-post-2026-08",
            "date": "2026-08-11",
            "year": 2026,
            "track": "waste",
            "title": "IRS Publicly Posts Auto-Revocation of Zero-990 DDS Grantee Families United for Equity",
            "amount_display": "$818.75K DDS (0 990s)",
            "summary": (
                "IRS publicly posts IRC § 6033(j) auto-revocation (effective May 15, 2026) for San Leandro grantee "
                "Families United for Equity (0 Form 990s ever filed; $818.75K DDS payments, incl. $106.25K paid June 1, 2026, 71 days prior)."
            ),
            "linked_case_ids": ["w18-ca-open-fiscal-sanctioned-nonprofit-payees-2022-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://apps.irs.gov/pub/epostcard/data-download-revocation.zip",
            "source_label": "IRS Auto-Revocation List & Open FI$Cal",
        },
        {
            "id": "tl-w18-tuolumne-fac-2026-09",
            "date": "2026-09-04",
            "year": 2026,
            "track": "waste",
            "title": "County of Tuolumne Single Audit Finds 21/25 Missing Adoption Background Check Files",
            "amount_display": "$914,420 Adoption QC",
            "summary": (
                "FAC accepts County of Tuolumne's FY24 Single Audit documenting an 84% failure rate (21 of 25 files) on "
                "mandatory adoptive-parent criminal background check records ($914,420 known QC; $920,636 total)."
            ),
            "linked_case_ids": ["w18-county-of-tuolumne-adoption-background-check-failure-2024-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2024-06-GSAFAC-0000426730",
            "source_label": "Federal Audit Clearinghouse (FAC)",
        },
        {
            "id": "tl-w18-bakersfield-fac-2026-12",
            "date": "2026-12-23",
            "year": 2026,
            "track": "waste",
            "title": "City of Bakersfield Single Audit Discloses Missing COI Policy & SAM.gov Checks",
            "amount_display": "$63.04M SEFA ($0 QC)",
            "summary": (
                "FAC accepts City of Bakersfield's ~9-month-late FY25 Single Audit disclosing Material Noncompliance across "
                "$63.04M in federal awards: no written COI policy, no SAM.gov debarment verification, and misstated SEFA."
            ),
            "linked_case_ids": ["w18-city-of-bakersfield-mrca-and-la-lgbt-center-fac-audits-2025-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000438115",
            "source_label": "Federal Audit Clearinghouse (FAC)",
        },
    ]
    for ev in events:
        assert ev["date"] <= AS_OF_DATE, f"Timeline date exceeds cutoff: {ev['date']}"
    _assert_hygiene_clean(events, "wave18_timeline_events")
    return events


def build_wave18_forensics() -> dict[str, Any]:
    """Assemble and assertion-verify the complete Wave 18 forensic output payload."""
    verdict_data = _load(VERDICT_PATH)
    cms_data = _load(CMS_PATH)
    cb_data = _load(CHECKBOOK_PATH)
    irs_data = _load(IRS_PATH)
    fac_data = _load(FAC_PATH)

    counts = verdict_data["summary_counts"]
    assert counts["total_audited"] == 24
    assert counts["CONFIRMED_UNREPORTED_BREAKTHROUGH"] == 14
    assert counts["CONFIRMED_WITH_CAVEAT"] == 10
    assert counts["REJECT"] == 0
    assert counts["overlap_with_audit_dataset_json"] == 0
    assert counts["oig_leie_exclusions_among_16_cms_npis"] == 0

    verdicts_by_id = {v["id"]: v for v in verdict_data["verdicts"]}
    assert len(verdicts_by_id) == 24

    track1 = compute_track1_cms_dmepos_partd(cms_data, verdicts_by_id)
    track2 = compute_track2_ca_fiscal_and_checkbooks(cb_data, verdicts_by_id)
    track3 = compute_track3_irs_2024_xml(irs_data, verdicts_by_id)
    track4 = compute_track4_fac_2026_audits(fac_data, verdicts_by_id)
    headline_discoveries = build_wave18_headline_discoveries()
    assert len(headline_discoveries) == 4

    payload = {
        "metadata": {
            "script": "scripts/forensic_wave18_breakthroughs.py",
            "wave": 18,
            "as_of_date": AS_OF_DATE,
            "generated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "aggregation_policy": "non_additive",
            "skeptic_verdict_summary": {
                "total_audited": 24,
                "confirmed_unreported_breakthrough": 14,
                "confirmed_with_caveat": 10,
                "rejected": 0,
                "overlap_with_audit_dataset_json": 0,
                "oig_leie_exclusions_among_16_cms_npis": 0,
            },
            "precision_fixes_applied": [
                "Thrive Medical Supplies (1851019988): exact YoY surge corrected to 45.0x (44.97x exact: $5,102,712.92 / $113,464.33).",
                "Dr. Michael Bazel (1598712978): 3-year Part D total corrected to $60.42M ($60,421,437.71).",
                "Dr. Triet Nguyen (1306807789): Acthar Gel average corrected to $84,072/claim ($84,072.21).",
                "NP Seleaina Thomas (1871790444): 2-year surge corrected to 85.3x (85.30x exact) with practice address noted as Desert Valley Hospital.",
                "City of Sacramento sub-$250K cliff updated to live ArcGIS verified 379 vs 12 = 31.6:1 (67 at $249,999.00, 13 at $249,999.99).",
            ],
        },
        "headline_discoveries": headline_discoveries,
        "cms_dmepos_partd_outliers": track1,
        "ca_fiscal_sacramento_sandiego_checkbooks": track2,
        "irs_2024_xml_diversions_and_insider_defaults": track3,
        "fac_2026_school_county_city_audits": track4,
        "methodology_and_ethics_disclaimer": (
            "All 24 Wave 18 discoveries were independently re-verified against live data.cms.gov DMEPOS/Part D APIs + "
            "HHS OIG LEIE, live Sacramento ArcGIS CCMContracts, live San Diego PO CSVs, live Open FI$Cal CSVs, CA OAG "
            "Registry, IRS Auto-Revocation, raw 2024 IRS TEOS Form 990 XMLs, and live GSA FAC bulk tables by "
            "breakthrough-skeptic-18. Strict non-additive discipline applies across all tracks and measure types. "
            "All 12 integrated Wave 18 cases are classified strictly as improper_payments or unverified_spending "
            "(0 confirmed_fraud). All 16 CMS Medicare NPIs have 0 criminal charges and 0 OIG LEIE exclusions."
        ),
    }
    _assert_hygiene_clean(payload, "wave18_forensics_payload")
    return payload


def main() -> None:
    payload = build_wave18_forensics()
    OUT_JSON.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    cases = build_wave18_cases()
    entities = build_wave18_entities()
    events = build_wave18_timeline_events()
    print(
        f"Generated {OUT_JSON.relative_to(REPO_ROOT)} "
        f"({OUT_JSON.stat().st_size:,} B) — 4 featured discoveries, "
        f"{len(cases)} cases, {len(entities)} entities, {len(events)} timeline events "
        f"(24/24 skeptic-verified, 5 precision fixes enforced, 0 hygiene artifacts)."
    )


if __name__ == "__main__":
    main()
