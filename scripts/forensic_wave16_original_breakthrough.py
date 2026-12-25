#!/usr/bin/env python3
"""
Reproducible Forensic Wave 16 Original Breakthrough Script (2000–2026):
Programmatically validates, filters, and assertion-verifies all skeptic-approved
Wave 16 original unreported discoveries across four live primary-record miners,
strictly governed by research/wave16_skeptic_verdict.json:

  - 23 candidate hits audited by breakthrough-skeptic-16:
      * 8 CONFIRMED_UNREPORTED_BREAKTHROUGH
      * 14 CONFIRMED_WITH_CAVEAT
      * 1 REJECT (w16-revoked-06: Sutter Mutual Water Company, EIN 94-1145434 —
        EXCLUDED everywhere from output, cases, entities, and timeline)

Four reproducible forensic tracks:
  1. Unreported Federal Single Audits (FAC API + PDFs + USASpending):
     Hope the Mission ($1.32M employee-owned catering vendor + ~$16.5M Homekey
     SLFRF undocumented procurement + 3.45x federal surge to $70.04M + Going
     Concern), Lennox USD ($3.50M 3-yr questioned costs + Disclaimer/partial
     Adverse GAAP), Empowered 4 Life Foundation (3-yr total Disclaimer on $6.42M
     SEFA / CACFP), County of Kings ($755,980 dual CDBG/HOME questioned costs),
     Eviction Defense Collaborative ($3.59M CDBG Disclaimer, explicitly caveated
     that SF's $5.12M sub-grant was awarded 2024-07-01, 2 years BEFORE the
     2026-07-27 FY24 Disclaimer filing), and Hub Cities Consortium JPA.
  2. IRS Form 990 XML Sworn Diversions & Schedule L Insider Loans/Rent:
     Hebrew Home dba SF Campus for Jewish Living ($3,709,987 phishing wire heist /
     $2,050,157 net loss), Ipakanni Early College Charter School ($374,747 / 32.2%
     of budget + June 2025 FCMAT audit), Elevate Hope Inc. (undisclosed-amount
     Part VI Line 5 diversion on $1.10M gov grants), Men's Health Foundation
     ($14.39M Schedule L Part IV including board-approved $13.06M non-cash CPOM
     "friendly PC" receivable reconciliation + skeptic bonus finding of $4.25M in
     remaining Schedule L Part II insider loans), Comprehensive Community Health
     Centers ($5.17M FMV board-member LLC rent), and Center for Family Health and
     Education ($1.48M officer-linked rent + FY24 Single Audit material weakness).
  3. Revoked & CA AG Delinquent/Suspended Public Grantees (IRS Auto-Revocation ×
     CA OAG 'May Not Operate' × USASpending):
     Del Norte Fire Safe Council (7.2 yrs CA OAG Delinquent + May 2025 IRS
     501(c)(3) auto-revocation on $3.09M USDA Forest Service grant / $1.11M
     outlaid), Inter-Tribal Council of California ($5.67M HHS ACF during 29-mo IRS
     gap), California Agricultural Export Council ($1.05M USDA post-revocation),
     OCT Water Quality Academy ($1.69M USDA after 10+ yrs CA OAG delinquency), and
     Mission Merced Incorporated ($1.51M county contract post-CA OAG suspension).
     Sutter Mutual Water Company (w16-revoked-06) is strictly excluded.
  4. LAPL Sub-$100K Open-Order Clustering & Municipal Bond Anomalies (LA Checkbook
     Socrata API + CDIAC DebtWatch + SCO ByTheNumbers):
     LAPL → Golden Star Technology Inc. (45-vs-2 cliff at $100K across 315
     distinct POs across FYs, 11 consecutive $99,951.50 same-day POs = $1.10M on
     June 4, 2026 — explicitly caveated that all 45 sub-$100K POs carry
     authority_name="OPEN ORDER" and GSD Blanket Order numbers like BO202517,
     indicating per-PO encumbrance/approval structuring under a GSD Open Order
     rather than necessarily bypassing Charter §371 competitive bidding),
     $835.41M in 2022 voter-approved GO bonds sitting 92%–99.5% unspent, $43.63B
     in SB 1029 Past-Due ADTRs ($15.92B at CCCFA + SCO/CDIAC non-filing at
     Woodland & St. Helena), Calexico CFD No. 2005-1 ($4.83M across 10 straight
     defaults) & Truckee Donner PUD CFD No. 04-1 (5-yr reserve depletion), and
     Fairfield CFD No. 2016-1 (16.77% itemized public CFD issuance fees) with
     caveated CSCDA Open PACE (2024-0185 private commercial C-PACE conduit).

Generates:
  - src/data/forensic_wave16_output.json

Strict non-additive rule: Dollar figures across tracks and measure types (SEFA
expenditures, questioned costs, Schedule L insider transactions/loans, unspent GO
bond proceeds, municipal bond par, Mello-Roos defaults, issuance fees, and
purchase-order encumbrances) are NEVER summed into a single composite total.
"""

from __future__ import annotations

import copy
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
RESEARCH_DIR = REPO_ROOT / "research"
OUT_JSON = REPO_ROOT / "src" / "data" / "forensic_wave16_output.json"
AS_OF_DATE = "2026-12-24"

VERDICT_PATH = RESEARCH_DIR / "wave16_skeptic_verdict.json"
IRS_PATH = RESEARCH_DIR / "wave16_irs_diversion_hits.json"
FAC_PATH = RESEARCH_DIR / "wave16_fac_single_audit_hits.json"
REVOKED_PATH = RESEARCH_DIR / "wave16_revoked_excluded_hits.json"
CA_OPEN_DATA_PATH = RESEARCH_DIR / "wave16_ca_open_data_hits.json"

REJECTED_HIT_IDS = {"w16-revoked-06"}
REJECTED_EINS = {"94-1145434", "941145434"}
REJECTED_SUBSTRINGS = ("sutter mutual water",)


def _load(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _assert_no_rejected_content(obj: Any, label: str) -> None:
    serialized = json.dumps(obj, ensure_ascii=False).lower()
    for bad in REJECTED_SUBSTRINGS:
        assert bad not in serialized, f"Rejected entity '{bad}' leaked into {label}"
    for bad_ein in ("94-1145434", "941145434", "w16-revoked-06"):
        assert bad_ein not in serialized, f"Rejected identifier '{bad_ein}' leaked into {label}"


def compute_track1_fac_single_audits(fac_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]) -> dict[str, Any]:
    """Track 1: Unreported FAC Single Audits (strictly non-additive)."""
    by_id = {d["id"]: d for d in fac_data["discoveries"]}
    assert len(by_id) == 6

    hope = by_id["fac-w16-hope-the-mission-self-dealing-going-concern"]
    lennox = by_id["fac-w16-lennox-school-district-3yr-adverse-questioned-costs"]
    kings = by_id["fac-w16-county-of-kings-cdbg-home-questioned-costs"]
    empowered = by_id["fac-w16-empowered-4-life-foundation-3yr-total-disclaimer"]
    edc = by_id["fac-w16-eviction-defense-collaborative-cdbg-disclaimer"]
    hub = by_id["fac-w16-hub-cities-consortium-jpa-going-concern-repeat-mw"]

    assert hope["financial_metrics_non_additive"]["exact_questioned_costs_usd"] == 1_318_527
    assert hope["financial_metrics_non_additive"]["undocumented_slfrf_motel_procurement_usd"] == 16_500_000
    assert hope["financial_metrics_non_additive"]["fy2023_federal_expenditures_expended_usd"] == 20_297_738
    assert hope["financial_metrics_non_additive"]["fy2024_federal_expenditures_expended_usd"] == 70_041_846
    assert lennox["financial_metrics_non_additive"]["three_year_cumulative_questioned_costs_usd"] == 3_504_332
    assert kings["financial_metrics_non_additive"]["exact_questioned_costs_usd"] == 755_980
    assert empowered["financial_metrics_non_additive"]["three_year_total_federal_expenditures_under_disclaimer_usd"] == 6_419_558
    assert edc["financial_metrics_non_additive"]["fy2024_cdbg_disclaimed_expended_usd"] == 3_589_571
    assert hub["financial_metrics_non_additive"]["exact_questioned_costs_usd"] == 29_106

    records = [
        {
            "id": d["id"],
            "auditee_name": d["auditee_name"],
            "ein": d["ein"],
            "uei": d["uei"],
            "skeptic_verdict": verdicts_by_id[d["id"]]["verdict"],
            "skeptic_caveat": verdicts_by_id[d["id"]]["caveats"],
            "report_ids": [r["report_id"] for r in d["fac_reports"]],
            "financial_metrics_non_additive": copy.deepcopy(d["financial_metrics_non_additive"]),
        }
        for d in fac_data["discoveries"]
    ]

    return {
        "aggregation_policy": "non_additive",
        "aggregation_note": (
            "Strictly non-additive: SEFA federal expenditures, Single Audit questioned costs, "
            "undocumented procurement exposure, and USASpending sub-awards are distinct measures "
            "and are never summed across entities or measure types."
        ),
        "auditees_count": len(records),
        "fac_reports_count": sum(len(r["report_ids"]) for r in records),
        "records": records,
    }


def compute_track2_irs_xml(irs_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]) -> dict[str, Any]:
    """Track 2: IRS Form 990 XML Sworn Diversions & Schedule L Insider Loans/Rent (strictly non-additive)."""
    by_id = {d["id"]: d for d in irs_data["discoveries"]}
    assert len(by_id) == 6

    hebrew = by_id["w16-irs-01"]
    ipakanni = by_id["w16-irs-02"]
    elevate = by_id["w16-irs-03"]
    mhf = by_id["w16-irs-04"]
    cchc = by_id["w16-irs-05"]
    cfhe = by_id["w16-irs-06"]

    assert hebrew["headline_metric_usd"] == 3_709_987
    assert hebrew["net_loss_usd"] == 2_050_157
    assert ipakanni["headline_metric_usd"] == 374_747
    assert elevate["exact_xml_fields"]["GovernmentGrantsAmt"] == 1_100_669
    assert mhf["headline_metric_usd"] == 14_393_013
    assert cchc["headline_metric_usd"] == 5_167_622
    assert cfhe["headline_metric_usd"] == 1_484_198

    records = []
    for d in irs_data["discoveries"]:
        rec = {
            "id": d["id"],
            "org_name": d["org_name"],
            "dba": d.get("dba"),
            "ein": d["ein"],
            "tax_yr": d["tax_yr"],
            "object_id": d["irs_provenance"]["object_id"],
            "skeptic_verdict": verdicts_by_id[d["id"]]["verdict"],
            "skeptic_caveat": verdicts_by_id[d["id"]]["caveats"],
            "exact_xml_fields": copy.deepcopy(d["exact_xml_fields"]),
            "headline_metric_usd": d["headline_metric_usd"],
            "headline_metric_basis": d["headline_metric_basis"],
        }
        if d["id"] == "w16-irs-04":
            rec["skeptic_bonus_schedule_l_part_ii_insider_loans"] = {
                "total_ye2025_balance_due_usd": 4_253_771,
                "loans": [
                    {
                        "purpose": "OPERATIONAL SUPPORT",
                        "original_principal_usd": 6_975_051,
                        "ye2025_balance_due_usd": 2_753_771,
                    },
                    {
                        "purpose": "DEPOSIT",
                        "original_principal_usd": 1_500_000,
                        "ye2025_balance_due_usd": 1_500_000,
                    },
                ],
                "cpom_caveat": (
                    "California Corporate Practice of Medicine (CPOM) 'friendly PC' structure; "
                    "Schedule O states the Board approved the 2018–2025 Medical Services Agreement "
                    "reconciliation ($13,060,453) as a non-cash reduction of amounts due from the related entity."
                ),
            }
        records.append(rec)

    return {
        "aggregation_policy": "non_additive",
        "aggregation_note": (
            "Strictly non-additive: Form 990 Part VI Line 5 asset diversions, GovernmentGrantsAmt, "
            "Schedule L Part IV insider transactions, and Schedule L Part II insider loan balances "
            "are distinct legal and accounting measures and are never summed."
        ),
        "xml_batches_scanned": 15,
        "organizations_profiled": len(records),
        "records": records,
    }


def compute_track3_revoked_delinquent(
    revoked_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 3: Revoked & CA AG Delinquent/Suspended Public Grantees (EXCLUDES w16-revoked-06)."""
    accepted_hits = []
    for h in revoked_data["hits"]:
        hid = h["id"]
        verdict_obj = verdicts_by_id[hid]
        if verdict_obj["verdict"] == "REJECT" or hid in REJECTED_HIT_IDS:
            continue
        assert h["identifiers"]["ein"] not in REJECTED_EINS
        accepted_hits.append(
            {
                "id": hid,
                "entity_name": h["entity_name"],
                "ein": h["identifiers"]["ein"],
                "location": h["location"],
                "skeptic_verdict": verdict_obj["verdict"],
                "skeptic_caveat": verdict_obj["caveats"],
                "sanction_status": copy.deepcopy(h["sanction_status"]),
                "public_funds_verified": copy.deepcopy(h["public_funds_verified"]),
            }
        )

    assert len(accepted_hits) == 5, f"Expected 5 accepted revoked/delinquent hits after excluding reject, got {len(accepted_hits)}"
    by_id = {h["id"]: h for h in accepted_hits}
    assert by_id["w16-revoked-01"]["public_funds_verified"]["total_obligated_2022_2026"] == 3_085_090.0
    assert by_id["w16-revoked-01"]["public_funds_verified"]["total_outlaid"] == 1_105_347.31
    assert by_id["w16-revoked-02"]["public_funds_verified"]["post_revocation_new_obligations"] == 1_050_000.0
    assert by_id["w16-revoked-03"]["public_funds_verified"]["total_obligated_during_29mo_revoked_window_top5_awards"] == 5_667_575.0
    assert by_id["w16-revoked-04"]["public_funds_verified"]["total_obligated_2022_2026"] == 1_690_764.29
    assert by_id["w16-revoked-05"]["public_funds_verified"]["verified_post_suspension_county_contracts"][0]["amount"] == 1_510_900.0

    result = {
        "aggregation_policy": "non_additive",
        "aggregation_note": (
            "Strictly non-additive: federal USASpending grant obligations, outlays, county "
            "special-services contracts, and annual Form 990 revenues are reported separately per "
            "entity. Administrative IRS §6033(j) auto-revocation and CA OAG Registry delinquency/suspension "
            "(Cal. Code Regs., tit. 11, §312) are strictly distinguished from criminal fraud."
        ),
        "rejected_candidates_excluded": 1,
        "accepted_grantees_count": len(accepted_hits),
        "records": accepted_hits,
    }
    _assert_no_rejected_content(result, "track3_revoked_delinquent")
    return result


def compute_track4_lapl_and_muni_bonds(
    ca_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 4: LAPL Sub-$100K Open-Order Clustering & CDIAC/SCO Municipal Bond Anomalies."""
    by_id = {d["id"]: d for d in ca_data["discoveries"]}
    assert len(by_id) == 5

    lapl = by_id["w16-lapl-sub-100k-po-splitting-golden-star-eplus-2020-2027"]
    unspent = by_id["w16-cdiac-adtr-835m-frozen-2022-go-bond-proceeds-2022-2025"]
    adtr = by_id["w16-cdiac-sco-43b-adtr-delinquency-cccfa-st-helena-woodland-2022-2026"]
    mello = by_id["w16-cdiac-mello-roos-serial-defaults-calexico-truckee-donner-2022-2026"]
    fees = by_id["w16-cdiac-extreme-issuance-fees-fairfield-cfd-cscda-pace-2024-2025"]

    assert lapl["statistical_proof"]["golden_star_all_pos_distribution_fy2019_2027"]["95k_to_99999_99"] == 45
    assert lapl["statistical_proof"]["golden_star_all_pos_distribution_fy2019_2027"]["100k_to_105k"] == 2
    assert lapl["smoking_gun_same_day_clusters"][0]["po_count"] == 11
    assert lapl["smoking_gun_same_day_clusters"][0]["each_po_amount_usd"] == 99_951.50
    assert lapl["smoking_gun_same_day_clusters"][0]["cluster_total_usd"] == 1_099_466.50
    assert unspent["amount_low_usd"] == 835_407_238.52
    assert adtr["amount_high_usd"] == 43_631_740_193.20
    assert adtr["amount_low_usd"] == 15_921_985_000.00
    assert mello["exact_records"]["calexico_cfd_2005_1"]["total_default_events_usd"] == 4_833_235.00
    assert fees["exact_records"][0]["cdiac_number"] == "2025-0525"
    assert fees["exact_records"][0]["issuance_cost_pct_of_principal"] == 16.77
    assert fees["exact_records"][1]["cdiac_number"] == "2024-0185"
    assert fees["exact_records"][1]["issuance_cost_pct_of_principal"] == 24.24

    return {
        "aggregation_policy": "non_additive",
        "aggregation_note": (
            "Strictly non-additive: LAPL purchase-order clusters, unspent GO bond proceeds, "
            "principal face value of SB 1029 Past-Due ADTR issues, Mello-Roos CFD defaults, "
            "and bond issuance fees are distinct non-comparable financial measures and are never summed."
        ),
        "lapl_open_order_clustering": {
            "id": lapl["id"],
            "skeptic_verdict": verdicts_by_id[lapl["id"]]["verdict"],
            "distinct_pos_across_fys_skeptic_verified": 315,
            "pos_95k_to_99999_99": 45,
            "pos_100k_to_105k": 2,
            "cliff_ratio": "22.5 to 1",
            "june_4_2026_cluster_po_count": 11,
            "june_4_2026_each_po_usd": 99_951.50,
            "june_4_2026_cluster_total_usd": 1_099_466.50,
            "authority_name_all_45_sub100k_pos": "OPEN ORDER",
            "sample_gsd_blanket_orders": ["BO202517", "BO202418", "BO202325", "BO202221"],
            "skeptic_caveat": verdicts_by_id[lapl["id"]]["caveats"],
        },
        "unspent_2022_go_bonds": {
            "id": unspent["id"],
            "skeptic_verdict": verdicts_by_id[unspent["id"]]["verdict"],
            "total_unspent_fy2025_usd": 835_407_238.52,
            "issues_count": 4,
            "skeptic_caveat": verdicts_by_id[unspent["id"]]["caveats"],
        },
        "sb1029_past_due_adtrs_and_sco_nonfilers": {
            "id": adtr["id"],
            "skeptic_verdict": verdicts_by_id[adtr["id"]]["verdict"],
            "past_due_issue_count_2022_2024": 1009,
            "past_due_total_principal_usd": 43_631_740_193.20,
            "cccfa_past_due_principal_usd": 15_921_985_000.00,
            "sco_failed_to_file_matches": ["City of Woodland (sole FY22-23 CA non-filing city)", "Woodland Finance Authority", "St. Helena Financing Authority"],
            "skeptic_caveat": verdicts_by_id[adtr["id"]]["caveats"],
        },
        "mello_roos_serial_defaults": {
            "id": mello["id"],
            "skeptic_verdict": verdicts_by_id[mello["id"]]["verdict"],
            "calexico_cfd_2005_1_defaults_count": 10,
            "calexico_cfd_2005_1_defaults_usd": 4_833_235.00,
            "truckee_donner_pud_reserve_actual_usd": 1_700_000,
            "truckee_donner_pud_reserve_covenant_usd": 3_300_000,
            "skeptic_caveat": verdicts_by_id[mello["id"]]["caveats"],
        },
        "issuance_fee_outliers": {
            "id": fees["id"],
            "skeptic_verdict": verdicts_by_id[fees["id"]]["verdict"],
            "lead_public_cfd": {
                "cdiac_number": "2025-0525",
                "issuer": "Fairfield CFD No. 2016-1 (Solano County)",
                "principal_usd": 2_860_000.00,
                "total_issuance_costs_usd": 479_501.93,
                "issuance_cost_pct": 16.77,
                "adtr_filing_status": "Past Due",
            },
            "caveated_private_cpace": {
                "cdiac_number": "2024-0185",
                "issuer": "CSCDA Open PACE (Whitmore Monterey Park)",
                "principal_usd": 15_458_800.00,
                "total_issuance_costs_usd": 3_746_840.29,
                "other_issuance_expenses_usd": 3_675_148.14,
                "issuance_cost_pct": 24.24,
                "caveat": (
                    "Private commercial C-PACE assessment repaid by the property owner rather than "
                    "general taxpayer funds; CDIAC OtherIssuanceExpenses on C-PACE deals can bundle "
                    "capitalized interest reserves or private lender origination/program fees."
                ),
            },
            "skeptic_caveat": verdicts_by_id[fees["id"]]["caveats"],
        },
    }


def build_wave16_headline_discoveries() -> list[dict[str, Any]]:
    """Build the 4 featured Wave 16 forensic discoveries with all skeptic caveats preserved."""
    return [
        {
            "id": "fd-wave16-fac-unreported-single-audits",
            "module": "nonprofit_990",
            "kicker": "Wave 16 · Live FAC Single Audits × USASpending",
            "stat_display": "$1.32M–$3.50M Questioned / 3-Yr Disclaimers",
            "title": "Unreported California FAC Single Audits: Hope the Mission Catering Conflict, Lennox USD 3-Yr Adverse/Questioned Costs & Empowered 4 Life 3-Yr Total Disclaimer",
            "summary": (
                "Live Federal Audit Clearinghouse (api.fac.gov) mining of FY2023–FY2025 California Single Audits surfaced six "
                "previously unreported audit failures: Hope the Mission (EIN 27-2053273) logged $1,318,527 in questioned costs "
                "for an employee-owned catering vendor who also authorized payments (Finding 2023-008), ~$16.5M in undocumented "
                "SLFRF Homekey motel procurement, and consecutive Going Concern warnings while federal spending surged 3.45x to "
                "$70.04M; Lennox School District logged Disclaimer (FY23) and partial Adverse GAAP opinions (FY24–FY25) with "
                "$3,504,332 in 3-year ESSER/IDEA questioned costs; Empowered 4 Life Foundation received three consecutive Total "
                "Disclaimers of Opinion on GAAP and USDA CACFP across $6.42M in federal reimbursements (latest accepted Dec. 22, 2026); "
                "County of Kings drew dual HUD CDBG/HOME Qualified Opinions ($755,980 questioned costs on 17/32 sampled housing loans); "
                "Eviction Defense Collaborative received a July 27, 2026 FY24 CDBG Disclaimer ($3.59M) + Going Concern (caveat: "
                "San Francisco's $5.12M CDBG sub-grant was awarded 2024-07-01, two years BEFORE the 2026-07-27 FY24 Disclaimer filing); "
                "and Hub Cities Consortium JPA logged a Going Concern warning and $29,106 in unsupported WIOA accruals. Strictly non-additive; no criminal convictions alleged."
            ),
            "ethics_tag": "Strictly Non-Additive · Official FAC Single Audits (Audit Findings / Questioned Costs — Not Criminal Convictions)",
            "source_url": "https://app.fac.gov/dissemination/summary/2023-12-GSAFAC-0000400384",
            "source_label": "Federal Audit Clearinghouse (FAC) Single Audit Portal (FY2023–FY2025)",
        },
        {
            "id": "fd-wave16-irs-xml-diversions-and-insider-loans",
            "module": "nonprofit_990",
            "kicker": "Wave 16 · 15 IRS 990 XML Batches (>500K Returns)",
            "stat_display": "$3.71M Heist · $14.39M + $4.25M Insider",
            "title": "Unreported IRS 990 XML Asset Diversions & Insider Loans: Hebrew Home $3.71M Wire Heist, Ipakanni Charter FCMAT Audit & Men's Health Foundation $18.65M Insider Exposure",
            "summary": (
                "Bulk parsing of all 15 live 2026 IRS TEOS Form 990 XML batches surfaced six unreported California findings: "
                "Hebrew Home for Aged Disabled dba SF Campus for Jewish Living (EIN 94-0545320) disclosed an unreported $3,709,987 "
                "external phishing wire-transfer heist ($2,050,157 net loss after $1.16M bank recoupment and $500K insurance) in May 2026 "
                "Schedule O; Ipakanni Early College Charter School (EIN 27-1644152) disclosed an estimated ~$374,747 multi-year diversion "
                "(32.2% of its 99.99% taxpayer-funded budget) involving its former business manager, corroborated by an unreported June 2025 "
                "FCMAT Extraordinary Audit (284 missing checks, 26 duplicate checks totaling $117,710); Elevate Hope Inc. checked "
                "MaterialDiversionOrMisuseInd=1 without stating a dollar loss (on $1,100,669 in TY24 government grants); Men's Health "
                "Foundation (EIN 47-0989142) reported $14,393,013 in TY25 Schedule L Part IV transactions (including a board-approved "
                "$13,060,453 non-cash retroactive 2018–2025 receivable reconciliation under California's Corporate Practice of Medicine "
                "(CPOM) 'friendly PC' structure) PLUS $4,253,771 in remaining Schedule L Part II insider loans ($2.75M + $1.50M) due from "
                "CEO Anthony M. Mills's related entity; and FQHCs Comprehensive Community Health Centers ($5.17M FMV board-member LLC rent) "
                "and Center for Family Health and Education ($1.48M officer-linked rent + FY24 Single Audit material weakness). Strictly non-additive."
            ),
            "ethics_tag": "Strictly Non-Additive · Sworn IRS Form 990 XML Filings & FCMAT Audit (CPOM & Non-Criminal Disclosures Preserved)",
            "source_url": "https://apps.irs.gov/pub/epostcard/990/xml/2026/2026_TEOS_XML_05B.zip",
            "source_label": "IRS TEOS 2026 Form 990 XML Bulk Data & California FCMAT Extraordinary Audit",
        },
        {
            "id": "fd-wave16-revoked-delinquent-grantees",
            "module": "hidden_blindspots",
            "kicker": "Wave 16 · IRS Auto-Revocation × CA OAG × USASpending",
            "stat_display": "5 Dual-Sanctioned / Revoked Grantees",
            "title": "Public Grants Flowing to IRS-Revoked & CA AG Delinquent/Suspended Nonprofits: Del Norte Fire Safe Council, Inter-Tribal Council, CAEC, OCT Water & Mission Merced",
            "summary": (
                "Cross-matching 140,460 California IRS Auto-Revocation records and 49,637 California Attorney General 'May Not Operate or Solicit' "
                "registry entries against live 2022–2026 USASpending.gov awards and county contracts identified five unreported compliance-screening "
                "gaps (after excluding 1 rejected candidate on materiality grounds): Del Norte Fire Safe Council (EIN 94-3413884) was 7.2 years "
                "Delinquent on the CA OAG list (CT0247756) when USDA Forest Service obligated a $3,085,090 wildfire grant ($1,105,347.31 outlaid), "
                "then lost its IRS 501(c)(3) status via May 2025 auto-revocation; Inter-Tribal Council of California (EIN 94-1678296) received "
                "$5,667,575 in HHS ACF tribal-consortium awards during a 29-month non-retroactive IRS revocation gap alongside four Single Audits "
                "with material weaknesses; California Agricultural Export Council (EIN 33-0670066) received $1,050,000 in USDA FAS awards after "
                "its Nov. 2024 501(c)(6) auto-revocation; OCT Water Quality Academy (EIN 20-8547253) received $1,690,764 across 13 USDA grants "
                "while 10+ years Delinquent on the CA OAG registry; and Mission Merced Incorporated (EIN 47-1217541) received a $1,510,900 Merced "
                "County contract while Suspended by CA OAG. Framed strictly as administrative tax/registry oversight gaps, not criminal fraud."
            ),
            "ethics_tag": "Strictly Non-Additive · Administrative IRC §6033(j) Revocation & CA OAG Reg. §312 Screening Gaps (Not Fraud)",
            "source_url": "https://apps.irs.gov/pub/epostcard/data-download-revocation.zip",
            "source_label": "IRS Auto-Revocation DB, CA OAG Registry of Charities & USASpending.gov API v2",
        },
        {
            "id": "fd-wave16-lapl-sub100k-and-muni-bond-anomalies",
            "module": "payroll_it",
            "kicker": "Wave 16 · LA Checkbook × CDIAC DebtWatch × SCO",
            "stat_display": "22.5× $100K Cliff · $835.4M Unspent GO · $43.63B Past-Due",
            "title": "LAPL Sub-$100K Open-Order Clustering (11× $99,951.50 Same-Day POs) & Municipal Bond Anomalies ($835.4M Unspent 2022 GO Bonds, $43.63B Past-Due ADTRs, Calexico Defaults & Fairfield 16.77% Fees)",
            "summary": (
                "Live Socrata and DebtWatch API forensics surfaced four unreported municipal spending anomalies: (1) Los Angeles Public Library "
                "issued 45 POs to Golden Star Technology Inc. in $95K–$99,999.99 vs. 2 in $100K–$105K (22.5-to-1 cliff across 315 distinct POs "
                "across FYs), including 11 consecutive June 4, 2026 POs for exactly $99,951.50 ($1,099,466.50 total) — caveat: all 45 sub-$100K "
                "POs carry authority_name='OPEN ORDER' and GSD Blanket Order numbers (e.g., BO202517), indicating sub-$100K per-PO "
                "encumbrance/approval structuring under a GSD Open Order rather than necessarily bypassing Charter §371 competitive bidding; "
                "(2) $835.41M in 2022 voter-approved GO bond proceeds sat 92%–99.5% unspent in FY2025 ADTRs across LA Prop HHH 2022-A ($379.27M), "
                "San Jose-Evergreen CCD ($231.68M), Santa Monica CCD ($114.70M, $0 spent FY24–FY25), and Beverly Hills USD ($109.76M, $0 spent FY24–FY25); "
                "(3) 1,009 Sold 2022–2024 issues totaling $43.63B face value are marked 'Past Due' on SB 1029 ADTRs (led by $15.92B in CCCFA "
                "clean-energy conduit bonds + double SCO/CDIAC non-filing at Woodland and St. Helena); and (4) Calexico CFD No. 2005-1 logged "
                "10 straight non-recourse Mello-Roos defaults ($4.83M, 2022–2026), Truckee Donner PUD CFD depleted reserves to 51.5% of covenant "
                "minimum, and Fairfield CFD No. 2016-1 (CDIAC 2025-0525) paid 16.77% ($479.5K) in itemized public CFD issuance fees (alongside "
                "caveated CSCDA Open PACE 2024-0185, a private commercial C-PACE assessment where OtherIssuanceExpenses can bundle capitalized "
                "interest/lender fees). Strictly non-additive across all measures."
            ),
            "ethics_tag": "Strictly Non-Additive · Live LA Controller, CDIAC DebtWatch & SCO APIs (All Skeptic Caveats Preserved)",
            "source_url": "https://controllerdata.lacity.org/d/pggv-e4fn",
            "source_label": "LA Controller Checkbook L.A. (pggv-e4fn), CDIAC DebtWatch & CA SCO ByTheNumbers",
        },
    ]


def build_wave16_cases() -> list[dict[str, Any]]:
    """Build 12 crisp, skeptic-verified Wave 16 audited cases (strictly improper_payments or unverified_spending)."""
    cases: list[dict[str, Any]] = [
        {
            "id": "w16-hope-the-mission-self-dealing-going-concern-2023-2024",
            "title": "Hope the Mission: $1.32M Employee-Owned Catering Conflict, ~$16.5M Undocumented SLFRF Motel Procurement & Going Concern Warnings (FY 2023–2024)",
            "short_title": "Hope the Mission FAC Single Audits ($1.32M / $16.5M)",
            "domain": "Homelessness & Housing",
            "taxonomy_id": "improper_payments",
            "severity_label": "FAC Single Audit Questioned Costs ($1.32M) & Repeat Material Weaknesses",
            "agency": "Hope the Mission (North Hills, CA; EIN 27-2053273) / CA HCD Homekey & SLFRF Pass-Through",
            "amount_low_usd": 1318527,
            "amount_high_usd": 16500000,
            "amount_display": "$1.32M questioned / ~$16.5M undocumented SLFRF",
            "amount_basis": (
                "Non-additive FAC Single Audit figures: $1,318,527 in exact questioned costs for an employee-owned catering "
                "vendor (Finding 2023-008) and ~$16.5M in SLFRF Homekey motel acquisition/renovation expenditures lacking federal "
                "procurement documentation (2 CFR §200.318–326); separate from $20.30M (FY23) and $70.04M (FY24) total SEFA expenditures."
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
            "overlap_note": "Strictly non-additive: never sum $1.32M questioned costs, ~$16.5M undocumented SLFRF procurement, and $70.04M FY24 SEFA.",
            "summary": (
                "Previously unreported Federal Audit Clearinghouse (FAC) Single Audits by Armanino (FY2023 accepted Jan. 26, 2026; "
                "FY2024 accepted March 31, 2026) documented that a catering vendor used by Hope the Mission (EIN 27-2053273) was "
                "owned by an employee who also participated in authorizing payments to that vendor, generating $1,318,527 in "
                "questioned costs (Finding 2023-008). Auditors also found ~$16.5M in SLFRF motel-to-housing acquisition/renovation "
                "spending lacked any federal procurement documentation and was omitted from the SEFA (Finding 2023-009), alongside "
                "consecutive Going Concern warnings and repeat FY2024 procurement/SEFA material weaknesses while federal spending "
                "surged 3.45x from $20.30M to $70.04M. Framed strictly around auditor-documented questioned costs and control failures; "
                "no criminal conviction is alleged."
            ),
            "where_money_went": [
                {
                    "entity": "Employee-Owned Catering Vendor (Finding 2023-008)",
                    "role": "Conflict-of-Interest Vendor Payments",
                    "amount_note": "$1,318,527 in FY2023 Single Audit questioned costs where an employee owned the catering vendor and helped authorize payments.",
                    "entity_type": "Contractor / Vendor",
                },
                {
                    "entity": "Hope the Mission SLFRF / Homekey Motel Renovations",
                    "role": "Undocumented Federal Procurement (ALN 21.027)",
                    "amount_note": "~$16.5M in SLFRF motel acquisition/renovation funds expended with zero documentation of federal competitive procurement or SEFA reporting.",
                    "entity_type": "Nonprofit Subrecipient",
                },
            ],
            "oversight_findings": [
                "FAC 2023-12-GSAFAC-0000400384 (accepted 2026-01-26): Qualified Opinions on SLFRF ($17.91M) and ESG ($1.07M), Going Concern=Yes, $1,318,527 questioned costs (Finding 2023-008), and ~$16.5M omitted from SEFA (Finding 2023-009).",
                "FAC 2024-12-GSAFAC-0000409290 (accepted 2026-03-31): Federal expenditures surged 3.45x to $70,041,846 with repeat Qualified Opinion on SLFRF procurement (Finding 2024-003), repeat SEFA material weakness (Finding 2024-004), and second consecutive Going Concern warning.",
                "Skeptic verification (Dec. 2026): Live FAC PDF text verified verbatim; zero prior press coverage found.",
            ],
            "agency_response": (
                "In July 2026, Hope the Mission issued a Finance & Accounting RFP seeking an OMB 2 CFR Part 200 compliance overhaul "
                "and 'Mega-Contract Blueprint ($100M+)' to remediate procurement and SEFA internal controls."
            ),
            "reforms_status": "In Progress",
            "sources": [
                {
                    "title": "FAC FY2023 Single Audit Summary — Hope the Mission (2023-12-GSAFAC-0000400384)",
                    "url": "https://app.fac.gov/dissemination/summary/2023-12-GSAFAC-0000400384",
                    "publisher": "Federal Audit Clearinghouse (GSA)",
                    "date": "2026-01-26",
                },
                {
                    "title": "FAC FY2024 Single Audit Summary — Hope the Mission (2024-12-GSAFAC-0000409290)",
                    "url": "https://app.fac.gov/dissemination/summary/2024-12-GSAFAC-0000409290",
                    "publisher": "Federal Audit Clearinghouse (GSA)",
                    "date": "2026-03-31",
                },
            ],
        },
        {
            "id": "w16-hebrew-home-sfcjl-phishing-wire-diversion-2025",
            "title": "Hebrew Home for Aged Disabled (SF Campus for Jewish Living): Unreported $3.71M Phishing Wire-Transfer Heist Disclosed Only in IRS Form 990 Schedule O (2025–2026)",
            "short_title": "SF Campus for Jewish Living ($3.71M Wire Heist)",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "improper_payments",
            "severity_label": "Sworn IRS Form 990 Part VI Line 5 Cyber-Enabled Asset Diversion",
            "agency": "Hebrew Home for Aged Disabled dba San Francisco Campus for Jewish Living (EIN 94-0545320)",
            "amount_low_usd": 2050157,
            "amount_high_usd": 3709987,
            "amount_display": "$3.71M gross ($2.05M net loss)",
            "amount_basis": (
                "Sworn TY2024 IRS Form 990 Part VI Line 5 / Schedule O gross financial loss ($3,709,987) from two socially "
                "engineered phishing wire transfers; $1,159,830 bank recoupment + $500,000 insurance proceeds yielded a $2,050,157 "
                "net unrecovered loss booked on Part IX Line 24d (separate from $522,643 GovernmentGrantsAmt and $119.88M total revenue)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": 1659830,
            "timeframe": "2024–2026",
            "era": "2018–2026",
            "region": "Bay Area",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": "Strictly non-additive: gross phishing loss ($3.71M) and net loss ($2.05M) are not summed with $522,643 government grants or $119.88M revenue.",
            "summary": (
                "In its May 15, 2026 TY2024 IRS Form 990 XML filing (202621359349309912_public.xml), Hebrew Home for Aged Disabled "
                "dba San Francisco Campus for Jewish Living (EIN 94-0545320, a major Medi-Cal/Medicare skilled nursing and senior "
                "living provider with $119.88M in annual revenue and $522,643 in direct government grants) checked "
                "MaterialDiversionOrMisuseInd=1 and disclosed an unreported cybersecurity breach involving two socially engineered "
                "phishing emails requesting illegitimate vendor wire transfers totaling $3,709,987. After $1,159,830 in bank "
                "recoupment and $500,000 in insurance proceeds, net unrecovered loss was $2,050,157. April 2025 HIPAA data-breach "
                "notices disclosed only unauthorized email access affecting 2,568 individuals, omitting the $3.71M wire loss entirely. "
                "Caveat: External BEC/phishing cybercrime victimized the organization (not insider embezzlement); framed strictly as "
                "an unreported cyber-enabled asset diversion and internal payment-control lapse."
            ),
            "where_money_went": [
                {
                    "entity": "External Phishing / BEC Wire Recipients (Unidentified)",
                    "role": "Illegitimate Vendor Wire Transfers",
                    "amount_note": "$3,709,987 wired via two socially engineered phishing emails during FY ended June 30, 2025; $1,659,830 recovered ($1,159,830 bank + $500,000 insurance), leaving $2,050,157 net loss.",
                    "entity_type": "External Cybercrime Actor",
                }
            ],
            "oversight_findings": [
                "IRS Form 990 XML 202621359349309912_public.xml (2026_TEOS_XML_05B.zip, filed May 15, 2026): Sworn Part VI Section A Line 5 confirms $3,709,987 gross loss and $2,050,157 net loss reflected on Part IX Line 24d.",
                "Organization reported incident to SFPD, HHS Office for Civil Rights, and insurers; prior April 2025 press coverage mentioned only PHI exposure of 2,568 individuals with zero mention of the $3.71M wire theft.",
            ],
            "agency_response": (
                "Schedule O reports the organization overhauled internal invoice approval and signature-authority policies and "
                "implemented mandatory two-party banking approval for electronic transfers exceeding $10,000."
            ),
            "reforms_status": "Implemented",
            "sources": [
                {
                    "title": "IRS TEOS 2026 Form 990 XML Batch 05B — Hebrew Home for Aged Disabled (Object 202621359349309912)",
                    "url": "https://apps.irs.gov/pub/epostcard/990/xml/2026/2026_TEOS_XML_05B.zip",
                    "publisher": "Internal Revenue Service (TEOS)",
                    "date": "2026-05-15",
                },
                {
                    "title": "ProPublica Nonprofit Explorer — Hebrew Home for Aged Disabled (EIN 94-0545320)",
                    "url": "https://projects.propublica.org/nonprofits/organizations/940545320",
                    "publisher": "ProPublica",
                    "date": "2026-05-15",
                },
            ],
        },
        {
            "id": "w16-ipakanni-charter-school-asset-diversion-fcmat-2021-2025",
            "title": "Ipakanni Early College Charter School (Oroville): $374.7K Multi-Year Asset Diversion (32.2% of Budget) & Unreported June 2025 FCMAT Extraordinary Fraud Audit",
            "short_title": "Ipakanni Charter School ($374.7K / FCMAT Audit)",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "improper_payments",
            "severity_label": "Sworn IRS 990 Material Diversion & California FCMAT AB 139 Extraordinary Audit",
            "agency": "Ipakanni Early College Charter School (Oroville, CA; EIN 27-1644152) / California FCMAT",
            "amount_low_usd": 117710,
            "amount_high_usd": 374747,
            "amount_display": "$374.7K est. diversion (32.2% of budget)",
            "amount_basis": (
                "Estimated multi-year asset diversion ($374,747, equal to 32.2% of the charter school's $1,165,261 annual budget "
                "which is 99.99% public grants) sworn on TY2023 Form 990 Part VI Line 5; lower bound reflects $117,710 in 26 "
                "duplicate checks quantified in FCMAT's June 23, 2025 AB 139 audit (284 additional missing checks unrecorded in QuickBooks)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2021–2026",
            "era": "2018–2026",
            "region": "Northern California",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": "Form 990 notes $374,747 is an estimated loss subject to adjustment during ongoing review/recovery; no criminal conviction is reported yet.",
            "summary": (
                "In its May 17, 2026 TY2023 IRS Form 990 XML filing (202611379349300106_public.xml), Ipakanni Early College Charter "
                "School in Oroville (EIN 27-1644152; 99.99% taxpayer-funded at $1,165,181 of $1,165,261 revenue) checked "
                "MaterialDiversionOrMisuseInd=true and disclosed an estimated ~$374,747 multi-year asset diversion involving its "
                "former business manager (alongside a -$580,996 prior-period net-asset adjustment). An unreported June 23, 2025 "
                "California FCMAT AB 139 Extraordinary Audit of $2.14M in 2021–2023 disbursements identified 284 missing checks "
                "unrecorded in QuickBooks and 26 duplicate checks totaling $117,710, noted two board members did not respond to "
                "three interview requests, and concluded sufficient evidence existed that fraud or misappropriation may have occurred, "
                "recommending referral to the State Controller, State Superintendent, and Butte County District Attorney. Note: Form 990 "
                "states $374,747 is an estimated loss subject to adjustment; no criminal conviction is alleged."
            ),
            "where_money_went": [
                {
                    "entity": "Unrecorded & Duplicate Check Disbursements (FCMAT AB 139 Scope)",
                    "role": "Multi-Year Public Charter Disbursement Diversion",
                    "amount_note": "Estimated ~$374,747 multi-year diversion (32.2% of annual budget); FCMAT documented 284 missing checks and 26 duplicate checks totaling $117,710.",
                    "entity_type": "Charter School Disbursements",
                }
            ],
            "oversight_findings": [
                "IRS Form 990 XML 202611379349300106_public.xml (2026_TEOS_XML_05A.zip, filed May 17, 2026): Discloses ~$374,747 estimated multi-year diversion involving former business manager and law enforcement referral.",
                "California FCMAT Extraordinary Audit (April 14, 2025; addendum June 23, 2025, Ed. Code §1241.5(c)): Audited 1,513 checks ($2,137,252), found 284 missing checks and 26 duplicate checks ($117,710), and recommended notification to SCO, CDE, and Butte County DA.",
            ],
            "agency_response": (
                "Charter school terminated the former business manager, engaged FCMAT, referred the matter to law enforcement, "
                "enhanced segregation of duties, and retained an independent third-party back-office financial service provider."
            ),
            "reforms_status": "In Progress",
            "sources": [
                {
                    "title": "California FCMAT Extraordinary Audit — Ipakanni Early College Charter School (June 23, 2025)",
                    "url": "https://www.fcmat.org/PublicationsReports/IpakanniECCS-final-report.pdf",
                    "publisher": "California Fiscal Crisis and Management Assistance Team (FCMAT)",
                    "date": "2025-06-23",
                },
                {
                    "title": "IRS TEOS 2026 Form 990 XML Batch 05A — Ipakanni Early College (Object 202611379349300106)",
                    "url": "https://apps.irs.gov/pub/epostcard/990/xml/2026/2026_TEOS_XML_05A.zip",
                    "publisher": "Internal Revenue Service (TEOS)",
                    "date": "2026-05-17",
                },
            ],
        },
        {
            "id": "w16-lennox-school-district-3yr-adverse-questioned-costs-2023-2025",
            "title": "Lennox School District: Three Consecutive Years of Disclaimer / Partial Adverse GAAP Opinions & $3.50M in Cumulative ESSER & IDEA Questioned Costs (FY 2023–2025)",
            "short_title": "Lennox USD ($3.50M 3-Yr Questioned Costs)",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "improper_payments",
            "severity_label": "3-Year FAC Single Audit Disclaimer / Partial Adverse GAAP & $3.50M Questioned Costs",
            "agency": "Lennox School District (Lennox, CA; EIN 95-6001848) / CA Dept. of Education Pass-Through",
            "amount_low_usd": 1157097,
            "amount_high_usd": 3504332,
            "amount_display": "$3.50M (3-yr cumulative questioned costs)",
            "amount_basis": (
                "Exact sum of 3 consecutive years of FAC Single Audit questioned costs across ESSER and IDEA: FY2023 $1,513,982 "
                "(Finding 2023-004) + FY2024 $833,253 (Finding 2024-004) + FY2025 $1,157,097 (Findings 2025-005 $107,376, "
                "2025-006 $329,703, 2025-007 $720,018) = $3,504,332. Strictly separated from $44.98M 3-yr SEFA and $3.34M 2025–2026 sub-awards."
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
            "overlap_note": "FY2024 and FY2025 GAAP opinions are mixed ('Adverse and Unmodified Opinions' — adverse on specific opinion units such as governmental activities due to missing capital asset records, unmodified on other funds).",
            "summary": (
                "Across three consecutive previously unreported FAC Single Audits by Eide Bailly LLP (FY2023–FY2025; latest accepted "
                "Feb. 24, 2026), Lennox School District (EIN 95-6001848) received a Disclaimer of Opinion (FY23) and partial Adverse "
                "GAAP opinions (FY24–FY25 — mixed 'Adverse and Unmodified Opinions' driven by missing capital asset records) while "
                "accumulating $3,504,332 in federal questioned costs across ESSER II/III and IDEA Special Education. Repeat findings "
                "cited lack of any capital asset/equipment inventory (2 CFR §200.313), unapproved ESSER capital spending, missing "
                "SAM.gov debarment verification ($329,703), and an $86,688 unallowable journal entry charged to IDEA. USASpending "
                "confirms $3.34M in 2025–2026 federal sub-grants continued flowing through CDE."
            ),
            "where_money_went": [
                {
                    "entity": "Lennox USD ESSER II/III Capital & Equipment Spending",
                    "role": "Repeat Unapproved / Uninventoried Capital Costs",
                    "amount_note": "$3,067,253 across FY23 ($1,513,982), FY24 ($833,253), and FY25 ($720,018) without capital asset inventory or required CDE preapproval.",
                    "entity_type": "School District",
                },
                {
                    "entity": "Lennox USD IDEA Special Education Cluster (ALN 84.027/84.173)",
                    "role": "FY2025 Questioned Costs (Debarment & Unallowable Charges)",
                    "amount_note": "$437,079 in FY2025 ($329,703 lacking SAM.gov debarment checks + $107,376 missing time accounting and unallowable journal entry).",
                    "entity_type": "School District",
                },
            ],
            "oversight_findings": [
                "FAC 2023-06-GSAFAC-0000033148 (FY23): Disclaimer of Opinion on GAAP, $1,513,982 ESSER II questioned costs (Finding 2023-004).",
                "FAC 2024-06-GSAFAC-0000344307 (FY24): Partial Adverse GAAP opinion (mixed Adverse/Unmodified), $833,253 repeat ESSER III questioned costs (Finding 2024-004).",
                "FAC 2025-06-GSAFAC-0000404634 (FY25, accepted Feb. 24, 2026): Partial Adverse GAAP opinion, $1,157,097 questioned costs across IDEA & ESSER III ($3,504,332 3-year total).",
            ],
            "agency_response": (
                "District Single Audit corrective action plans committed to completing a physical capital-asset inventory and "
                "implementing SAM.gov suspension/debarment checks; repeat findings persisted across FY2023–FY2025."
            ),
            "reforms_status": "In Progress",
            "sources": [
                {
                    "title": "FAC FY2025 Single Audit Summary — Lennox School District (2025-06-GSAFAC-0000404634)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000404634",
                    "publisher": "Federal Audit Clearinghouse (GSA)",
                    "date": "2026-02-24",
                },
                {
                    "title": "FAC FY2024 Single Audit Summary — Lennox School District (2024-06-GSAFAC-0000344307)",
                    "url": "https://app.fac.gov/dissemination/summary/2024-06-GSAFAC-0000344307",
                    "publisher": "Federal Audit Clearinghouse (GSA)",
                    "date": "2025-01-06",
                },
            ],
        },
        {
            "id": "w16-empowered-4-life-cacfp-3yr-disclaimer-2023-2025",
            "title": "Empowered 4 Life Foundation (Inglewood): Three Consecutive Years of Total Disclaimer of Opinion on GAAP & USDA Child Food Program (CACFP) + Going Concern ($6.42M Federal Funds, FY 2023–2025)",
            "short_title": "Empowered 4 Life (3-Yr Total Disclaimer / $6.42M)",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "3 Consecutive FAC Total Disclaimers of Opinion & Going Concern",
            "agency": "Empowered 4 Life Foundation (Inglewood, CA; EIN 80-0691282) / USDA CACFP via CDE",
            "amount_low_usd": 2153140,
            "amount_high_usd": 6419558,
            "amount_display": "$6.42M (3-yr federal funds under Disclaimer)",
            "amount_basis": (
                "3-year cumulative SEFA federal expenditures under consecutive Total Disclaimers of Opinion: FY2023 $2,266,274 + "
                "FY2024 $2,000,144 + FY2025 $2,153,140 = $6,419,558 (of which $5,113,144 is USDA CACFP ALN 10.558). Framed "
                "strictly as auditor inability to verify disbursements — not proven meal fraud."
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
            "overlap_note": "Disclaimer of Opinion means auditors could not obtain sufficient audit evidence to express any opinion — distinct from proven fraud.",
            "summary": (
                "Across three consecutive previously unreported FAC Single Audits by Vasquez & Company LLP (FY2023 accepted April 10, "
                "2026; FY2024 accepted Aug. 31, 2026; FY2025 accepted Dec. 22, 2026), Empowered 4 Life Foundation in Inglewood "
                "(EIN 80-0691282) received complete Disclaimers of Opinion on BOTH its financial statements (GAAP) and its major "
                "federal program — USDA's Child and Adult Care Food Program (CACFP, ALN 10.558, passed through CDE) — plus Going "
                "Concern warnings in FY2024 and FY2025. Auditors cited the absence of a dedicated accounting team and severe delays "
                "producing supporting records while $6,419,558 in federal child-nutrition reimbursements ($5.11M CACFP) continued "
                "flowing over FY2023–FY2025. Framed strictly as three years of unverified federal spending, not proven meal fraud."
            ),
            "where_money_went": [
                {
                    "entity": "Empowered 4 Life Foundation — USDA CACFP (ALN 10.558)",
                    "role": "CDE Pass-Through Child Nutrition Sponsor",
                    "amount_note": "$6,419,558 in FY2023–FY2025 SEFA federal expenditures ($5,113,144 CACFP) with zero verifiable audit opinion across 3 consecutive years.",
                    "entity_type": "Nonprofit Subrecipient",
                }
            ],
            "oversight_findings": [
                "FAC 2023-09-GSAFAC-0000415260 (accepted 2026-04-10): Total Disclaimer on GAAP and CACFP ($2,266,274 SEFA); FY2022 audit was ~3 years delinquent.",
                "FAC 2024-09-GSAFAC-0000427715 (accepted 2026-08-31): Second Total Disclaimer + Going Concern ($2,000,144 SEFA); submitted 14 months late.",
                "FAC 2025-09-GSAFAC-0000440320 (accepted 2026-12-22): Third consecutive Total Disclaimer + Going Concern ($2,153,140 SEFA; $1,684,698 CACFP).",
            ],
            "agency_response": (
                "Management acknowledged staffing and accounting-system delays in FAC corrective action responses while continuing "
                "to submit catch-up Single Audits through December 2026."
            ),
            "reforms_status": "In Progress",
            "sources": [
                {
                    "title": "FAC FY2025 Single Audit Summary — Empowered 4 Life Foundation (2025-09-GSAFAC-0000440320)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-09-GSAFAC-0000440320",
                    "publisher": "Federal Audit Clearinghouse (GSA)",
                    "date": "2026-12-22",
                },
                {
                    "title": "FAC FY2024 Single Audit Summary — Empowered 4 Life Foundation (2024-09-GSAFAC-0000427715)",
                    "url": "https://app.fac.gov/dissemination/summary/2024-09-GSAFAC-0000427715",
                    "publisher": "Federal Audit Clearinghouse (GSA)",
                    "date": "2026-08-31",
                },
            ],
        },
        {
            "id": "w16-del-norte-fire-safe-council-dual-sanction-usda-2024-2026",
            "title": "Del Norte Fire Safe Council: 7+ Years Delinquent on CA AG 'May Not Operate' List at $3.09M USDA Forest Service Grant Award, Then IRS 501(c)(3) Auto-Revoked (2024–2026)",
            "short_title": "Del Norte Fire Safe Council ($3.09M Dual Sanction)",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Dual Administrative Sanction (CA OAG Delinquent + IRS §6033(j) Auto-Revoked)",
            "agency": "Del Norte Fire Safe Council (Crescent City, CA; EIN 94-3413884) / USDA Forest Service",
            "amount_low_usd": 1105347.31,
            "amount_high_usd": 3085090,
            "amount_display": "$3.09M obligated ($1.11M outlaid)",
            "amount_basis": (
                "USDA Forest Service Wildfire Resiliency grant FAIN 23DG11052012192 obligated $3,085,090.00 on May 3, 2024 "
                "($1,105,347.31 outlaid per USASpending API v2) — more than 52x the $58,900 annual revenue on its last Form 990-EZ (TY2021)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2017–2026",
            "era": "2018–2026",
            "region": "Northern California",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": "Strictly administrative non-filing IRS revocation (IRC §6033(j)) and CA OAG Registry delinquency (Cal. Code Regs., tit. 11, §312) — not criminal fraud; DNFSC website documents active fireline clearing work.",
            "summary": (
                "Live registry cross-matching revealed a dual federal-state compliance screening gap: Del Norte Fire Safe Council "
                "(EIN 94-3413884) had been listed as Delinquent on the California Attorney General's 'May Not Operate or Solicit' "
                "registry (CT0247756, issuance date March 2, 2017) for 7.2 years when USDA Forest Service obligated a $3,085,090.00 "
                "wildfire resiliency grant (FAIN 23DG11052012192) on May 3, 2024 (with $1,105,347.31 outlaid). One year into the "
                "five-year grant, the IRS auto-revoked its 501(c)(3) tax-exempt status effective May 15, 2025 (posted Aug. 12, 2025) "
                "for three consecutive years of Form 990 non-filing; as of December 2026 it remains unreinstated and absent from "
                "IRS EO BMF (eo_ca.csv). Caveat: Strictly administrative non-filing revocation and state registry delinquency — not "
                "criminal fraud; DNFSC's public website documents active 2025–2026 trail and fireline clearing."
            ),
            "where_money_went": [
                {
                    "entity": "Del Norte Fire Safe Council (FAIN 23DG11052012192)",
                    "role": "USDA Forest Service Wildfire Resiliency Grantee",
                    "amount_note": "$3,085,090.00 obligated May 3, 2024 ($1,105,347.31 outlaid) during 7+ yr CA OAG delinquency and subsequent May 2025 IRS 501(c)(3) auto-revocation.",
                    "entity_type": "Nonprofit Grantee",
                }
            ],
            "oversight_findings": [
                "CA OAG charities-may-not-operate.csv: CT0247756 listed as Delinquent (Current Issuance Date 2017-03-02; 7.2 years delinquent at May 2024 award).",
                "IRS Auto-Revocation List & EO BMF: 501(c)(3) auto-revoked effective 2025-05-15 (posted 2025-08-12), unreinstated and absent from eo_ca.csv as of Dec. 2026.",
                "USASpending API v2: Confirmed $3,085,090.00 obligated and $1,105,347.31 outlaid on 23DG11052012192 (period 2024-05-03 to 2029-01-01).",
            ],
            "agency_response": (
                "No public response from USDA Forest Service or Del Norte Fire Safe Council regarding the CA OAG delinquency or "
                "May 2025 IRS auto-revocation; DNFSC continues publishing local wildfire-clearing project updates."
            ),
            "reforms_status": "Proposed",
            "sources": [
                {
                    "title": "IRS Auto-Revocation of Tax-Exempt Status List — EIN 94-3413884",
                    "url": "https://apps.irs.gov/pub/epostcard/data-download-revocation.zip",
                    "publisher": "Internal Revenue Service",
                    "date": "2025-08-12",
                },
                {
                    "title": "CA Attorney General Registry of Charities 'May Not Operate or Solicit' List (CT0247756)",
                    "url": "https://oag.ca.gov/sites/all/files/agweb/pdfs/charities/reports/charities-may-not-operate.csv",
                    "publisher": "California Department of Justice (OAG)",
                    "date": "2026-12-08",
                },
            ],
        },
        {
            "id": "w16-kings-county-cdbg-home-questioned-costs-2025",
            "title": "County of Kings: Dual Qualified Opinions on HUD CDBG & HOME Programs With $755,980 in FY2025 Questioned Costs on Unverified Housing Loans (2025–2026)",
            "short_title": "County of Kings ($756K CDBG/HOME Questioned)",
            "domain": "Homelessness & Housing",
            "taxonomy_id": "improper_payments",
            "severity_label": "FAC Dual Major-Program Qualified Opinions & $755,980 Questioned Costs",
            "agency": "County of Kings (Hanford, CA; EIN 94-6000814) / CA HCD Pass-Through HUD CDBG & HOME",
            "amount_low_usd": 350896,
            "amount_high_usd": 755980,
            "amount_display": "$756.0K questioned costs ($82.1M SEFA)",
            "amount_basis": (
                "Exact FY2025 FAC Single Audit questioned costs: $350,896 on HUD CDBG (Finding 2025-003, 11 of 16 sampled loans) + "
                "$405,084 on HUD HOME (Finding 2025-004, 6 of 16 sampled loans) = $755,980. Strictly separated from $82,134,018 "
                "total FY2025 SEFA and $12.17M in ongoing federal prime/sub-awards."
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
            "overlap_note": "Questioned costs reflect failure to document borrower insurance/occupancy compliance on 17 of 32 sampled housing loans — framed as grant monitoring failure, not fraud.",
            "summary": (
                "In a previously unreported FY2025 Single Audit by Price Paige & Company (2025-06-GSAFAC-0000409752, accepted "
                "April 9, 2026; $82,134,018 total federal expenditures), County of Kings (EIN 94-6000814) received Qualified "
                "Opinions, material weaknesses, and material noncompliance findings on BOTH HUD Community Development Block Grants "
                "(ALN 14.228, $7.79M) and HOME Investment Partnerships (ALN 14.239, $6.82M). In continuing loan compliance testing, "
                "the county could not produce proof of hazard insurance or borrower occupancy for 11 of 16 sampled CDBG loans "
                "(68.8% failure rate; $350,896 questioned costs) and 6 of 16 sampled HOME loans (37.5% failure rate; $405,084 "
                "questioned costs), totaling $755,980. Framed strictly as housing-loan monitoring and documentation failure, not fraud."
            ),
            "where_money_went": [
                {
                    "entity": "County of Kings HUD CDBG & HOME Housing Loan Portfolios",
                    "role": "Unverified Borrower Insurance & Occupancy Compliance",
                    "amount_note": "$350,896 CDBG questioned costs (11/16 sampled loans) and $405,084 HOME questioned costs (6/16 sampled loans) = $755,980 total.",
                    "entity_type": "County Government",
                }
            ],
            "oversight_findings": [
                "FAC 2025-06-GSAFAC-0000409752 (accepted 2026-04-09): Unmodified GAAP opinion, but Material Weakness + Material Noncompliance + Dual Qualified Opinions on CDBG (Finding 2025-003) and HOME (Finding 2025-004).",
                "USASpending confirms $2.55M in 2023–2026 prime grants and $9.63M in 2025–2026 sub-awards continuing to flow to Kings County.",
            ],
            "agency_response": (
                "County of Kings submitted a Single Audit corrective action plan to strengthen annual borrower insurance and "
                "occupancy verification tracking across its CA HCD pass-through CDBG and HOME loan portfolios."
            ),
            "reforms_status": "In Progress",
            "sources": [
                {
                    "title": "FAC FY2025 Single Audit Summary — County of Kings (2025-06-GSAFAC-0000409752)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000409752",
                    "publisher": "Federal Audit Clearinghouse (GSA)",
                    "date": "2026-04-09",
                }
            ],
        },
        {
            "id": "w16-calexico-truckee-donner-mello-roos-defaults-2022-2026",
            "title": "Silent Mello-Roos Meltdown & CDIAC Debt Anomalies: Calexico CFD 10 Straight Defaults ($4.83M), Truckee Donner Reserve Depletion, Fairfield 16.77% Fees, $835.4M Unspent 2022 GO Bonds & $43.63B Past-Due ADTRs (2022–2026)",
            "short_title": "Mello-Roos Defaults, Fairfield Fees & ADTR Gaps",
            "domain": "Infrastructure & Transit",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Live CDIAC DebtWatch Defaults, Reserve Depletion & Transparency Non-Compliance",
            "agency": "Calexico CFD No. 2005-1 / Truckee Donner PUD CFD No. 04-1 / Fairfield CFD No. 2016-1 / CCCFA & Local Bond Issuers",
            "amount_low_usd": 4833235,
            "amount_high_usd": 5830000,
            "amount_display": "$4.83M defaults (+$1.6M reserve deficit; separate $835.4M unspent GO / $43.63B Past-Due ADTRs)",
            "amount_basis": (
                "Strictly non-additive: headline numeric bounds track Calexico CFD No. 2005-1's 10 consecutive semi-annual "
                "Mello-Roos defaults ($4,833,235.00) and Truckee Donner PUD CFD No. 04-1's 5 single-counted shared-reserve draws "
                "(~$996.7K). Companion CDIAC anomalies — Fairfield CFD No. 2016-1 16.77% issuance fees ($479,501.93), $835.41M "
                "unspent 2022 GO bond proceeds, and $43.63B principal face value of SB 1029 Past-Due ADTRs — are NEVER summed with defaults."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2022–2026",
            "era": "2018–2026",
            "region": "Statewide",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Mello-Roos CFD bonds are non-recourse special-tax obligations backed solely by parcels within the CFD "
                "(bondholders absorb payment defaults, not city General Funds). CSCDA Open PACE (2024-0185) is a private "
                "commercial C-PACE assessment where OtherIssuanceExpenses can bundle capitalized interest/lender fees."
            ),
            "summary": (
                "Live CDIAC DebtWatch and CA SCO ByTheNumbers API forensics uncovered four unreported California municipal-finance "
                "anomalies: (1) Calexico CFD No. 2005-1 (CDIAC 2006-0807) defaulted on 10 consecutive semi-annual debt-service dates "
                "(March 2022–Sept. 2026, totaling $4,833,235.00), while Truckee Donner PUD CFD No. 04-1 (2004-1553 / 2005-0453) "
                "drew on its shared Gray's Crossing Reserve Fund five straight years, depleting reserves to $1.7M vs. $3.3M "
                "covenant minimum (caveat: Mello-Roos CFD bonds are non-recourse special-tax obligations absorbed by bondholders, "
                "not city General Funds); (2) Fairfield CFD No. 2016-1 (CDIAC 2025-0525) paid 16.77% ($479,501.93 on $2.86M par) "
                "in fully itemized public CFD issuance costs (>10x typical 1%–1.5% rates; now Past Due on ADTR), alongside caveated "
                "CSCDA Open PACE (CDIAC 2024-0185, 24.24% / $3.75M, a private commercial C-PACE assessment where OtherIssuanceExpenses "
                "can bundle capitalized interest/lender fees); (3) $835.41M in 2022 voter-approved GO bond proceeds remained 92%–99.5% "
                "unspent in FY2025 ADTRs across LA Prop HHH 2022-A ($379.27M), San Jose-Evergreen CCD ($231.68M), Santa Monica CCD "
                "($114.70M, $0 spent FY24–FY25), and Beverly Hills USD ($109.76M, $0 spent FY24–FY25); and (4) 1,009 Sold 2022–2024 "
                "issues ($43.63B principal face value, led by $15.92B in CCCFA clean-energy conduit bonds) are 'Past Due' on mandatory "
                "SB 1029 ADTRs, with double SCO/CDIAC non-filing at Woodland (sole FY22-23 CA non-filing city) and St. Helena Financing Authority."
            ),
            "where_money_went": [
                {
                    "entity": "Calexico CFD No. 2005-1 (CDIAC 2006-0807) & Truckee Donner PUD CFD No. 04-1",
                    "role": "Non-Recourse Mello-Roos Defaults & Reserve Depletion",
                    "amount_note": "$4,833,235.00 across 10 consecutive Calexico CFD defaults (2022–2026); Truckee Donner reserve depleted to $1.7M vs. $3.3M covenant minimum.",
                    "entity_type": "Special District / CFD",
                },
                {
                    "entity": "Fairfield CFD No. 2016-1 (CDIAC 2025-0525) & Caveated CSCDA Open PACE (2024-0185)",
                    "role": "High-Ratio Bond Issuance Costs",
                    "amount_note": "Fairfield CFD paid $479,501.93 (16.77%) in itemized public CFD fees; CSCDA Open PACE reported $3.75M (24.24%) on a private commercial C-PACE assessment.",
                    "entity_type": "Municipal Debt Conduit",
                },
            ],
            "oversight_findings": [
                "CDIAC DebtWatch Draws API: Verified 10 consecutive Default notices on Calexico 2006-0807 ($4,833,235.00) and 5 single-counted annual Gray's Crossing reserve draws at Truckee Donner PUD.",
                "CDIAC DebtWatch ADTR API: Confirmed $835,407,238.52 remaining unspent in FY2025 across four 2022 GO bond issues (caveat: ADTR tracks cash disbursements, not encumbered construction contracts).",
                "CDIAC Issues API & SCO ByTheNumbers: Confirmed 1,009 Past-Due 2022–2024 ADTR issues ($43.63B principal face value — statutory transparency non-compliance, NOT stolen funds) and City of Woodland as 1 of 1 Failed-to-File California cities in FY22-23.",
            ],
            "agency_response": (
                "Truckee Donner PUD's October 2026 Board Staff Report (Resolution 2026-15) acknowledged the $169,000 August 2026 "
                "reserve draw and $1.6M covenant deficit; no press or enforcement actions have addressed Calexico's 2022–2026 streak "
                "or CCCFA's Past-Due ADTR backlog."
            ),
            "reforms_status": "Proposed",
            "sources": [
                {
                    "title": "CDIAC DebtWatch — Draws, ADTR & Issuance Search Portal (California State Treasurer)",
                    "url": "https://debtwatch.treasurer.ca.gov/",
                    "publisher": "California Debt and Investment Advisory Commission (CDIAC)",
                    "date": "2026-12-24",
                },
                {
                    "title": "CA State Controller ByTheNumbers — FY 2022–23 Cities FTR Non-Filers (kvz8-ymxm)",
                    "url": "https://bythenumbers.sco.ca.gov/resource/kvz8-ymxm.json",
                    "publisher": "California State Controller's Office (SCO)",
                    "date": "2026-12-10",
                },
            ],
        },
        {
            "id": "w16-lapl-golden-star-sub100k-open-order-clustering-2020-2026",
            "title": "Los Angeles Public Library: 22.5-to-1 Cliff at $100,000 & 11 Consecutive Same-Day $99,951.50 GSD Open-Order POs ($1.10M) to Golden Star Technology Inc. (FY 2019–2027)",
            "short_title": "LAPL Sub-$100K GSD Open-Order Clustering",
            "domain": "IT & Procurement",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Verified Sub-$100K Per-PO Threshold Clustering Under GSD Open Orders",
            "agency": "City of Los Angeles — Los Angeles Public Library (Dept. 44) & Dept. of General Services (GSD)",
            "amount_low_usd": 1099466.50,
            "amount_high_usd": 4850000,
            "amount_display": "$1.10M same-day cluster ($3.27M–$4.85M sub-$100K POs)",
            "amount_basis": (
                "Non-additive forensic bounds: $1,099,466.50 is the exact June 4, 2026 same-day cluster of 11 consecutive "
                "$99,951.50 POs ($48.50 below $100,000) to Golden Star Technology Inc.; $3,267,175.06 spans 33 FY24–FY27 sub-$100K "
                "Golden Star POs; $4.85M+ includes FY19–FY27 Golden Star (45 POs) and ePlus Technology (12 POs, including an 8-PO "
                "$771,055.05 Palo Alto cluster) in the $95K–$99,999.99 band."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2019–2026",
            "era": "2018–2026",
            "region": "Los Angeles County",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "CRITICAL PROCUREMENT CAVEAT: All 45 sub-$100K Golden Star POs carry authority_name=\"OPEN ORDER\" and GSD Blanket "
                "Order numbers (e.g., BO202517), indicating sub-$100K per-PO encumbrance/approval structuring under a GSD Open "
                "Order rather than necessarily bypassing Charter §371 competitive bidding."
            ),
            "summary": (
                "Live Socrata API analysis of Los Angeles Controller Checkbook L.A. (pggv-e4fn) uncovered an unmistakable "
                "22.5-to-1 procurement cliff at $100,000 across 315 distinct POs (across FYs) from the Los Angeles Public Library "
                "to Golden Star Technology Inc.: 45 POs in $95,000–$99,999.99 vs. only 2 in $100,000–$105,000. On June 4, 2026, "
                "LAPL issued 12 consecutive POs (GAE44BO26005056M–67M) to Golden Star, of which 11 were for exactly $99,951.50 "
                "($48.50 below $100,000; $1,099,466.50 combined). A parallel pattern appeared with ePlus Technology Inc. (8 POs in "
                "two days totaling $771,055.05 for Palo Alto firewalls). CRITICAL CAVEAT: All 45 sub-$100K Golden Star POs carry "
                "authority_name=\"OPEN ORDER\" and annual GSD Blanket Order numbers (e.g., BO202517, BO202418, BO202325, BO202221), "
                "indicating sub-$100K per-PO encumbrance/approval structuring under a GSD Open Order rather than necessarily "
                "bypassing Charter §371 competitive bidding. Warrants City Controller/GSD audit of BO202517; no illegal bid-splitting is alleged."
            ),
            "where_money_went": [
                {
                    "entity": "Golden Star Technology Inc.",
                    "role": "IT Hardware Reseller (GSD Open Orders e.g. BO202517)",
                    "amount_note": "45 POs in $95K–$99,999.99 vs. 2 in $100K–$105K across 315 distinct POs across FYs, including 11 consecutive $99,951.50 POs ($1,099,466.50) on June 4, 2026.",
                    "entity_type": "Contractor / Vendor",
                },
                {
                    "entity": "ePlus Technology Inc.",
                    "role": "Network Security Hardware Reseller",
                    "amount_note": "12 POs in $95K–$99,999.99 vs. 0 in $100K–$105K, including 8 consecutive POs ($771,055.05) on May 3–4, 2022.",
                    "entity_type": "Contractor / Vendor",
                },
            ],
            "oversight_findings": [
                "LA Controller Checkbook API (pggv-e4fn, updated Dec. 10, 2026): Verified 45 vs. 2 cliff at $100,000 across 315 distinct POs across FYs and exact June 4, 2026 sequence GAE44BO26005056M–67M.",
                "Skeptic raw-API verification: Confirmed all 45 sub-$100K POs carry authority_name=\"OPEN ORDER\" and GSD Blanket Order numbers (e.g., BO202517), requiring audit of departmental per-PO approval limits rather than assuming Charter §371 bidding evasion.",
            ],
            "agency_response": "No prior City Controller audit or public statement from LAPL or GSD regarding BO202517 or the June 4, 2026 PO cluster.",
            "reforms_status": "Proposed",
            "sources": [
                {
                    "title": "City of Los Angeles Controller Checkbook L.A. Dataset (pggv-e4fn)",
                    "url": "https://controllerdata.lacity.org/d/pggv-e4fn",
                    "publisher": "Office of the Los Angeles City Controller",
                    "date": "2026-12-10",
                },
                {
                    "title": "LA Controller Checkbook L.A. Socrata API Endpoint (pggv-e4fn.json)",
                    "url": "https://controllerdata.lacity.org/resource/pggv-e4fn.json",
                    "publisher": "Office of the Los Angeles City Controller",
                    "date": "2026-12-10",
                },
            ],
        },
        {
            "id": "w16-mens-health-foundation-insider-reconciliation-loans-2025",
            "title": "Men's Health Foundation (Los Angeles): $14.39M Schedule L Part IV ($13.06M Retroactive Receivable Reconciliation) + $4.25M Remaining Part II Insider Loans & FQHC Rent Cohort (TY 2025)",
            "short_title": "Men's Health Foundation ($14.39M + $4.25M Loans)",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Disclosed IRS Form 990 Schedule L Insider Reconciliation, Loans & Clinic Rent Concentration",
            "agency": "Men's Health Foundation (EIN 47-0989142) / Companion TY25 IRS XML FQHC Cohort (CCHC, CFHE, Elevate Hope)",
            "amount_low_usd": 4253771,
            "amount_high_usd": 14393013,
            "amount_display": "$14.39M Schedule L Part IV + $4.25M Part II loans",
            "amount_basis": (
                "Strictly non-additive TY2025 IRS Form 990 Schedule L disclosures at Men's Health Foundation (EIN 47-0989142): "
                "$14,393,013 Schedule L Part IV ($13,060,453 board-approved non-cash retroactive 2018–2025 Medical Services "
                "Agreement receivable reconciliation + $685,522 shared facility + $647,038 contracted labor/EHR) AND $4,253,771 "
                "in remaining Schedule L Part II insider loans ($2,753,771 operational support + $1,500,000 deposit) due from "
                "CEO Anthony M. Mills's related entity. Never summed with $2.51M government grants or companion clinic rent figures."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2018–2026",
            "era": "2018–2026",
            "region": "Los Angeles County",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "CPOM CAVEAT: Under California's Corporate Practice of Medicine (CPOM) bar, nonprofit clinics routinely contract "
                "with a physician-owned 'friendly PC' medical group. Schedule O states the Board approved the $13.06M reconciliation "
                "as a non-cash reduction of amounts due from the related entity. No fraud is alleged."
            ),
            "summary": (
                "In its Oct. 28, 2026 TY2025 IRS Form 990 XML (202623019349302217_public.xml), Men's Health Foundation (Los Angeles, "
                "EIN 47-0989142; $59.48M revenue, $2.51M government grants) disclosed $14,393,013 in Schedule L Part IV transactions "
                "with CEO Anthony M. Mills's related entity — led by a board-approved $13,060,453 non-cash retroactive 2018–2025 "
                "Medical Services Agreement reconciliation reducing receivables due from the related entity. Independent raw-XML "
                "audit additionally uncovered $4,253,771 in remaining Schedule L Part II insider loans still owed to the nonprofit at "
                "year-end 2025 ($2,753,771 balance on a $6.98M operational support loan + $1,500,000 deposit). Caveat: Under "
                "California's Corporate Practice of Medicine (CPOM) 'friendly PC' structure, nonprofit clinics routinely contract with "
                "physician-owned medical groups, and Schedule O notes the board-approved non-cash reconciliation. Companion TY2024–TY2025 "
                "IRS XML filings also surfaced extreme disclosed insider clinic rent at Comprehensive Community Health Centers "
                "(EIN 42-1553807, $5.17M FMV rent to board member Dr. Ara Tavitian's LLCs) and Center for Family Health and Education "
                "(EIN 27-0224623, $1.48M officer-linked rent + FY24 Single Audit material weakness), plus Elevate Hope Inc.'s "
                "(EIN 27-3778816) undisclosed-amount Part VI Line 5 diversion on $1,100,669 in TY24 government grants."
            ),
            "where_money_went": [
                {
                    "entity": "CEO Anthony M. Mills's Related Entity (Men's Health Foundation)",
                    "role": "CPOM 'Friendly PC' Medical Services Reconciliation & Insider Loans",
                    "amount_note": "$14,393,013 Schedule L Part IV ($13,060,453 board-approved non-cash receivable reduction) PLUS $4,253,771 remaining YE2025 Schedule L Part II insider loans.",
                    "entity_type": "Related-Party Medical Entity",
                },
                {
                    "entity": "Companion IRS XML Cohort (CCHC, CFHE & Elevate Hope Inc.)",
                    "role": "Disclosed FQHC Insider Rent & Undisclosed-Amount 990 Diversion",
                    "amount_note": "CCHC $5,167,622 FMV board-member LLC rent; CFHE $1,484,198 officer-linked rent (+ FY24 Single Audit material weakness); Elevate Hope undisclosed-amount Part VI Line 5 diversion ($1.10M gov grants).",
                    "entity_type": "Nonprofit Health / Youth Cohort",
                },
            ],
            "oversight_findings": [
                "IRS Form 990 XML 202623019349302217_public.xml (2026_TEOS_XML_11D.zip): Confirmed $14,393,013 Schedule L Part IV AND skeptic bonus finding of $4,253,771 Schedule L Part II insider loans due from CEO Anthony M. Mills's related entity.",
                "IRS Form 990 XMLs 202623209349327842 (CCHC) & 202613209349318676 (CFHE): Confirmed $5.17M and $1.48M in single-year related-party medical office rent (lawfully disclosed; warrants independent FMV verification, not alleging impropriety).",
            ],
            "agency_response": (
                "Men's Health Foundation Schedule O states the Board approved the 2018–2025 Medical Services Agreement reconciliation "
                "and no cash was paid in settling it; CCHC reports 11/11 independent voting board members and fair-market-value leases."
            ),
            "reforms_status": "Proposed",
            "sources": [
                {
                    "title": "IRS TEOS 2026 Form 990 XML Batch 11D — Men's Health Foundation (Object 202623019349302217)",
                    "url": "https://apps.irs.gov/pub/epostcard/990/xml/2026/2026_TEOS_XML_11D.zip",
                    "publisher": "Internal Revenue Service (TEOS)",
                    "date": "2026-10-28",
                },
                {
                    "title": "ProPublica Nonprofit Explorer — Men's Health Foundation (EIN 47-0989142)",
                    "url": "https://projects.propublica.org/nonprofits/organizations/470989142",
                    "publisher": "ProPublica",
                    "date": "2026-10-28",
                },
            ],
        },
        {
            "id": "w16-eviction-defense-collaborative-hub-cities-fac-2024-2026",
            "title": "Eviction Defense Collaborative (San Francisco) & Hub Cities Consortium JPA: Late FY2024 Single Audit Disclaimers, Going Concern Warnings & Local Pass-Through Oversight Gaps (2024–2026)",
            "short_title": "Eviction Defense Collaborative & Hub Cities JPA",
            "domain": "Homelessness & Housing",
            "taxonomy_id": "unverified_spending",
            "severity_label": "FAC Major-Program Disclaimer ($3.59M CDBG) & Going Concern Warnings",
            "agency": "Eviction Defense Collaborative, Inc. (EIN 94-3342323) & Hub Cities Consortium JPA (EIN 95-4173716)",
            "amount_low_usd": 3589571,
            "amount_high_usd": 4219272,
            "amount_display": "$3.59M disclaimed CDBG ($4.22M SEFA) + $29.1K WIOA",
            "amount_basis": (
                "Non-additive FAC FY2024 metrics: Eviction Defense Collaborative expended $4,219,272 total federal funds "
                "($3,589,571 HUD CDBG ALN 14.218 under a Disclaimer of Opinion); separate from San Francisco's $5,117,000 CDBG "
                "sub-grant (awarded 2024-07-01) and Hub Cities Consortium JPA's $5,126,010 SEFA / $29,106 questioned WIOA accruals."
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
            "overlap_note": (
                "CRITICAL TIMING CAVEAT: San Francisco's $5,117,000 CDBG sub-grant (220962-24) to Eviction Defense Collaborative "
                "was awarded on 2024-07-01, more than two years BEFORE the 2026-07-27 FY24 Disclaimer filing — NOT after knowing "
                "about the Disclaimer."
            ),
            "summary": (
                "In a previously unreported FY2024 Single Audit by O'Connor & Co (2024-06-GSAFAC-0000424642, filed 16 months late "
                "and accepted July 27, 2026), San Francisco's Eviction Defense Collaborative (EIN 94-3342323) received a Disclaimer "
                "of Opinion on its $3.59M HUD CDBG major program ($4.22M total SEFA) plus a Going Concern warning and material "
                "weaknesses after its Controller and accounting staff departed during a QuickBooks-to-Blackbaud NXT migration. "
                "CRITICAL TIMING CAVEAT: The City and County of San Francisco's $5,117,000 CDBG sub-grant (220962-24) was awarded "
                "on 2024-07-01 — two years BEFORE the 2026-07-27 FY24 Disclaimer filing — highlighting how 16-month audit submission "
                "lags blind municipal grantors during renewal cycles. A companion late-audit blind spot surfaced at Southeast LA's "
                "Hub Cities Consortium JPA (EIN 95-4173716; FAC 2024-06-GSAFAC-0000395077 accepted Jan. 19, 2026), which logged a "
                "Going Concern warning, repeat SEFA material weakness, $29,106 in unsupported WIOA accruals, and a June 1, 2026 "
                "LA County Auditor-Controller Priority 1 compliance review covering ~$2.2M in Sept. 2024–March 2025 DEO payments."
            ),
            "where_money_went": [
                {
                    "entity": "Eviction Defense Collaborative, Inc. (San Francisco)",
                    "role": "HUD CDBG Tenant Right to Counsel Lead Partner",
                    "amount_note": "$3,589,571 FY24 CDBG expended under Disclaimer of Opinion + Going Concern (filed 2026-07-27); SF's $5.12M sub-grant was awarded 2024-07-01, 2 years prior to the filing.",
                    "entity_type": "Nonprofit Subrecipient",
                },
                {
                    "entity": "Hub Cities Consortium JPA (South Gate, LA County)",
                    "role": "WIOA & SLFRF Workforce Joint Powers Authority",
                    "amount_note": "$5,126,010 FY24 SEFA with Going Concern, repeat SEFA material weakness, $29,106 unsupported WIOA accruals, and June 2026 LA County Auditor-Controller Priority 1 review.",
                    "entity_type": "Joint Powers Authority",
                },
            ],
            "oversight_findings": [
                "FAC 2024-06-GSAFAC-0000424642 (accepted 2026-07-27): Disclaimer of Opinion on HUD CDBG ($3.59M), Going Concern=Yes, and Finding 2024-002 flagging insufficient documentation after Controller departure.",
                "LA County Auditor-Controller Contract Compliance Review (June 1, 2026): Issued Priority 1 corrective recommendation on Hub Cities Consortium JPA following late audits, repeat SEFA material weaknesses, and Going Concern warning.",
            ],
            "agency_response": (
                "Eviction Defense Collaborative retained outsourced accounting firm Scrubbed.net to rebuild ledger controls; "
                "Hub Cities Consortium JPA agreed to address LA County Auditor-Controller Priority 1 recommendations."
            ),
            "reforms_status": "In Progress",
            "sources": [
                {
                    "title": "FAC FY2024 Single Audit Summary — Eviction Defense Collaborative (2024-06-GSAFAC-0000424642)",
                    "url": "https://app.fac.gov/dissemination/summary/2024-06-GSAFAC-0000424642",
                    "publisher": "Federal Audit Clearinghouse (GSA)",
                    "date": "2026-07-27",
                },
                {
                    "title": "FAC FY2024 Single Audit Summary — Hub Cities Consortium JPA (2024-06-GSAFAC-0000395077)",
                    "url": "https://app.fac.gov/dissemination/summary/2024-06-GSAFAC-0000395077",
                    "publisher": "Federal Audit Clearinghouse (GSA)",
                    "date": "2026-01-19",
                },
            ],
        },
        {
            "id": "w16-revoked-delinquent-grantees-cluster-2022-2026",
            "title": "Federal & County Grants Flowing to IRS-Revoked & CA AG Delinquent/Suspended Nonprofits: Inter-Tribal Council ($5.67M), CAEC ($1.05M), OCT Water ($1.69M) & Mission Merced ($1.51M) (2022–2026)",
            "short_title": "Revoked & CA AG Delinquent Grantees Cluster",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Federal-State Tax & Charity Registry Screening Gaps (Administrative Sanctions)",
            "agency": "Inter-Tribal Council of California / CA Agricultural Export Council / OCT Water Quality Academy / Mission Merced Inc.",
            "amount_low_usd": 1050000,
            "amount_high_usd": 5667575,
            "amount_display": "$1.05M–$5.67M per grantee (non-additive)",
            "amount_basis": (
                "Strictly non-additive per-grantee obligations during active IRS auto-revocation or CA OAG delinquency/suspension: "
                "Inter-Tribal Council of California $5,667,575 HHS ACF (29-mo IRS gap); OCT Water Quality Academy $1,690,764 USDA "
                "(10+ yrs CA OAG delinquent); Mission Merced Inc. $1,510,900 Merced County contract (CA OAG Suspended); California "
                "Agricultural Export Council $1,050,000 USDA FAS (post-501(c)(6) revocation). Never summed across grantees."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2022–2026",
            "era": "2018–2026",
            "region": "Statewide",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly administrative IRS §6033(j) auto-revocation and CA OAG Registry delinquency/suspension (Cal. Code Regs., "
                "tit. 11, §312) — NOT federal SAM.gov debarment or criminal fraud. Eligibility caveats for tribal-consortium and "
                "agricultural trade-association grants are preserved."
            ),
            "summary": (
                "Programmatic cross-matching of the IRS Auto-Revocation database, IRS EO BMF, CA Attorney General 'May Not Operate "
                "or Solicit' registry, USASpending API v2, and county board contracts uncovered four additional unreported "
                "federal-state vetting gaps (companion to Del Norte Fire Safe Council): (1) Inter-Tribal Council of California "
                "(EIN 94-1678296) received $5,667,575 across five HHS ACF awards during a 29-month non-retroactive IRS 501(c)(3) "
                "revocation gap (Aug. 2022–Jan. 2025) while four Single Audits logged 6–7 findings/yr and material weaknesses "
                "(caveat: tribal-consortium eligibility does not depend solely on 501(c)(3) status); (2) California Agricultural "
                "Export Council (EIN 33-0670066) received $1,050,000 in USDA FAS awards after its Nov. 2024 501(c)(6) auto-revocation "
                "(caveat: FAS programs allow trade associations, though USDA touted funding 'nonprofit groups'); (3) OCT Water "
                "Quality Academy (EIN 20-8547253) received $1,690,764 across 13 USDA grants (2022–Aug. 2026) while 10+ years "
                "Delinquent on the CA OAG registry (CT0231364; federal 501(c)(3) remains active); and (4) Mission Merced Incorporated "
                "(EIN 47-1217541, $11.99M FY25 revenue) executed a $1,510,900 Merced County contract (CON345060, July 8, 2025) "
                "more than two years after being placed on elevated 'Suspended' status by CA OAG (CT0285158). Framed strictly as "
                "intergovernmental compliance-screening gaps, not criminal fraud."
            ),
            "where_money_went": [
                {
                    "entity": "Inter-Tribal Council of California (EIN 94-1678296)",
                    "role": "HHS ACF Tribal Consortium Grantee (29-Mo IRS Gap)",
                    "amount_note": "$5,667,575 obligated across 5 HHS ACF awards during Aug. 2022–Jan. 2025 unexempt gap alongside 4 Single Audits with material weaknesses.",
                    "entity_type": "Nonprofit / Tribal Consortium",
                },
                {
                    "entity": "CAEC, OCT Water Quality Academy & Mission Merced Inc.",
                    "role": "USDA & County Grantees Under IRS Revocation or CA OAG Sanction",
                    "amount_note": "CAEC $1,050,000 USDA post-revocation; OCT Water $1,690,764 USDA (10+ yrs CA OAG Delinquent); Mission Merced $1,510,900 Merced County contract (CA OAG Suspended).",
                    "entity_type": "Nonprofit Grantees",
                },
            ],
            "oversight_findings": [
                "IRS Auto-Revocation DB & EO BMF: Verified ITCC 29-month non-retroactive gap (revoked 2022-08-15, prospective ruling 2025-01) and CAEC unreinstated 501(c)(6) revocation (2024-11-15).",
                "CA OAG charities-may-not-operate.csv: Verified OCT Water Quality Academy CT0231364 Delinquent since 2016-02-26 (10.8 yrs) and Mission Merced CT0285158 Suspended since 2023-04-19.",
                "Skeptic review strictly excluded 1 rejected candidate on legal materiality grounds; zero prior press coverage across all four accepted grantees.",
            ],
            "agency_response": (
                "Inter-Tribal Council obtained prospective IRS reinstatement in January 2025; CAEC, OCT Water Quality Academy, "
                "and Mission Merced remain on their respective IRS revocation or CA OAG non-compliant lists as of December 2026."
            ),
            "reforms_status": "Proposed",
            "sources": [
                {
                    "title": "IRS Auto-Revocation of Tax-Exempt Status List & CA EO BMF",
                    "url": "https://apps.irs.gov/pub/epostcard/data-download-revocation.zip",
                    "publisher": "Internal Revenue Service",
                    "date": "2026-12-08",
                },
                {
                    "title": "CA Attorney General Registry of Charities 'May Not Operate or Solicit' List",
                    "url": "https://oag.ca.gov/sites/all/files/agweb/pdfs/charities/reports/charities-may-not-operate.csv",
                    "publisher": "California Department of Justice (OAG)",
                    "date": "2026-12-08",
                },
                {
                    "title": "Merced County Board of Supervisors Contract CON345060 — Mission Merced ($1,510,900)",
                    "url": "https://web2.co.merced.ca.us/boardagenda/2025/20250708Board/345035/345037/345146/345060/CON345060.pdf",
                    "publisher": "County of Merced",
                    "date": "2025-07-08",
                },
            ],
        },
    ]

    assert len(cases) == 12
    for c in cases:
        assert c["taxonomy_id"] in {"improper_payments", "unverified_spending"}, (
            f"Wave 16 taxonomy violation on {c['id']}: {c['taxonomy_id']}"
        )
    _assert_no_rejected_content(cases, "wave16_cases")
    return cases


def build_wave16_entities() -> list[dict[str, Any]]:
    """Build 14 cross-referenced Wave 16 entity profiles (zero overlap with existing 299)."""
    entities = [
        {
            "id": "ent-hope-the-mission",
            "name": "Hope the Mission",
            "type": "Nonprofit",
            "role": "Los Angeles Homelessness & Homekey Subrecipient (EIN 27-2053273)",
            "exposure_spend_note": "$70.04M FY24 SEFA (3.45x surge from FY23); $1.32M employee-owned catering vendor questioned costs & ~$16.5M undocumented SLFRF procurement (FAC Single Audits).",
            "political_activity_note": None,
            "case_ids": ["w16-hope-the-mission-self-dealing-going-concern-2023-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-hebrew-home-sfcjl",
            "name": "Hebrew Home for Aged Disabled (SF Campus for Jewish Living)",
            "type": "Nonprofit",
            "role": "San Francisco Medi-Cal/Medicare Senior Living Provider (EIN 94-0545320)",
            "exposure_spend_note": "$3,709,987 gross ($2,050,157 net) unreported external phishing wire-transfer loss disclosed in May 2026 Form 990 Schedule O.",
            "political_activity_note": None,
            "case_ids": ["w16-hebrew-home-sfcjl-phishing-wire-diversion-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-ipakanni-charter",
            "name": "Ipakanni Early College Charter School",
            "type": "Public Education",
            "role": "Oroville Public Charter School (EIN 27-1644152; 99.99% Publicly Funded)",
            "exposure_spend_note": "~$374,747 estimated multi-year asset diversion (32.2% of budget) & June 2025 California FCMAT Extraordinary Audit (284 missing checks, $117.7K duplicate checks).",
            "political_activity_note": None,
            "case_ids": ["w16-ipakanni-charter-school-asset-diversion-fcmat-2021-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-lennox-school-district",
            "name": "Lennox School District",
            "type": "Public Education",
            "role": "Los Angeles County K-8 Public School District (EIN 95-6001848)",
            "exposure_spend_note": "3 consecutive years of Disclaimer/partial Adverse GAAP opinions & $3,504,332 cumulative ESSER/IDEA questioned costs (FY2023–FY2025 FAC Single Audits).",
            "political_activity_note": None,
            "case_ids": ["w16-lennox-school-district-3yr-adverse-questioned-costs-2023-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-empowered-4-life",
            "name": "Empowered 4 Life Foundation",
            "type": "Nonprofit",
            "role": "Inglewood USDA CACFP Child Nutrition Sponsor (EIN 80-0691282)",
            "exposure_spend_note": "3 consecutive Total Disclaimers of Opinion on GAAP & USDA CACFP + Going Concern across $6.42M in FY2023–FY2025 federal reimbursements.",
            "political_activity_note": None,
            "case_ids": ["w16-empowered-4-life-cacfp-3yr-disclaimer-2023-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-del-norte-fire-safe-council",
            "name": "Del Norte Fire Safe Council",
            "type": "Nonprofit",
            "role": "Del Norte County Wildfire Resiliency Grantee (EIN 94-3413884)",
            "exposure_spend_note": "7.2 yrs CA OAG Delinquent (CT0247756) at $3.09M USDA Forest Service award ($1.11M outlaid); IRS 501(c)(3) auto-revoked May 2025 (unreinstated).",
            "political_activity_note": None,
            "case_ids": ["w16-del-norte-fire-safe-council-dual-sanction-usda-2024-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-county-of-kings",
            "name": "County of Kings",
            "type": "Local Agency",
            "role": "Central Valley County Government & HUD CDBG/HOME Subrecipient (EIN 94-6000814)",
            "exposure_spend_note": "FY2025 Single Audit ($82.13M SEFA) drew dual Qualified Opinions and $755,980 questioned costs on unverified CDBG/HOME housing loans.",
            "political_activity_note": None,
            "case_ids": ["w16-kings-county-cdbg-home-questioned-costs-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-calexico-cfd-2005-1",
            "name": "City of Calexico CFD No. 2005-1",
            "type": "Special District",
            "role": "Imperial County Mello-Roos Community Facilities District (CDIAC 2006-0807)",
            "exposure_spend_note": "10 consecutive semi-annual non-recourse Mello-Roos bond defaults totaling $4,833,235.00 (March 2022–Sept. 2026).",
            "political_activity_note": None,
            "case_ids": ["w16-calexico-truckee-donner-mello-roos-defaults-2022-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-truckee-donner-pud-cfd",
            "name": "Truckee Donner PUD CFD No. 04-1",
            "type": "Special District",
            "role": "Nevada County Mello-Roos Community Facilities District (Gray's Crossing)",
            "exposure_spend_note": "5 consecutive annual shared-reserve draws (2022–2026) depleting reserve to $1.7M vs. $3.3M covenant minimum.",
            "political_activity_note": None,
            "case_ids": ["w16-calexico-truckee-donner-mello-roos-defaults-2022-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-golden-star-technology",
            "name": "Golden Star Technology Inc.",
            "type": "Contractor",
            "role": "City of Los Angeles GSD Open-Order IT Hardware Reseller",
            "exposure_spend_note": "45 LAPL POs in $95K–$99,999.99 vs. 2 in $100K–$105K across 315 distinct POs (all GSD OPEN ORDER e.g. BO202517), including 11× $99,951.50 on June 4, 2026.",
            "political_activity_note": None,
            "case_ids": ["w16-lapl-golden-star-sub100k-open-order-clustering-2020-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-mens-health-foundation",
            "name": "Men's Health Foundation",
            "type": "Nonprofit",
            "role": "Los Angeles HIV/STD Nonprofit Clinic (EIN 47-0989142)",
            "exposure_spend_note": "TY2025 Form 990 disclosed $14.39M Schedule L Part IV ($13.06M board-approved non-cash CPOM receivable reconciliation) + $4.25M remaining Part II insider loans.",
            "political_activity_note": None,
            "case_ids": ["w16-mens-health-foundation-insider-reconciliation-loans-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-eviction-defense-collaborative",
            "name": "Eviction Defense Collaborative, Inc.",
            "type": "Nonprofit",
            "role": "San Francisco HUD CDBG Tenant Right to Counsel Subrecipient (EIN 94-3342323)",
            "exposure_spend_note": "FY2024 Single Audit (accepted 2026-07-27) issued Disclaimer on $3.59M CDBG + Going Concern; SF's $5.12M sub-grant was awarded 2024-07-01 (2 yrs prior).",
            "political_activity_note": None,
            "case_ids": ["w16-eviction-defense-collaborative-hub-cities-fac-2024-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-inter-tribal-council-ca",
            "name": "Inter-Tribal Council of California, Inc.",
            "type": "Nonprofit",
            "role": "Roseville Inter-Tribal Consortium & HHS ACF Grantee (EIN 94-1678296)",
            "exposure_spend_note": "$5.67M in HHS ACF awards during 29-month non-retroactive IRS 501(c)(3) revocation gap (Aug. 2022–Jan. 2025) alongside 4 Single Audits with material weaknesses.",
            "political_activity_note": None,
            "case_ids": ["w16-revoked-delinquent-grantees-cluster-2022-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-mission-merced",
            "name": "Mission Merced Incorporated",
            "type": "Nonprofit",
            "role": "Merced County Homeless Navigation Center Operator (EIN 47-1217541)",
            "exposure_spend_note": "Placed on CA OAG Registry 'Suspended' list (CT0285158, April 2023); received $1.51M Merced County contract CON345060 in July 2025.",
            "political_activity_note": None,
            "case_ids": ["w16-revoked-delinquent-grantees-cluster-2022-2026"],
            "corruption_ids": [],
        },
    ]
    _assert_no_rejected_content(entities, "wave16_entities")
    return entities


def build_wave16_timeline_events() -> list[dict[str, Any]]:
    """Build 8 chronological Wave 16 timeline milestones (all <= 2026-12-24)."""
    events = [
        {
            "id": "tl-w16-ipakanni-fcmat-2025-06",
            "date": "2025-06-23",
            "year": 2025,
            "track": "fraud",
            "title": "FCMAT Extraordinary Audit Flags Missing & Duplicate Checks at Ipakanni Charter School",
            "amount_display": "$374.7K est. diversion",
            "summary": (
                "California FCMAT issues AB 139 Extraordinary Audit addendum on Oroville's Ipakanni Early College Charter School "
                "(284 missing checks, 26 duplicate checks totaling $117,710), later corroborated by a May 2026 Form 990 disclosing "
                "~$374,747 (32.2% of budget) in estimated multi-year asset diversion."
            ),
            "linked_case_ids": ["w16-ipakanni-charter-school-asset-diversion-fcmat-2021-2025"],
            "linked_corruption_ids": [],
            "source_url": "https://www.fcmat.org/PublicationsReports/IpakanniECCS-final-report.pdf",
            "source_label": "California FCMAT Extraordinary Audit",
        },
        {
            "id": "tl-w16-del-norte-fsc-revoked-2025-08",
            "date": "2025-08-12",
            "year": 2025,
            "track": "waste",
            "title": "IRS Posts 501(c)(3) Auto-Revocation of Del Norte Fire Safe Council During $3.09M USDA Grant",
            "amount_display": "$3.09M USDA grant",
            "summary": (
                "IRS publicly posts auto-revocation of Del Norte Fire Safe Council's 501(c)(3) status (effective May 15, 2025) "
                "one year after USDA Forest Service obligated $3.09M ($1.11M outlaid) despite 7+ years of CA OAG delinquency."
            ),
            "linked_case_ids": ["w16-del-norte-fire-safe-council-dual-sanction-usda-2024-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://apps.irs.gov/pub/epostcard/data-download-revocation.zip",
            "source_label": "IRS Auto-Revocation DB",
        },
        {
            "id": "tl-w16-hope-the-mission-fac-2026-01",
            "date": "2026-01-26",
            "year": 2026,
            "track": "waste",
            "title": "Hope the Mission FY2023 Single Audit Reveals $1.32M Employee-Owned Catering Conflict",
            "amount_display": "$1.32M / ~$16.5M SLFRF",
            "summary": (
                "FAC accepts Hope the Mission's FY2023 Single Audit disclosing $1,318,527 in questioned costs for an employee-owned "
                "catering vendor, ~$16.5M in undocumented SLFRF Homekey motel procurement, and a Going Concern warning."
            ),
            "linked_case_ids": ["w16-hope-the-mission-self-dealing-going-concern-2023-2024"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2023-12-GSAFAC-0000400384",
            "source_label": "Federal Audit Clearinghouse (FAC)",
        },
        {
            "id": "tl-w16-lennox-usd-fac-2026-02",
            "date": "2026-02-24",
            "year": 2026,
            "track": "waste",
            "title": "Lennox School District Logs 3rd Straight Disclaimer / Partial Adverse GAAP Single Audit",
            "amount_display": "$3.50M 3-yr questioned",
            "summary": (
                "FAC accepts Lennox School District's FY2025 Single Audit bringing 3-year cumulative ESSER/IDEA questioned costs "
                "to $3,504,332 across three consecutive Disclaimer/partial Adverse GAAP opinion years."
            ),
            "linked_case_ids": ["w16-lennox-school-district-3yr-adverse-questioned-costs-2023-2025"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000404634",
            "source_label": "Federal Audit Clearinghouse (FAC)",
        },
        {
            "id": "tl-w16-hebrew-home-990-2026-05",
            "date": "2026-05-15",
            "year": 2026,
            "track": "fraud",
            "title": "Hebrew Home (SF Campus for Jewish Living) Discloses $3.71M Phishing Wire Heist in 990",
            "amount_display": "$3.71M gross ($2.05M net)",
            "summary": (
                "TY2024 IRS Form 990 Schedule O reveals two socially engineered phishing wire transfers totaling $3,709,987 "
                "($2,050,157 net loss) omitted from April 2025 HIPAA data-breach reporting."
            ),
            "linked_case_ids": ["w16-hebrew-home-sfcjl-phishing-wire-diversion-2025"],
            "linked_corruption_ids": [],
            "source_url": "https://apps.irs.gov/pub/epostcard/990/xml/2026/2026_TEOS_XML_05B.zip",
            "source_label": "IRS TEOS Form 990 XML",
        },
        {
            "id": "tl-w16-lapl-golden-star-2026-06",
            "date": "2026-06-04",
            "year": 2026,
            "track": "waste",
            "title": "LA Public Library Issues 11 Consecutive $99,951.50 Same-Day GSD Open-Order POs",
            "amount_display": "$1.10M (11× $99,951.50)",
            "summary": (
                "Los Angeles Public Library issues 11 consecutive $99,951.50 POs ($48.50 below $100K; $1,099,466.50 total) to "
                "Golden Star Technology Inc. under GSD Open Order BO202517, part of a 22.5-to-1 sub-$100K cliff across 315 distinct POs."
            ),
            "linked_case_ids": ["w16-lapl-golden-star-sub100k-open-order-clustering-2020-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://controllerdata.lacity.org/d/pggv-e4fn",
            "source_label": "LA Controller Checkbook L.A.",
        },
        {
            "id": "tl-w16-calexico-cfd-default-2026-09",
            "date": "2026-09-01",
            "year": 2026,
            "track": "waste",
            "title": "Calexico CFD No. 2005-1 Records 10th Consecutive Semi-Annual Mello-Roos Bond Default",
            "amount_display": "$4.83M cumulative",
            "summary": (
                "Calexico CFD No. 2005-1 (CDIAC 2006-0807) logs its 10th straight semi-annual non-recourse payment default "
                "($781,263.75), bringing 2022–2026 defaulted debt service to $4,833,235.00."
            ),
            "linked_case_ids": ["w16-calexico-truckee-donner-mello-roos-defaults-2022-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://debtwatch.treasurer.ca.gov/",
            "source_label": "CDIAC DebtWatch",
        },
        {
            "id": "tl-w16-empowered-4-life-fac-2026-12",
            "date": "2026-12-22",
            "year": 2026,
            "track": "waste",
            "title": "Empowered 4 Life Foundation Receives 3rd Consecutive Total Disclaimer on USDA CACFP",
            "amount_display": "$6.42M 3-yr SEFA",
            "summary": (
                "FAC accepts Empowered 4 Life Foundation's FY2025 Single Audit marking three straight years of Total Disclaimer "
                "of Opinion on GAAP and USDA CACFP plus Going Concern warnings across $6.42M in federal reimbursements."
            ),
            "linked_case_ids": ["w16-empowered-4-life-cacfp-3yr-disclaimer-2023-2025"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2025-09-GSAFAC-0000440320",
            "source_label": "Federal Audit Clearinghouse (FAC)",
        },
    ]
    _assert_no_rejected_content(events, "wave16_timeline_events")
    return events


def build_wave16_forensics() -> dict[str, Any]:
    """Assemble and assertion-verify the complete Wave 16 forensic output payload."""
    verdict_data = _load(VERDICT_PATH)
    irs_data = _load(IRS_PATH)
    fac_data = _load(FAC_PATH)
    revoked_data = _load(REVOKED_PATH)
    ca_data = _load(CA_OPEN_DATA_PATH)

    assert verdict_data["summary_counts"] == {
        "total_candidates_audited": 23,
        "CONFIRMED_UNREPORTED_BREAKTHROUGH": 8,
        "CONFIRMED_WITH_CAVEAT": 14,
        "REJECT": 1,
    }, f"Unexpected skeptic summary_counts: {verdict_data['summary_counts']}"

    verdicts_by_id = {v["id"]: v for v in verdict_data["verdicts"]}
    assert len(verdicts_by_id) == 23
    assert verdicts_by_id["w16-revoked-06"]["verdict"] == "REJECT"

    track1 = compute_track1_fac_single_audits(fac_data, verdicts_by_id)
    track2 = compute_track2_irs_xml(irs_data, verdicts_by_id)
    track3 = compute_track3_revoked_delinquent(revoked_data, verdicts_by_id)
    track4 = compute_track4_lapl_and_muni_bonds(ca_data, verdicts_by_id)
    headline_discoveries = build_wave16_headline_discoveries()
    assert len(headline_discoveries) == 4

    output = {
        "metadata": {
            "wave": 16,
            "module_id": "wave16_original_breakthrough",
            "script": "scripts/forensic_wave16_original_breakthrough.py",
            "as_of_date": AS_OF_DATE,
            "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "aggregation_policy": "non_additive",
            "skeptic_verdict_summary": copy.deepcopy(verdict_data["summary_counts"]),
            "rejected_candidates_excluded_count": 1,
            "non_additive_rule": (
                "Strictly non-additive: never sum unlike financial measures (SEFA expenditures, Single Audit "
                "questioned costs, IRS 990 diversions, Schedule L insider transactions/loans, USASpending grant "
                "obligations, PO encumbrances, unspent GO bond proceeds, Past-Due ADTR principal face value, "
                "Mello-Roos defaults, or bond issuance fees)."
            ),
        },
        "headline_discoveries": headline_discoveries,
        "fac_unreported_single_audits": track1,
        "irs_xml_diversions_and_insider_loans": track2,
        "revoked_delinquent_grantees": track3,
        "lapl_sub100k_and_muni_bond_anomalies": track4,
        "methodology_and_ethics_disclaimer": (
            "All Wave 16 discoveries were independently re-verified against live federal/state APIs, raw IRS TEOS "
            "Form 990 XMLs, official FAC Single Audit PDFs, and press-novelty searches by breakthrough-skeptic-16. "
            "One candidate failing legal materiality review was excluded in full. None of the newly discovered audits, "
            "990 disclosures, administrative revocations, or procurement/debt anomalies represent criminal convictions; "
            "all Wave 16 cases are strictly classified as improper_payments or unverified_spending, never confirmed_fraud."
        ),
    }
    _assert_no_rejected_content(output, "forensic_wave16_output")
    return output


def main() -> None:
    payload = build_wave16_forensics()
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(
        f"Generated {OUT_JSON.relative_to(REPO_ROOT)}: "
        f"{len(payload['headline_discoveries'])} headline discoveries, "
        f"{len(build_wave16_cases())} cases, {len(build_wave16_entities())} entities, "
        f"{len(build_wave16_timeline_events())} timeline events (1 rejected candidate excluded)."
    )


if __name__ == "__main__":
    main()
