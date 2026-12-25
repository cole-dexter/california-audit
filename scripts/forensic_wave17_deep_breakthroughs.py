#!/usr/bin/env python3
"""
Reproducible Forensic Wave 17 Deep Breakthroughs Script (2000–2026):
Programmatically validates, cleans ingest-hygiene prose bugs, and assertion-verifies
all 24 skeptic-verified Wave 17 original unreported discoveries across four live
primary-record miners, strictly governed by research/wave17_skeptic_verdict.json:

  - 24 candidate hits audited by breakthrough-skeptic-17:
      * 15 CONFIRMED_UNREPORTED_BREAKTHROUGH
      * 9 CONFIRMED_WITH_CAVEAT
      * 0 REJECT

Mandatory Ingest Hygiene Fixes Applied Programmatically:
  1. research/wave17_irs_2025_xml_hits.json: Unquoted bash `$` interpolation
     corrupted prose strings (`$850,000 -> 50,000`, `$0 -> /bin/bash`), while all
     structured numeric JSON fields and `verbatim_schedule_o` are 100% intact.
     This script reads strictly from structured numeric fields and writes clean
     prose — ZERO `/bin/bash` or stripped-dollar artifacts anywhere.
  2. research/wave17_cms_medicare_outliers.json: Two minor prose typos fixed on
     ingest using verified live structured provider fields:
       - NP Milka Mbugua (NPI 1437705662): 99.66% ($8,624,709.09) suppressed
         across 5 visible codes ($29,039.39 visible), NOT 99.70%.
       - Dr. Ravindra Gautam (NPI 1891791703): $4.56M ($4,556,307.41; 20.04%)
         suppressed, NOT $4.84M.

Four reproducible forensic tracks:
  1. 2025 IRS TEOS Form 990 XML Bulk Scan (16 ZIP batches, 748,906 returns):
     SBCC Foundation ($850K unapproved noncharitable trust grant reported to CA AG),
     Kaiser Foundation Hospitals ($1.50M / $1.455M net across 2 thefts referred to
     law enforcement; 0.004% of $38.20B revenue), Western Center on Law & Poverty
     ($563,362 external BEC wire impersonation, 99.998% / $563,351 recovered ->
     $11 net loss), SCUHS ($2.19M defaulted board-approved Schedule L Part II loan
     to corp 49%-owned by retiring President John Scaringe, BalanceDueAmt=$0),
     Unicare Community Health Center ($3.75M lawful Schedule L Part IV across 5
     C-suite-owned entities amid -$1.98M net assets), and Salinas Regional Sports
     Authority ($7.10M lawful Schedule L Part IV construction fee to Don Chapin Co.
     under written COI recusal policy).
  2. GSA FAC Single Audit Full-Text Miner (FY2023–FY2025 findings_text.csv):
     Su Casa Community Housing (personal expenses + admitted internal approval
     collusion), Next Move Homeless Services (compliance-officer COI + $24,980
     missing-lease QC), Salvation Army Golden State Division ($4.11M 3-yr TEFAP
     eligibility QC + shared-UEI caveat), Prime Healthcare Foundation ($3.05M
     non-overlapping procurement QC + Georgia subsidiary caveat), SDCCD ($2.18M
     FY24 time-and-effort QC + FY25 remediation caveat), and County of Trinity
     (partial Adverse GAAP limited to Waterworks District No. 1 + $1.77M FY24
     non-overlapping CDBG/HOME loan QC).
  3. SF OpenBook & Checkbook L.A. × CA OAG / IRS Sanctions & Threshold Splitting:
     SF Prop Q unbid sub-$10K PO splitting (637 POs / $6.26M across 6 repeat
     vendors, 146-to-0 & 87-to-1 cliffs), SF Charter § 9.118(b) 11.00-to-1 sub-$10M
     contract cliff (multi-year cap scope, Health Commission review & distinct-RFP
     caveats), and sanctioned municipal payees: The Apple Orchard ($5.64M FY22–26 /
     $7.22M FY20–26 while CA OAG Delinquent since 2008), Mothers-in-Action ($624.5K
     across 44 txns DURING 34-mo IRS auto-revocation gap + CA OAG Delinquent since
     2005), Grand Hope Park ($1.65M FY22–27 / $2.30M FY20–27 LA City Clerk trust
     fund while CA OAG Delinquent since 2006), and GlobalSF ($1.20M SF OEWD ending
     July 2022 during CA OAG delinquency, >3 years BEFORE Nov. 2025 IRS revocation).
  4. California CY 2024 CMS Medicare Q4xxx Skin-Substitute Surge ($999.55M visible,
     +202.83% YoY, 6.66x since CY22) & <11-Beneficiary Suppression Blindspot across
     10 previously unreported NPIs ($149.94M CY24 Part B; 0 criminal charges, 0 FCA
     settlements, 0 OIG LEIE exclusions — strictly statistical billing anomalies).

Generates:
  - src/data/forensic_wave17_output.json

Strict non-additive rule: Dollar figures across tracks and measure types (IRS
diversions, Schedule L loans/transactions, SEFA expenditures, Single Audit
questioned costs, municipal PO/contract totals, and CMS Medicare Part B payouts)
are NEVER summed into a single composite total.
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
OUT_JSON = REPO_ROOT / "src" / "data" / "forensic_wave17_output.json"
AS_OF_DATE = "2026-12-24"

VERDICT_PATH = RESEARCH_DIR / "wave17_skeptic_verdict.json"
FAC_PATH = RESEARCH_DIR / "wave17_fac_fraud_text_hits.json"
CMS_PATH = RESEARCH_DIR / "wave17_cms_medicare_outliers.json"
MUNI_PATH = RESEARCH_DIR / "wave17_muni_checkbook_sanctions.json"
IRS_PATH = RESEARCH_DIR / "wave17_irs_2025_xml_hits.json"


def _load(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _assert_hygiene_clean(obj: Any, label: str) -> None:
    """Guarantee ZERO /bin/bash or shell-stripped-dollar artifacts and no stale CMS typos."""
    serialized = json.dumps(obj, ensure_ascii=False)
    assert "/bin/bash" not in serialized, f"Shell artifact '/bin/bash' found in {label}"
    # Check for shell-stripped dollar patterns like ' ,186,302', '(,500,000', ' 50,000 grant', ' 63,362'
    bad_patterns = (
        r"\(\,[0-9]{3}",
        r"\s\,[0-9]{3}",
        r"99\.70%",
        r"8,627,758\.45",
        r"\$4\.84M",
    )
    for pat in bad_patterns:
        assert not re.search(pat, serialized), f"Hygiene pattern {pat!r} leaked into {label}"


def compute_track1_irs_2025_xml(
    irs_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 1: 2025 IRS TEOS Form 990 XML Bulk Scan (read strictly from numeric fields)."""
    by_id = {d["id"]: d for d in irs_data["discoveries"]}
    assert len(by_id) == 6

    sbcc = by_id["w17-irs-01"]
    kaiser = by_id["w17-irs-02"]
    wclp = by_id["w17-irs-03"]
    scuhs = by_id["w17-irs-04"]
    unicare = by_id["w17-irs-05"]
    salinas = by_id["w17-irs-06"]

    assert sbcc["headline_metric_usd"] == 850_000
    assert sbcc["exact_xml_fields"]["GovernmentGrantsAmt"] == 1_204_373
    assert kaiser["headline_metric_usd"] == 1_500_000
    assert kaiser["net_loss_usd"] == 1_455_000
    assert kaiser["recovered_usd"] == 45_000
    assert kaiser["exact_xml_fields"]["GovernmentGrantsAmt"] == 298_284_438
    assert wclp["headline_metric_usd"] == 563_362
    assert wclp["recovered_usd"] == 563_351
    assert wclp["net_loss_usd"] == 11
    assert scuhs["headline_metric_usd"] == 2_186_302
    assert scuhs["exact_xml_fields"]["ScheduleL_PartII_Loans"][0]["balance_due"] == 0
    assert scuhs["exact_xml_fields"]["ScheduleL_PartII_Loans"][0]["default"] == "1"
    assert unicare["headline_metric_usd"] == 3_749_640
    assert unicare["exact_xml_fields"]["NetAssetsOrFundBalancesEOYAmt"] == -1_980_995
    assert salinas["headline_metric_usd"] == 7_098_588
    assert salinas["exact_xml_fields"]["GovernmentGrantsAmt"] == 2_719_583

    clean_bases = {
        "w17-irs-01": (
            "Unapproved, unreturned $850,000 grant to a noncharitable trust sworn under TY2023 Form 990 "
            "Part VI Line 5 / Schedule O and reported to the California Attorney General (re-grant of funds "
            "from other charities, not general funds; involved individuals no longer affiliated; separate from "
            "$1,204,373 GovernmentGrantsAmt and $1,084,846 in USASpending federal prime awards)."
        ),
        "w17-irs-02": (
            "Combined gross asset thefts ($500,000 + $1,000,000 = $1,500,000; ~$45,000 reimbursed -> "
            "$1,455,000 net unrecovered) sworn under TY2024 Form 990 Part VI Line 5 / Schedule O and referred "
            "to law enforcement (0.004% of $38.20B total revenue; separate from $298,284,438 GovernmentGrantsAmt)."
        ),
        "w17-irs-03": (
            "Gross $563,362 wire-transfer diversion from external business-email-compromise / fraudulent "
            "impersonation sworn under TY2024 Form 990 Part VI Line 5 / Schedule O; 99.998% ($563,351) was "
            "subsequently recovered ($230,317 in April 2025 + $333,034 in June 2025), leaving a net loss of just $11."
        ),
        "w17-irs-04": (
            "Lawful TY2023 Schedule L Part II disclosure of a $2,186,302 original-principal loan from the "
            "university to Integrative Practitioners Corporation (49% owned by retiring President John Scaringe), "
            "marked DefaultInd=1 and BalanceDueAmt=$0 alongside BoardOrCommitteeApprovalInd=1 and WrittenAgreementInd=1."
        ),
        "w17-irs-05": (
            "Lawful TY2023 Schedule L Part IV disclosure of $3,749,640 in single-year payments across 5 C-suite-owned "
            "clinic-landlord, billing, and call-center entities ($1,861,914 Call Noor Inc. + $747,560 123 West East "
            "Street LLC + $576,426 AEG Billing + $288,540 Silver Lake Co. + $275,200 Silver Lake AEG Co.; "
            "SharingOfRevenuesInd=0 on all 5 lines) while the FQHC ended FY2024 with -$1,980,995 negative net assets."
        ),
        "w17-irs-06": (
            "Lawful TY2024 Schedule L Part IV disclosure of a $7,098,588 construction fee paid to Don Chapin Co. "
            "(controlled entity of unpaid board member Don Chapin; SharingOfRevenuesInd=0; formal director-recusal "
            "and due-diligence COI policy disclosed in Schedule O), equal to 261.0% of $2,719,583 GovernmentGrantsAmt."
        ),
    }

    def _clean_caveats(caveats: list[str]) -> list[str]:
        return [
            c
            for c in caveats
            if not c.startswith("Clean shell-stripped") and not c.startswith("Prose-vs-JSON discrepancy to fix on ingest")
        ]

    records = []
    for d in irs_data["discoveries"]:
        did = d["id"]
        rec = {
            "id": did,
            "org_name": d["org_name"],
            "dba": d.get("dba"),
            "ein": d["ein"],
            "city": d["city"],
            "tax_yr": d["tax_yr"],
            "object_id": d["irs_provenance"]["object_id"],
            "zip_url": d["irs_provenance"]["zip_url"],
            "skeptic_verdict": verdicts_by_id[did]["verdict"],
            "skeptic_caveat": _clean_caveats(verdicts_by_id[did]["caveats"]),
            "exact_xml_fields": copy.deepcopy(d["exact_xml_fields"]),
            "headline_metric_usd": d["headline_metric_usd"],
            "headline_metric_basis": clean_bases[did],
            "net_loss_usd": d.get("net_loss_usd"),
            "recovered_usd": d.get("recovered_usd"),
            "usaspending_sampled_usd": d["usaspending_verification"]["total_award_amount_sampled_usd"],
        }
        records.append(rec)

    out = {
        "aggregation_policy": "non_additive",
        "aggregation_note": (
            "Strictly non-additive: Form 990 Part VI Line 5 asset diversions, Schedule L Part II defaulted "
            "insider loan principal, Schedule L Part IV related-party business transactions, and "
            "GovernmentGrantsAmt are distinct legal/accounting measures and are never summed."
        ),
        "xml_batches_scanned": 16,
        "total_xml_returns_scanned": 748_906,
        "ca_gov_grant_filings_scanned": 4_255,
        "organizations_profiled": len(records),
        "records": records,
    }
    _assert_hygiene_clean(out, "track1_irs_2025_xml")
    return out


def compute_track2_fac_fraud_text(
    fac_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 2: GSA FAC Single Audit Full-Text Miner (FY2023–FY2025)."""
    by_id = {d["id"]: d for d in fac_data["discoveries"]}
    assert len(by_id) == 6

    su_casa = by_id["fac-w17-su-casa-community-housing-personal-expenses-collusion"]
    next_move = by_id["fac-w17-next-move-homeless-services-compliance-employee-coi"]
    salvation = by_id["fac-w17-salvation-army-golden-state-3yr-tefap-questioned-costs"]
    prime = by_id["fac-w17-prime-healthcare-foundation-3m-procurement-questioned-costs"]
    sdccd = by_id["fac-w17-sdccd-218m-time-and-effort-questioned-costs"]
    trinity = by_id["fac-w17-county-of-trinity-3yr-adverse-cdbg-home-questioned-costs"]

    assert su_casa["financial_metrics_non_additive"]["fy2025_federal_expenditures_expended_usd"] == 2_082_397
    assert next_move["financial_metrics_non_additive"]["fy2025_exact_questioned_costs_usd"] == 24_980
    assert salvation["financial_metrics_non_additive"]["cumulative_3yr_tefap_eligibility_questioned_costs_usd"] == 4_113_343
    assert prime["financial_metrics_non_additive"]["strictly_non_overlapping_questioned_costs_usd"] == 3_052_922
    assert sdccd["financial_metrics_non_additive"]["fy2024_exact_known_questioned_costs_usd"] == 2_181_317
    assert trinity["financial_metrics_non_additive"]["fy2024_non_overlapping_known_questioned_costs_usd"] == 1_766_142

    records = [
        {
            "id": d["id"],
            "auditee_name": d["auditee_name"],
            "city": d["auditee_city"],
            "ein": d["ein"],
            "uei": d["uei"],
            "auditor_firm": d["auditor_firm"],
            "skeptic_verdict": verdicts_by_id[d["id"]]["verdict"],
            "skeptic_caveat": verdicts_by_id[d["id"]]["caveats"],
            "report_ids": [r["report_id"] for r in d["fac_reports"]],
            "financial_metrics_non_additive": copy.deepcopy(d["financial_metrics_non_additive"]),
        }
        for d in fac_data["discoveries"]
    ]

    out = {
        "aggregation_policy": "non_additive",
        "aggregation_note": (
            "Strictly non-additive: SEFA federal expenditures, Single Audit questioned costs (strictly "
            "deduplicated where findings share FAINs or multi-year housing loan portfolios), and USASpending "
            "obligations are never summed across measure types or overlapping fiscal years."
        ),
        "auditees_count": len(records),
        "fac_reports_count": sum(len(r["report_ids"]) for r in records),
        "records": records,
    }
    _assert_hygiene_clean(out, "track2_fac_fraud_text")
    return out


def compute_track3_muni_checkbook_sanctions(
    muni_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 3: SF OpenBook & Checkbook L.A. × CA OAG / IRS Sanctions & Threshold Splitting."""
    by_id = {d["id"]: d for d in muni_data["discoveries"]}
    assert len(by_id) == 6

    propq = by_id["w17-sf-propq-unbid-sub10k-po-splitting-rec-adm-puc-2022-2027"]
    charter = by_id["w17-sf-charter-9118b-sub10m-contract-cliff-dph-hom-2022-2026"]
    apple = by_id["w17-la-the-apple-orchard-delinquent-oag-564m-graffiti-2022-2026"]
    mothers = by_id["w17-la-mothers-in-action-dual-irs-revoked-oag-delinquent-2023-2026"]
    grand = by_id["w17-la-grand-hope-park-delinquent-oag-trust-fund-165m-2022-2027"]
    globalsf = by_id["w17-sf-globalsf-dual-oag-delinquent-irs-revoked-oewd-120m-2020-2023"]

    assert propq["amount_low_usd"] == 3_063_163.05
    assert propq["amount_high_usd"] == 6_258_862.84
    assert sum(v["propq_notbid_9k_to_9999_count"] for v in propq["verified_vendor_breakdowns"]) == 637
    assert charter["statistical_proof"]["cqi5_hm2d_prime_contractor_histogram_start_2022_plus"]["9750000_to_9999999"] == 99
    assert charter["statistical_proof"]["cqi5_hm2d_prime_contractor_histogram_start_2022_plus"]["10000000_to_10249999"] == 9
    assert apple["public_funds_verified"]["fy2022_fy2026_total_usd"] == 5_639_572.32
    assert apple["public_funds_verified"]["fy2020_fy2026_total_usd"] == 7_223_581.25
    assert mothers["public_funds_verified"]["paid_during_34mo_irs_revocation_window_usd"] == 624_500.00
    assert mothers["public_funds_verified"]["revocation_window_txn_count"] == 44
    assert grand["public_funds_verified"]["fy2022_fy2027_total_usd"] == 1_652_346.30
    assert grand["public_funds_verified"]["fy2020_fy2027_total_usd"] == 2_304_305.70
    assert globalsf["public_funds_verified"]["fy2020_fy2023_vouchers_paid_usd"] == 1_200_698.39

    out = {
        "aggregation_policy": "non_additive",
        "aggregation_note": (
            "Strictly non-additive: SF Prop Q unbid PO totals ($6.26M), SF Charter § 9.118(b) stacked "
            "multi-year contract ceilings ($149.31M), and municipal payments to CA OAG delinquent or "
            "IRS-revoked nonprofits are distinct procurement/registry measures and are never summed."
        ),
        "discoveries_count": 6,
        "sf_propq_splitting": {
            "id": propq["id"],
            "skeptic_verdict": verdicts_by_id[propq["id"]]["verdict"],
            "skeptic_caveat": verdicts_by_id[propq["id"]]["caveats"],
            "six_vendor_propq_po_count": 637,
            "six_vendor_propq_total_usd": propq["amount_high_usd"],
            "rec_top3_propq_total_usd": propq["amount_low_usd"],
            "vendors": [
                {
                    "department": v["department"],
                    "vendor": v["vendor"],
                    "propq_9k_9999_count": v["propq_notbid_9k_to_9999_count"],
                    "propq_9k_9999_usd": v["propq_notbid_9k_to_9999_usd"],
                    "pos_9500_to_9999_99": v["pos_9500_to_9999_99"],
                    "pos_10000_to_10500": v["pos_10000_to_10500"],
                    "same_day_multi_po_dates": v["same_day_multi_po_dates"],
                }
                for v in propq["verified_vendor_breakdowns"]
            ],
        },
        "sf_charter_9118b_cliff": {
            "id": charter["id"],
            "skeptic_verdict": verdicts_by_id[charter["id"]]["verdict"],
            "skeptic_caveat": verdicts_by_id[charter["id"]]["caveats"],
            "cliff_9750k_to_9999k": 99,
            "cliff_10000k_to_10249k": 9,
            "cliff_ratio": "11.00 to 1",
            "contracts_9900k_to_9999k": 71,
            "stacked_four_vendor_agreed_usd": charter["amount_high_usd"],
            "statutory_and_oversight_caveat": (
                "Charter § 9.118(b) applies to cumulative multi-year anticipated contract expenditures >= $10M "
                "(or terms > 10 years, exempting construction). Staying below $10M bypasses Board of Supervisors "
                "legislative approval, though DPH contracts still undergo SF Health Commission review; some stacked "
                "contracts stem from distinct RFPs (e.g., Felton Institute RFPs 7310, 8667, 8816), whereas RAMS's "
                "3 consecutive sub-$10M IDs under single solicitation RFGA 7089 ($29.70M) and the 11.00-to-1 citywide "
                "cliff reflect threshold-hugging."
            ),
        },
        "sanctioned_municipal_payees": [
            {
                "id": apple["id"],
                "entity_name": apple["entity_name"],
                "ein": apple["identifiers"]["ein"],
                "ca_oag_reg": apple["identifiers"]["ca_oag_reg_number"],
                "city": "Los Angeles",
                "fy2022_fy2026_usd": apple["public_funds_verified"]["fy2022_fy2026_total_usd"],
                "fy2020_fy2026_usd": apple["public_funds_verified"]["fy2020_fy2026_total_usd"],
                "skeptic_verdict": verdicts_by_id[apple["id"]]["verdict"],
                "skeptic_caveat": verdicts_by_id[apple["id"]]["caveats"],
            },
            {
                "id": mothers["id"],
                "entity_name": mothers["entity_name"],
                "ein": mothers["identifiers"]["ein"],
                "ca_oag_reg": mothers["identifiers"]["ca_oag_reg_number"],
                "city": "Los Angeles",
                "paid_during_irs_revocation_window_usd": mothers["public_funds_verified"]["paid_during_34mo_irs_revocation_window_usd"],
                "revocation_window_txns": mothers["public_funds_verified"]["revocation_window_txn_count"],
                "skeptic_verdict": verdicts_by_id[mothers["id"]]["verdict"],
                "skeptic_caveat": verdicts_by_id[mothers["id"]]["caveats"],
            },
            {
                "id": grand["id"],
                "entity_name": grand["entity_name"],
                "ein": grand["identifiers"]["ein"],
                "ca_oag_reg": grand["identifiers"]["ca_oag_reg_number"],
                "city": "Los Angeles",
                "fy2022_fy2027_usd": grand["public_funds_verified"]["fy2022_fy2027_total_usd"],
                "fy2020_fy2027_usd": grand["public_funds_verified"]["fy2020_fy2027_total_usd"],
                "skeptic_verdict": verdicts_by_id[grand["id"]]["verdict"],
                "skeptic_caveat": verdicts_by_id[grand["id"]]["caveats"],
            },
            {
                "id": globalsf["id"],
                "entity_name": globalsf["entity_name"],
                "ein": globalsf["identifiers"]["ein"],
                "ca_oag_reg": globalsf["identifiers"]["ca_oag_reg_number"],
                "city": "San Francisco",
                "fy2020_fy2023_vouchers_usd": globalsf["public_funds_verified"]["fy2020_fy2023_vouchers_paid_usd"],
                "fy2022_fy2023_vouchers_usd": globalsf["public_funds_verified"]["fy2022_fy2023_vouchers_paid_usd"],
                "temporal_caveat": (
                    "All $1,200,698.39 in SF OEWD payments occurred during GlobalSF's CA OAG delinquency "
                    "(FY2020–July 2022), more than 3 years BEFORE its Nov. 15, 2025 IRS 501(c)(3) auto-revocation."
                ),
                "skeptic_verdict": verdicts_by_id[globalsf["id"]]["verdict"],
                "skeptic_caveat": verdicts_by_id[globalsf["id"]]["caveats"],
            },
        ],
    }
    _assert_hygiene_clean(out, "track3_muni_checkbook_sanctions")
    return out


def compute_track4_cms_medicare_outliers(
    cms_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 4: California CY 2024 CMS Medicare Q4xxx Surge & <11-Bene Suppression Blindspot.
    Applies exact structured-JSON corrections: Mbugua 99.66% ($8,624,709.09) across 5 visible
    codes ($29,039.39 visible) and Gautam $4.56M ($4,556,307.41 / 20.04%) suppressed."""
    agg = cms_data["california_q4xxx_statewide_aggregate_growth"]
    assert agg["cy2022"]["visible_medicare_payment"] == 150_114_531.05
    assert agg["cy2023"]["visible_medicare_payment"] == 330_069_870.99
    assert agg["cy2024"]["visible_medicare_payment"] == 999_553_060.71
    assert agg["two_year_growth_multiple_2022_to_2024"] == 6.66

    providers_flat = []
    for disc in cms_data["discoveries"]:
        for p in disc["providers"]:
            assert p["hhs_oig_leie_excluded"] is False
            providers_flat.append(
                {
                    "discovery_id": disc["id"],
                    "skeptic_verdict": verdicts_by_id[disc["id"]]["verdict"],
                    "npi": p["npi"],
                    "provider_name": p["provider_name"],
                    "credentials": p.get("credentials"),
                    "provider_type": p["provider_type"],
                    "city": disc["city"],
                    "county": disc["county"],
                    "hhs_oig_leie_excluded": False,
                    "cy2024_total_medicare_payment": p["cy2024_total_medicare_payment"],
                    "cy2024_total_beneficiaries": p["cy2024_total_beneficiaries"],
                    "cy2024_payment_per_beneficiary": p["cy2024_payment_per_beneficiary"],
                    "cy2024_visible_q4xxx_payment": p["cy2024_visible_q4xxx_payment"],
                    "cy2024_visible_all_hcpcs_payment": p["cy2024_visible_all_hcpcs_payment"],
                    "cy2024_cms_suppressed_under_11_bene_payment": p["cy2024_cms_suppressed_under_11_bene_payment"],
                    "cy2024_cms_suppressed_share_pct": p["cy2024_cms_suppressed_share_pct"],
                    "cy2024_visible_hcpcs_code_count": len(p["top_cy2024_hcpcs_codes"]),
                    "cy2023_total_medicare_payment": p["cy2023_total_medicare_payment"],
                }
            )

    assert len(providers_flat) == 10
    by_npi = {p["npi"]: p for p in providers_flat}
    # Assert exact skeptic-verified hygiene corrections
    mbugua = by_npi["1437705662"]
    assert mbugua["cy2024_cms_suppressed_share_pct"] == 99.66
    assert mbugua["cy2024_cms_suppressed_under_11_bene_payment"] == 8_624_709.09
    assert mbugua["cy2024_visible_all_hcpcs_payment"] == 29_039.39
    assert mbugua["cy2024_visible_hcpcs_code_count"] == 5

    gautam = by_npi["1891791703"]
    assert gautam["cy2024_cms_suppressed_under_11_bene_payment"] == 4_556_307.41
    assert gautam["cy2024_cms_suppressed_share_pct"] == 20.04

    combined_cy24_10_npis = round(sum(p["cy2024_total_medicare_payment"] for p in providers_flat), 2)
    assert combined_cy24_10_npis == 149_944_657.22

    out = {
        "aggregation_policy": "non_additive",
        "aggregation_note": (
            "Strictly non-additive statistical anomaly benchmarks: statewide visible Q4xxx totals ($999.55M "
            "CY2024) exclude <11-beneficiary suppressed rows and are never summed with individual provider "
            "two-year totals or non-Medicare datasets. Zero criminal charges and zero OIG LEIE exclusions."
        ),
        "defamation_guardrail": cms_data["metadata"]["defamation_and_evidentiary_guardrail"],
        "statewide_q4xxx_growth": copy.deepcopy(agg),
        "unreported_npis_count": len(providers_flat),
        "combined_10_npi_cy2024_medicare_payment_usd": combined_cy24_10_npis,
        "oig_leie_excluded_count": 0,
        "criminal_charges_count": 0,
        "providers": providers_flat,
    }
    _assert_hygiene_clean(out, "track4_cms_medicare_outliers")
    return out


def build_wave17_headline_discoveries() -> list[dict[str, Any]]:
    """Build 4 strictly non-additive, skeptic-verified Wave 17 featured forensic discoveries."""
    discoveries = [
        {
            "id": "fd-wave17-irs-2025-diversions-and-defaulted-loans",
            "module": "nonprofit_990",
            "kicker": "Wave 17 · 2025 IRS TEOS XML Bulk Scan (16 ZIPs, 748,906 Returns)",
            "stat_display": "$850K Trust · $2.19M Default · $3.75M C-Suite",
            "title": "2025 IRS 990 XML Scan: SBCC Foundation $850K Unapproved Trust Grant, SCUHS $2.19M Defaulted President-Linked Loan, Unicare $3.75M C-Suite Self-Dealing & Kaiser $1.50M Thefts",
            "summary": (
                "Bulk-parsing all 16 live 2025 IRS TEOS Form 990 XML ZIP batches (748,906 returns; 4,255 CA charities with "
                "GovernmentGrantsAmt >= $100K) uncovered 6 previously unreported California disclosures: (1) The Foundation for "
                "Santa Barbara City College (EIN 95-3234551; $1.20M gov grants) swore under Part VI Line 5 to an unapproved, "
                "unreturned $850,000 re-grant (from other charities' funds, not general funds) to a noncharitable trust, reported "
                "to the CA Attorney General after involved individuals departed; (2) Kaiser Foundation Hospitals (EIN 94-1105628; "
                "$298.3M gov grants) disclosed two law-enforcement-referred asset thefts totaling $1,500,000 ($500K + $1.00M; "
                "~$45K reimbursed -> $1,455,000 net loss, representing 0.004% of $38.20B annual revenue); (3) Western Center on "
                "Law & Poverty ($2.08M gov grants) disclosed a $563,362 external BEC wire-impersonation diversion that was 99.998% "
                "recovered ($563,351 recouped), leaving just an $11 net loss; (4) Southern California University of Health Sciences "
                "(EIN 95-0948050; $4.30M federal awards) lawfully disclosed a board-approved, written Schedule L Part II loan of "
                "$2,186,302 to Integrative Practitioners Corporation (49%-owned by retiring President John Scaringe) marked "
                "DefaultInd=1 with BalanceDueAmt=$0; (5) Unicare Community Health Center ($13.22M HHS grants) lawfully disclosed "
                "$3,749,640 in single-year Schedule L Part IV payments across 5 C-suite-owned landlord/billing/call-center firms "
                "(SharingOfRevenuesInd=0) amid -$1.98M negative net assets; and (6) Salinas Regional Sports Authority ($2.72M gov "
                "grants) lawfully disclosed a $7,098,588 construction fee to board-member-controlled Don Chapin Co. under a written "
                "COI recusal policy ($0 board pay). Strictly non-additive across diversions and lawful Schedule L disclosures."
            ),
            "ethics_tag": "Strictly Non-Additive · Raw 2025 IRS TEOS XML Verified (Diversions vs. Lawful Schedule L Separated)",
            "source_url": "https://apps.irs.gov/pub/epostcard/990/xml/2025/2025_TEOS_XML_05A.zip",
            "source_label": "IRS 2025 TEOS Form 990 XML Bulk Batches (05A, 07A, 11B, 11C) & USASpending.gov",
        },
        {
            "id": "fd-wave17-fac-collusion-coi-and-questioned-costs",
            "module": "nonprofit_990",
            "kicker": "Wave 17 · GSA FAC Single Audit Full-Text Miner (FY2023–FY2025)",
            "stat_display": "$4.11M TEFAP · $3.05M Prime · $2.18M SDCCD",
            "title": "Unreported FAC Single Audits: Su Casa Admitted Internal Collusion, Next Move Compliance-Officer COI, Salvation Army $4.11M TEFAP, Prime $3.05M, SDCCD $2.18M & Trinity $1.77M",
            "summary": (
                "Full-text mining of GSA Federal Audit Clearinghouse findings_text.csv across California FY2023–FY2025 Single "
                "Audits surfaced 6 previously unreported audit disclosures (12 FAC reports): (1) Su Casa Community Housing "
                "(Encinitas, FY25 $2.08M SEFA) drew Finding 2025-002 for unquantified personal expenses charged to its HUD project "
                "and management's verbatim admission of 'collusion among individuals responsible for reviewing and approving "
                "expenditures'; (2) Next Move Homeless Services (Sacramento, FY25 $3.51M SEFA, accepted Dec. 1, 2026) disclosed "
                "a related-party vendor conflict involving an employee overseeing program compliance (administratively mitigated, "
                "$0 QC on 2025-002) plus $24,980 missing-lease questioned costs (2025-001) and 15/16 undocumented rent files; "
                "(3) The Salvation Army Golden State Division (SF) filed 3 Single Audits in a 60-day Q2 2026 burst showing "
                "$4,113,343 in 3-year repeat USDA TEFAP eligibility questioned costs (+$43,861 POP; missing Sub-ERA/EFA-7 forms, "
                "not proven food theft; shared UEI LF19U9DKFQM6 caveat); (4) Prime Healthcare Foundation (Ontario) logged "
                "$3,052,922 in non-overlapping FY24–FY25 procurement questioned costs (excluding overlapping $153,169; caveat: "
                "2 of 3 questioned FY24 grants funded its Riverdale, GA hospital subsidiary consolidated on the CA parent audit); "
                "(5) San Diego CCD logged $2,181,317 in FY24 payroll questioned costs (14/14 CTE & 25/30 Title III/V staff lacked "
                "time-and-effort records; caveat: remediated in FY25 with no repeat); and (6) County of Trinity logged a partial "
                "Adverse GAAP opinion (limited specifically to Waterworks District No. 1 component unit; unmodified on primary "
                "County units) and $1,766,142 in non-overlapping FY24 CDBG/HOME loan-monitoring questioned costs. Strictly non-additive."
            ),
            "ethics_tag": "Strictly Non-Additive · Live GSA FAC findings_text.csv Verbatim Verified (All Skeptic Caveats Preserved)",
            "source_url": "https://app.fac.gov/dissemination/summary/2025-12-GSAFAC-0000424937",
            "source_label": "GSA Federal Audit Clearinghouse (FAC Bulk Dissemination Tables) & USASpending.gov",
        },
        {
            "id": "fd-wave17-sf-la-checkbook-splitting-and-sanctions",
            "module": "payroll_it",
            "kicker": "Wave 17 · SF OpenBook & Checkbook L.A. × CA OAG / IRS Registries",
            "stat_display": "637 Prop Q POs · 11.0× $10M Cliff · $11.35M Sanctioned",
            "title": "SF Unbid Prop Q Sub-$10K PO Splitting ($6.26M, 146-to-0 Cliff), SF 11.0× Sub-$10M Charter § 9.118(b) Cliff & LA/SF Payments to CA OAG Delinquent / IRS-Revoked Nonprofits",
            "summary": (
                "Live Socrata API mining of SF OpenBook (n9pm-xkyq, cqi5-hm2d) and Checkbook L.A. (pggv-e4fn, 5662-zu2k) "
                "cross-matched against CA OAG 'May Not Operate' (49,556 records) and IRS Auto-Revocation (138,193 CA rows) "
                "uncovered 6 unreported municipal findings: (1) SF REC, ADM/GSA, and PUC issued 637 'PROP Q AUTHORITY NOT BID' "
                "POs in $9,000–$9,999.99 totaling $6,258,862.84 ($3.06M REC top 3) to 6 repeat vendors — including 146-to-0 "
                "(Romeo Packing), 74-to-0 (Classic Amusement), and 87-to-1 (Rolling Stock) cliffs at $10,000 and up to 9 same-day "
                "POs (administrative procurement red flag under SF Admin Code § 21.03(a), not criminal fraud); (2) SF Supplier "
                "Contracts exhibit an 11.00-to-1 cliff below the $10M Charter § 9.118(b) Board of Supervisors cap (99 contracts in "
                "$9.75M–$9.999M vs. 9 in $10.00M–$10.249M; $149.31M across 4 repeat-stacking vendors including RAMS's 3 consecutive "
                "IDs under single solicitation RFGA 7089 — caveated for multi-year cap scope, SF Health Commission oversight, and "
                "distinct-RFP scoping such as Felton's RFPs 7310/8667/8816); and (3) four sanctioned nonprofit payees verified via "
                "EIN/Vendor-ID/ZIP triangulation: LA paid The Apple Orchard $5.64M FY22–26 ($7.22M FY20–26; CA OAG Delinquent since "
                "2008), Mothers-in-Action $624,500 across 44 txns DURING its 34-month IRS 501(c)(3) auto-revocation window (May "
                "2023–Feb 2026; CA OAG Delinquent since 2005), and Grand Hope Park $1.65M FY22–27 ($2.30M FY20–27; CA OAG Delinquent "
                "since 2006), while SF OEWD paid GlobalSF $1.20M in FY20–July 2022 during its 2018 CA OAG delinquency — explicitly "
                "more than 3 years BEFORE its Nov. 15, 2025 IRS revocation. Strictly non-additive."
            ),
            "ethics_tag": "Strictly Non-Additive · Live DataSF, Checkbook L.A., CA OAG & IRS Registries (Non-Criminal Framing)",
            "source_url": "https://data.sfgov.org/City-Management-and-Ethics/Vendor-Payments-Vouchers-/n9pm-xkyq",
            "source_label": "DataSF OpenBook (n9pm-xkyq, cqi5-hm2d), Checkbook L.A. (pggv-e4fn), CA OAG & IRS",
        },
        {
            "id": "fd-wave17-cms-q4xxx-surge-and-suppression-blindspot",
            "module": "hidden_blindspots",
            "kicker": "Wave 17 · Live CMS Medicare Part B APIs × NPPES × OIG LEIE (Zero Overlap)",
            "stat_display": "$999.55M CA Q4xxx (+203%) · $1.13M/Bene · 99.89% Hidden",
            "title": "California CY 2024 CMS Medicare Q4xxx Skin-Substitute Surge ($999.55M Visible, 6.66× Since CY22) & <11-Beneficiary Suppression Blindspot Across 10 Unreported NPIs ($149.94M)",
            "summary": (
                "Live CY 2022–2024 data.cms.gov Provider & Service API analysis (zero overlap with 163 existing NPIs; 0 criminal "
                "charges, 0 FCA settlements, 0 HHS OIG LEIE exclusions — strictly verifiable CMS statistical billing anomalies) "
                "found California's visible Q4xxx skin-substitute spending surged 6.66× from $150.11M (CY22) to $330.07M (CY23) "
                "to $999.55M (CY24, +202.83% YoY across 400 NPIs) — and exceeds $1.0B once CMS's <11-beneficiary suppression is "
                "included. Ten unreported clinicians collected $149.94M in CY24: (1) Fresno podiatrist Dr. Shawn Cazzell ($15.86M "
                "across 14 patients = $1.13M/bene, #2 in CA, 3,947.7× CA Podiatry median/bene, after $0 in CY23; published "
                "wound-care researcher) & partner Dr. Emmy Oji ($2.40M); (2) Beaumont PT Patrick Black ($22.90M CY23–24; $8.42M "
                "CY24 = 199.7× CA PT median); (3) Corona Del Mar dermatologists Dr. Catherine Lee & Dr. Mark Tran ($43.68M CY24 / "
                "$62.75M CY23–24); (4) two independent Corona physicians (distinct addresses, no corporate/clinical affiliation "
                "implied): Dr. Michael Sedrak ($17.85M / 84 patients, 99.4% Q4xxx) & Dr. Qais Ayouby ($22.18M); (5) Barstow/"
                "Helendale group internist Dr. Ravindra Gautam ($40.09M CY23–24; $22.74M CY24 with $4.56M [$4,556,307.41 / 20.04%] "
                "suppressed); and (6) the CMS <11-beneficiary suppression blindspot exemplified by Shafter PA Nathan Allen "
                "($8.16M / 21 patients, 99.89% [$8,151,125.66] suppressed) & Elk Grove NP Milka Mbugua ($8.65M / 48 patients, "
                "99.66% [$8,624,709.09] suppressed across 5 visible codes totaling $29,039.39). High utilization is NOT proof of "
                "unlawful billing; warrants clinical-documentation review."
            ),
            "ethics_tag": "Statistical Billing Anomaly Only · 0 Criminal Charges · 0 OIG LEIE Exclusions (CMS Live APIs)",
            "source_url": "https://data.cms.gov/provider-summary-by-type-of-service/medicare-physician-other-practitioners/medicare-physician-other-practitioners-by-provider-and-service",
            "source_label": "CMS Medicare Physician & Other Practitioners APIs (CY2022–2024), NPPES v2.1 & HHS OIG LEIE",
        },
    ]
    _assert_hygiene_clean(discoveries, "wave17_headline_discoveries")
    return discoveries


def build_wave17_cases() -> list[dict[str, Any]]:
    """Build 12 skeptic-verified Wave 17 audited cases (strictly improper_payments or unverified_spending)."""
    cases: list[dict[str, Any]] = [
        {
            "id": "w17-sbcc-foundation-unapproved-noncharitable-trust-grant-2022-2025",
            "title": "The Foundation for Santa Barbara City College: Sworn $850,000 Unapproved, Unreturned Grant to a Noncharitable Trust Reported to the CA Attorney General (2022–2025)",
            "short_title": "SBCC Foundation ($850K Unapproved Trust Grant)",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "improper_payments",
            "severity_label": "Sworn IRS Form 990 Part VI Line 5 Material Asset Diversion",
            "agency": "The Foundation for Santa Barbara City College (EIN 95-3234551)",
            "amount_low_usd": 850000,
            "amount_high_usd": 850000,
            "amount_display": "$850,000 unreturned grant",
            "amount_basis": (
                "Sworn TY2023 IRS Form 990 Part VI Section A Line 5 / Schedule O unapproved, unreturned $850,000 grant "
                "to a noncharitable trust (separate from $1,204,373 GovernmentGrantsAmt, $1,084,846 in USASpending "
                "federal prime awards, and $9.25M total revenue)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": 0,
            "timeframe": "2022–2025",
            "era": "2018–2026",
            "region": "Central Coast / Southern California",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": "Strictly non-additive: single-filing sworn Form 990 diversion ($850,000) is never summed with $1.20M GovernmentGrantsAmt or $1.08M USASpending awards.",
            "summary": (
                "In its May 10, 2025 TY2023 IRS Form 990 XML filing (202521309349300542_public.xml in 2025_TEOS_XML_05A.zip), "
                "The Foundation for Santa Barbara City College (EIN 95-3234551; $1,204,373 in sworn GovernmentGrantsAmt and "
                "$1,084,846 across 4 USASpending.gov USDA/EPA/NSF prime awards) checked MaterialDiversionOrMisuseInd=1 and "
                "disclosed in Schedule O that an $850,000 grant was made in August 2022 to a noncharitable trust without "
                "Foundation Board approval of either the grant or the trust's creation. The Foundation stated the grant did "
                "not appear to be for a charitable purpose or consistent with use restrictions, noted it was a re-grant of "
                "funds from other charities rather than Foundation general funds, confirmed involved individuals are no longer "
                "affiliated, made a legal demand on the trustees (who have not returned the funds), and notified and is "
                "cooperating with the California Attorney General. Zero local or national press coverage found."
            ),
            "where_money_went": [
                {
                    "entity": "Unidentified Noncharitable Trust (Form 990 Schedule O)",
                    "role": "Unapproved Re-Grant Recipient",
                    "amount_note": "$850,000 granted in August 2022 without Board approval; trustees have not complied with legal demand to unwind and return funds.",
                    "entity_type": "Noncharitable Trust",
                }
            ],
            "oversight_findings": [
                "IRS Form 990 XML 202521309349300542_public.xml (filed May 10, 2025): Sworn Part VI Line 5 confirms $850,000 unapproved, unreturned grant to a noncharitable trust.",
                "USASpending.gov confirms 4 direct federal prime awards totaling $1,084,846 (NSF 2400982 $649,927; NSF 2100405 $299,974; EPA 98T11201 $99,945; USDA).",
            ],
            "agency_response": (
                "Schedule O reports the Board retained expert counsel, notified the California Attorney General, reinstated "
                "in-person dual check signing above set thresholds, instituted regular Board disbursement reporting, created "
                "a fiscal agent policy, and re-educated Board and staff on fiduciary obligations and COI/whistleblower rules."
            ),
            "reforms_status": "Implemented",
            "sources": [
                {
                    "title": "IRS 2025 TEOS Form 990 XML Batch 05A — Foundation for SBCC (Object 202521309349300542)",
                    "url": "https://apps.irs.gov/pub/epostcard/990/xml/2025/2025_TEOS_XML_05A.zip",
                    "publisher": "Internal Revenue Service (TEOS)",
                    "date": "2025-05-10",
                },
                {
                    "title": "ProPublica Nonprofit Explorer — The Foundation for Santa Barbara City College (EIN 95-3234551)",
                    "url": "https://projects.propublica.org/nonprofits/organizations/953234551",
                    "publisher": "ProPublica",
                    "date": "2025-05-10",
                },
            ],
        },
        {
            "id": "w17-scuhs-unicare-kaiser-irs-2025-xml-diversions-and-insider-deals-2024-2025",
            "title": "2025 IRS Form 990 XML Deep Scan: SCUHS $2.19M Defaulted President-Linked Loan, Unicare $3.75M C-Suite Transactions, Kaiser $1.50M Thefts, WCLP $563K BEC ($11 Net) & Salinas $7.10M Board-Linked Construction",
            "short_title": "2025 IRS XML: SCUHS, Unicare, Kaiser, WCLP & Salinas",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Sworn 2025 Form 990 Diversions & Lawful Schedule L Governance Disclosures",
            "agency": "SCUHS (EIN 95-0948050), Unicare CHC (EIN 95-4746420), Kaiser Foundation Hospitals (EIN 94-1105628), WCLP (EIN 95-2897721) & Salinas Regional Sports Authority (EIN 80-0291222)",
            "amount_low_usd": 1455000,
            "amount_high_usd": 7098588,
            "amount_display": "$1.46M net thefts · $2.19M loan · $3.75M / $7.10M Sched L",
            "amount_basis": (
                "Strictly non-additive single-filing 2025 IRS TEOS XML figures (never summed): Kaiser Foundation Hospitals "
                "$1,500,000 gross ($1,455,000 net) asset thefts; WCLP $563,362 gross external BEC ($11 net loss after "
                "99.998% recovery); SCUHS $2,186,302 defaulted Schedule L Part II loan (BalanceDueAmt=$0); Unicare CHC "
                "$3,749,640 Schedule L Part IV; and Salinas Regional Sports Authority $7,098,588 Schedule L Part IV."
            ),
            "original_estimate_usd": None,
            "recovered_usd": 608351,
            "timeframe": "2023–2026",
            "era": "2018–2026",
            "region": "Statewide",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": "Strictly non-additive: never sum Part VI Line 5 diversions (Kaiser, WCLP) with lawful Schedule L Part II/IV governance disclosures (SCUHS, Unicare, Salinas).",
            "summary": (
                "Scanning all 16 live 2025 IRS TEOS Form 990 XML ZIP batches (748,906 returns) surfaced five additional "
                "unreported California taxpayer-funded nonprofit disclosures (strictly separating sworn Part VI Line 5 "
                "diversions from lawful Schedule L disclosures): (1) Southern California University of Health Sciences "
                "(Whittier, EIN 95-0948050; $4.30M federal awards) lawfully disclosed a board-approved, written Schedule L "
                "Part II loan of $2,186,302 to Integrative Practitioners Corporation (49%-owned by retiring President John "
                "Scaringe) marked DefaultInd=1 with BalanceDueAmt=$0 (no allegation of illegality); (2) Unicare Community "
                "Health Center (Ontario FQHC, EIN 95-4746420; $13.22M HHS grants) lawfully disclosed $3,749,640 in TY2023 "
                "Schedule L Part IV payments across 5 C-suite-owned landlord, billing, and call-center companies ($1.86M "
                "Call Noor, $748K 123 West East Street LLC, $576K AEG Billing, $289K Silver Lake Co., $275K Silver Lake AEG; "
                "SharingOfRevenuesInd=0 on all 5 lines, written COI policy) while ending FY2024 with -$1,980,995 negative net "
                "assets; (3) Kaiser Foundation Hospitals (Oakland, EIN 94-1105628; $298.3M gov grants) swore to two asset "
                "thefts ($500,000 and $1,000,000 with ~$45,000 reimbursed -> $1,455,000 net loss, 0.004% of $38.20B revenue), "
                "both referred to law enforcement; (4) Western Center on Law & Poverty (LA, EIN 95-2897721; $2.08M gov grants) "
                "disclosed an external BEC wire-impersonation loss of $563,362 that was 99.998% recovered ($563,351 recouped), "
                "reducing net loss to just $11; and (5) Salinas Regional Sports Authority (EIN 80-0291222; $2.72M gov grants) "
                "lawfully disclosed a $7,098,588 construction fee to board-member-controlled Don Chapin Co. (unpaid director, "
                "formal director-recusal and due-diligence COI policy disclosed in Schedule O, SharingOfRevenuesInd=0)."
            ),
            "where_money_went": [
                {
                    "entity": "Integrative Practitioners Corporation (49%-owned by SCUHS President John Scaringe)",
                    "role": "Lawful Schedule L Part II Insider Loan Recipient",
                    "amount_note": "$2,186,302 original principal marked DefaultInd=1, BalanceDueAmt=$0 (BoardOrCommitteeApprovalInd=1, WrittenAgreementInd=1).",
                    "entity_type": "Related-Party Corporation",
                },
                {
                    "entity": "Five Unicare C-Suite-Owned Entities (Call Noor, AEG Billing, 3 Clinic Landlord LLCs)",
                    "role": "Lawful Schedule L Part IV Related-Party Vendors",
                    "amount_note": "$3,749,640 single-year payments (SharingOfRevenuesInd=0) while Unicare reported -$1.98M ending net assets.",
                    "entity_type": "Related-Party Vendors",
                },
                {
                    "entity": "Don Chapin Co. (Board-Member-Controlled Civil Contractor)",
                    "role": "Lawful Schedule L Part IV Construction Contractor",
                    "amount_note": "$7,098,588 construction fee under Salinas Regional Sports Authority's written COI recusal policy ($0 director pay).",
                    "entity_type": "Related-Party Contractor",
                },
            ],
            "oversight_findings": [
                "Raw 2025 IRS TEOS XML verification (batches 05A, 07A, 11B, 11C): exact XML tags independently verified by skeptic auditor across all 5 filings.",
                "Strict framing guardrails: WCLP's $563,362 loss was external BEC with 99.998% recovery ($11 net loss); SCUHS, Unicare, and Salinas are lawful Schedule L disclosures with COI policies, not allegations of illegality.",
            ],
            "agency_response": (
                "Kaiser Foundation Hospitals and WCLP both referred thefts to law enforcement and strengthened internal "
                "controls; SCUHS, Unicare, and Salinas each disclosed formal written Board COI policies in Schedule O."
            ),
            "reforms_status": "Under Review",
            "sources": [
                {
                    "title": "IRS 2025 TEOS Form 990 XML Batch 07A — SCUHS (Object 202501969349302070)",
                    "url": "https://apps.irs.gov/pub/epostcard/990/xml/2025/2025_TEOS_XML_07A.zip",
                    "publisher": "Internal Revenue Service (TEOS)",
                    "date": "2025-07-15",
                },
                {
                    "title": "IRS 2025 TEOS Form 990 XML Batch 11C — Kaiser Foundation Hospitals & WCLP",
                    "url": "https://apps.irs.gov/pub/epostcard/990/xml/2025/2025_TEOS_XML_11C.zip",
                    "publisher": "Internal Revenue Service (TEOS)",
                    "date": "2025-11-17",
                },
                {
                    "title": "IRS 2025 TEOS Form 990 XML Batch 11B — Salinas Regional Sports Authority (Object 202543209349300814)",
                    "url": "https://apps.irs.gov/pub/epostcard/990/xml/2025/2025_TEOS_XML_11B.zip",
                    "publisher": "Internal Revenue Service (TEOS)",
                    "date": "2025-11-15",
                },
            ],
        },
        {
            "id": "w17-su-casa-community-housing-personal-expenses-collusion-2025",
            "title": "Su Casa Community Housing (Encinitas): FY2025 HUD Single Audit Documents Personal Expenses Charged to Project & Management Admission of Internal Approval 'Collusion'",
            "short_title": "Su Casa Community Housing (Personal Expenses & Collusion)",
            "domain": "Homelessness & Housing",
            "taxonomy_id": "unverified_spending",
            "severity_label": "FAC Single Audit Material Weakness & Admitted Internal Collusion",
            "agency": "Su Casa Community Housing (Encinitas, CA; EIN 33-0623580) / HUD Multifamily Housing",
            "amount_low_usd": 2082397,
            "amount_high_usd": 2082397,
            "amount_display": "$2.08M FY25 SEFA (personal expenses unquantified)",
            "amount_basis": (
                "FY2025 Single Audit total SEFA federal expenditures ($2,082,397); the exact dollar amount of personal "
                "expenses charged to the HUD project in Finding 2025-002 is not quantified in FAC findings_text and "
                "$2,082,397 must NOT be described as the amount diverted."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2025–2026",
            "era": "2018–2026",
            "region": "San Diego County",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": "Strictly non-additive: $2,082,397 is total FY2025 HUD SEFA exposure, NOT the quantified amount of personal expenses.",
            "summary": (
                "Previously unreported FY2025 GSA FAC Single Audit (2025-12-GSAFAC-0000424937, accepted Aug. 3, 2026, "
                "audited by Leaf & Cole, LLP; $2,082,397 SEFA federal expenditures) for Encinitas HUD affordable-housing "
                "nonprofit Su Casa Community Housing (EIN 33-0623580) abruptly reversed two prior clean low-risk years "
                "(FY2023–FY2024). In Finding 2025-002 ('Personal Expenses Charged To The Project'), auditors identified "
                "personal expenses charged and expensed to the HUD project in violation of the HUD Regulatory Agreement "
                "(exact dollar amount unquantified in FAC findings_text). Management's verbatim response attributed the "
                "breakdown to 'collusion among individuals responsible for reviewing and approving expenditures,' noted "
                "turnover in key personnel and Board leadership, and replaced the prior management company (Finding 2025-001 "
                "also flagged untimely invoice approvals across fiscal periods). No criminal conviction is alleged."
            ),
            "where_money_went": [
                {
                    "entity": "Su Casa Community Housing HUD Project (Finding 2025-002)",
                    "role": "Unquantified Personal Expenses Charged to Project",
                    "amount_note": "Personal/non-Project expenses charged to HUD project ($2,082,397 total FY25 SEFA); management admitted internal approval collusion.",
                    "entity_type": "Nonprofit HUD Project",
                }
            ],
            "oversight_findings": [
                "FAC 2025-12-GSAFAC-0000424937 (accepted 2026-08-03): Material Weaknesses 2025-001 (improper invoice approval/period cutoff) and 2025-002 (personal expenses charged to HUD project; management admitted internal approval collusion).",
                "Zero prior news coverage found; prior FY2023 ($2.13M) and FY2024 ($2.11M) Single Audits had zero findings.",
            ],
            "agency_response": (
                "Management replaced the previous property management company and cited turnover in key personnel and "
                "Board leadership to restore compliance with expenditure-approval controls."
            ),
            "reforms_status": "In Progress",
            "sources": [
                {
                    "title": "FAC FY2025 Single Audit Summary — Su Casa Community Housing (2025-12-GSAFAC-0000424937)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-12-GSAFAC-0000424937",
                    "publisher": "Federal Audit Clearinghouse (GSA)",
                    "date": "2026-08-03",
                },
                {
                    "title": "FAC FY2025 Single Audit PDF — Su Casa Community Housing (2025-12-GSAFAC-0000424937)",
                    "url": "https://app.fac.gov/dissemination/report/pdf/2025-12-GSAFAC-0000424937",
                    "publisher": "Federal Audit Clearinghouse (GSA)",
                    "date": "2026-08-03",
                },
            ],
        },
        {
            "id": "w17-next-move-homeless-services-compliance-coi-2025",
            "title": "Next Move Homeless Services (Sacramento): Dec. 2026 Single Audit Uncovers Related-Party Vendor Conflict Involving Compliance Employee & $24,980 Missing-Lease Questioned Costs",
            "short_title": "Next Move Homeless Services (Compliance COI & CoC)",
            "domain": "Homelessness & Housing",
            "taxonomy_id": "unverified_spending",
            "severity_label": "FAC Single Audit Compliance-Officer COI & Repeat CoC Material Weaknesses",
            "agency": "Next Move Homeless Services (Sacramento, CA; EIN 94-2172933) / HUD Continuum of Care (Sacramento Steps Forward)",
            "amount_low_usd": 24980,
            "amount_high_usd": 2718214,
            "amount_display": "$24,980 questioned / $2.72M HUD CoC",
            "amount_basis": (
                "Non-additive FAC FY2025 Single Audit figures: $24,980 exact questioned costs ($11,160 + $13,820 on "
                "missing master/sublease documentation in Finding 2025-001; $0 questioned costs assigned to Finding "
                "2025-002 compliance-employee COI) within $2,718,214 HUD CoC major program expenditures ($3,510,455 total SEFA)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2023–2026",
            "era": "2018–2026",
            "region": "Sacramento Metro",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": "Strictly non-additive: never sum $24,980 questioned costs, $2.72M CoC expenditures, $3.51M FY25 SEFA, and $17.82M 2022–2025 USASpending sub-awards.",
            "summary": (
                "Previously unreported FY2025 Single Audit (2025-12-GSAFAC-0000435066, accepted Dec. 1, 2026, audited by "
                "Eide Bailly LLP; $3,510,455 SEFA; $2,718,214 HUD Continuum of Care ALN 14.267 passed through Sacramento "
                "Steps Forward) for Next Move Homeless Services (EIN 94-2172933) disclosed in repeat Finding 2025-002 that "
                "for 1 of 16 contracts tested, a vendor had a related-party conflict of interest with an Organization "
                "employee overseeing program compliance (and 6 of 16 lacked suspension/debarment verification docs). "
                "Auditors noted management became aware and administratively mitigated the conflict, assigning $0 questioned "
                "costs to 2025-002. Separately, Material Weakness 2025-001 identified $24,980 in questioned costs ($11,160 + "
                "$13,820) for missing master/sublease agreements (14/60 nonpayroll exceptions), and Material Weakness "
                "2025-003 found 15 of 16 sampled rental participants lacked rent-reasonableness documentation. Zero press "
                "coverage of the Dec. 2026 Single Audit exists."
            ),
            "where_money_went": [
                {
                    "entity": "HUD Continuum of Care Rental & Vendor Disbursements (ALN 14.267)",
                    "role": "Undocumented Leases, Rent Reasonableness & Related-Party Vendor",
                    "amount_note": "$24,980 questioned costs on missing leases (2025-001); 15/16 undocumented rent-reasonableness files (2025-003); compliance-employee vendor COI administratively mitigated (2025-002).",
                    "entity_type": "Nonprofit Homeless Service Provider",
                }
            ],
            "oversight_findings": [
                "FAC 2025-12-GSAFAC-0000435066 (accepted 2026-12-01): Findings 2025-001 ($24,980 QC, MW), 2025-002 (compliance-employee related-party COI, repeat SD, $0 QC), and 2025-003 (15/16 rent-reasonableness failure, MW).",
                "USASpending.gov confirms 16 HUD sub-awards totaling $17,818,732.67 (2022–2025), including $3.84M (SSF-NM-SUS-24-01, July 2025) awarded after FY23 MWs and before the Dec. 2026 FY25 audit.",
            ],
            "agency_response": (
                "Auditors reported management administratively mitigated the compliance-employee conflict of interest upon "
                "becoming aware of the matter; corrective actions for lease and rent-reasonableness documentation are underway."
            ),
            "reforms_status": "In Progress",
            "sources": [
                {
                    "title": "FAC FY2025 Single Audit Summary — Next Move Homeless Services (2025-12-GSAFAC-0000435066)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-12-GSAFAC-0000435066",
                    "publisher": "Federal Audit Clearinghouse (GSA)",
                    "date": "2026-12-01",
                },
                {
                    "title": "FAC FY2025 Single Audit PDF — Next Move Homeless Services (2025-12-GSAFAC-0000435066)",
                    "url": "https://app.fac.gov/dissemination/report/pdf/2025-12-GSAFAC-0000435066",
                    "publisher": "Federal Audit Clearinghouse (GSA)",
                    "date": "2026-12-01",
                },
            ],
        },
        {
            "id": "w17-salvation-army-golden-state-tefap-questioned-costs-2023-2025",
            "title": "The Salvation Army Golden State Division (San Francisco): $4.11M in Repeat USDA TEFAP Eligibility Questioned Costs & Modified Opinions Across Three Audits Dumped in Q2 2026",
            "short_title": "Salvation Army Golden State ($4.11M TEFAP QC)",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "improper_payments",
            "severity_label": "3 Consecutive Modified Opinions & $4.11M USDA TEFAP Questioned Costs",
            "agency": "The Salvation Army, Western Territory, Golden State Division (San Francisco, CA; UEI LF19U9DKFQM6) / USDA TEFAP",
            "amount_low_usd": 4113343,
            "amount_high_usd": 4157204,
            "amount_display": "$4.11M TEFAP QC ($4.16M all QC, FY23–25)",
            "amount_basis": (
                "Cumulative 3-year distinct annual USDA TEFAP commodity-eligibility questioned costs audited by Deloitte "
                "& Touche LLP: $956,107 (FY23 2023-006) + $1,862,618 (FY24 2024-003) + $1,294,618 (FY25 2025-002) = "
                "$4,113,343 (+ $43,861 separate FY24 payroll POP finding 2024-005 = $4,157,204). Separate from annual "
                "division SEFA expenditures ($7.29M FY23, $10.01M FY24, $5.80M FY25)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2023–2026",
            "era": "2018–2026",
            "region": "Bay Area",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": "Shared-UEI attribution caveat: UEI LF19U9DKFQM6 (EIN 94-1156347) is shared across Western Territory divisions; Golden State's $7.29M/$10.01M/$5.80M SEFA is strictly division-specific, never territory-wide USASpending totals.",
            "summary": (
                "Between April 28 and June 25, 2026 (with FY2023 ~19 months overdue), The Salvation Army's San Francisco-"
                "based Golden State Division filed three consecutive Single Audits by Deloitte & Touche LLP revealing "
                "$4,113,343 in repeat USDA TEFAP Food Distribution Cluster (ALN 10.568/10.569) eligibility questioned costs "
                "and Modified Opinions across three straight years: $956,107 in FY2023 (missing signed Sub-ERA agreements), "
                "$1,862,618 in FY2024 (distribution sites lacking recipient self-declaration forms), and $1,294,618 in "
                "FY2025 (10 of 60 sampled recipients lacking signed EFA-7 eligibility forms), plus $43,861 in FY2024 pre-"
                "grant payroll questioned costs. Caveats: Questioned costs reflect missing Sub-ERA agreements and EFA-7 "
                "self-declaration paperwork, NOT proven theft or diversion of USDA food; UEI LF19U9DKFQM6 is shared across "
                "Western Territory divisions so federal exposure is sourced strictly to Golden State's division FAC reports."
            ),
            "where_money_went": [
                {
                    "entity": "Golden State Division TEFAP Food Distribution Sites (ALN 10.568 / 10.569)",
                    "role": "Undocumented Sub-ERA & EFA-7 Commodity Eligibility",
                    "amount_note": "$4,113,343 in 3-year repeat TEFAP eligibility questioned costs ($956K FY23 + $1.86M FY24 + $1.29M FY25) due to missing agreements/self-declaration forms.",
                    "entity_type": "Nonprofit Social Services Division",
                }
            ],
            "oversight_findings": [
                "FAC 2023-09-GSAFAC-0000413981 (accepted 2026-04-28), 2024-09-GSAFAC-0000414628 (2026-05-05), and 2025-09-GSAFAC-0000421384 (2026-06-25): 3 straight Modified Opinions & Material Weaknesses on USDA TEFAP.",
                "Zero prior news coverage found; Golden State DHQ posted compliance/audit-support accounting roles in San Francisco in Oct.–Dec. 2026.",
            ],
            "agency_response": (
                "Golden State Divisional Headquarters posted compliance and audit-support accounting roles in late 2026 "
                "following the Q2 2026 filing of its three overdue/consecutive Single Audits."
            ),
            "reforms_status": "In Progress",
            "sources": [
                {
                    "title": "FAC FY2024 Single Audit Summary — Salvation Army Golden State (2024-09-GSAFAC-0000414628)",
                    "url": "https://app.fac.gov/dissemination/summary/2024-09-GSAFAC-0000414628",
                    "publisher": "Federal Audit Clearinghouse (GSA)",
                    "date": "2026-05-05",
                },
                {
                    "title": "FAC FY2025 Single Audit Summary — Salvation Army Golden State (2025-09-GSAFAC-0000421384)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-09-GSAFAC-0000421384",
                    "publisher": "Federal Audit Clearinghouse (GSA)",
                    "date": "2026-06-25",
                },
            ],
        },
        {
            "id": "w17-prime-healthcare-foundation-procurement-questioned-costs-2024-2025",
            "title": "Prime Healthcare Foundation (Ontario): $3.05M in Non-Overlapping FY2024–FY2025 Federal Questioned Costs After Operating Without 2 CFR Procurement & COI Policies",
            "short_title": "Prime Healthcare Foundation ($3.05M Procurement QC)",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "improper_payments",
            "severity_label": "Repeat Modified Opinions & $3.05M Non-Overlapping Questioned Costs",
            "agency": "Prime Healthcare Foundation, Inc. (Ontario, CA; EIN 20-8065139) / SLFRF, Dept. of Education & HHS",
            "amount_low_usd": 3052922,
            "amount_high_usd": 3052922,
            "amount_display": "$3.05M non-overlapping QC",
            "amount_basis": (
                "Strictly non-overlapping FY2024–FY2025 Single Audit questioned costs audited by Ernst & Young LLP: "
                "$917,218 (FY24 2024-001 SLFRF) + $981,704 (FY24 2024-002 FIPSE P116Z230323) + $1,154,000 (FY25 2025-001 "
                "HHS Congressional Directives CE147096) = $3,052,922. Overlapping FY24 2024-003 ($153,169 on same FAIN "
                "P116Z230323) is excluded to prevent double-counting."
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
            "overlap_note": "Geographic attribution caveat: Consolidated on Ontario, CA parent's Single Audit, but 2 of 3 questioned grants (FY24 SLFRF $917,218 & FIPSE $981,704) funded its Riverdale, Georgia hospital subsidiary (Southern Regional, LLC). Overlapping $153,169 excluded.",
            "summary": (
                "Previously unreported FY2024 (accepted Aug. 28, 2025; $8.08M SEFA) and FY2025 (accepted Aug. 28, 2026; "
                "$3.33M SEFA) Single Audits by Ernst & Young LLP for Ontario-headquartered Prime Healthcare Foundation, Inc. "
                "(EIN 20-8065139; ~$1.4B revenue, 14 nonprofit hospitals) logged $3,052,922 in strictly non-overlapping "
                "questioned costs and repeat Modified Opinions after operating without documented 2 CFR §§ 200.318–327 "
                "federal procurement and written conflict-of-interest policies until Sept. 30, 2025. Entire procurement "
                "populations were questioned on SLFRF ($917,218) and HHS Congressional Directives ($1,154,000, CE147096), "
                "alongside $981,704 in post-advance-payment FIPSE expenditures (overlapping $153,169 excluded). Skeptic "
                "caveats: Two of the three questioned grants (FY24 Georgia SLFRF and FIPSE P116Z230323) funded its "
                "Riverdale, Georgia hospital subsidiary (Southern Regional, LLC) consolidated on the CA parent audit, and "
                "questioned costs reflect missing written policies and payment timing rather than proven kickbacks."
            ),
            "where_money_went": [
                {
                    "entity": "Prime Healthcare Foundation Consolidated Hospitals (incl. Southern Regional, LLC in GA)",
                    "role": "Entire Procurement Populations Questioned Under 2 CFR 200.318–327",
                    "amount_note": "$3,052,922 non-overlapping questioned costs ($917K GA SLFRF + $982K GA FIPSE + $1.15M HHS CE147096); procurement policy implemented Sept. 30, 2025.",
                    "entity_type": "Nonprofit Hospital System",
                }
            ],
            "oversight_findings": [
                "FAC 2024-12-GSAFAC-0000375359 (2025-08-28) & 2025-12-GSAFAC-0000426972 (2026-08-28): Repeat Modified Opinions & Material Weaknesses across SLFRF, FIPSE, and HHS Congressional Directives.",
                "Overlapping Finding 2024-003 ($153,169 on FAIN P116Z230323) properly excluded from the $3,052,922 non-overlapping sum.",
            ],
            "agency_response": (
                "Management reported implementing a new written 2 CFR federal procurement policy on September 30, 2025 in "
                "response to the FY2024 findings (after the close of the FY2025 HHS award year)."
            ),
            "reforms_status": "Implemented",
            "sources": [
                {
                    "title": "FAC FY2024 Single Audit Summary — Prime Healthcare Foundation (2024-12-GSAFAC-0000375359)",
                    "url": "https://app.fac.gov/dissemination/summary/2024-12-GSAFAC-0000375359",
                    "publisher": "Federal Audit Clearinghouse (GSA)",
                    "date": "2025-08-28",
                },
                {
                    "title": "FAC FY2025 Single Audit Summary — Prime Healthcare Foundation (2025-12-GSAFAC-0000426972)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-12-GSAFAC-0000426972",
                    "publisher": "Federal Audit Clearinghouse (GSA)",
                    "date": "2026-08-28",
                },
            ],
        },
        {
            "id": "w17-sdccd-time-and-effort-questioned-costs-2024",
            "title": "San Diego Community College District: $2.18M in FY2024 Federal Payroll Questioned Costs (14/14 CTE & 25/30 Title III/V Staff Lacked Time-and-Effort Records; Remediated in FY2025)",
            "short_title": "San Diego CCD ($2.18M FY24 Payroll QC — Remediated)",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "improper_payments",
            "severity_label": "FY2024 Modified Opinion & $2.18M Payroll Questioned Costs (Remediated FY2025)",
            "agency": "San Diego Community College District (San Diego, CA; EIN 95-2644299) / Dept. of Education CTE & Title III/V",
            "amount_low_usd": 2181317,
            "amount_high_usd": 2181317,
            "amount_display": "$2.18M FY24 known QC (remediated FY25)",
            "amount_basis": (
                "FY2024 Single Audit Finding 2024-002 exact known payroll questioned costs: $749,547 Career Technical "
                "Education (ALN 84.048) + $1,431,770 Higher Education Institutional Aid (ALN 84.031) = $2,181,317 "
                "(separate from $66.49M FY24 and $77.10M FY25 total SEFA expenditures)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2024–2026",
            "era": "2018–2026",
            "region": "San Diego County",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": "Remediation caveat: Subsequent FY2025 Single Audit (2025-06-GSAFAC-0000398972, accepted Feb. 20, 2026) showed NO repeat of Finding 2024-002, indicating the district remediated the time-and-effort control weakness in FY2025.",
            "summary": (
                "Previously unreported FY2024 Single Audit (2024-06-GSAFAC-0000347821, accepted Jan. 17, 2025, audited by "
                "Eide Bailly LLP; $66.49M SEFA) for San Diego Community College District (EIN 95-2644299) issued a Modified "
                "Opinion and Material Weakness (Finding 2024-002) with $2,181,317 in known federal payroll questioned costs "
                "($749,547 CTE Perkins ALN 84.048 + $1,431,770 Title III/V Higher Education Institutional Aid ALN 84.031). "
                "Auditors found 14 of 14 sampled CTE employees (100%) and 25 of 30 sampled Title III/V employees (83%) "
                "lacked time-and-effort records under 2 CFR § 200.430, while the remaining 5 Title III/V records lacked "
                "review/approval. Skeptic caveats: Subsequent FY2025 Single Audit (accepted Feb. 20, 2026; $77.10M SEFA) "
                "reported NO repeat of Finding 2024-002, indicating FY2025 remediation, and missing time-and-effort "
                "documentation does not prove employees failed to perform grant-funded work."
            ),
            "where_money_went": [
                {
                    "entity": "SDCCD Federal Grant Payroll (CTE ALN 84.048 & Title III/V ALN 84.031)",
                    "role": "Undocumented FY2024 Federal Time-and-Effort Payroll",
                    "amount_note": "$749,547 CTE + $1,431,770 Title III/V = $2,181,317 FY24 known questioned costs; no repeat finding in FY2025 Single Audit.",
                    "entity_type": "Community College District",
                }
            ],
            "oversight_findings": [
                "FAC 2024-06-GSAFAC-0000347821 (accepted 2025-01-17): Modified Opinion & MW Finding 2024-002 ($2,181,317 known questioned costs; 14/14 CTE & 25/30 Title III/V missing time-and-effort).",
                "FAC 2025-06-GSAFAC-0000398972 (accepted 2026-02-20): No repeat of Finding 2024-002, confirming remediation of the FY2024 time-and-effort weakness.",
            ],
            "agency_response": (
                "SDCCD remediated the time-and-effort control deficiency prior to its FY2025 Single Audit (accepted Feb. "
                "20, 2026), which cleared Finding 2024-002 with no repeat."
            ),
            "reforms_status": "Implemented",
            "sources": [
                {
                    "title": "FAC FY2024 Single Audit Summary — SDCCD (2024-06-GSAFAC-0000347821)",
                    "url": "https://app.fac.gov/dissemination/summary/2024-06-GSAFAC-0000347821",
                    "publisher": "Federal Audit Clearinghouse (GSA)",
                    "date": "2025-01-17",
                },
                {
                    "title": "FAC FY2025 Single Audit Summary — SDCCD (2025-06-GSAFAC-0000398972)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000398972",
                    "publisher": "Federal Audit Clearinghouse (GSA)",
                    "date": "2026-02-20",
                },
            ],
        },
        {
            "id": "w17-trinity-county-adverse-cdbg-home-questioned-costs-2023-2025",
            "title": "County of Trinity: Partial Adverse GAAP Opinion (Waterworks District No. 1), Adverse HUD Opinions & $1.77M in Non-Overlapping FY2024 CDBG/HOME Questioned Costs (FY2023–FY2025)",
            "short_title": "County of Trinity ($1.77M FY24 CDBG/HOME QC)",
            "domain": "Homelessness & Housing",
            "taxonomy_id": "improper_payments",
            "severity_label": "Partial Adverse GAAP & 3-Yr Repeat HUD CDBG/HOME Questioned Costs",
            "agency": "County of Trinity (Weaverville, CA; EIN 94-6000544) / HUD CDBG & HOME",
            "amount_low_usd": 1766142,
            "amount_high_usd": 1766142,
            "amount_display": "$1.77M FY24 non-overlapping QC",
            "amount_basis": (
                "FY2024 Single Audit non-overlapping known questioned costs audited by CliftonLarsonAllen LLP: "
                "$1,145,575 HOME loans (2024-006) + $565,610 CDBG loans (2024-004/2024-005 deduplicated once) + "
                "$33,314 POP payroll (2024-009) + $21,643 unsupported allocation (2024-013) = $1,766,142. Multi-year "
                "housing loan questioned costs ($766,688 FY23; $1,766,142 FY24; $171,748 FY25) are NEVER summed across years."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2023–2026",
            "era": "2018–2026",
            "region": "Northern California / Rural",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": "GAAP & loan-portfolio caveats: FY2024 Adverse GAAP opinion applied specifically to discretely presented component unit Waterworks District No. 1 (unmodified on primary County opinion units); CDBG/HOME questioned costs are unmonitored loan balances (not stolen cash) and are never summed across FY23–FY25.",
            "summary": (
                "Three consecutive unreported Single Audits by CliftonLarsonAllen LLP (FY2023–FY2025; $18.86M–$20.22M "
                "annual SEFA) for County of Trinity (EIN 94-6000544) documented chronic failure to perform required annual "
                "occupancy monitoring on HUD CDBG (ALN 14.228) and HOME (ALN 14.239) housing loans. In FY2024 (accepted "
                "Sept. 17, 2025), auditors issued $1,766,142 in strictly non-overlapping known questioned costs ($1,145,575 "
                "across 6 HOME loans, $565,610 across 6 CDBG loans deduplicated across Findings 2024-004/2024-005, plus "
                "$33,314 POP payroll and $21,643 unsupported cost-allocation charges), alongside Adverse/Qualified HUD "
                "opinions. Skeptic caveats: The FY2024 partial Adverse GAAP opinion applied specifically to a discretely "
                "presented component unit (Waterworks District No. 1), while primary County opinion units received "
                "unmodified opinions; questioned costs reflect unmonitored multi-year loan balances (not stolen cash) and "
                "are properly NOT summed with FY2023 ($766,688) or FY2025 ($171,748)."
            ),
            "where_money_went": [
                {
                    "entity": "Trinity County HUD CDBG & HOME Housing Loan Portfolios",
                    "role": "Unmonitored Multi-Year Residential Loan Balances",
                    "amount_note": "$1,145,575 HOME + $565,610 CDBG (deduplicated) + $54,957 payroll/allocation = $1,766,142 FY24 non-overlapping known questioned costs.",
                    "entity_type": "County Housing Program",
                }
            ],
            "oversight_findings": [
                "FAC 2024-06-GSAFAC-0000380502 (accepted 2025-09-17): Partial Adverse GAAP (Waterworks District No. 1), Adverse/Qualified HUD opinions, and $1,766,142 non-overlapping known questioned costs.",
                "FAC 2025-06-GSAFAC-0000409782 (accepted 2026-03-23): Repeat HOME loan questioned costs ($171,748) and CDBG Modified Opinion for unsubmitted federal reports; DOJ sub-award VW25025501 ($150,206) followed Dec. 4, 2025.",
            ],
            "agency_response": (
                "County of Trinity restored unmodified GAAP opinions in FY2025 while continuing corrective action on "
                "repeat HUD CDBG/HOME occupancy-monitoring and reporting weaknesses."
            ),
            "reforms_status": "In Progress",
            "sources": [
                {
                    "title": "FAC FY2024 Single Audit Summary — County of Trinity (2024-06-GSAFAC-0000380502)",
                    "url": "https://app.fac.gov/dissemination/summary/2024-06-GSAFAC-0000380502",
                    "publisher": "Federal Audit Clearinghouse (GSA)",
                    "date": "2025-09-17",
                },
                {
                    "title": "FAC FY2025 Single Audit Summary — County of Trinity (2025-06-GSAFAC-0000409782)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000409782",
                    "publisher": "Federal Audit Clearinghouse (GSA)",
                    "date": "2026-03-23",
                },
            ],
        },
        {
            "id": "w17-sf-propq-unbid-sub10k-po-splitting-2022-2027",
            "title": "San Francisco OpenBook Unbid 'PROP Q AUTHORITY NOT BID' Sub-$10K PO Splitting: 637 POs ($6.26M) Across 6 Repeat Vendors Including 146-to-0 & 87-to-1 Cliffs (FY2022–FY2027)",
            "short_title": "SF Prop Q Unbid Sub-$10K PO Splitting ($6.26M)",
            "domain": "IT & Procurement",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Systematic Sub-$10K Unbid Procurement Threshold-Hugging",
            "agency": "City and County of San Francisco — Recreation & Park (REC), City Administrator/GSA (ADM) & PUC",
            "amount_low_usd": 3063163,
            "amount_high_usd": 6258863,
            "amount_display": "$6.26M (637 unbid $9K–$9,999.99 POs)",
            "amount_basis": (
                "Non-additive DataSF n9pm-xkyq bounds (FY2022–FY2027): $3,063,163.05 across 310 'PROP Q AUTHORITY NOT BID' "
                "$9,000–$9,999.99 POs at SF Recreation & Park (Romeo Packing, Habitat Potential, Classic Amusement); "
                "$6,258,862.84 across all 637 verified unbid $9K–$9,999.99 POs across 6 repeat SF vendor relationships."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2022–2026",
            "era": "2018–2026",
            "region": "Bay Area",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": "Administrative procurement red flag (SF Admin Code § 21.03(a)), not proof of criminal fraud: public voucher data lacks line-item invoices to rule out distinct facilities/vehicles on same-day POs, though 146-to-0 and 87-to-1 cliffs show systematic threshold-hugging.",
            "summary": (
                "Live Socrata API analysis of DataSF Vendor Payments (n9pm-xkyq, FY2022–FY2027) uncovered a citywide "
                "2.54-to-1 cliff at San Francisco's $10,000 Proposition Q direct unbid purchasing limit (SF Admin Code "
                "§ 21.03(a), which prohibits splitting purchases to avoid OCA competitive bidding). Six repeat vendor "
                "relationships explicitly tagged 'PROP Q AUTHORITY NOT BID' accounted for 637 unbid POs in $9,000–$9,999.99 "
                "totaling $6,258,862.84: Romeo Packing Co. at REC (146 POs in $9.5K–$9,999.99 vs. 0 in $10K–$10.5K; 149 "
                "Prop Q POs = $1.48M; 37 same-day multi-PO dates), Rolling Stock Inc. at ADM/GSA (174 vs. 2 = 87.0:1; 193 "
                "Prop Q POs = $1.91M; 43 same-day dates), Classic Amusement at REC (74 vs. 0; 79 Prop Q POs = $773K; up to "
                "5 same-day $9,900 POs = $49,500), Habitat Potential at REC (71 vs. 0; $807K), A D Brakes at ADM/GSA (67 "
                "vs. 2; $770K; up to 9 same-day POs = $88,119), and ABA Protection Inc. at PUC (24 vs. 0; $521K). Framed "
                "strictly as an administrative procurement red flag, not proof of criminal fraud."
            ),
            "where_money_went": [
                {
                    "entity": "Rolling Stock Inc. & A D Brakes (SF ADM/GSA Fleet Vendors)",
                    "role": "Unbid Prop Q $9K–$9,999.99 PO Recipients",
                    "amount_note": "Rolling Stock: 193 Prop Q POs ($1,905,156.43; 87.0:1 cliff); A D Brakes: 79 Prop Q POs ($769,836.28; up to 9 same-day POs).",
                    "entity_type": "Municipal Contractor",
                },
                {
                    "entity": "Romeo Packing Co., Habitat Potential & Classic Amusement (SF REC Vendors)",
                    "role": "Unbid Prop Q $9K–$9,999.99 PO Recipients",
                    "amount_note": "310 combined Prop Q POs totaling $3,063,163.05 with 146-to-0, 71-to-0, and 74-to-0 cliffs at $10,000.",
                    "entity_type": "Municipal Contractor",
                },
            ],
            "oversight_findings": [
                "DataSF n9pm-xkyq live verification (Dec. 2026): exact penny-for-penny match confirmed across top 3 vendors (Romeo Packing 146 vs 0, Rolling Stock 174 vs 2, Classic Amusement 74 vs 0).",
                "Zero prior news articles or SF Controller audits found covering these six vendors' Prop Q sub-$10K cliffs.",
            ],
            "agency_response": (
                "No public SF Controller or OCA audit response has been published addressing these six vendors' Prop Q "
                "sub-$10,000 purchase-order clusters as of December 2026."
            ),
            "reforms_status": "Pending",
            "sources": [
                {
                    "title": "DataSF Vendor Payments (Vouchers) / SF OpenBook (n9pm-xkyq)",
                    "url": "https://data.sfgov.org/City-Management-and-Ethics/Vendor-Payments-Vouchers-/n9pm-xkyq",
                    "publisher": "City and County of San Francisco (DataSF)",
                    "date": "2026-12-21",
                }
            ],
        },
        {
            "id": "w17-sf-charter-9118b-sub10m-contract-cliff-2022-2026",
            "title": "San Francisco 11.00-to-1 Sub-$10M Charter § 9.118(b) Contract Cliff: 99 Prime Contracts in $9.75M–$9.999M vs. 9 Above & Sequential $9,999,999 Stacked Contracts at DPH/HSH (2022–2026)",
            "short_title": "SF 11:1 Sub-$10M Charter § 9.118(b) Cliff ($149.3M)",
            "domain": "IT & Procurement",
            "taxonomy_id": "unverified_spending",
            "severity_label": "11.00-to-1 Legislative Oversight Threshold Cliff (Charter § 9.118(b))",
            "agency": "City and County of San Francisco — DPH, HOM, ADM & LIB",
            "amount_low_usd": 149307962,
            "amount_high_usd": 149307962,
            "amount_display": "$149.31M (4 stacked portfolios) · 11.0× cliff",
            "amount_basis": (
                "Combined multi-year agreed_amt ceilings across four documented repeat-stacking vendor portfolios in "
                "$9.5M–$9.999M (DataSF cqi5-hm2d, term_start_date >= 2022-01-01): RAMS 5x ($49.69M), Five Keys 5x "
                "($49.63M), Felton Institute 3x literal $9,999,999 ($30.00M), and OverDrive 2x ($19.99M). Strictly "
                "contract ceilings (separate from actual pmt_amt disbursed)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2022–2026",
            "era": "2018–2026",
            "region": "Bay Area",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": "Mandatory Charter § 9.118(b) caveats: $10M cap covers cumulative multi-year anticipated contract expenditures (exempting construction); staying below $10M bypasses Board of Supervisors approval, NOT all oversight (DPH contracts undergo SF Health Commission review); and some stacked contracts stem from distinct RFPs (Felton RFPs 7310/8667/8816), whereas RAMS's 3 consecutive IDs under single solicitation RFGA 7089 ($29.70M) reflect direct sub-$10M splitting.",
            "summary": (
                "Live Socrata API analysis of DataSF Supplier Contracts (cqi5-hm2d, Prime Contractor, term_start_date >= "
                "2022-01-01) revealed an exact 11.00-to-1 cliff immediately below San Francisco Charter § 9.118(b)'s "
                "$10,000,000 Board of Supervisors legislative-approval threshold: 99 agreements in $9.75M–$9.999M (71 in "
                "$9.90M–$9.999M alone) versus just 9 in $10.00M–$10.249M (224 in $9.0M–$9.999M vs. 21 in $10.0M–$11.0M), "
                "concentrated at DPH (38 contracts, $376.4M) and HOM (34 contracts, $336.5M). Four repeat-stacking vendor "
                "portfolios total $149.31M in sub-$10M ceilings: Richmond Area Multi-Services (5x = $49.69M, including 3 "
                "consecutive contract IDs 1000029526–1000029528 under single solicitation RFGA 7089 totaling $29.70M), "
                "Five Keys Schools and Programs (5x = $49.63M), Felton Institute (3 literal $9,999,999 DPH contracts = "
                "$29,999,997), and OverDrive (2x = $19.99M). Skeptic caveats: Charter § 9.118(b) governs cumulative "
                "multi-year anticipated expenditures (exempting construction); DPH sub-$10M contracts still receive SF "
                "Health Commission review; and Felton's 3 contracts stem from distinct RFPs (7310, 8667, 8816)."
            ),
            "where_money_went": [
                {
                    "entity": "Richmond Area Multi-Services Inc. (RAMS)",
                    "role": "DPH Behavioral Health Contractor (RFGA 7089 Split)",
                    "amount_note": "5 sub-$10M contracts ($49.69M agreed / $16.74M paid), including 3 consecutive IDs (1000029526–28) under single solicitation RFGA 7089 totaling $29.70M.",
                    "entity_type": "Nonprofit Contractor",
                },
                {
                    "entity": "Felton Institute & Five Keys Schools and Programs",
                    "role": "DPH / HSH Multi-Contract Nonprofit Operators",
                    "amount_note": "Felton: 3 literal $9,999,999 DPH contracts across distinct RFPs 7310/8667/8816 ($30.00M agreed); Five Keys: 5 HSH contracts ($49.63M agreed).",
                    "entity_type": "Nonprofit Contractor",
                },
            ],
            "oversight_findings": [
                "DataSF cqi5-hm2d live verification (Dec. 2026): exact 11.00-to-1 cliff (99 vs. 9) and 71 contracts in $9.90M–$9.999M independently confirmed.",
                "Oversight nuance verified via SF City Attorney Opinion & Oct. 2024 SF Health Commission report: sub-$10M DPH contracts bypass Board of Supervisors approval while remaining subject to Health Commission review.",
            ],
            "agency_response": (
                "DPH submits sub-$10M behavioral health agreements to the SF Health Commission; no Board of Supervisors "
                "Charter § 9.118(b) aggregation reform has been enacted for multi-contract vendor stacking."
            ),
            "reforms_status": "Pending",
            "sources": [
                {
                    "title": "DataSF Supplier Contracts (cqi5-hm2d)",
                    "url": "https://data.sfgov.org/City-Management-and-Ethics/Supplier-Contracts/cqi5-hm2d",
                    "publisher": "City and County of San Francisco (DataSF)",
                    "date": "2026-12-21",
                }
            ],
        },
        {
            "id": "w17-la-sf-checkbook-sanctioned-payees-2020-2027",
            "title": "Checkbook L.A. & SF OpenBook Sanctioned Nonprofit Payees: Apple Orchard ($7.22M), Mothers-in-Action ($624.5K During IRS Revocation), Grand Hope Park ($2.30M) & GlobalSF ($1.20M)",
            "short_title": "LA & SF Sanctioned Payees (Apple Orchard, MIA, Grand Hope, GlobalSF)",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "improper_payments",
            "severity_label": "Municipal Payments to CA OAG Delinquent / IRS-Revoked Nonprofits",
            "agency": "City of Los Angeles (Board of Public Works, Council, LADOT, City Clerk) & City/County of San Francisco (OEWD)",
            "amount_low_usd": 624500,
            "amount_high_usd": 7223581,
            "amount_display": "$7.22M Apple Orchard · $624.5K MIA · $2.30M Grand Hope · $1.20M GlobalSF",
            "amount_basis": (
                "Strictly non-additive municipal checkbook disbursements verified by EIN/Vendor-ID/ZIP triangulation: "
                "The Apple Orchard $5,639,572.32 FY22–26 ($7,223,581.25 FY20–26); Mothers-in-Action $624,500.00 across "
                "44 txns during its 34-month IRS auto-revocation window (May 2023–Feb 2026); Grand Hope Park $1,652,346.30 "
                "FY22–27 ($2,304,305.70 FY20–27); and GlobalSF $1,200,698.39 FY20–23 ($431,901.03 FY22–23)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2020–2026",
            "era": "2018–2026",
            "region": "Los Angeles County",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": "CRITICAL TEMPORAL CAVEAT (GlobalSF): All $1.20M in SF OEWD payments ended July 2022 during GlobalSF's 2018 CA OAG delinquency — MORE THAN 3 YEARS BEFORE its Nov. 15, 2025 IRS auto-revocation. Administrative compliance failures under Cal. Code Regs. tit. 11 § 312 / IRC § 6033(j), not proof of criminal fraud.",
            "summary": (
                "Cross-matching Checkbook L.A. (pggv-e4fn + 5662-zu2k) and SF OpenBook (n9pm-xkyq) against CA OAG's "
                "49,556-record 'May Not Operate or Solicit' Registry and 138,193 CA IRS Auto-Revocation records (with "
                "exact EIN, Vendor-ID, and multi-ZIP triangulation eliminating name-collision risk) uncovered four "
                "unreported municipal vendor-vetting gaps: (1) LA Board of Public Works paid The Apple Orchard dba Pacific "
                "Graffiti Solutions (EIN 42-1583301) $5.64M in FY22–26 ($7.22M FY20–26) while listed CA OAG Delinquent "
                "(CT0144488) since July 2008; (2) City of Los Angeles disbursed $624,500 across 44 transactions to "
                "Mothers-in-Action, Inc. (EIN 95-4688627) DURING its 34-month IRS 501(c)(3) auto-revocation window (May "
                "15, 2023–Feb. 28, 2026; prospectively reinstated March 2026) while also CA OAG Delinquent since Dec. 2005; "
                "(3) LA City Clerk remitted $1.65M FY22–27 ($2.30M FY20–27, through Nov. 2, 2026) from a statutory park "
                "trust fund (LAAC § 5.577) to Grand Hope Park, Inc. (EIN 95-4484415) while CA OAG Delinquent since June "
                "2006 (remains active IRS 501(c)(3) operating the park); and (4) SF OEWD paid GlobalSF (EIN 82-2776545) "
                "$1.20M across FY20–July 2022 during its Dec. 2018 CA OAG delinquency — explicitly more than 3 years "
                "BEFORE its Nov. 15, 2025 IRS revocation (unreinstated). Framed strictly as administrative registration "
                "and vendor-vetting compliance failures, not criminal fraud."
            ),
            "where_money_went": [
                {
                    "entity": "The Apple Orchard dba Pacific Graffiti Solutions (EIN 42-1583301)",
                    "role": "LA Board of Public Works Graffiti-Removal Contractor",
                    "amount_note": "$5,639,572.32 FY22–26 ($7,223,581.25 FY20–26) while CA OAG Delinquent since 2008-07-18.",
                    "entity_type": "Nonprofit Contractor",
                },
                {
                    "entity": "Mothers-in-Action, Inc. (EIN 95-4688627)",
                    "role": "LA City Council / LADOT Grantee & Lessor",
                    "amount_note": "$624,500.00 across 44 txns paid during its 34-month IRS 501(c)(3) auto-revocation gap (May 2023–Feb 2026) + CA OAG Delinquent since 2005.",
                    "entity_type": "Nonprofit Contractor",
                },
                {
                    "entity": "Grand Hope Park, Inc. (EIN 95-4484415) & GlobalSF (EIN 82-2776545)",
                    "role": "LA Trust-Fund Operator & SF OEWD Grantee",
                    "amount_note": "Grand Hope Park: $1.65M FY22–27 ($2.30M FY20–27) CA OAG Delinquent since 2006; GlobalSF: $1.20M FY20–July 2022 during CA OAG delinquency (>3 yrs before Nov. 2025 IRS revocation).",
                    "entity_type": "Nonprofit Grantee",
                },
            ],
            "oversight_findings": [
                "Zero name-collision errors: LA Vendor List (5662-zu2k) dual-ZIP matches independently confirmed for Apple Orchard (90034/90232), Mothers-in-Action (90011/90043), and Grand Hope Park (90015).",
                "Zero prior news articles found covering any of the four entities' CA OAG delinquency or IRS auto-revocation status.",
            ],
            "agency_response": (
                "Mothers-in-Action obtained prospective IRS 501(c)(3) reinstatement in March 2026 (EO BMF RULING=202603); "
                "neither Los Angeles nor San Francisco enforces automated pre-disbursement blocks against the CA OAG "
                "'May Not Operate' list."
            ),
            "reforms_status": "Pending",
            "sources": [
                {
                    "title": "Checkbook L.A. Vendor Payments (pggv-e4fn) & Vendor List (5662-zu2k)",
                    "url": "https://controllerdata.lacity.org/d/pggv-e4fn",
                    "publisher": "Los Angeles City Controller",
                    "date": "2026-12-10",
                },
                {
                    "title": "CA Attorney General Registry of Charities — May Not Operate or Solicit List",
                    "url": "https://oag.ca.gov/sites/all/files/agweb/pdfs/charities/reports/charities-may-not-operate.csv",
                    "publisher": "California Office of the Attorney General",
                    "date": "2026-12-21",
                },
                {
                    "title": "IRS Automatic Revocation of Exemption List",
                    "url": "https://apps.irs.gov/pub/epostcard/data-download-revocation.zip",
                    "publisher": "Internal Revenue Service",
                    "date": "2026-12-08",
                },
            ],
        },
        {
            "id": "w17-ca-cms-q4xxx-surge-and-suppression-blindspot-2024",
            "title": "California CY 2024 CMS Medicare Q4xxx Skin-Substitute Surge ($999.55M Visible, +203% YoY) & <11-Beneficiary Suppression Blindspot Across 10 Unreported Clinicians ($149.94M)",
            "short_title": "CA CY24 CMS Q4xxx Surge ($999.55M) & 10 Unreported NPIs",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Verifiable CMS Statistical Billing Anomalies (0 Criminal Charges / 0 LEIE Exclusions)",
            "agency": "Centers for Medicare & Medicaid Services (CMS) — California Medicare Part B Providers",
            "amount_low_usd": 149944657,
            "amount_high_usd": 999553061,
            "amount_display": "$999.55M CA Q4xxx (+203%) / $149.94M across 10 NPIs",
            "amount_basis": (
                "Strictly non-additive CMS live-API Medicare Part B figures: $999,553,060.71 statewide California visible "
                "Q4xxx payments in CY 2024 (+202.83% YoY from $330.07M CY23; 6.66× $150.11M CY22, excluding <11-bene "
                "suppressed rows) and $149,944,657.22 combined CY 2024 Part B payments across 10 previously unreported "
                "California NPIs (zero overlap with 163 existing NPIs)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2022–2024",
            "era": "2018–2026",
            "region": "Statewide",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": "STRICT STATISTICAL-ANOMALY GUARDRAIL: Zero criminal charges, zero False Claims Act settlements, and zero HHS OIG LEIE exclusions across all 10 profiled clinicians as of Dec. 25, 2026. High CMS reimbursement is a public-record statistical outlier warranting medical-necessity review, NOT proof of unlawful billing.",
            "summary": (
                "Live CY 2022–2024 data.cms.gov Provider & Service API queries (cross-checked against NPPES v2.1 and HHS "
                "OIG LEIE; 0 criminal charges, 0 FCA settlements, 0 OIG LEIE exclusions — strictly statistical billing "
                "anomalies) show California's visible Medicare Part B Q4xxx skin-substitute spending surged 6.66× from "
                "$150.11M (CY22) to $330.07M (CY23) to $999.55M (CY24, +202.83% YoY across 400 NPIs) — and exceeds $1.0B "
                "including CMS <11-beneficiary suppressed rows. Ten previously unreported clinicians collected $149.94M "
                "in CY 2024: (1) Fresno podiatrist Dr. Shawn Cazzell (NPI 1629392568, published wound-care researcher; "
                "$15.86M / 14 patients = $1.13M/bene, #2 in CA, 3,947.7× CA Podiatry median/bene after $0 in CY23) & "
                "partner Dr. Emmy Oji ($2.40M); (2) Beaumont PT Patrick Black (NPI 1326439159; $22.90M CY23–24, $8.42M "
                "CY24 = 199.7× CA PT median); (3) Corona Del Mar dermatologists Dr. Catherine Lee & Dr. Mark Tran "
                "($43.68M CY24 / $62.75M CY23–24); (4) two independent Corona physicians at distinct addresses (no "
                "corporate/clinical affiliation implied): Dr. Michael Sedrak ($17.85M / 84 patients, 99.4% Q4xxx) & Dr. "
                "Qais Ayouby ($22.18M); (5) Barstow/Helendale group internist Dr. Ravindra Gautam (NPI 1891791703; $40.09M "
                "CY23–24, $22.74M CY24 with $4.56M [$4,556,307.41 / 20.04%] suppressed); and (6) the CMS <11-beneficiary "
                "suppression blindspot exemplified by Shafter PA Nathan Allen ($8.16M / 21 patients, 99.89% [$8,151,125.66] "
                "suppressed) & Elk Grove NP Milka Mbugua (NPI 1437705662; $8.65M / 48 patients, 99.66% [$8,624,709.09] "
                "suppressed across 5 visible codes totaling $29,039.39). Note: Public data cannot directly observe which "
                "suppressed HCPCS codes generated the $16.78M blindspot."
            ),
            "where_money_went": [
                {
                    "entity": "10 Unreported CA Medicare Part B Clinicians (Zero LEIE / Zero Criminal Charges)",
                    "role": "CMS CY 2024 Statistical Billing Outliers",
                    "amount_note": "$149,944,657.22 combined CY24 Part B (Cazzell/Oji $18.26M, Black $8.42M, Lee/Tran $43.68M, Sedrak $17.85M & Ayouby $22.18M [independent], Gautam $22.74M, Allen $8.16M & Mbugua $8.65M).",
                    "entity_type": "Medicare Part B Clinicians",
                }
            ],
            "oversight_findings": [
                "Live data.cms.gov CY2022–CY2024 verification: exact penny-for-penny confirmation across all 10 NPIs, including Mbugua 99.66% ($8,624,709.09) suppressed across 5 visible codes and Gautam $4.56M ($4,556,307.41 / 20.04%) suppressed.",
                "HHS OIG LEIE UPDATED.csv verification: 0 of 10 NPIs excluded; 0 criminal charges or FCA actions; strictly statistical billing anomalies warranting documentation/medical-necessity review.",
            ],
            "agency_response": (
                "CMS finalized Local Coverage Determinations (LCDs) and payment-rate reforms for skin-substitute "
                "products effective 2025–2026 amid nationwide Medicare Part B Q4xxx expenditure surges."
            ),
            "reforms_status": "In Progress",
            "sources": [
                {
                    "title": "CMS Medicare Physician & Other Practitioners by Provider and Service (CY 2024)",
                    "url": "https://data.cms.gov/provider-summary-by-type-of-service/medicare-physician-other-practitioners/medicare-physician-other-practitioners-by-provider-and-service",
                    "publisher": "Centers for Medicare & Medicaid Services (CMS)",
                    "date": "2026-04-01",
                },
                {
                    "title": "HHS OIG List of Excluded Individuals/Entities (LEIE)",
                    "url": "https://oig.hhs.gov/exclusions/downloadables/UPDATED.csv",
                    "publisher": "HHS Office of Inspector General",
                    "date": "2026-12-25",
                },
            ],
        },
    ]
    assert len(cases) == 12
    for c in cases:
        assert c["taxonomy_id"] in {"improper_payments", "unverified_spending"}, c["id"]
    _assert_hygiene_clean(cases, "wave17_cases")
    return cases


def build_wave17_entities() -> list[dict[str, Any]]:
    """Build 14 clean, non-overlapping Wave 17 cross-audit entities."""
    entities = [
        {
            "id": "ent-sbcc-foundation",
            "name": "The Foundation for Santa Barbara City College",
            "type": "Nonprofit",
            "role": "Santa Barbara Community College Foundation (EIN 95-3234551)",
            "exposure_spend_note": "Sworn TY2023 Form 990 Part VI Line 5 disclosure of an unapproved, unreturned $850,000 grant to a noncharitable trust reported to the CA Attorney General.",
            "political_activity_note": None,
            "case_ids": ["w17-sbcc-foundation-unapproved-noncharitable-trust-grant-2022-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-scuhs",
            "name": "Southern California University of Health Sciences",
            "type": "Public Education",
            "role": "Whittier Nonprofit Health-Sciences University (EIN 95-0948050)",
            "exposure_spend_note": "Lawfully disclosed $2,186,302 board-approved Schedule L Part II loan to corp 49%-owned by retiring President John Scaringe (DefaultInd=1, BalanceDueAmt=$0).",
            "political_activity_note": None,
            "case_ids": ["w17-scuhs-unicare-kaiser-irs-2025-xml-diversions-and-insider-deals-2024-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-unicare-chc",
            "name": "Unicare Community Health Center Inc.",
            "type": "Nonprofit Community Health System (FQHC)",
            "role": "Ontario Federally Qualified Health Center (EIN 95-4746420; $13.22M HHS Grants)",
            "exposure_spend_note": "Lawfully disclosed $3,749,640 in single-year Schedule L Part IV payments to 5 C-suite-owned entities (SharingOfRevenuesInd=0) amid -$1.98M net assets.",
            "political_activity_note": None,
            "case_ids": ["w17-scuhs-unicare-kaiser-irs-2025-xml-diversions-and-insider-deals-2024-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-kaiser-foundation-hospitals",
            "name": "Kaiser Foundation Hospitals (EIN 94-1105628)",
            "type": "Health Plan / Integrated System",
            "role": "Oakland Nonprofit Hospital System ($298.3M Gov Grants; $38.20B Revenue)",
            "exposure_spend_note": "Sworn TY2024 Form 990 Part VI Line 5 disclosure of two law-enforcement-referred asset thefts ($500K + $1.00M; ~$45K reimbursed -> $1,455,000 net loss, 0.004% of revenue).",
            "political_activity_note": None,
            "case_ids": ["w17-scuhs-unicare-kaiser-irs-2025-xml-diversions-and-insider-deals-2024-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-su-casa-community-housing",
            "name": "Su Casa Community Housing",
            "type": "Nonprofit Housing Developer",
            "role": "Encinitas HUD Affordable Housing Nonprofit (EIN 33-0623580)",
            "exposure_spend_note": "FY2025 FAC Single Audit ($2.08M SEFA) flagged unquantified personal expenses charged to HUD project and management's admission of internal approval collusion.",
            "political_activity_note": None,
            "case_ids": ["w17-su-casa-community-housing-personal-expenses-collusion-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-next-move-homeless-services",
            "name": "Next Move Homeless Services",
            "type": "Nonprofit Homeless Service Provider",
            "role": "Sacramento HUD Continuum of Care Subrecipient (EIN 94-2172933)",
            "exposure_spend_note": "Dec. 2026 Single Audit ($3.51M SEFA) disclosed compliance-employee vendor COI (mitigated, $0 QC) + $24,980 missing-lease QC and 15/16 undocumented rent files.",
            "political_activity_note": None,
            "case_ids": ["w17-next-move-homeless-services-compliance-coi-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-salvation-army-golden-state",
            "name": "The Salvation Army, Golden State Division",
            "type": "Nonprofit",
            "role": "San Francisco USDA TEFAP Food Distribution Division (Shared UEI LF19U9DKFQM6)",
            "exposure_spend_note": "$4,113,343 in 3-year repeat USDA TEFAP eligibility questioned costs (+$43,861 POP) & Modified Opinions across 3 Single Audits filed in Q2 2026.",
            "political_activity_note": None,
            "case_ids": ["w17-salvation-army-golden-state-tefap-questioned-costs-2023-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-prime-healthcare-foundation",
            "name": "Prime Healthcare Foundation, Inc.",
            "type": "Nonprofit",
            "role": "Ontario Nonprofit Hospital Foundation (EIN 20-8065139; 14 Hospitals)",
            "exposure_spend_note": "$3,052,922 non-overlapping FY24–FY25 procurement questioned costs (2 of 3 FY24 questioned grants funded its Riverdale, GA hospital subsidiary).",
            "political_activity_note": None,
            "case_ids": ["w17-prime-healthcare-foundation-procurement-questioned-costs-2024-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-sdccd",
            "name": "San Diego Community College District",
            "type": "Public Education",
            "role": "San Diego Public Community College District (EIN 95-2644299)",
            "exposure_spend_note": "$2,181,317 FY2024 known federal payroll questioned costs (14/14 CTE & 25/30 Title III/V missing time-and-effort); remediated in FY2025 Single Audit.",
            "political_activity_note": None,
            "case_ids": ["w17-sdccd-time-and-effort-questioned-costs-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-county-of-trinity",
            "name": "County of Trinity",
            "type": "Local Agency",
            "role": "Northern California County Government (EIN 94-6000544)",
            "exposure_spend_note": "FY2024 partial Adverse GAAP (Waterworks District No. 1 component unit) & $1,766,142 non-overlapping CDBG/HOME loan-monitoring questioned costs.",
            "political_activity_note": None,
            "case_ids": ["w17-trinity-county-adverse-cdbg-home-questioned-costs-2023-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-sf-propq-split-vendors",
            "name": "SF Prop Q Repeat Vendors (Romeo Packing, Rolling Stock, Classic Amusement)",
            "type": "Contractor",
            "role": "San Francisco REC/ADM/PUC Unbid Prop Q Vendors",
            "exposure_spend_note": "637 'PROP Q AUTHORITY NOT BID' $9K–$9,999.99 POs totaling $6.26M across 6 repeat vendors (146-to-0 & 87-to-1 cliffs at $10,000; administrative red flag).",
            "political_activity_note": None,
            "case_ids": ["w17-sf-propq-unbid-sub10k-po-splitting-2022-2027"],
            "corruption_ids": [],
        },
        {
            "id": "ent-the-apple-orchard",
            "name": "The Apple Orchard (dba Pacific Graffiti Solutions)",
            "type": "Nonprofit Contractor",
            "role": "City of Los Angeles Graffiti-Removal Contractor (EIN 42-1583301)",
            "exposure_spend_note": "$5.64M FY22–26 ($7.22M FY20–26) from LA Board of Public Works while CA OAG Delinquent (CT0144488) since July 2008.",
            "political_activity_note": None,
            "case_ids": ["w17-la-sf-checkbook-sanctioned-payees-2020-2027"],
            "corruption_ids": [],
        },
        {
            "id": "ent-mothers-in-action",
            "name": "Mothers-in-Action, Inc.",
            "type": "Nonprofit Contractor",
            "role": "Los Angeles Community Nonprofit & LADOT Lessor (EIN 95-4688627)",
            "exposure_spend_note": "$624,500 across 44 LA payments DURING its 34-month IRS 501(c)(3) auto-revocation gap (May 2023–Feb 2026) + CA OAG Delinquent since 2005.",
            "political_activity_note": None,
            "case_ids": ["w17-la-sf-checkbook-sanctioned-payees-2020-2027"],
            "corruption_ids": [],
        },
        {
            "id": "ent-globalsf",
            "name": "GlobalSF",
            "type": "Nonprofit",
            "role": "San Francisco Economic Development Nonprofit (EIN 82-2776545)",
            "exposure_spend_note": "$1.20M SF OEWD payments (FY20–July 2022) during CA OAG delinquency since 2018 (>3 yrs BEFORE its Nov. 15, 2025 IRS auto-revocation).",
            "political_activity_note": None,
            "case_ids": ["w17-la-sf-checkbook-sanctioned-payees-2020-2027"],
            "corruption_ids": [],
        },
    ]
    _assert_hygiene_clean(entities, "wave17_entities")
    return entities


def build_wave17_timeline_events() -> list[dict[str, Any]]:
    """Build 8 chronological Wave 17 timeline milestones (all <= 2026-12-24)."""
    events = [
        {
            "id": "tl-w17-sdccd-fac-2025-01",
            "date": "2025-01-17",
            "year": 2025,
            "track": "waste",
            "title": "San Diego CCD FY2024 Single Audit Flags $2.18M in Undocumented Federal Payroll",
            "amount_display": "$2.18M FY24 QC",
            "summary": (
                "FAC accepts San Diego Community College District's FY2024 Single Audit reporting $2,181,317 in known "
                "payroll questioned costs (14/14 CTE & 25/30 Title III/V staff lacked time-and-effort records), later "
                "remediated with no repeat in FY2025."
            ),
            "linked_case_ids": ["w17-sdccd-time-and-effort-questioned-costs-2024"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2024-06-GSAFAC-0000347821",
            "source_label": "Federal Audit Clearinghouse (FAC)",
        },
        {
            "id": "tl-w17-sbcc-foundation-990-2025-05",
            "date": "2025-05-10",
            "year": 2025,
            "track": "fraud",
            "title": "SBCC Foundation Form 990 Discloses Unapproved $850K Grant to Noncharitable Trust",
            "amount_display": "$850,000 unreturned",
            "summary": (
                "The Foundation for Santa Barbara City College files TY2023 Form 990 Part VI Line 5 disclosing an "
                "unapproved, unreturned $850,000 re-grant to a noncharitable trust reported to the California Attorney General."
            ),
            "linked_case_ids": ["w17-sbcc-foundation-unapproved-noncharitable-trust-grant-2022-2025"],
            "linked_corruption_ids": [],
            "source_url": "https://apps.irs.gov/pub/epostcard/990/xml/2025/2025_TEOS_XML_05A.zip",
            "source_label": "IRS 2025 TEOS Form 990 XML",
        },
        {
            "id": "tl-w17-scuhs-990-2025-07",
            "date": "2025-07-15",
            "year": 2025,
            "track": "waste",
            "title": "SCUHS Form 990 Schedule L Discloses $2.19M Defaulted Loan to President-Linked Corp",
            "amount_display": "$2.19M defaulted loan",
            "summary": (
                "Southern California University of Health Sciences files TY2023 Form 990 Schedule L Part II disclosing a "
                "board-approved $2,186,302 loan to Integrative Practitioners Corporation (49%-owned by President John "
                "Scaringe) marked DefaultInd=1 with BalanceDueAmt=$0."
            ),
            "linked_case_ids": ["w17-scuhs-unicare-kaiser-irs-2025-xml-diversions-and-insider-deals-2024-2025"],
            "linked_corruption_ids": [],
            "source_url": "https://apps.irs.gov/pub/epostcard/990/xml/2025/2025_TEOS_XML_07A.zip",
            "source_label": "IRS 2025 TEOS Form 990 XML",
        },
        {
            "id": "tl-w17-trinity-county-fac-2025-09",
            "date": "2025-09-17",
            "year": 2025,
            "track": "waste",
            "title": "County of Trinity Draws Partial Adverse GAAP & $1.77M CDBG/HOME Questioned Costs",
            "amount_display": "$1.77M FY24 QC",
            "summary": (
                "FAC accepts County of Trinity's FY2024 Single Audit reporting a partial Adverse GAAP opinion (limited to "
                "Waterworks District No. 1 component unit) and $1,766,142 in non-overlapping CDBG/HOME loan questioned costs."
            ),
            "linked_case_ids": ["w17-trinity-county-adverse-cdbg-home-questioned-costs-2023-2025"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2024-06-GSAFAC-0000380502",
            "source_label": "Federal Audit Clearinghouse (FAC)",
        },
        {
            "id": "tl-w17-kaiser-990-2025-11",
            "date": "2025-11-17",
            "year": 2025,
            "track": "fraud",
            "title": "Kaiser Foundation Hospitals TY2024 Form 990 Discloses $1.50M Across Two Asset Thefts",
            "amount_display": "$1.50M ($1.46M net)",
            "summary": (
                "Kaiser Foundation Hospitals discloses two law-enforcement-referred asset thefts ($500K and $1.00M; ~$45K "
                "reimbursed, $1,455,000 net loss — 0.004% of $38.20B revenue) in TY2024 Form 990 Part VI Line 5."
            ),
            "linked_case_ids": ["w17-scuhs-unicare-kaiser-irs-2025-xml-diversions-and-insider-deals-2024-2025"],
            "linked_corruption_ids": [],
            "source_url": "https://apps.irs.gov/pub/epostcard/990/xml/2025/2025_TEOS_XML_11C.zip",
            "source_label": "IRS 2025 TEOS Form 990 XML",
        },
        {
            "id": "tl-w17-salvation-army-fac-2026-06",
            "date": "2026-06-25",
            "year": 2026,
            "track": "waste",
            "title": "Salvation Army Golden State Completes 3-Year Audit Dump With $4.11M TEFAP Questioned Costs",
            "amount_display": "$4.11M 3-yr TEFAP QC",
            "summary": (
                "FAC accepts the third of three consecutive Single Audits filed in 60 days by The Salvation Army Golden "
                "State Division, totaling $4,113,343 in repeat USDA TEFAP eligibility questioned costs (FY2023–FY2025)."
            ),
            "linked_case_ids": ["w17-salvation-army-golden-state-tefap-questioned-costs-2023-2025"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2025-09-GSAFAC-0000421384",
            "source_label": "Federal Audit Clearinghouse (FAC)",
        },
        {
            "id": "tl-w17-su-casa-fac-2026-08",
            "date": "2026-08-03",
            "year": 2026,
            "track": "waste",
            "title": "Su Casa Community Housing Single Audit Admits Personal Expenses & Approval Collusion",
            "amount_display": "$2.08M FY25 SEFA",
            "summary": (
                "FAC accepts Su Casa Community Housing's FY2025 HUD Single Audit citing unquantified personal expenses "
                "charged to the project and management's admission of internal expenditure-approval collusion."
            ),
            "linked_case_ids": ["w17-su-casa-community-housing-personal-expenses-collusion-2025"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2025-12-GSAFAC-0000424937",
            "source_label": "Federal Audit Clearinghouse (FAC)",
        },
        {
            "id": "tl-w17-next-move-fac-2026-12",
            "date": "2026-12-01",
            "year": 2026,
            "track": "waste",
            "title": "Next Move Homeless Services Single Audit Flags Compliance-Officer Vendor Conflict",
            "amount_display": "$24.98K QC / $2.72M CoC",
            "summary": (
                "FAC accepts Next Move Homeless Services' FY2025 Single Audit disclosing a related-party vendor conflict "
                "with a program-compliance employee (administratively mitigated, $0 QC) plus $24,980 missing-lease QC."
            ),
            "linked_case_ids": ["w17-next-move-homeless-services-compliance-coi-2025"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2025-12-GSAFAC-0000435066",
            "source_label": "Federal Audit Clearinghouse (FAC)",
        },
    ]
    for ev in events:
        assert ev["date"] <= AS_OF_DATE, f"Timeline date exceeds cutoff: {ev['date']}"
    _assert_hygiene_clean(events, "wave17_timeline_events")
    return events


def build_wave17_forensics() -> dict[str, Any]:
    """Assemble and assertion-verify the complete Wave 17 forensic output payload."""
    verdict_data = _load(VERDICT_PATH)
    fac_data = _load(FAC_PATH)
    cms_data = _load(CMS_PATH)
    muni_data = _load(MUNI_PATH)
    irs_data = _load(IRS_PATH)

    summary = verdict_data["summary"]
    assert summary["total_candidates_audited"] == 24
    assert summary["confirmed_unreported_breakthrough"] == 15
    assert summary["confirmed_with_caveat"] == 9
    assert summary["rejected"] == 0

    verdicts_by_id = {v["id"]: v for v in verdict_data["verdicts"]}
    assert len(verdicts_by_id) == 24

    track1 = compute_track1_irs_2025_xml(irs_data, verdicts_by_id)
    track2 = compute_track2_fac_fraud_text(fac_data, verdicts_by_id)
    track3 = compute_track3_muni_checkbook_sanctions(muni_data, verdicts_by_id)
    track4 = compute_track4_cms_medicare_outliers(cms_data, verdicts_by_id)
    headline_discoveries = build_wave17_headline_discoveries()
    assert len(headline_discoveries) == 4

    payload = {
        "metadata": {
            "script": "scripts/forensic_wave17_deep_breakthroughs.py",
            "wave": 17,
            "as_of_date": AS_OF_DATE,
            "generated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "aggregation_policy": "non_additive",
            "skeptic_verdict_summary": {
                "total_candidates_audited": 24,
                "confirmed_unreported_breakthrough": 15,
                "confirmed_with_caveat": 9,
                "rejected": 0,
            },
            "ingest_hygiene_fixes_applied": [
                "2025 IRS TEOS XML hits read strictly from structured numeric JSON fields and verbatim_schedule_o; zero shell-interpolated or stripped-dollar prose artifacts.",
                "CMS NP Milka Mbugua (NPI 1437705662) corrected to 99.66% ($8,624,709.09) suppressed across 5 visible codes ($29,039.39 visible).",
                "CMS Dr. Ravindra Gautam (NPI 1891791703) corrected to $4.56M ($4,556,307.41; 20.04%) suppressed.",
            ],
        },
        "headline_discoveries": headline_discoveries,
        "irs_2025_xml_diversions_and_loans": track1,
        "fac_collusion_coi_and_questioned_costs": track2,
        "sf_la_checkbook_splitting_and_sanctions": track3,
        "cms_q4xxx_surge_and_suppression_blindspot": track4,
        "methodology_and_ethics_disclaimer": (
            "All 24 Wave 17 discoveries were independently re-verified against raw 2025 IRS TEOS XMLs, live GSA FAC "
            "findings_text.csv, live DataSF / Checkbook L.A. Socrata APIs, CA OAG Registry, IRS Auto-Revocation, and "
            "live data.cms.gov CY2022–CY2024 APIs + HHS OIG LEIE by breakthrough-skeptic-17. Strict non-additive "
            "discipline applies across all tracks and measure types. All 12 integrated Wave 17 cases are classified "
            "strictly as improper_payments or unverified_spending (0 confirmed_fraud). All 10 CMS Medicare clinicians "
            "have 0 criminal charges and 0 OIG LEIE exclusions and are framed strictly as statistical billing anomalies."
        ),
    }
    _assert_hygiene_clean(payload, "wave17_forensics_payload")
    return payload


def main() -> None:
    payload = build_wave17_forensics()
    OUT_JSON.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    cases = build_wave17_cases()
    entities = build_wave17_entities()
    events = build_wave17_timeline_events()
    print(
        f"Generated {OUT_JSON.relative_to(REPO_ROOT)} "
        f"({OUT_JSON.stat().st_size:,} B) — 4 featured discoveries, "
        f"{len(cases)} cases, {len(entities)} entities, {len(events)} timeline events "
        f"(24/24 skeptic-verified, 0 hygiene artifacts)."
    )


if __name__ == "__main__":
    main()
