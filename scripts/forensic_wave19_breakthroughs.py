#!/usr/bin/env python3
"""
Reproducible Forensic Wave 19 Original Unreported Breakthroughs Script (2000–2026):
Programmatically validates, applies all mandatory skeptic fixes and caveats, and
assertion-verifies all 23 skeptic-verified Wave 19 original unreported discoveries across
four live primary-record miners, strictly governed by research/wave19_skeptic_verdict.json:

  - 23 candidate hits audited by breakthrough-skeptic-19:
      * 13 CONFIRMED_UNREPORTED_BREAKTHROUGH
      * 10 CONFIRMED_WITH_CAVEAT
      * 0 REJECT
      * 0 dataset overlaps with src/data/audit-dataset.json
      * 0 HHS OIG LEIE exclusions across all 17 CMS CCNs

Mandatory Skeptic Fixes & Caveats Enforced Programmatically:
  1. CMS Gevorgyan Arithmetic Fix: True CY 2022–2024 sum is $49,184,411 ($49.18M)
     ($18,072,956 + $8,451,103 + $22,660,352) — NEVER $51.40M / $51,401,564.
     Strictly uncharged statistical-anomaly framing (0 criminal charges, 0 OIG LEIE
     exclusions) across all 17 CCNs.
  2. Marin County rp6f-b7dy Truncation Fix: Socrata metadata explicitly defines rp6f-b7dy
     as delegated contracts <= $50,000 by design — NEVER cite "309 vs. 1" or "309 vs 1"
     above $50K. Frame strictly on Liebert Cassidy Whitmore's 3 brand-new $50,000 HR
     contracts in 60 days (Mar–Apr 2024: 32401561, 32401591, 32401789) after prior 2022
     contract 32201064 hit the $50K cap (noting 32201064 & Wayfinder 32200051 were
     amended/re-reported prior contracts).
  3. Riverside County CA OAG Data Legend Fix: Per the official Aug. 25, 2026 CA OAG Data
     Legend, 'Current Issuance Date' is the initial registration approval date, NOT the
     delinquency start date — NEVER claim "Delinquent for 12 years" or "100% post-delinquency"
     on Raincross Boxing Academy, Open Arms Housing, or Immanuel Sobriety Inc. Frame strictly
     as currently listed Delinquent on the Dec. 2026 CA OAG "May Not Operate or Solicit"
     registry while receiving active late-2026 Riverside County payments (noting Raincross's
     blank FEIN in raw OAG CSV and administrative Cal. Code Regs. tit. 11, § 312 delinquency
     != fraud).
  4. FAC & IRS Caveats:
     - Wilshire House (33-0234678): $642,483 late residual-receipts deposit was cured
       June 9, 2025 (Resolved, NOT missing or diverted funds).
     - Opening Doors (37-1417129): Keep $14,112 exact known QC strictly separate from
       $553,607 nonstatistical projection of missing wage-rate approval forms.
     - Lawful Disclosed Schedule L Caveats: Caritas CEO/VP Finance take $0 Form 990 salary
       & -$11.17M negative net assets reflect non-cash real-estate depreciation; Health Access
       for All has clean FY22–FY25 Single Audits (0 findings); St. Anthony CEO & spouse loaned
       $325,380 ($325K) TO the clinic.

Generates:
  - src/data/forensic_wave19_output.json

Strict non-additive rule: Dollar figures across tracks and measure types (CMS Hospice/HHA
payments, IRS Form 990 grants/loans/Schedule L transactions, municipal POs/contracts,
Riverside County checkbook disbursements, SEFA federal expenditures, known vs. projected
questioned costs, and post-audit federal grant obligations) are NEVER summed into a single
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
OUT_JSON = REPO_ROOT / "src" / "data" / "forensic_wave19_output.json"
AS_OF_DATE = "2026-12-26"

VERDICT_PATH = RESEARCH_DIR / "wave19_skeptic_verdict.json"
CMS_PATH = RESEARCH_DIR / "wave19_cms_hospice_hha_hits.json"
IRS_PATH = RESEARCH_DIR / "wave19_irs_2023_xml_hits.json"
CHECKBOOK_PATH = RESEARCH_DIR / "wave19_ca_county_checkbooks.json"
FAC_PATH = RESEARCH_DIR / "wave19_fac_housing_dol_hits.json"


def _load(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _assert_hygiene_clean(obj: Any, label: str) -> None:
    """Guarantee zero stale/retracted claims and zero shell/dollar-stripping artifacts."""
    serialized = json.dumps(obj, ensure_ascii=False)
    assert "/bin/bash" not in serialized, f"Shell artifact '/bin/bash' found in {label}"
    forbidden_patterns = (
        r"51\.40M",
        r"51,401,564",
        r"309 vs\.? 1",
        r"309 in \$45K",
        r"12 years",
        r"Over 12 Years",
        r"100% post-delinquency",
        r"100% Disbursed AFTER",
        r"Delinquent since 9/",
        r"Delinquent Since Sept",
        r"\(\,[0-9]{3}",
        r"\s\,[0-9]{3}",
    )
    for pat in forbidden_patterns:
        assert not re.search(pat, serialized, re.IGNORECASE), (
            f"Forbidden/retracted pattern {pat!r} leaked into {label}"
        )


def compute_track1_cms_hospice_hha(
    cms_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 1: Live CMS Medicare Hospice (FY22–24 + HCI) & HHA (CY22–24) Outliers (17 CCNs)."""
    by_id = {d["id"]: d for d in cms_data["discoveries"]}
    assert len(by_id) == 6

    gev = by_id["w19-hha-gevorgyan-3ccn-outlier-cap-migration-chain"]
    burbank = by_id["w19-hha-burbank-3800-w-burbank-4ccn-epb-outlier-cluster"]
    tarzana = by_id["w19-hospice-tarzana-19634-ventura-4ccn-live-discharge-cluster"]
    glendale = by_id["w19-hospice-burbank-glendale-hp-dew-senior-95pct-ld"]
    oc_gg = by_id["w19-hospice-orange-county-garden-grove-95pct-ld-pair"]
    noho = by_id["w19-hospice-north-hollywood-10999-riverside-98pct-ld-cluster"]

    # 1. Verify Gevorgyan exact CY 2022–2024 sum = $49,184,411 ($49.18M) — NEVER $51.40M!
    gev_providers = {p["ccn"]: p for p in gev["providers"]}
    assert len(gev_providers) == 3
    gev_cy24_sum = sum(p["cy2024_medicare_payment_usd"] for p in gev["providers"])
    gev_3yr_sum = sum(p["cumulative_cy2022_2024_payment_usd"] for p in gev["providers"])
    assert gev_cy24_sum == 20_976_651.0
    assert gev_3yr_sum == 49_184_411.0
    assert gev["cluster_totals"]["cumulative_cy2022_2024_payment_usd"] == 49_184_411.0
    assert round(gev_3yr_sum / 1_000_000, 2) == 49.18
    assert gev_providers["559635"]["cy2024_outlier_payment_usd"] == 1_003_367.0
    assert gev_providers["753116"]["cy2024_outlier_payment_usd"] == 823_453.0
    assert gev_providers["559412"]["cy2024_outlier_payment_usd"] == 253_775.0

    # 2. Verify 3800 W Burbank Blvd 4-HHA cluster
    assert burbank["cluster_totals"]["ccn_count"] == 4
    assert burbank["cluster_totals"]["cy2024_medicare_payment_usd"] == 11_823_058.0
    assert burbank["cluster_totals"]["cumulative_cy2022_2024_payment_usd"] == 26_332_855.0
    burbank_by_ccn = {p["ccn"]: p for p in burbank["providers"]}
    assert burbank_by_ccn["757029"]["cy2024_episodes_per_beneficiary"] == 8.17
    assert burbank_by_ccn["559156"]["cy2024_episodes_per_beneficiary"] == 8.12

    # 3. Verify North Hollywood 10999 Riverside Dr vanished hospice pair
    assert noho["cluster_totals"]["ccn_count"] == 2
    assert noho["cluster_totals"]["active_q4_2026_count"] == 0
    assert noho["cluster_totals"]["fy2024_medicare_payment_usd"] == 11_549_077.0
    assert noho["cluster_totals"]["cumulative_fy2022_2024_payment_usd"] == 17_550_981.0
    assert noho["cluster_totals"]["care_compare_live_discharges_sum"] == 371
    assert noho["cluster_totals"]["care_compare_decedents_sum"] == 6
    assert noho["cluster_totals"]["aggregate_live_discharge_rate_pct"] == 98.41

    # 4. Verify 3 active hospice clusters (8 active CCNs, $16.67M FY24 combined)
    active_hospice_fy24 = (
        tarzana["cluster_totals"]["fy2024_medicare_payment_usd"]
        + glendale["cluster_totals"]["fy2024_medicare_payment_usd"]
        + oc_gg["cluster_totals"]["fy2024_medicare_payment_usd"]
    )
    assert active_hospice_fy24 == 16_671_327.0
    assert round(active_hospice_fy24 / 1_000_000, 2) == 16.67
    assert tarzana["cluster_totals"]["active_q4_2026_count"] == 4
    assert glendale["cluster_totals"]["active_q4_2026_count"] == 2
    assert oc_gg["cluster_totals"]["active_q4_2026_count"] == 2

    # Verify 0 HHS OIG LEIE exclusions across all 17 CCNs
    all_ccns: list[dict[str, Any]] = []
    for disc_id, disc in by_id.items():
        assert disc_id in verdicts_by_id
        for p in disc["providers"]:
            assert p["oig_leie_excluded"] is False
            all_ccns.append({
                "ccn": p["ccn"],
                "provider_name": p["provider_name"],
                "city": p["city"],
                "cluster_id": disc_id,
                "active_q4_2026": p["active_q4_2026_cms_enrollment"],
                "oig_leie_excluded": False,
            })
    assert len(all_ccns) == 17

    out = {
        "aggregation_policy": "non_additive",
        "aggregation_note": (
            "Strictly non-additive: Medicare Hospice (Part A, FY 2022–2024) and Medicare Home Health Agency "
            "(Part A/B, CY 2022–2024) are distinct CMS programs and reporting periods and are never summed across "
            "programs or into other Wave 19 tracks. All 17 CCNs have 0 criminal charges, 0 DOJ FCA actions, and "
            "0 HHS OIG LEIE exclusions as of Dec. 26, 2026 and are framed strictly as verifiable statistical anomalies."
        ),
        "ccn_count": 17,
        "oig_leie_exclusions_count": 0,
        "criminal_charges_count": 0,
        "precision_fixes_verified": {
            "gevorgyan_3ccn_cy2022_2024_sum_usd": 49_184_411.0,
            "gevorgyan_3ccn_cy2022_2024_display": "$49.18M",
            "gevorgyan_3ccn_cy2024_sum_usd": 20_976_651.0,
            "trustbridge_entity_distinction": (
                "North Hollywood's Trustbridge Hospice Care LLC (CCN A11551) is strictly distinct from "
                "the unrelated Florida nonprofit Trustbridge / Empath Health."
            ),
        },
        "clusters": {
            "north_hollywood_10999_riverside_vanished_pair": {
                "ccns": ["B51601", "A11551"],
                "fy2024_usd": 11_549_077.0,
                "fy2022_2024_usd": 17_550_981.0,
                "live_discharges": 371,
                "decedents": 6,
                "aggregate_live_discharge_rate_pct": 98.41,
                "active_q4_2026_count": 0,
                "cms_fy24_apu_noncompliant_ccn": "A11551",
                "verdict": verdicts_by_id["w19-hospice-north-hollywood-10999-riverside-98pct-ld-cluster"]["verdict"],
            },
            "gevorgyan_3ccn_hha_network": {
                "owner": "John H. Gevorgyan (CMS PECOS OID 0547653560)",
                "ccns": ["559635", "753116", "559412"],
                "cy2024_usd": 20_976_651.0,
                "cy2022_2024_usd": 49_184_411.0,
                "cy2024_outlier_usd": 2_080_595.0,
                "cy2024_outlier_share_pct": 9.92,
                "active_q4_2026_count": 3,
                "verdict": verdicts_by_id["w19-hha-gevorgyan-3ccn-outlier-cap-migration-chain"]["verdict"],
            },
            "burbank_3800_w_burbank_4hha_cluster": {
                "ccns": ["757029", "559156", "059577", "559039"],
                "cy2024_usd": 11_823_058.0,
                "cy2022_2024_usd": 26_332_855.0,
                "cy2024_outlier_usd": 1_156_071.0,
                "weighted_episodes_per_beneficiary": 7.55,
                "ca_rank_1_epb_ccn": "757029 (8.17 ep/b)",
                "ca_rank_2_epb_ccn": "559156 (8.12 ep/b)",
                "active_q4_2026_count": 4,
                "verdict": verdicts_by_id["w19-hha-burbank-3800-w-burbank-4ccn-epb-outlier-cluster"]["verdict"],
            },
            "active_94_97pct_ld_hospice_clusters_8ccn": {
                "tarzana_19634_ventura_4ccn_fy24_usd": 7_718_431.0,
                "tarzana_diamond_key_hci_note": "B31573 Diamond Key holds HCI 10.0/10 while the other three suites post 90.7%–95.1% live-discharge rates.",
                "glendale_burbank_2ccn_fy24_usd": 4_491_037.0,
                "garden_grove_oc_2ccn_fy24_usd": 4_461_859.0,
                "combined_8_active_ccn_fy24_usd": 16_671_327.0,
                "active_q4_2026_count": 8,
            },
        },
        "ccns_verified": all_ccns,
    }
    _assert_hygiene_clean(out, "track1_cms_hospice_hha")
    return out


def compute_track2_irs_2023_xml(
    irs_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 2: 2023 IRS TEOS Form 990 XML Bulk Scan (12 ZIPs, 705,154 returns, 6 hits)."""
    by_id = {d["id"]: d for d in irs_data["discoveries"]}
    assert len(by_id) == 6

    aseb = by_id["w19-irs-01"]
    burbank_hsg = by_id["w19-irs-02"]
    hbri = by_id["w19-irs-03"]
    caritas = by_id["w19-irs-04"]
    hafa = by_id["w19-irs-05"]
    st_anthony = by_id["w19-irs-06"]

    assert aseb["ein"] == "94-3081330"
    assert aseb["exact_xml_fields"]["GovernmentGrantsAmt"] == 713_293
    assert aseb["exact_xml_fields"]["MaterialDiversionOrMisuseInd"] == "true"

    assert burbank_hsg["ein"] == "94-2837785"
    assert burbank_hsg["exact_xml_fields"]["GovernmentGrantsAmt"] == 35_637_007
    assert burbank_hsg["exact_xml_fields"]["ScheduleL_PartII_DefaultedLoans"][0]["balance_due_amt"] == 128_288
    assert burbank_hsg["exact_xml_fields"]["ScheduleL_PartII_DefaultedLoans"][0]["default_ind"] == "1"

    assert hbri["ein"] == "91-1875177"
    assert hbri["exact_xml_fields"]["ScheduleL_PartII_TotalBalanceDueAmt"] == 1_276_376
    assert hbri["exact_xml_fields"]["NetAssetsOrFundBalancesEOYAmt"] == 1_411_655
    assert round(1_276_376 / 1_411_655 * 100, 1) == 90.4

    assert caritas["ein"] == "33-0694603"
    assert caritas["exact_xml_fields"]["ScheduleL_PartIV_TotalTransactionAmt"] == 1_847_458
    assert caritas["exact_xml_fields"]["NetAssetsOrFundBalancesEOYAmt"] == -11_168_802

    assert hafa["ein"] == "46-2972741"
    assert hafa["exact_xml_fields"]["ScheduleL_PartIV_TotalTransactionAmt"] == 1_824_702
    assert hafa["exact_xml_fields"]["ScheduleL_PartII_Loans"][0]["balance_due_amt"] == 41_412

    assert st_anthony["ein"] == "95-4764981"
    assert st_anthony["exact_xml_fields"]["ScheduleL_PartIV_TotalTransactionAmt"] == 1_169_585
    st_loans_to_org = sum(x["balance_due_amt"] for x in st_anthony["exact_xml_fields"]["ScheduleL_PartII_LoansToOrg"])
    assert st_loans_to_org == 325_380

    out = {
        "aggregation_policy": "non_additive",
        "aggregation_note": (
            "Strictly non-additive: single-filing GovernmentGrantsAmt, sworn Part VI Line 5 asset diversions, "
            "Schedule L Part II insider loans, and lawful disclosed Schedule L Part IV related-party transactions "
            "are distinct accounting measures and are never summed."
        ),
        "corpus_scanned": {
            "zip_batches": 12,
            "total_xml_returns": 705_154,
            "ca_501c3_gov_grants_gte_500k": 4_190,
            "verified_unreported_hits": 6,
        },
        "hits": [
            {
                "id": "w19-irs-01",
                "ein": "94-3081330",
                "org_name": "Alzheimer's Services of the East Bay (ASEB)",
                "category": "Sworn Part VI Line 5 Material Diversion (PayPal Payroll Siphoning)",
                "gov_grants_usd": 713_293,
                "net_assets_usd": -112_322,
                "material_diversion_ind": True,
                "caveat": "Exact stolen dollar amount omitted from Schedule O ('Ongoing investigation'); $0 direct USASpending federal prime awards (state/county/local grants); no uncharged individual named.",
                "verdict": verdicts_by_id["w19-irs-01"]["verdict"],
            },
            {
                "id": "w19-irs-02",
                "ein": "94-2837785",
                "org_name": "Burbank Housing Development Corporation",
                "category": "Schedule L Part II Defaulted Officer Loan (DefaultInd=1)",
                "gov_grants_usd": 35_637_007,
                "defaulted_loan_balance_usd": 128_288,
                "original_principal_usd": 125_000,
                "caveat": "Board-approved with written agreement; single-filing TY 2022 defaulted balance (subsequent post-TY 2022 repayment/cure status unverified from TY 2022 XML alone).",
                "verdict": verdicts_by_id["w19-irs-02"]["verdict"],
            },
            {
                "id": "w19-irs-03",
                "ein": "91-1875177",
                "org_name": "Human BioMolecular Research Institute (HBRI)",
                "category": "Schedule L Part II Insider Loans = 90.4% of Net Assets",
                "gov_grants_usd": 608_341,
                "insider_loans_total_usd": 1_276_376,
                "net_assets_usd": 1_411_655,
                "loans_pct_of_net_assets": 90.4,
                "caveat": "DefaultInd=false, board-approved with written agreements (Cashman note secured by deferred compensation); ProPublica confirms FY25 revenue collapsed to $8,820 with unaudited statements and persisting Schedule L flags.",
                "verdict": verdicts_by_id["w19-irs-03"]["verdict"],
            },
            {
                "id": "w19-irs-04",
                "ein": "33-0694603",
                "org_name": "The Caritas Corporation",
                "category": "Lawful Disclosed Schedule L Part IV Related-Party Contracts",
                "gov_grants_usd": 1_443_685,
                "schedule_l_part_iv_usd": 1_847_458,
                "net_assets_usd": -11_168_802,
                "caveat": "Lawfully disclosed Schedule L (NOT illegal self-dealing): CEO Robert R. Redwitz & VP Finance Jennifer E. Riva take $0 direct Form 990 salary while Redwitz Inc. provides accounting/management; 6/7 board independent; independently audited; -$11.17M net assets reflect non-cash real-estate depreciation on $201M bond-financed mobile home parks.",
                "verdict": verdicts_by_id["w19-irs-04"]["verdict"],
            },
            {
                "id": "w19-irs-05",
                "ein": "46-2972741",
                "org_name": "Health Access for All Inc. (Angeles Community Health Center)",
                "category": "Lawful Disclosed Schedule L Part IV Clinic Leases",
                "gov_grants_usd": 3_329_587,
                "schedule_l_part_iv_usd": 1_824_702,
                "schedule_l_part_ii_loan_usd": 41_412,
                "caveat": "Lawfully disclosed Schedule L (NOT illegal self-dealing); FAC/Philanthropy confirm clean Single Audits with ZERO findings across FY2022–FY2025.",
                "verdict": verdicts_by_id["w19-irs-05"]["verdict"],
            },
            {
                "id": "w19-irs-06",
                "ein": "95-4764981",
                "org_name": "St. Anthony Medical Centers",
                "category": "Lawful Disclosed Schedule L Part IV Rent & Dental Services",
                "gov_grants_usd": 2_394_902,
                "schedule_l_part_iv_usd": 1_169_585,
                "loans_to_org_from_ceo_spouse_usd": 325_380,
                "caveat": "Lawfully disclosed Schedule L (NOT illegal self-dealing); CEO & spouse also provided $325,380 ($325K) in working-capital loans TO the clinic.",
                "verdict": verdicts_by_id["w19-irs-06"]["verdict"],
            },
        ],
    }
    _assert_hygiene_clean(out, "track2_irs_2023_xml")
    return out


def compute_track3_ca_checkbooks(
    cb_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 3: Pasadena Dual PO Cliffs, Marin LCW 3x $50K Contracts & Riverside OAG-Delinquent Payees."""
    by_id = {d["id"]: d for d in cb_data["discoveries"]}
    assert len(by_id) == 5

    pas = by_id["w19-pasadena-sub75k-sub25k-noncontract-po-splitting-2023-2027"]
    marin = by_id["w19-marin-county-sub50k-delegated-contract-stacking-2022-2024"]
    raincross = by_id["w19-riverside-raincross-boxing-oag-delinquent-probation-928k"]
    open_arms = by_id["w19-riverside-open-arms-housing-oag-delinquent-bh-639k"]
    immanuel = by_id["w19-riverside-immanuel-sobriety-oag-delinquent-bankruptcy-494k"]

    # Pasadena assertions
    cs = pas["cliff_statistics_7digit_noncontract_pos"]
    assert cs["total_dataset_rows"] == 1393
    assert cs["total_7digit_pos"] == 1302
    assert cs["total_5digit_formal_contracts"] == 91
    assert cs["threshold_75000_charter_1002d"]["pos_70000_to_75000"] == 23
    assert cs["threshold_75000_charter_1002d"]["pos_74000_to_75000"] == 18
    assert cs["threshold_75000_charter_1002d"]["pos_74000_to_75000_total_usd"] == 1_347_736.58
    assert cs["threshold_75000_charter_1002d"]["pos_75000_01_to_80000"] == 0
    assert cs["threshold_25000_pmc_408_living_wage"]["pos_20000_to_25000"] == 66
    assert cs["threshold_25000_pmc_408_living_wage"]["pos_24000_to_25000"] == 48
    assert cs["threshold_25000_pmc_408_living_wage"]["pos_24000_to_25000_total_usd"] == 1_197_943.86
    assert cs["threshold_25000_pmc_408_living_wage"]["pos_25000_01_to_30000"] == 12
    assert cs["threshold_25000_pmc_408_living_wage"]["cliff_ratio_20k_25k_vs_25k_30k"] == 5.5

    # Marin County assertions (strictly stripping rp6f-b7dy truncation artifact!)
    lcw = next(v for v in marin["repeat_vendors_same_month_and_quarter_stacks"] if v["vendor_name"] == "LIEBERT CASSIDY WHITMORE")
    new_lcw_contracts = [c for c in lcw["contracts"] if c["contract_number"] in {"32401561", "32401591", "32401789"}]
    assert len(new_lcw_contracts) == 3
    assert sum(c["amount_usd"] for c in new_lcw_contracts) == 150_000.0

    # Riverside County assertions (strictly stripping erroneous Current Issuance Date delinquency-start claims!)
    assert raincross["payment_summary_fy22_fy27"]["total_usd"] == 927_586.58
    assert raincross["payment_summary_fy22_fy27"]["transaction_count"] == 120
    assert open_arms["payment_summary_fy22_fy27"]["total_usd"] == 638_665.0
    assert open_arms["payment_summary_fy22_fy27"]["transaction_count"] == 63
    assert immanuel["payment_summary_fy22_fy27"]["total_usd"] == 494_016.67
    assert immanuel["payment_summary_fy22_fy27"]["transaction_count"] == 34

    out = {
        "aggregation_policy": "non_additive",
        "aggregation_note": (
            "Strictly non-additive: City of Pasadena purchase orders, Marin County delegated HR contracts, "
            "and Riverside County checkbook disbursements to CA OAG-delinquent nonprofits are distinct local "
            "procurement/compliance datasets and are never summed across jurisdictions."
        ),
        "pasadena_dual_po_cliffs": {
            "total_rows": 1393,
            "seven_digit_pos": 1302,
            "five_digit_formal_contracts": 91,
            "sub_75k_cliff": "23-to-0 ($70K–$75K: 23, $74K–$75K: 18 totaling $1,347,736.58 vs $75,000.01–$80K: 0; 20 POs >$80K prove non-truncation)",
            "sub_25k_cliff": "5.5-to-1 ($20K–$25K: 66, $24K–$25K: 48 totaling $1,197,943.86 vs $25,000.01–$30K: 12)",
            "robert_meyers_studio": "6 consecutive $24,999 Finance POs ($149,994) for 'Oversized Printing' (Feb 2023–Jul 2024) right before formal contract 33054 ($554,500 on 2024-08-26)",
            "supplymates_llc": "4 same-day $24,999 POs on 2023-07-01 across 4 departments (operational context: July 1 fiscal-year start for annual blanket office-supply POs; SupplyMates also holds a Council-approved Police PO)",
            "verdict": verdicts_by_id["w19-pasadena-sub75k-sub25k-noncontract-po-splitting-2023-2027"]["verdict"],
        },
        "marin_county_lcw_delegated_contracts": {
            "dataset_id": "rp6f-b7dy",
            "truncation_fix_applied": (
                "Live Socrata metadata confirms rp6f-b7dy contains delegated contracts <= $50,000 by design; "
                "prior above-$50K cliff counts were stripped as a dataset-truncation artifact. Contract 32201064 "
                "(LCW) and Wayfinder 32200051 were earlier-year contracts amended/re-reported in later quarters."
            ),
            "verified_lcw_new_contracts_mar_apr_2024": [
                {"contract_number": "32401561", "month": "2024-03", "amount_usd": 50_000.0, "department": "HUMAN RESOURCES"},
                {"contract_number": "32401591", "month": "2024-04", "amount_usd": 50_000.0, "department": "HUMAN RESOURCES"},
                {"contract_number": "32401789", "month": "2024-04", "amount_usd": 50_000.0, "department": "HUMAN RESOURCES"},
            ],
            "prior_amended_contract": "32201064 (originated $20K Jan 2022, amended to $40K Sep 2023 and $50K Feb 2024)",
            "caveat": "Distinct legal matters can lawfully be contracted separately; warrants Board scope review.",
            "verdict": verdicts_by_id["w19-marin-county-sub50k-delegated-contract-stacking-2022-2024"]["verdict"],
        },
        "riverside_county_currently_oag_delinquent_payees": {
            "oag_data_legend_fix_applied": (
                "Per the official Aug. 25, 2026 CA OAG Charity Registration Reports Data Legend, 'Current Issuance Date' "
                "is the initial registration approval date — NOT the delinquency start date. All three nonprofits are "
                "verified currently listed Delinquent on the Dec. 2026 CA OAG 'May Not Operate or Solicit' registry "
                "while receiving active late-2026 Riverside County payments (administrative Cal. Code Regs. tit. 11, "
                "§ 312 delinquency != fraud; all three retain active federal 501(c)(3) status)."
            ),
            "payees": [
                {
                    "entity_name": "Raincross Boxing Academy",
                    "ein": "47-1301237",
                    "ca_oag_ct": "CT0211146",
                    "sos_entity_number": "3685611",
                    "fy22_fy27_total_usd": 927_586.58,
                    "fy27_active_usd": 71_963.0,
                    "latest_payment_date": "2026-11-23",
                    "tx_count": 120,
                    "department": "Probation",
                    "caveat": "Blank FEIN in raw CA OAG CSV (linked via exact legal name, Riverside ZIP 92517, and SOS #3685611); administrative § 312 delinquency != fraud.",
                    "verdict": verdicts_by_id["w19-riverside-raincross-boxing-oag-delinquent-probation-928k"]["verdict"],
                },
                {
                    "entity_name": "Open Arms Housing",
                    "ein": "93-1607479",
                    "ca_oag_ct": "CT0288740",
                    "fy24_fy27_total_usd": 638_665.0,
                    "fy27_active_usd": 130_125.0,
                    "latest_payment_date": "2026-11-18",
                    "tx_count": 63,
                    "department": "Behavioral Health / Mental Health",
                    "caveat": "Currently Delinquent on Dec. 2026 CA OAG list while receiving active FY27 disbursements; administrative § 312 delinquency != fraud.",
                    "verdict": verdicts_by_id["w19-riverside-open-arms-housing-oag-delinquent-bh-639k"]["verdict"],
                },
                {
                    "entity_name": "Immanuel Sobriety Inc.",
                    "ein": "26-3480204",
                    "ca_oag_ct": "CT0294411",
                    "fy25_fy27_total_usd": 494_016.67,
                    "fy27_active_usd": 264_617.76,
                    "latest_payment_date": "2026-10-26",
                    "tx_count": 34,
                    "department": "Behavioral Health / DPSS / Housing",
                    "bankruptcy_case": "6:23-bk-10806-WJ (2023)",
                    "caveat": "Currently Delinquent on Dec. 2026 CA OAG list alongside 2023 bankruptcy while ramping to $264.6K in early FY27; administrative § 312 delinquency != fraud.",
                    "verdict": verdicts_by_id["w19-riverside-immanuel-sobriety-oag-delinquent-bankruptcy-494k"]["verdict"],
                },
            ],
        },
    }
    _assert_hygiene_clean(out, "track3_ca_checkbooks")
    return out


def compute_track4_fac_housing_transit(
    fac_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 4: GSA FAC FY2024–FY2025 Housing, Veterans & Transit Single Audits × USASpending (6 hits)."""
    by_id = {d["id"]: d for d in fac_data["discoveries"]}
    assert len(by_id) == 6

    haclb = by_id["fac-w19-haclb-long-beach-113m-sec8-hcv-qc-and-93m-home-falsified-docs"]
    adjoin = by_id["fac-w19-adjoin-939k-va-ssvf-questioned-costs-and-104m-post-audit-award"]
    wilshire = by_id["fac-w19-santa-monica-rhf-wilshire-house-642k-hud-residual-receipts-qc"]
    vermont = by_id["fac-w19-vermont-seniors-610k-hud-replacement-reserve-shortfall-5-years"]
    yolo = by_id["fac-w19-yolo-transit-359k-fta-overclaims-547k-stripped-and-98m-post-audit-grants"]
    opening = by_id["fac-w19-opening-doors-sacramento-554k-likely-qc-hhs-refugee-payroll-and-fy25-mw"]

    assert haclb["financial_metrics_non_additive"]["fy2025_federal_expenditures_expended_usd"] == 346_529_030.0
    assert haclb["financial_metrics_non_additive"]["non_overlapping_known_questioned_costs_usd"] == 29_566
    assert haclb["financial_metrics_non_additive"]["max_potential_questioned_costs_usd"] == 1_128_681
    assert haclb["financial_metrics_non_additive"]["home_loans_under_investigation_balance_usd"] == 9_300_000

    assert adjoin["financial_metrics_non_additive"]["non_overlapping_known_questioned_costs_usd"] == 939_294
    assert adjoin["usaspending_verification"]["post_audit_obligations_usd"] == 10_357_322.0

    assert wilshire["financial_metrics_non_additive"]["non_overlapping_known_questioned_costs_usd"] == 642_483

    assert vermont["financial_metrics_non_additive"]["non_overlapping_known_questioned_costs_usd"] == 610_030
    assert vermont["financial_metrics_non_additive"]["fy2025_federal_expenditures_expended_usd"] == 28_697_631.0

    assert yolo["financial_metrics_non_additive"]["non_overlapping_known_questioned_costs_usd"] == 358_691
    assert yolo["financial_metrics_non_additive"]["stripped_ineligible_post_period_claims_usd"] == 546_636
    assert yolo["financial_metrics_non_additive"]["prior_overclaimed_reclaimed_sefa_adjustment_usd"] == 1_106_389
    assert yolo["usaspending_verification"]["post_audit_awards_after_2025_03_28_count"] == 9
    assert yolo["usaspending_verification"]["post_audit_obligations_usd"] == 9_773_842.0

    assert opening["financial_metrics_non_additive"]["non_overlapping_known_questioned_costs_usd"] == 14_112
    assert opening["financial_metrics_non_additive"]["max_potential_questioned_costs_usd"] == 553_607
    assert opening["usaspending_verification"]["post_audit_obligations_usd"] == 811_983.0

    out = {
        "aggregation_policy": "non_additive",
        "aggregation_note": (
            "Strictly non-additive: SEFA annual federal expenditures, exact known questioned costs, "
            "projected/nonstatistical likely questioned costs, cured late deposits, HOME loan balances under "
            "litigation, and post-audit federal grant obligations are strictly separated and never summed."
        ),
        "audits": [
            {
                "id": haclb["id"],
                "auditee": "Housing Authority of the City of Long Beach (HACLB) / City of Long Beach",
                "report_id": "2025-09-GSAFAC-0000422141",
                "sefa_fy25_usd": 346_529_030.0,
                "known_qc_usd": 29_566,
                "likely_qc_usd": 1_128_681,
                "late_hcv_reexams": "1,363 of 7,226 (18.86%)",
                "home_loans_under_litigation_usd": 9_300_000,
                "home_loan_count": 18,
                "caveat": "City disputes equating extrapolated likely QC ($1.13M) with actual overpayments and states it acted under HUD directives during the multi-year developer investigation/litigation.",
                "verdict": verdicts_by_id[haclb["id"]]["verdict"],
            },
            {
                "id": adjoin["id"],
                "auditee": "Adjoin (San Diego)",
                "report_ids": ["2024-12-GSAFAC-0000378262", "2025-12-GSAFAC-0000426672"],
                "known_qc_usd": 939_294,
                "post_audit_va_award_id": "2022-CA-019-26",
                "post_audit_va_award_usd": 10_357_322.0,
                "remediation_date": "November 2025",
                "caveat": "Adjoin disputed the $939,294 finding citing internal tracking files outside the general ledger and reported awaiting VA determination; no criminal wrongdoing alleged.",
                "verdict": verdicts_by_id[adjoin["id"]]["verdict"],
            },
            {
                "id": opening["id"],
                "auditee": "Opening Doors, Inc. (Sacramento)",
                "report_ids": ["2024-12-GSAFAC-0000379927", "2025-12-GSAFAC-0000425446"],
                "known_qc_usd": 14_112,
                "nonstatistical_likely_qc_usd": 553_607,
                "post_audit_hud_award_id": "CA1833D9T032405",
                "post_audit_hud_award_usd": 811_983.0,
                "caveat": "Exact known questioned costs are $14,112; $553,607 is strictly a nonstatistical projection of missing wage-rate-change approval forms (documentation control failure, NOT proven payroll overpayments).",
                "verdict": verdicts_by_id[opening["id"]]["verdict"],
            },
            {
                "id": yolo["id"],
                "auditee": "Yolo County Transportation District",
                "report_ids": ["2024-06-GSAFAC-0000363590", "2025-06-GSAFAC-0000408970"],
                "known_qc_usd": 358_691,
                "stripped_post_period_claims_usd": 546_636,
                "prior_overclaim_sefa_adjustment_usd": 1_106_389,
                "post_audit_fta_grants_count": 9,
                "post_audit_fta_grants_usd": 9_773_842.0,
                "dot_oig_corroboration": "U.S. DOT OIG May 21, 2025 Summary Report on Significant Single Audit Findings",
                "caveat": "The 9 post-audit FTA grants ($9.77M) are Section 5307 formula transit grants supporting routine public transit operations; FY2025 audit notes ongoing remediation.",
                "verdict": verdicts_by_id[yolo["id"]]["verdict"],
            },
            {
                "id": vermont["id"],
                "auditee": "Vermont Seniors (Los Angeles)",
                "report_ids": ["2025-12-GSAFAC-0000423853", "2024-12-GSAFAC-0000409314"],
                "sefa_fy25_usd": 28_697_631.0,
                "cumulative_reserve_shortfall_usd": 610_030,
                "consecutive_fiscal_years_unfunded": 5,
                "caveat": "Cumulative $610,030 HUD replacement-reserve shortfall counted ONCE across FY2021–FY2025; chronic regulatory/cash-flow compliance failure, not proof of theft.",
                "verdict": verdicts_by_id[vermont["id"]]["verdict"],
            },
            {
                "id": wilshire["id"],
                "auditee": "Santa Monica RHF Housing, Inc. dba Wilshire House",
                "report_id": "2025-09-GSAFAC-0000391173",
                "known_qc_usd": 642_483,
                "resolution_status": "Resolved",
                "cured_date": "2025-06-09",
                "caveat": "Finding resolution status: Resolved — Management made the required $642,483 residual receipts deposit on June 9, 2025 (5-month late deposit beyond 90-day HAP deadline, NOT missing or diverted funds).",
                "verdict": verdicts_by_id[wilshire["id"]]["verdict"],
            },
        ],
    }
    _assert_hygiene_clean(out, "track4_fac_housing_transit")
    return out


def build_wave19_headline_discoveries() -> list[dict[str, Any]]:
    """Build 4 strictly non-additive, skeptic-verified Wave 19 featured forensic discoveries."""
    discoveries = [
        {
            "id": "fd-wave19-cms-hospice-hha-clusters",
            "module": "hidden_blindspots",
            "kicker": "Wave 19 · Live CMS Medicare Hospice & Home Health APIs (17 Unreported CCNs)",
            "stat_display": "$11.55M Vanished 98.4% LD · $49.18M Gevorgyan 3-CCN · $11.82M Burbank 4-HHA",
            "title": "CMS Hospice & Home Health Clusters: North Hollywood 98.4%-LD Vanished Pair ($11.55M), Gevorgyan 3-CCN HHA Chain ($49.18M CY22–24), 3800 W Burbank 4-HHA Cluster & 8 Active 94%–97%-LD Hospices ($16.67M)",
            "summary": (
                "Live CMS Hospice (FY22–24 + Nov. 2026 Care Compare HCI) and Home Health Agency (CY22–24 + Q4 2026 PECOS) "
                "mining across 17 previously unreported California CCNs (strictly uncharged statistical anomalies with 0 criminal "
                "charges and 0 HHS OIG LEIE exclusions) surfaced 6 clusters: (1) At 10999 Riverside Dr (North Hollywood), "
                "Provider Link Hospice (B51601, $7.57M FY24, 98.86% LD, 98.7% nursing gaps) and Trustbridge Hospice Care LLC "
                "(A11551, $3.98M FY24, 97.35% LD, also on CMS's FY24 Non-Compliant APU list; strictly distinct from Florida's "
                "Trustbridge / Empath Health) collected $11.55M FY24 ($17.55M FY22–24) with 371 live discharges vs. 6 total "
                "deaths (98.41%) before both vanished from Q4 2026 active enrollments; (2) Single owner John H. Gevorgyan "
                "controls 3 Van Nuys/Panorama City HHAs (559635 On Call, 753116 Elevate, 559412 Ares) totaling $20.98M CY24 "
                "($49.18M [$49,184,411] CY22–24), all sitting at Medicare's 9.7%–10.1% statutory outlier cap ($2.08M outlier, "
                "incl. CA #1 & #3); (3) 3800 W Burbank Blvd houses 4 active HHAs ($11.82M CY24 / $26.33M CY22–24) including "
                "CA's #1 (757029 GMM, 8.17 ep/b) and #2 (559156 M.A., 8.12 ep/b) episodes-per-beneficiary agencies, all at "
                "9.6%–10.1% outlier cap; and (4) 8 still-active Q4 2026 hospices across Tarzana 19634 Ventura Blvd ($7.72M; "
                "note B31573 Diamond Key holds HCI 10.0/10), Glendale/Burbank ($4.49M, Dew Senior HCI 4.0/10), and Garden Grove "
                "($4.46M, Warm Care 96.8% LD) billed $16.67M FY24. Strictly non-additive."
            ),
            "ethics_tag": "Statistical Billing Anomalies Only · 0 Criminal Charges · 0 OIG LEIE Exclusions (17 CCNs)",
            "source_url": "https://data.cms.gov/provider-summary-by-type-of-service/medicare-post-acute-care-and-hospice/medicare-post-acute-care-and-hospice-by-provider-and-service",
            "source_label": "CMS Hospice & HHA Utilization APIs (2022–2024), Care Compare HCI, PECOS Q4 2026 & HHS OIG LEIE",
        },
        {
            "id": "fd-wave19-irs-2023-diversions-and-insider-loans",
            "module": "nonprofit_990",
            "kicker": "Wave 19 · 2023 IRS TEOS Form 990 XML Bulk Scan (12 ZIPs, 705,154 Returns)",
            "stat_display": "ASEB PayPal Diversion · $1.28M HBRI (90.4% Net Assets) · $128K Burbank Default",
            "title": "2023 IRS 990 XML Scan: ASEB Sworn PayPal Payroll Diversion, HBRI $1.28M Insider Loans (90.4% Net Assets), Burbank Housing Defaulted Officer Loan & Caritas / Health Access / St. Anthony Schedule L Clusters",
            "summary": (
                "Bulk-parsing all 12 untouched 2023 IRS TEOS Form 990 XML batches (705,154 returns; 4,190 CA 501(c)(3)s with "
                "GovernmentGrantsAmt >= $500K) uncovered 6 raw-XML-verified, zero-prior-press California disclosures: "
                "(1) Alzheimer's Services of the East Bay (Berkeley, EIN 94-3081330; $713,293 state/county/local gov grants; "
                "-$112,322 net assets) swore under TY21 Part VI Line 5 to 9 months of PayPal transfers out of its payroll "
                "account to an unidentifiable PayPal account set up to its accountant's home address (exact loss omitted; "
                "local press covered its Dec. 2024 closure but missed the diversion); (2) Human BioMolecular Research Institute "
                "(San Diego, EIN 91-1875177; 94.5% gov-funded; $1.87M NIH grant) held $1,276,376 in Schedule L Part II loans "
                "to President John Cashman ($940,415 past Feb. 2022 maturity, secured by deferred comp) and his 50%-owned "
                "startup ChemRegen Inc. ($335,961) = 90.4% of net assets (ProPublica confirms FY25 revenue collapsed to $8,820 "
                "with unaudited statements); (3) Burbank Housing Development Corp. (Santa Rosa, EIN 94-2837785; $35.64M gov "
                "grants) reported a board-approved $128,288 loan to officer Ben Wickham in default (DefaultInd=1, TY22); and "
                "(4) Three lawfully disclosed Schedule L Part IV related-party clusters (NOT illegal self-dealing): Caritas Corp. "
                "($1.85M; CEO/VP Finance take $0 Form 990 salary & -$11.17M net assets reflect non-cash real-estate depreciation), "
                "Health Access for All ($1.82M clinic leases; clean FY22–FY25 Single Audits with 0 findings), and St. Anthony "
                "Medical Centers ($1.17M rent/dental; CEO & spouse also loaned $325,380 TO the clinic). Strictly non-additive."
            ),
            "ethics_tag": "Strictly Non-Additive · Raw 2023 IRS TEOS XML Verified (Diversions vs. Lawful Schedule L Separated)",
            "source_url": "https://apps.irs.gov/pub/epostcard/990/xml/2023/2023_TEOS_XML_11A.zip",
            "source_label": "IRS 2023 TEOS Form 990 XML Bulk Batches (05A, 11A), ProPublica & USASpending.gov",
        },
        {
            "id": "fd-wave19-pasadena-marin-riverside-checkbooks",
            "module": "payroll_it",
            "kicker": "Wave 19 · Pasadena ArcGIS, Marin Socrata & Riverside County Checkbooks",
            "stat_display": "23-to-0 & 5.5-to-1 Pasadena Cliffs · 3× $50K Marin LCW · $2.06M Riverside OAG-Delinquent",
            "title": "Pasadena Dual PO Cliffs (23-to-0 Below $75K / 5.5-to-1 Below $25K), Marin County LCW 3× $50K HR Contracts in 60 Days & Active Late-2026 Riverside County Payments to CA OAG-Delinquent Nonprofits",
            "summary": (
                "Live mining of untapped California municipal/county open portals surfaced 5 unreported procurement and "
                "compliance findings with strict methodological caveats: (1) City of Pasadena's 1,302 7-digit non-contract POs "
                "(ArcGIS FeatureServer; 20 POs >$80K prove non-truncation) show a 23-to-0 cliff below the $75K Charter § 1002(D) "
                "threshold ($74K–$75K: 18 totaling $1.35M vs. 0 in $75K–$80K) and a 5.5-to-1 cliff below $25K ($24K–$25K: 48 "
                "totaling $1.20M vs. 12 in $25K–$30K), led by 6 consecutive $24,999 Finance POs ($149,994) to Robert Meyers "
                "Studio for 'Oversized Printing' right before formal contract 33054 ($554.5K) and 4 same-day July 1, 2023 "
                "$24,999 POs to SupplyMates (operational context: July 1 fiscal-year start for annual blanket POs); (2) Marin "
                "County HR issued 3 brand-new $50,000 delegated contracts (32401561, 32401591, 32401789) to Liebert Cassidy "
                "Whitmore in 60 days (Mar–Apr 2024) right after amended 2022 contract 32201064 hit the $50K cap (note: Socrata "
                "rp6f-b7dy only publishes delegated contracts <= $50K by design, and distinct legal matters can lawfully be "
                "contracted separately); and (3) Riverside County disbursed active late-2026 payments to 3 nonprofits currently "
                "listed Delinquent on the Dec. 2026 CA OAG 'May Not Operate or Solicit' registry: Raincross Boxing Academy "
                "($927.6K FY22–FY27 Probation; blank FEIN in raw OAG CSV), Open Arms Housing ($638.7K FY24–FY27 Behavioral "
                "Health), and Immanuel Sobriety Inc. ($494.0K FY25–FY27, ramping to $264.6K early FY27 alongside 2023 bankruptcy). "
                "Note: CA OAG Current Issuance Date is initial registration approval date, NOT delinquency start date, and "
                "administrative Cal. Code Regs. tit. 11, § 312 delinquency != fraud. Strictly non-additive."
            ),
            "ethics_tag": "Strictly Non-Additive · Live ArcGIS, Socrata, Riverside Checkbook & CA OAG (All Caveats Enforced)",
            "source_url": "https://data.countyofriverside.us/Administrative-and-Fiscal-Services/Check-Book/swwh-4ka9",
            "source_label": "Pasadena ArcGIS, Marin Socrata (rp6f-b7dy), Riverside Checkbook (swwh-4ka9) & CA OAG",
        },
        {
            "id": "fd-wave19-fac-housing-transit-post-audit-grants",
            "module": "nonprofit_990",
            "kicker": "Wave 19 · GSA FAC Housing, Veterans & Transit Single Audits × USASpending",
            "stat_display": "$1.13M HACLB + $9.3M HOME · $939K Adjoin -> $10.36M VA · $359K YoloTD -> $9.77M FTA",
            "title": "GSA FAC Housing & Transit Audits: Long Beach HACLB ($1.13M Likely QC & $9.3M HOME Falsified-Doc Litigation), Adjoin ($939K -> $10.36M VA Award), YoloTD ($359K -> $9.77M FTA), Vermont Seniors, Opening Doors & Wilshire House",
            "summary": (
                "Cross-matching live GSA FAC FY2024–FY2025 Single Audits (11 reports) against USASpending.gov prime awards "
                "surfaced 6 unreported California housing, veterans, and transit audit findings (0 criminal allegations): "
                "(1) Housing Authority of the City of Long Beach (FY25 Crowe LLP, $346.53M SEFA) logged repeat Material "
                "Weaknesses: 1,363 of 7,226 (18.86%) late Section 8 HCV re-examinations ($29,566 known / $1,128,681 likely QC; "
                "City disputes equating projection with actual overpayments) and 18 HOME loans ($9.3M, $0 QC) under multi-year "
                "HUD-coordinated litigation after City staff identified developer documents that 'appeared to be inaccurate or "
                "falsified'; (2) San Diego veterans grantee Adjoin drew $939,294 in exact known VA SSVF questioned costs "
                "(unremediated until Nov. 2025; disputed by Adjoin) yet received a brand-new $10,357,322 VA SSVF grant "
                "(2022-CA-019-26, Oct. 1, 2025) six weeks after audit acceptance; (3) Sacramento's Opening Doors had $14,112 "
                "exact known QC strictly separated from $553,607 nonstatistical projection of missing wage-rate approval forms "
                "(documentation failure, not proven overpayments) plus FY25 reporting Material Weakness and an $811,983 post-audit "
                "HUD CoC grant; (4) Yolo County Transportation District drew $358,691 known FTA overclaims (separate from $546,636 "
                "stripped post-period claims & $1.11M prior SEFA adjustment) and a May 21, 2025 U.S. DOT OIG priority referral "
                "for missing bid/debarment checks, followed by 9 Section 5307 formula grants ($9,773,842); (5) Vermont Seniors "
                "left a $610,030 HUD replacement-reserve shortfall unfunded for 5 consecutive years (FY21–FY25, counted once); "
                "and (6) Wilshire House's $642,483 late HUD residual-receipts deposit was cured June 9, 2025 (Resolved, NOT "
                "missing funds). Strictly non-additive."
            ),
            "ethics_tag": "Strictly Non-Additive · Live GSA FAC Bulk Tables, USASpending API & DOT OIG Verified",
            "source_url": "https://app.fac.gov/dissemination/summary/2025-09-GSAFAC-0000422141",
            "source_label": "GSA Federal Audit Clearinghouse (FAC), USASpending.gov API & U.S. DOT OIG",
        },
    ]
    _assert_hygiene_clean(discoveries, "wave19_headline_discoveries")
    return discoveries


def build_wave19_cases() -> list[dict[str, Any]]:
    """Build 12 skeptic-verified Wave 19 audited cases (strictly improper_payments or unverified_spending)."""
    cases: list[dict[str, Any]] = [
        # 1. North Hollywood 10999 Riverside Dr 98.4%-LD Vanished Hospice Pair
        {
            "id": "w19-north-hollywood-10999-riverside-vanished-hospice-pair-2022-2026",
            "title": "North Hollywood 10999 Riverside Dr Vanished Hospice Pair (Provider Link B51601 & Trustbridge A11551): $11.55M FY24, 371 Live Discharges vs. 6 Deaths (98.4%) & Q4 2026 Disappearance",
            "short_title": "10999 Riverside Dr Vanished Hospice Pair ($11.55M / 98.4% LD)",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Uncharged CMS Hospice Statistical Outlier & Enrollment Disappearance (0 OIG Exclusions)",
            "agency": "CMS Medicare Hospice — Provider Link Hospice (B51601) & Trustbridge Hospice Care LLC (A11551)",
            "amount_low_usd": 11549077,
            "amount_high_usd": 17550981,
            "amount_display": "$11.55M FY24 · $17.55M FY22–24",
            "amount_basis": (
                "Low bound = FY 2024 CMS Medicare Hospice payments ($7,568,408 B51601 + $3,980,669 A11551 = $11,549,077); "
                "High bound = cumulative FY 2022–2024 payments ($9,402,698 + $8,148,283 = $17,550,981)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2022–2026",
            "era": "2018–2026",
            "region": "Los Angeles County (North Hollywood)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive uncharged CMS statistical anomaly (0 criminal charges, 0 HHS OIG LEIE exclusions). "
                "Disappearance from Q4 2026 active CMS enrollments may reflect voluntary closure, revocation, or ownership "
                "transfer. ENTITY DISTINCTION: North Hollywood's Trustbridge Hospice Care LLC (CCN A11551) is completely "
                "unrelated to the Florida nonprofit Trustbridge / Empath Health."
            ),
            "summary": (
                "At a single North Hollywood office building (10999 Riverside Dr), two Medicare-certified hospices — "
                "Provider Link Hospice and Palliative Care Inc (CCN B51601, STE 210) and Trustbridge Hospice Care LLC "
                "(CCN A11551, STE 102; strictly distinct from the unrelated Florida nonprofit Trustbridge / Empath Health) — "
                "collected $11,549,077 in FY 2024 ($17,550,981 FY 2022–2024) before both vanished from Q4 2026 active CMS "
                "Hospice Enrollments with 0 HHS OIG LEIE exclusions and 0 criminal charges. Provider Link surged +312.6% YoY "
                "to $7,568,408 FY24 (180 beneficiaries, 35,797 days, 198.9-day ALOS, 6.90 nursing min/day) with a 98.86% "
                "live-discharge rate (261 live discharges vs. 3 deaths), 98.7% nursing-visit gaps, and HCI 5.0/10. Trustbridge "
                "collected $3,980,669 FY24 (118 beneficiaries, 19,378 days) with a 97.35% live-discharge rate (110 live "
                "discharges vs. 3 deaths), 70.9% late live discharges, HCI 7.0/10, and a separate CMS FY 2024 Non-Compliant "
                "APU listing. Combined: 371 of 377 patients discharged alive (98.41% vs. 40.7% CA median; 6 total deaths)."
            ),
            "where_money_went": [
                {
                    "entity": "Provider Link Hospice and Palliative Care Inc (CCN B51601, STE 210)",
                    "role": "Medicare Hospice (Inactive in Q4 2026; 0 OIG LEIE Exclusions)",
                    "amount_note": "$7,568,408 FY24 ($9,402,698 FY22–24); 261 live discharges vs. 3 deaths (98.86%); 98.7% nursing gaps; HCI 5.0/10.",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "Trustbridge Hospice Care LLC (CCN A11551, STE 102 — North Hollywood, NOT Florida Trustbridge)",
                    "role": "Medicare Hospice (Inactive in Q4 2026; CMS FY24 APU Non-Compliant)",
                    "amount_note": "$3,980,669 FY24 ($8,148,283 FY22–24); 110 live discharges vs. 3 deaths (97.35%); 70.9% late LD; 0 OIG exclusions.",
                    "entity_type": "Healthcare Provider",
                },
            ],
            "oversight_findings": [
                "Live CMS Hospice Utilization (FY22–24) and Care Compare HCI (Nov. 2026) verified 371 live discharges vs. 6 total deaths (98.41%).",
                "CMS Q4 2026 Hospice Enrollments confirmed both CCNs are absent (active_q4_2026_count = 0); CMS FY24 APU list flagged A11551.",
                "Live HHS OIG LEIE check confirmed 0 exclusions as of Dec. 26, 2026; zero prior press or DOJ coverage.",
            ],
            "agency_response": "No public enforcement action or OIG LEIE exclusion as of Dec. 26, 2026; warrants retrospective CMS medical-record audit.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "CMS Medicare Post-Acute Care and Hospice Utilization (FY 2024 API)",
                    "url": "https://data.cms.gov/data-api/v1/dataset/a188cf07-b76b-4353-a75c-8fc48bb79655/data",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-26",
                },
                {
                    "title": "CMS Care Compare Hospice Care Index (Dataset 252m-zfp9, Nov. 2026)",
                    "url": "https://data.cms.gov/provider-data/dataset/252m-zfp9",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-11-01",
                },
            ],
        },
        # 2. John H. Gevorgyan 3-CCN HHA Outlier-Cap & Migration Chain
        {
            "id": "w19-gevorgyan-3ccn-hha-outlier-cap-migration-chain-2022-2024",
            "title": "John H. Gevorgyan 3-CCN Home Health Network (On Call 559635, Elevate 753116 & Ares 559412): $20.98M CY24 ($49.18M CY22–24) & 9.7%–10.1% Statutory Outlier-Cap Saturation",
            "short_title": "Gevorgyan 3-CCN HHA Outlier-Cap Chain ($49.18M CY22–24)",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Uncharged CMS Home Health Shared-Owner Statistical Anomaly (0 Charges / 0 OIG Exclusions)",
            "agency": "CMS Medicare Home Health — On Call Home Care (559635), Elevate Home Health (753116) & Ares Home Health (559412)",
            "amount_low_usd": 20976651,
            "amount_high_usd": 49184411,
            "amount_display": "$20.98M CY24 · $49.18M CY22–24",
            "amount_basis": (
                "Low bound = CY 2024 combined Medicare HHA payments ($20,976,651); High bound = live-verified CY 2022–2024 "
                "cumulative sum ($18,072,956 + $8,451,103 + $22,660,352 = $49,184,411 [$49.18M])."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2022–2024",
            "era": "2018–2026",
            "region": "Los Angeles County (Van Nuys & Panorama City)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive uncharged CMS statistical anomaly / audit target only (0 criminal charges, "
                "0 DOJ FCA actions, 0 HHS OIG LEIE exclusions; two LEIE surname hits for Gevorgyan are unrelated individuals). "
                "High outlier payments and cross-CCN shifts require clinical chart audit to assess medical necessity."
            ),
            "summary": (
                "Live CMS Q4 2026 PECOS ownership data linked to CY 2022–2024 Home Health Utilization show single individual "
                "owner John H. Gevorgyan (CMS Owner Associate ID 0547653560) indirectly owns 100% of three active San Fernando "
                "Valley HHAs via three holding companies (On Call Group Inc, Elevate Medical Management, Ares Healthcare Group "
                "Inc) that collectively received $20,976,651 in CY 2024 and $49,184,411 ($49.18M) across CY 2022–2024. All three "
                "CCNs simultaneously sit at Medicare's statutory 10% HHA outlier payment ceiling (10.10%, 9.74%, and 9.81% — "
                "totaling $2,080,595 in CY 2024 outlier payments vs. the $24,451 CA HHA median), including California's #1 "
                "(559635 On Call Home Care, $1,003,367 outlier) and #3 (753116 Elevate Home Health, $823,453 outlier) agencies. "
                "Across CY 2022–2024, volume shifted sharply across the owner's CCNs: Ares (14412 Friar St STE 202) fell from "
                "$10.35M (2022) to $2.59M (2024), while On Call one floor below (STE 102) surged from $444K (2022) to $9.94M "
                "(2024) and newly billing Elevate (14547 Titus St STE 110A) jumped from $0 (2023) to $8.45M (2024). Framed "
                "strictly as an uncharged statistical anomaly (0 criminal charges, 0 OIG LEIE exclusions)."
            ),
            "where_money_went": [
                {
                    "entity": "On Call Home Care Inc (CCN 559635, Van Nuys)",
                    "role": "Medicare HHA (100% Indirectly Owned by John H. Gevorgyan; Active Q4 2026)",
                    "amount_note": "$9,938,009 CY24 ($18,072,956 CY22–24); $1,003,367 outlier (10.10%, CA #1); 660 benes / 4,333 episodes; 0 OIG exclusions.",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "Elevate Home Health Inc (CCN 753116, Panorama City)",
                    "role": "Medicare HHA (100% Indirectly Owned by John H. Gevorgyan; Active Q4 2026)",
                    "amount_note": "$8,451,103 CY24 ($0 CY22–23); $823,453 outlier (9.74%, CA #3); 659 benes / 3,498 episodes; 0 OIG exclusions.",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "Ares Home Health Inc (CCN 559412, Van Nuys)",
                    "role": "Medicare HHA (100% Indirectly Owned by John H. Gevorgyan; Active Q4 2026)",
                    "amount_note": "$2,587,539 CY24 ($22,660,352 CY22–24, down from $10.35M CY22); $253,775 outlier (9.81%); 0 OIG exclusions.",
                    "entity_type": "Healthcare Provider",
                },
            ],
            "oversight_findings": [
                "Live CMS HHA Utilization APIs (CY22–24) verified exact 3-year sum of $49,184,411 ($49.18M) and $2,080,595 CY24 outlier payments.",
                "Live CMS Q4 2026 PECOS HHA All Owners confirmed common owner John H. Gevorgyan (OID 0547653560) across all 3 CCNs.",
                "Live HHS OIG LEIE check confirmed 0 exclusions for John H. Gevorgyan or the 3 agencies; zero prior press coverage.",
            ],
            "agency_response": "No charges, DOJ actions, or OIG LEIE exclusions as of Dec. 26, 2026; statistical utilization-review target only.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "CMS Medicare Home Health Agency Utilization (CY 2024 API)",
                    "url": "https://data.cms.gov/data-api/v1/dataset/7013adbd-3cf9-4a64-a61f-d7d65a0eaa97/data",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-26",
                },
                {
                    "title": "CMS PECOS Home Health Agency All Owners (Q4 2026 API)",
                    "url": "https://data.cms.gov/data-api/v1/dataset/87e65a9e-3695-4b48-bd5c-4d5f4dfc7f08/data",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-26",
                },
            ],
        },
        # 3. 3800 W Burbank Blvd 4-HHA Shared-Address Cluster
        {
            "id": "w19-burbank-3800-w-burbank-4hha-cluster-2022-2024",
            "title": "3800 W Burbank Blvd 4-HHA Shared-Address Cluster (GMM, M.A., Vida & MMA): CA's #1 & #2 Episodes-per-Beneficiary HHAs (8.17 & 8.12 Ep/Bene), $11.82M CY24 & All Four at 9.6%–10.1% Outlier Cap",
            "short_title": "3800 W Burbank Blvd 4-HHA Cluster ($11.82M CY24)",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Uncharged CMS Home Health Shared-Address Statistical Outlier (0 Charges / 0 OIG Exclusions)",
            "agency": "CMS Medicare Home Health — GMM (757029), M.A. (559156), Vida (059577) & MMA (559039)",
            "amount_low_usd": 11823058,
            "amount_high_usd": 26332855,
            "amount_display": "$11.82M CY24 · $26.33M CY22–24",
            "amount_basis": (
                "Low bound = CY 2024 combined Medicare HHA payments across 4 active suites at 3800 W Burbank Blvd ($11,823,058); "
                "High bound = cumulative CY 2022–2024 payments ($26,332,855)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2022–2024",
            "era": "2018–2026",
            "region": "Los Angeles County (Burbank)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive uncharged CMS statistical anomaly / audit target only (0 criminal charges, "
                "0 OIG LEIE exclusions). All four agencies list distinct 100% individual owners in PECOS Q4 2026; "
                "shared medical-office buildings and high episode counts require clinical chart audit."
            ),
            "summary": (
                "A single Burbank office building at 3800 W Burbank Blvd (Suites 100, 101, 103, and 105) houses four active, "
                "separately owned Medicare Home Health Agencies that billed $11,823,058 in CY 2024 ($26,332,855 CY 2022–2024) "
                "across 750 beneficiaries and 5,660 episodes (7.55 weighted episodes/beneficiary = 2.02× the 3.73 CA HHA median). "
                "The building houses both California's #1 (757029 GMM Home Health Care Inc, STE 103: 8.17 ep/bene, $4.87M CY24, "
                "up from $0 CY22) and #2 (559156 M.A. Home Health Services Inc, STE 100: 8.12 ep/bene, $3.28M CY24) highest "
                "episodes-per-beneficiary HHAs among >=$3M agencies statewide, alongside 059577 Vida Home Health (STE 101: "
                "6.65 ep/b, $2.03M) and 559039 MMA Home Health (STE 105: 6.19 ep/b, $1.64M). All four simultaneously hit "
                "Medicare's ~10% outlier cap (9.59%–10.12%; $1,156,071 combined CY24 outlier) with 0 OIG LEIE exclusions."
            ),
            "where_money_went": [
                {
                    "entity": "GMM Home Health Care Inc (CCN 757029, STE 103) & M.A. Home Health Services Inc (CCN 559156, STE 100)",
                    "role": "CA #1 & #2 Episodes-per-Beneficiary HHAs (Distinct PECOS Owners; Active Q4 2026)",
                    "amount_note": "GMM $4.87M CY24 (8.17 ep/b, 9.74% outlier); M.A. $3.28M CY24 (8.12 ep/b, 9.59% outlier); 0 OIG exclusions.",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "Vida Home Health Services Inc (CCN 059577, STE 101) & MMA Home Health Care Inc (CCN 559039, STE 105)",
                    "role": "Co-Located Active Burbank HHAs (Distinct PECOS Owners; Active Q4 2026)",
                    "amount_note": "Vida $2.03M CY24 (6.65 ep/b, 10.12% outlier); MMA $1.64M CY24 (6.19 ep/b, 9.86% outlier); 0 OIG exclusions.",
                    "entity_type": "Healthcare Provider",
                },
            ],
            "oversight_findings": [
                "Live CMS HHA Utilization APIs (CY22–24) verified all 4 suites, 7.55 weighted ep/bene, and $1,156,071 CY24 outlier payments.",
                "Live PECOS Q4 2026 confirmed distinct 100% individual owners and Active status across all 4 CCNs; 0 OIG LEIE exclusions.",
            ],
            "agency_response": "No charges or OIG LEIE exclusions as of Dec. 26, 2026; statistical utilization-review target only.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "CMS Medicare Home Health Agency Utilization (CY 2024 API)",
                    "url": "https://data.cms.gov/data-api/v1/dataset/7013adbd-3cf9-4a64-a61f-d7d65a0eaa97/data",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-26",
                },
                {
                    "title": "CMS PECOS Home Health Agency Enrollments (Q4 2026 API)",
                    "url": "https://data.cms.gov/data-api/v1/dataset/bd36db5c-c05d-4f37-8ab6-e69fd0fcd21c/data",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-26",
                },
            ],
        },
        # 4. Tarzana 19634 Ventura Blvd, Glendale/Burbank & Garden Grove Active 94%-97%-LD Hospice Clusters
        {
            "id": "w19-active-hospice-94-97pct-ld-clusters-tarzana-glendale-oc-2022-2026",
            "title": "Active Q4 2026 Hospice 94%–97% Live-Discharge Clusters (Tarzana 19634 Ventura Blvd, Glendale/Burbank & Garden Grove): $16.67M FY24 Across 8 Active CCNs",
            "short_title": "Tarzana, Glendale & Garden Grove Active Hospices ($16.67M FY24)",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Uncharged CMS Active Hospice Statistical Outliers (0 Charges / 0 OIG Exclusions)",
            "agency": "CMS Medicare Hospice — 8 Active Q4 2026 Hospices in Tarzana, Glendale/Burbank & Garden Grove",
            "amount_low_usd": 16671327,
            "amount_high_usd": 24059706,
            "amount_display": "$16.67M FY24 · $24.06M FY22–24",
            "amount_basis": (
                "Low bound = combined FY 2024 Medicare Hospice payments across 8 active Q4 2026 CCNs ($7,718,431 Tarzana + "
                "$4,491,037 Glendale/Burbank + $4,461,859 Garden Grove = $16,671,327); High bound = FY 2022–2024 cumulative ($24,059,706)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2022–2026",
            "era": "2018–2026",
            "region": "Southern California (Los Angeles County & Orange County)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive uncharged CMS statistical anomalies across 8 active Q4 2026 hospices (0 criminal charges, "
                "0 OIG LEIE exclusions). Note: Tarzana co-tenant Diamond Key Hospice (B31573) holds HCI 10.0/10 (57.7% LD) "
                "while the other three suites at 19634 Ventura Blvd post 90.7%–95.1% live-discharge rates."
            ),
            "summary": (
                "Live CMS FY 2022–2024 Hospice Utilization and Nov. 2026 Care Compare HCI cross-matching flagged 8 still-active "
                "Q4 2026 hospices across three Southern California clusters billing $16,671,327 in FY 2024 ($24,059,706 FY22–24) "
                "with 0 OIG LEIE exclusions and 0 criminal charges: (1) Tarzana 19634 Ventura Blvd (4 active suites, $7.72M FY24, "
                "+917% YoY): Pro-Choice Hospice (B31659, $3.57M, 95.10% LD [136/143], 73.5% late LD, 90.9% nursing gaps, HCI 5.0), "
                "Oak Hospice (B41682, 95.0% LD), Bright Universe (B31614, 90.67% LD), and Diamond Key (B31573, $2.33M, HCI 10.0/10); "
                "(2) Glendale/Burbank ($4.49M FY24, +361% YoY, 95.02% combined LD): HP Hospice Care (B31676, $2.41M, 94.97% LD, "
                "owner Liana Enfiajyan also holds PECOS ownership in Glendale HHA 757581 A&E Home Health) and Dew Senior Health "
                "(B31737, $2.08M, 95.12% LD, 85.2% nursing gaps, HCI 4.0/10); and (3) Orange County Garden Grove ($4.46M FY24, "
                "94.54% combined LD): Warm Care Hospice (A01692, $2.60M, 96.77% LD [60 live discharges vs. 2 deaths], CA #1 active "
                ">=$1.5M, 188.8-day ALOS, HCI 6.0) and Compassionate Health Hospice (921526, $1.86M, 93.39% LD, 90.4% nursing gaps, HCI 5.0)."
            ),
            "where_money_went": [
                {
                    "entity": "19634 Ventura Blvd 4-Hospice Cluster (Pro-Choice B31659, Diamond Key B31573, Bright Universe B31614, Oak B41682)",
                    "role": "Active Q4 2026 Tarzana Hospices (0 OIG LEIE Exclusions)",
                    "amount_note": "$7,718,431 FY24 (+917% YoY); Pro-Choice 95.1% LD / HCI 5.0; Diamond Key holds HCI 10.0/10.",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "HP Hospice Care (B31676, Glendale) & Dew Senior Health (B31737, Burbank)",
                    "role": "Active Q4 2026 LA County Hospices (0 OIG LEIE Exclusions)",
                    "amount_note": "$4,491,037 FY24 (267 LD vs 14 deaths = 95.0%); Dew Senior HCI 4.0/10; HP owner cross-owns HHA 757581.",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "Warm Care Hospice (A01692) & Compassionate Health Hospice (921526, Garden Grove)",
                    "role": "Active Q4 2026 Orange County Hospices (0 OIG LEIE Exclusions)",
                    "amount_note": "$4,461,859 FY24 (173 LD vs 10 deaths = 94.5%); Warm Care 96.77% LD (60/62, CA #1 active >=$1.5M).",
                    "entity_type": "Healthcare Provider",
                },
            ],
            "oversight_findings": [
                "Live CMS Hospice Utilization (FY22–24) and Care Compare HCI (252m-zfp9) verified all 8 CCNs and active Q4 2026 status.",
                "Live HHS OIG LEIE confirmed 0 exclusions across all 8 agencies and their PECOS owners; zero prior press coverage.",
            ],
            "agency_response": "No charges or OIG LEIE exclusions as of Dec. 26, 2026; warrants CMS quality and utilization review.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "CMS Medicare Post-Acute Care and Hospice Utilization (FY 2024 API)",
                    "url": "https://data.cms.gov/data-api/v1/dataset/a188cf07-b76b-4353-a75c-8fc48bb79655/data",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-26",
                },
                {
                    "title": "CMS Care Compare Hospice Care Index (Dataset 252m-zfp9, Nov. 2026)",
                    "url": "https://data.cms.gov/provider-data/dataset/252m-zfp9",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-11-01",
                },
            ],
        },
        # 5. Alzheimer's Services of the East Bay (94-3081330, sworn PayPal payroll diversion)
        {
            "id": "w19-alzheimers-services-east-bay-paypal-payroll-diversion-2021-2023",
            "title": "Alzheimer's Services of the East Bay (Berkeley, 63.1% Gov-Funded): Sworn Form 990 Disclosure of 9-Month Payroll-to-PayPal Diversion to Accountant's Home Address Prior to Closure",
            "short_title": "Alzheimer's Services of the East Bay (Sworn PayPal Diversion)",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "improper_payments",
            "severity_label": "Sworn 2023 IRS Form 990 Part VI Line 5 Material Asset Diversion",
            "agency": "Alzheimer's Services of the East Bay / ASEB (EIN 94-3081330, Berkeley, CA)",
            "amount_low_usd": 713293,
            "amount_high_usd": 713293,
            "amount_display": "$713,293 TY21 gov grants (loss undisclosed)",
            "amount_basis": (
                "Sworn TY 2021 (FYE 2022-06-30) GovernmentGrantsAmt of $713,293 (63.1% of $1,129,816 revenue; $0 direct "
                "USASpending federal prime awards — state/county/local public funding). Exact stolen PayPal dollar amount "
                "was omitted from Schedule O ('Ongoing investigation')."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2021–2024",
            "era": "2018–2026",
            "region": "Bay Area (Alameda County — Berkeley)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly single-filing primary-record figure ($713,293 TY21 GovernmentGrantsAmt); exact diverted dollar "
                "loss is omitted from Schedule O. Quotes ASEB's own sworn Form 990 verbatim without naming any uncharged individual."
            ),
            "summary": (
                "In its May 15, 2023 TY 2021 IRS Form 990 XML filing (202301359349318365_public.xml in 2023_TEOS_XML_05A.zip), "
                "Berkeley dementia adult day care nonprofit Alzheimer's Services of the East Bay (EIN 94-3081330; $713,293 "
                "state/county/local GovernmentGrantsAmt = 63.1% of $1,129,816 revenue; -$112,322 year-end net assets; $0 "
                "USASpending direct federal prime awards) checked MaterialDiversionOrMisuseInd=true and disclosed verbatim in "
                "Schedule O Part VI Line 5: 'PayPal was used to transfer funds out of ASEB Payroll Account on or around each "
                "payroll date. These transactions occurred regularly from on or around July 2021 until Accountant's departure "
                "from the organization in March 2022... sent from ASEB Payroll Account to a PayPal account that is not "
                "identifiable through PayPal... set up to go to the Accountant's home address. Board discussions/resolutions: "
                "Ongoing investigation.' Exact stolen dollar loss was omitted. Local press later covered ASEB's Dec. 2024 "
                "closure citing general funding pressures, but zero outlets reported the sworn Form 990 payroll diversion."
            ),
            "where_money_went": [
                {
                    "entity": "Former Accountant (unnamed in sworn Form 990 Schedule O; departed March 2022)",
                    "role": "Former Organizational Accountant",
                    "amount_note": "Sworn Schedule O discloses regular payroll-date PayPal transfers (Jul 2021–Mar 2022) to an unidentifiable PayPal account set up to the accountant's home address (exact loss omitted).",
                    "entity_type": "Former Nonprofit Employee",
                }
            ],
            "oversight_findings": [
                "Raw IRS XML 202301359349318365_public.xml (2023_TEOS_XML_05A.zip) independently verified MaterialDiversionOrMisuseInd=true and verbatim Schedule O.",
                "ProPublica Nonprofit Explorer corroborated TY21 GovernmentGrantsAmt ($713,293) and -$112,322 net assets; zero prior press on the diversion.",
            ],
            "agency_response": "Schedule O reported 'Ongoing investigation' following the accountant's March 2022 departure; ASEB subsequently closed in Dec. 2024.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "IRS 2023 TEOS Form 990 XML Batch 05A — ASEB (Object 202301359349318365)",
                    "url": "https://apps.irs.gov/pub/epostcard/990/xml/2023/2023_TEOS_XML_05A.zip",
                    "publisher": "Internal Revenue Service (TEOS)",
                    "date": "2023-05-15",
                },
                {
                    "title": "ProPublica Nonprofit Explorer — Alzheimer's Services of the East Bay (EIN 94-3081330)",
                    "url": "https://projects.propublica.org/nonprofits/organizations/943081330",
                    "publisher": "ProPublica",
                    "date": "2023-05-15",
                },
            ],
        },
        # 6. Human BioMolecular Research Institute ($1.28M loans = 90.4% net assets) + Burbank Housing (DefaultInd=1)
        {
            "id": "w19-hbri-insider-loans-90pct-net-assets-and-burbank-housing-default-2022-2025",
            "title": "2023 IRS 990 Schedule L Insider Loans: Human BioMolecular Research Institute ($1.28M = 90.4% of Net Assets to President & ChemRegen) & Burbank Housing Development Corp. ($128K DefaultInd=1 Officer Loan)",
            "short_title": "HBRI ($1.28M Insider Loans) & Burbank Housing ($128K Default)",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Sworn 2023 IRS Form 990 Schedule L Part II Insider Loan Concentration & Default",
            "agency": "Human BioMolecular Research Institute (EIN 91-1875177, San Diego) & Burbank Housing Development Corp. (EIN 94-2837785, Santa Rosa)",
            "amount_low_usd": 128288,
            "amount_high_usd": 1276376,
            "amount_display": "$1.28M HBRI (90.4% Net Assets) · $128K Burbank Default",
            "amount_basis": (
                "Strictly non-additive single-filing Schedule L Part II loan balances: $1,276,376 at HBRI ($940,415 to "
                "President John Cashman + $335,961 to ChemRegen Inc. = 90.4% of $1,411,655 net assets) and $128,288 "
                "DefaultInd=1 loan at Burbank Housing (separate from $35,637,007 Burbank gov grants & $1.87M HBRI NIH grant)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2022–2025",
            "era": "2018–2026",
            "region": "San Diego County & Sonoma County",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive governance disclosures (MaterialDiversionOrMisuseInd=false/0 on both). HBRI loans "
                "reported DefaultInd=false with board approval, written agreements, and deferred-compensation security on "
                "Cashman's note; Burbank Housing's DefaultInd=1 officer loan was board-approved with written agreement "
                "(post-TY22 repayment/cure status unverified from TY22 XML alone)."
            ),
            "summary": (
                "Raw 2023 IRS TEOS Form 990 XML parsing surfaced two previously unreported California insider-loan disclosures: "
                "(1) San Diego's 94.5%-government-funded Human BioMolecular Research Institute (EIN 91-1875177; $608,341 TY22 "
                "gov grants; $1,865,800 direct HHS/NIH U01NS112108; xml 202313179349308171) carried $1,276,376 in Schedule L "
                "Part II loans FROM the institute to President John Cashman ($940,415 balance on a $912,000 note past its Feb. "
                "28, 2022 maturity, secured by deferred compensation) and his 50%-owned for-profit startup ChemRegen Inc. "
                "($335,961 seed loan) — equal to 90.4% of $1,411,655 net assets and 198.3% of annual revenue (both DefaultInd=false, "
                "board-approved, written agreements). ProPublica API v2 corroborates HBRI's revenue subsequently collapsed to "
                "$108,065 (FY24) and $8,820 (FY25) with unaudited statements and persisting Schedule L flags; and (2) Santa Rosa's "
                "Burbank Housing Development Corporation (EIN 94-2837785; $35,637,007 TY22 gov grants; xml 202303199349300430) "
                "disclosed a board-approved $125,000 loan FROM the org to officer Ben Wickham with a $128,288 balance in default "
                "(DefaultInd=1; subsequent post-TY22 cure status unverified from TY22 XML alone)."
            ),
            "where_money_went": [
                {
                    "entity": "John Cashman (HBRI President) & ChemRegen Inc. (50%-Owned Startup)",
                    "role": "Schedule L Part II Insider Borrowers (DefaultInd=false; Board-Approved)",
                    "amount_note": "$940,415 personal note (past Feb. 2022 maturity, secured by deferred comp) + $335,961 ChemRegen = $1,276,376 (90.4% of net assets).",
                    "entity_type": "Nonprofit Officer & Related Startup",
                },
                {
                    "entity": "Ben Wickham (Officer, Burbank Housing Development Corp.)",
                    "role": "Schedule L Part II Insider Borrower (DefaultInd=1 in TY22; Board-Approved)",
                    "amount_note": "$128,288 defaulted balance ($125,000 original principal) on TY22 Form 990; post-TY22 cure status unverified from TY22 XML.",
                    "entity_type": "Nonprofit Officer",
                },
            ],
            "oversight_findings": [
                "Raw IRS XMLs 202313179349308171 (HBRI) and 202303199349300430 (Burbank Housing) verified every Schedule L field.",
                "ProPublica API v2 confirmed HBRI's FY25 revenue collapsed to $8,820 with unaudited financials; zero prior press on either loan.",
            ],
            "agency_response": "Framed strictly as taxpayer-stewardship and nonprofit governance concentration disclosures based on sworn Form 990 filings.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "IRS 2023 TEOS Form 990 XML Batch 11A — HBRI & Burbank Housing",
                    "url": "https://apps.irs.gov/pub/epostcard/990/xml/2023/2023_TEOS_XML_11A.zip",
                    "publisher": "Internal Revenue Service (TEOS)",
                    "date": "2023-11-15",
                },
                {
                    "title": "ProPublica Nonprofit Explorer — HBRI (EIN 91-1875177)",
                    "url": "https://projects.propublica.org/nonprofits/organizations/911875177",
                    "publisher": "ProPublica",
                    "date": "2025-06-30",
                },
            ],
        },
        # 7. Caritas, Health Access for All & St. Anthony Disclosed Schedule L Related-Party Clusters
        {
            "id": "w19-caritas-health-access-st-anthony-schedule-l-clusters-2021-2023",
            "title": "2023 IRS 990 Lawful Disclosed Schedule L Related-Party Clusters: Caritas Corp. ($1.85M), Health Access for All ($1.82M Clinic Leases) & St. Anthony Medical Centers ($1.17M)",
            "short_title": "Caritas, Health Access & St. Anthony Schedule L Clusters",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Lawful Disclosed IRS Form 990 Schedule L Part IV Governance Watchpoints (0 Diversions)",
            "agency": "The Caritas Corporation (33-0694603), Health Access for All (46-2972741) & St. Anthony Medical Centers (95-4764981)",
            "amount_low_usd": 1169585,
            "amount_high_usd": 1847458,
            "amount_display": "$1.85M Caritas · $1.82M Health Access · $1.17M St. Anthony",
            "amount_basis": (
                "Strictly non-additive single-filing Schedule L Part IV business-transaction totals: $1,847,458 (Caritas TY22), "
                "$1,824,702 (Health Access for All TY22), and $1,169,585 (St. Anthony TY21) — never summed across entities."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2021–2023",
            "era": "2018–2026",
            "region": "Southern California (Orange County & Los Angeles County)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "CRITICAL LAWFUL SCHEDULE L CAVEAT: All three are lawfully disclosed Schedule L Part IV related-party "
                "contracts (MaterialDiversionOrMisuseInd=0 on all three), NOT illegal self-dealing. Caritas CEO/VP Finance "
                "take $0 direct Form 990 salary & -$11.17M negative net assets reflect non-cash real-estate depreciation on "
                "$201M bond-financed mobile home parks; Health Access for All has clean FY22–FY25 Single Audits (0 findings); "
                "St. Anthony CEO & spouse also loaned $325,380 ($325K) TO the clinic."
            ),
            "summary": (
                "Raw 2023 IRS TEOS Form 990 XML mining identified three previously unreported, lawfully disclosed Schedule L "
                "Part IV related-party concentration watchpoints (all MaterialDiversionOrMisuseInd=0; NOT illegal self-dealing): "
                "(1) Irvine affordable housing nonprofit The Caritas Corporation (EIN 33-0694603; $1.44M gov grants) disclosed "
                "$1,847,458 across 6 insider-owned firms (incl. $837.5K accounting/management + $127.7K rent to Redwitz Inc. "
                "and $776.8K property management to board member Bob Thiergartner's Birtcher Anderson) — with essential context "
                "that CEO Robert R. Redwitz and VP Finance Jennifer E. Riva take $0 direct Form 990 salary, 6 of 7 voting "
                "board members are independent, statements are independently audited, and its -$11.17M net assets reflect "
                "non-cash real-estate depreciation on $201M in bond-financed mobile home parks rather than cash insolvency; "
                "(2) LA FQHC Health Access for All Inc. / Angeles Community Health Center (EIN 46-2972741; $3.33M gov grants; "
                "$3.27M HRSA) disclosed $1,824,702 in clinic leases to 4 CEO/Dental-Director-owned LLCs plus a $41,412 loan "
                "(DefaultInd=0) to Peyman Banooni Medical Group — with clean FY2022–FY2025 Single Audits showing ZERO findings; "
                "and (3) LA clinic St. Anthony Medical Centers (EIN 95-4764981; $2.39M gov grants; $6.16M HRSA) disclosed "
                "$1,169,585 (17.4% of revenue) to CEO-owned rental entities ($873.8K) and CEO's spouse ($295.8K dental), while "
                "its CEO & spouse also provided $325,380 ($325K) in working-capital loans TO the clinic."
            ),
            "where_money_went": [
                {
                    "entity": "Redwitz Inc., The GDR Group & Birtcher Anderson (Caritas Corp. Schedule L Part IV)",
                    "role": "Lawfully Disclosed Accounting/Management & Property-Management Vendors",
                    "amount_note": "$1,847,458 total TY22 (CEO/VP Finance take $0 Form 990 salary; 6/7 independent board; audited).",
                    "entity_type": "Related-Party Vendors (Disclosed)",
                },
                {
                    "entity": "4 CEO/Dental-Director Clinic Property LLCs (Health Access for All Schedule L Part IV)",
                    "role": "Lawfully Disclosed FQHC Clinic Landlords",
                    "amount_note": "$1,824,702 TY22 rent + $41,412 operating loan (DefaultInd=0); clean FY22–FY25 Single Audits (0 findings).",
                    "entity_type": "Related-Party Landlords (Disclosed)",
                },
                {
                    "entity": "GAF Management LLP, St Paul Management & Dr. Gihan Anthony DDS (St. Anthony Schedule L)",
                    "role": "Lawfully Disclosed Clinic Landlords & Dental Provider",
                    "amount_note": "$1,169,585 TY21 (17.4% revenue); CEO & spouse also loaned $325,380 ($325K) TO the clinic.",
                    "entity_type": "Related-Party Vendors (Disclosed)",
                },
            ],
            "oversight_findings": [
                "Raw 2023 IRS XMLs (202313199349308866, 202323199349326237, 202341179349300234) verified all Schedule L figures.",
                "FAC/Philanthropy confirmed Health Access for All had 0 Single Audit findings across FY2022–FY2025.",
            ],
            "agency_response": "All transactions are lawfully disclosed on IRS Schedule L; framed strictly as fair-market-value governance watchpoints.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "IRS 2023 TEOS Form 990 XML Batch 11A — Caritas & Health Access for All",
                    "url": "https://apps.irs.gov/pub/epostcard/990/xml/2023/2023_TEOS_XML_11A.zip",
                    "publisher": "Internal Revenue Service (TEOS)",
                    "date": "2023-11-15",
                },
                {
                    "title": "IRS 2023 TEOS Form 990 XML Batch 05A — St. Anthony Medical Centers",
                    "url": "https://apps.irs.gov/pub/epostcard/990/xml/2023/2023_TEOS_XML_05A.zip",
                    "publisher": "Internal Revenue Service (TEOS)",
                    "date": "2023-04-27",
                },
            ],
        },
        # 8. City of Pasadena Dual PO-Splitting Cliffs + Marin County LCW 3x $50K HR Contracts in 60 Days
        {
            "id": "w19-pasadena-dual-po-cliffs-and-marin-lcw-contracts-2023-2027",
            "title": "City of Pasadena Dual PO-Splitting Cliffs (23-to-0 Below $75K / 5.5-to-1 Below $25K; Robert Meyers Studio 6× $24,999) & Marin County LCW 3× $50K HR Contracts in 60 Days",
            "short_title": "Pasadena Dual PO Cliffs & Marin LCW 3× $50K Contracts",
            "domain": "IT & Procurement",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Municipal Procurement Threshold-Clustering & Delegated-Contract Stacking Watchpoints",
            "agency": "City of Pasadena (Finance, Public Works, Police, Fire, Housing) & County of Marin (Human Resources)",
            "amount_low_usd": 1424212,
            "amount_high_usd": 2545680,
            "amount_display": "23-to-0 & 5.5-to-1 Pasadena Cliffs · 3× $50K Marin LCW",
            "amount_basis": (
                "Low bound = $1,424,211.54 across 33 near-ceiling Pasadena POs to 7 repeat vendors; High bound = $2,545,680.44 "
                "all citywide Pasadena 7-digit POs in $24K–$25K ($1.20M) + $74K–$75K ($1.35M) bands. Marin County LCW's 3 "
                "brand-new $50,000 HR contracts ($150,000) reported strictly separately."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2023–2027",
            "era": "2018–2026",
            "region": "Los Angeles County (Pasadena) & Marin County",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive statistical procurement anomalies (does not assert criminal bid-splitting). "
                "CRITICAL MARIN CAVEAT: Socrata dataset rp6f-b7dy contains delegated contracts <= $50,000 by design; "
                "LCW contract 32201064 and Wayfinder 32200051 were amended/re-reported prior-year contracts. "
                "PASADENA SUPPLYMATES CAVEAT: July 1 is Pasadena's fiscal-year start for annual departmental blanket POs."
            ),
            "summary": (
                "Live municipal portal mining uncovered two distinct California procurement threshold anomalies: "
                "(1) City of Pasadena's ArcGIS FeatureServer (1,393 rows: 1,302 7-digit non-contract POs + 91 5-digit formal "
                "contracts; 20 7-digit POs above $80K prove non-truncation) exhibits a sharp 23-to-0 cliff below the $75,000 "
                "Charter § 1002(D) formal competitive-bid ceiling (23 in $70K–$75K, 18 in $74K–$75K = $1,347,736.58 vs. 0 in "
                "$75,000.01–$80K) and a 5.5-to-1 cliff below $25,000 (66 in $20K–$25K, 48 in $24K–$25K = $1,197,943.86 vs. 12 "
                "in $25,000.01–$30K). Robert Meyers Studio received 6 consecutive $24,999 Finance POs ($149,994) for identical "
                "'Oversized Printing' (Feb 2023–Jul 2024) right before formal contract 33054 ($554,500 on 2024-08-26); "
                "SupplyMates LLC received 4 same-day $24,999 POs on 2023-07-01 across 4 departments (operational context: July "
                "1 is fiscal-year start for annual blanket POs, and SupplyMates also holds a Council-approved Police PO); and "
                "(2) In Marin County's rp6f-b7dy registry (which by design only lists delegated contracts <= $50,000), Human "
                "Resources issued 3 brand-new $50,000 contracts to Liebert Cassidy Whitmore in 60 days (Mar–Apr 2024: 32401561, "
                "32401591, 32401789) immediately after amended 2022 contract 32201064 hit the $50,000 cap (distinct legal "
                "matters can lawfully be contracted separately; warrants Board scope review)."
            ),
            "where_money_went": [
                {
                    "entity": "Robert Meyers Studio (Pasadena Finance Department)",
                    "role": "Printing Vendor (6 Sequential $24,999 POs Before $554.5K Formal Contract)",
                    "amount_note": "6 consecutive $24,999 POs ($149,994, Feb 2023–Jul 2024) for 'Oversized Printing' right before formal contract 33054.",
                    "entity_type": "Vendor / Contractor",
                },
                {
                    "entity": "SupplyMates LLC (Pasadena Multi-Department Blanket POs)",
                    "role": "Office Supplies Vendor (4 Same-Day July 1, 2023 $24,999 POs)",
                    "amount_note": "$399,990.08 across 10 near-ceiling POs (context: July 1 FY-start blanket POs + Council-approved Police PO).",
                    "entity_type": "Vendor / Contractor",
                },
                {
                    "entity": "Liebert Cassidy Whitmore (Marin County Human Resources)",
                    "role": "Employment Law Firm (3 Brand-New $50,000 Contracts in 60 Days)",
                    "amount_note": "3 new $50K HR contracts in Mar–Apr 2024 (32401561, 32401591, 32401789) after 2022 contract 32201064 hit $50K cap.",
                    "entity_type": "Vendor / Contractor",
                },
            ],
            "oversight_findings": [
                "Live Pasadena ArcGIS FeatureServer verified exact 23-to-0 ($75K) and 5.5-to-1 ($25K) cliffs with 20 POs >$80K proving non-truncation.",
                "Live Marin County Socrata rp6f-b7dy verified LCW's 3 brand-new $50K HR contracts in Mar–Apr 2024 after 32201064 amendment.",
            ],
            "agency_response": "No prior public audit or press coverage; warrants municipal requisition-file and Board scope review.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "City of Pasadena Open Data — Purchase Orders and Contracts (3 Years) ArcGIS FeatureServer",
                    "url": "https://services2.arcgis.com/zNjnZafDYCAJAbN0/arcgis/rest/services/Purchase_Orders_and_Contracts_(3_years)/FeatureServer/0",
                    "publisher": "City of Pasadena",
                    "date": "2026-12-26",
                },
                {
                    "title": "County of Marin Open Data — Delegated Contracts (Dataset rp6f-b7dy)",
                    "url": "https://data.marincounty.gov/d/rp6f-b7dy",
                    "publisher": "County of Marin",
                    "date": "2026-12-26",
                },
            ],
        },
        # 9. Riverside County Active Late-2026 Payments to Currently CA OAG-Delinquent Nonprofits
        {
            "id": "w19-riverside-county-active-payments-oag-delinquent-nonprofits-2022-2026",
            "title": "Riverside County Active Late-2026 Payments to Three Currently CA OAG-Delinquent Nonprofits: Raincross Boxing ($927.6K), Open Arms Housing ($638.7K) & Immanuel Sobriety ($494.0K)",
            "short_title": "Riverside County OAG-Delinquent Payees ($2.06M Across 3 Nonprofits)",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "improper_payments",
            "severity_label": "County Disbursements Without Active CA OAG Registry Standing (Administrative § 312 Delinquency)",
            "agency": "County of Riverside (Probation, Behavioral Health, Mental Health, DPSS, Housing)",
            "amount_low_usd": 494017,
            "amount_high_usd": 927587,
            "amount_display": "$927.6K Raincross · $638.7K Open Arms · $494.0K Immanuel",
            "amount_basis": (
                "Per-entity FY22–FY27 Riverside County checkbook disbursements (range shows smallest to largest of the 3 "
                "currently OAG-Delinquent nonprofits: $494,016.67 Immanuel Sobriety, $638,665.00 Open Arms Housing, "
                "$927,586.58 Raincross Boxing Academy; combined = $2,060,268.25 across 217 transactions, all active in late 2026)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2022–2026",
            "era": "2018–2026",
            "region": "Inland Empire (Riverside County)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "CRITICAL CA OAG DATA LEGEND FIX: Per the Aug. 25, 2026 CA OAG Charity Registration Reports Data Legend, "
                "'Current Issuance Date' is the initial registration approval date — NOT the delinquency start date. "
                "All three nonprofits ARE currently listed Delinquent on the Dec. 2026 CA OAG 'May Not Operate or Solicit' "
                "registry while receiving active late-2026 Riverside County payments. Administrative Cal. Code Regs. tit. 11, "
                "§ 312 delinquency != fraud; all three retain active federal 501(c)(3) status. Raincross Boxing's raw OAG CSV "
                "row has a blank FEIN (linked via exact legal name, Riverside ZIP 92517, and SOS #3685611)."
            ),
            "summary": (
                "Cross-matching Riverside County's live Auditor-Controller Check Book (swwh-4ka9, updated Dec. 7, 2026) "
                "against the Dec. 2026 California Attorney General 'May Not Operate or Solicit' registry (49,539 records) "
                "identified three nonprofits currently listed Delinquent under Cal. Code Regs. tit. 11, § 312 that continued "
                "receiving active late-2026 county payments: (1) Raincross Boxing Academy (CT0211146, SOS #3685611, EIN "
                "47-1301237; note raw OAG CSV FEIN is blank) received $927,586.58 across 120 FY22–FY27 Probation transactions, "
                "including $71,963 in FY27 through Nov. 23, 2026; (2) Open Arms Housing (CT0288740, EIN 93-1607479) received "
                "$638,665.00 across 63 FY24–FY27 Behavioral/Mental Health Client-Housing Support transactions, including "
                "$130,125 in FY27 through Nov. 18, 2026; and (3) Immanuel Sobriety Inc. (CT0294411, EIN 26-3480204; 2023 "
                "federal bankruptcy 6:23-bk-10806-WJ) received $494,016.67 across 34 FY25–FY27 Behavioral Health/DPSS/Housing "
                "transactions, ramping to $264,617.76 in early FY27 through Oct. 26, 2026. Note: CA OAG Current Issuance Date "
                "is initial registration approval date (NOT delinquency start date), all three retain active federal 501(c)(3) "
                "status, and administrative § 312 delinquency is a state filing deficiency rather than proof of criminal fraud."
            ),
            "where_money_went": [
                {
                    "entity": "Raincross Boxing Academy (CT0211146 / EIN 47-1301237)",
                    "role": "Probation JJCPA Contractor (Currently CA OAG Delinquent; Blank FEIN in Raw OAG CSV)",
                    "amount_note": "$927,586.58 FY22–FY27 (120 Probation tx, incl. $71,963 FY27 through 2026-11-23); active 501(c)(3).",
                    "entity_type": "Nonprofit Contractor",
                },
                {
                    "entity": "Open Arms Housing (CT0288740 / EIN 93-1607479)",
                    "role": "Behavioral/Mental Health Housing Contractor (Currently CA OAG Delinquent)",
                    "amount_note": "$638,665.00 FY24–FY27 (63 tx, incl. $130,125 FY27 through 2026-11-18); active 501(c)(3).",
                    "entity_type": "Nonprofit Contractor",
                },
                {
                    "entity": "Immanuel Sobriety Inc. (CT0294411 / EIN 26-3480204)",
                    "role": "Residential Rehab Contractor (Currently CA OAG Delinquent; 2023 Bankruptcy 6:23-bk-10806-WJ)",
                    "amount_note": "$494,016.67 FY25–FY27 (34 tx, ramping to $264,617.76 early FY27 through 2026-10-26); active 501(c)(3).",
                    "entity_type": "Nonprofit Contractor",
                },
            ],
            "oversight_findings": [
                "Live Riverside County swwh-4ka9 API verified exact FY22–FY27 disbursement totals and Oct.–Nov. 2026 active payments.",
                "Live Dec. 2026 CA OAG charities-may-not-operate.csv verified current Delinquent status for CT0211146, CT0288740, and CT0294411.",
            ],
            "agency_response": "No public response as of Dec. 26, 2026; governance finding is lack of pre-payment CA OAG Registry standing verification.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "County of Riverside Open Data — Auditor-Controller Check Book (swwh-4ka9)",
                    "url": "https://data.countyofriverside.us/Administrative-and-Fiscal-Services/Check-Book/swwh-4ka9",
                    "publisher": "County of Riverside",
                    "date": "2026-12-07",
                },
                {
                    "title": "California Attorney General Registry of Charities — May Not Operate or Solicit List",
                    "url": "https://oag.ca.gov/sites/all/files/agweb/pdfs/charities/reports/charities-may-not-operate.csv",
                    "publisher": "California Office of the Attorney General",
                    "date": "2026-12-26",
                },
            ],
        },
        # 10. Housing Authority of the City of Long Beach (HACLB)
        {
            "id": "w19-haclb-long-beach-sec8-hcv-qc-and-home-falsified-docs-2024-2026",
            "title": "Housing Authority of the City of Long Beach (FY25 Single Audit): 18.86% Late Section 8 Re-Exams ($29.6K Known / $1.13M Likely QC) & 18 HOME Loans ($9.3M) Tied to Developer 'Inaccurate or Falsified' Docs",
            "short_title": "Long Beach HACLB ($1.13M HCV Likely QC & $9.3M HOME Litigation)",
            "domain": "Homelessness & Housing",
            "taxonomy_id": "unverified_spending",
            "severity_label": "GSA FAC FY2025 Repeat Material Weaknesses & HUD-Coordinated Developer Litigation",
            "agency": "Housing Authority of the City of Long Beach (HACLB) / City of Long Beach (UEI RXK8HCFVLS49)",
            "amount_low_usd": 29566,
            "amount_high_usd": 1128681,
            "amount_display": "$29.6K known · $1.13M likely QC · $9.3M HOME loans",
            "amount_basis": (
                "Low bound = $29,566 exact known Section 8 HCV questioned costs (Finding 2025-002); High bound = $1,128,681 "
                "extrapolated likely QC across 1,363 late re-exams. $9.3M HOME loan balance under HUD-coordinated litigation "
                "($0 auditor QC) and $346.53M SEFA expenditures are reported strictly separately."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2024–2026",
            "era": "2018–2026",
            "region": "Los Angeles County (City of Long Beach)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive: SEFA expenditures ($346.53M), known QC ($29,566), extrapolated likely QC ($1,128,681), "
                "and $9.3M HOME loans ($0 QC) are never summed. Preserves City management's recorded responses disputing "
                "equating extrapolated QC with actual overpayments and noting it acted under HUD directives during litigation."
            ),
            "summary": (
                "Accepted June 29, 2026, the City of Long Beach / Housing Authority of the City of Long Beach FY2025 Single "
                "Audit (2025-09-GSAFAC-0000422141, Crowe LLP; $346,529,030 federal expenditures) disclosed three repeat "
                "Material Weaknesses: (1) Finding 2025-002 (repeat of 2024-003, Section 8 HCV ALN 14.871): 1,363 of 7,226 "
                "annual tenant re-examinations (18.86%) were completed late, yielding $29,566 in exact known questioned costs "
                "(60-file sample) and $1,128,681 in extrapolated likely questioned costs (0.86% of HAP; City management disputes "
                "equating extrapolated likely QC with actual overpayments); (2) Finding 2025-001 (repeat of 2024-001, HUD HOME "
                "ALN 14.239; $0 QC): 18 multifamily construction loans totaling $9.3M lacked eligibility records after City "
                "staff identified developer-submitted documents that 'appeared to be inaccurate or falsified,' triggering a "
                "multi-year investigation and litigation in direct collaboration with HUD (City states HUD instructed it to "
                "continue normal operations to preserve investigative integrity); and (3) Finding 2025-003: HQS reinspection "
                "enforcement weakness (1 failed inspection >15 months overdue). Zero prior press coverage."
            ),
            "where_money_went": [
                {
                    "entity": "Section 8 Housing Choice Voucher Program (HACLB — ALN 14.871)",
                    "role": "Public Housing Authority Voucher Administration",
                    "amount_note": "1,363/7,226 (18.86%) late re-exams; $29,566 known QC / $1,128,681 extrapolated likely QC (City disputes equating with actual overpayments).",
                    "entity_type": "Local Agency",
                },
                {
                    "entity": "HUD HOME Multifamily Developer Loan Portfolio (18 Loans, ALN 14.239)",
                    "role": "Multifamily Affordable Housing Loans Under Investigation/Litigation",
                    "amount_note": "$9.3M balance ($0 auditor QC) under multi-year HUD-coordinated investigation/litigation over developer documents that 'appeared to be inaccurate or falsified.'",
                    "entity_type": "Developer / Contractor",
                },
            ],
            "oversight_findings": [
                "Live GSA FAC report 2025-09-GSAFAC-0000422141 (Crowe LLP) verified $346,529,030 SEFA, Findings 2025-001/002/003, and verbatim management responses.",
                "Prior-year report 2024-09-GSAFAC-0000372641 confirmed all three findings are repeat Material Weaknesses; zero prior press.",
            ],
            "agency_response": (
                "City recruited additional Housing Specialists for HCV re-exams, disputed equating extrapolated likely QC with "
                "actual overpayments, and stated it enforced contractual rights and followed HUD directives during developer litigation."
            ),
            "reforms_status": "In Progress",
            "sources": [
                {
                    "title": "GSA FAC FY2025 Single Audit — City of Long Beach / HACLB (2025-09-GSAFAC-0000422141)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-09-GSAFAC-0000422141",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2026-06-29",
                },
                {
                    "title": "GSA FAC FY2024 Single Audit — City of Long Beach / HACLB (2024-09-GSAFAC-0000372641)",
                    "url": "https://app.fac.gov/dissemination/summary/2024-09-GSAFAC-0000372641",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2025-06-30",
                },
            ],
        },
        # 11. Adjoin VA SSVF ($939.3K known QC + $10.36M post-audit VA grant) + Opening Doors ($14.1K known / $553.6K likely QC)
        {
            "id": "w19-adjoin-va-ssvf-and-opening-doors-fac-post-audit-grants-2024-2026",
            "title": "Post-Audit Federal Awards Despite Single Audit Findings: Adjoin ($939.3K Known VA SSVF QC -> $10.36M New VA Grant) & Opening Doors ($14.1K Known / $553.6K Nonstatistical Likely QC -> $812K HUD Grant)",
            "short_title": "Adjoin ($939K QC -> $10.36M VA) & Opening Doors ($14K/$554K QC)",
            "domain": "Homelessness & Housing",
            "taxonomy_id": "unverified_spending",
            "severity_label": "GSA FAC Questioned Costs Followed by Post-Audit VA & HUD Grants",
            "agency": "Adjoin (San Diego, EIN 33-0008269) & Opening Doors, Inc. (Sacramento, EIN 37-1417129)",
            "amount_low_usd": 939294,
            "amount_high_usd": 10357322,
            "amount_display": "$939.3K Adjoin QC -> $10.36M VA · $14.1K / $553.6K Opening Doors",
            "amount_basis": (
                "Strictly non-additive: Adjoin exact known VA SSVF QC ($939,294) vs. post-audit VA SSVF grant 2022-CA-019-26 "
                "($10,357,322); Opening Doors exact known QC ($14,112) strictly separated from $553,607 nonstatistical "
                "projection of missing wage-rate forms and $811,983 post-audit HUD CoC grant."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2024–2026",
            "era": "2018–2026",
            "region": "San Diego County & Sacramento County",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive. OPENING DOORS CAVEAT: Exact known questioned costs are $14,112; the $553,607 figure "
                "is strictly a nonstatistical projection of missing wage-rate-change approval forms (documentation control "
                "failure, NOT proven payroll overpayments). ADJOIN CAVEAT: Adjoin disputed the $939,294 finding citing "
                "internal tracking files outside the general ledger and awaited VA determination; 0 criminal allegations."
            ),
            "summary": (
                "Cross-matching live GSA FAC Single Audits against USASpending.gov prime awards identified two California "
                "nonprofits that received major new federal housing grants shortly after unresolved Single Audit questioned "
                "costs: (1) San Diego veterans housing nonprofit Adjoin (EIN 33-0008269, UEI HZLNZKX3R233; JGD & Associates) "
                "drew $939,294 in exact known VA SSVF questioned costs (Finding 2024-001, accepted 2025-08-22: $937,794 admin "
                "expenses not recorded in the general ledger + $1,500 unallowed supplemental pay; Adjoin disputed citing "
                "internal tracking files). Its FY2025 audit (2025-12-GSAFAC-0000426672) confirmed Finding 2024-001 was not "
                "remediated until November 2025 — yet VA obligated a brand-new $10,357,322 SSVF grant (2022-CA-019-26, Start "
                "Date 2025-10-01) six weeks after audit acceptance and one month before remediation; and (2) Sacramento's "
                "Opening Doors, Inc. (EIN 37-1417129, UEI DBL5ZPBLQC11; CliftonLarsonAllen LLP) recorded $14,112 in exact "
                "known questioned costs and $553,607 in nonstatistical projected likely questioned costs on HHS refugee payroll "
                "(missing wage-rate-change approval forms — a documentation control failure, NOT proven overpayments) plus "
                "6/6 missing vendor debarment checks (FY24, accepted 2025-09-12), escalating to a FY25 Material Weakness on "
                "reporting — yet received a post-audit $811,983 HUD CoC grant (CA1833D9T032405, Start Date 2026-01-01)."
            ),
            "where_money_went": [
                {
                    "entity": "Adjoin (San Diego — VA SSVF ALN 64.033)",
                    "role": "Veterans Supportive Services Nonprofit",
                    "amount_note": "$939,294 exact known QC (remediated Nov. 2025; disputed); received $10,357,322 VA grant 2022-CA-019-26 on 2025-10-01.",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Opening Doors, Inc. (Sacramento — HHS Refugee ALN 93.576 & HUD CoC)",
                    "role": "Refugee Resettlement & Housing Nonprofit",
                    "amount_note": "$14,112 exact known QC strictly separated from $553,607 nonstatistical likely QC; FY25 reporting MW; $811,983 HUD grant 2026-01-01.",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Live FAC reports (2024-12-GSAFAC-0000378262, 2025-12-GSAFAC-0000426672, 2024-12-GSAFAC-0000379927, 2025-12-GSAFAC-0000425446) verified.",
                "Live USASpending API confirmed exact post-audit awards 2022-CA-019-26 ($10,357,322) and CA1833D9T032405 ($811,983).",
            ],
            "agency_response": (
                "Adjoin implemented Finding 2024-001 remediation in Nov. 2025 while awaiting VA determination; Opening Doors "
                "accepted responsibility for strengthening wage-approval documentation and reporting controls."
            ),
            "reforms_status": "In Progress",
            "sources": [
                {
                    "title": "GSA FAC FY2024 & FY2025 Single Audits — Adjoin (2024-12-GSAFAC-0000378262)",
                    "url": "https://app.fac.gov/dissemination/summary/2024-12-GSAFAC-0000378262",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2025-08-22",
                },
                {
                    "title": "GSA FAC FY2024 & FY2025 Single Audits — Opening Doors, Inc. (2024-12-GSAFAC-0000379927)",
                    "url": "https://app.fac.gov/dissemination/summary/2024-12-GSAFAC-0000379927",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2025-09-12",
                },
            ],
        },
        # 12. Yolo County Transportation District + Vermont Seniors & Wilshire House
        {
            "id": "w19-yolotd-fta-overclaims-vermont-seniors-and-wilshire-house-2021-2026",
            "title": "Yolo County Transportation District ($358.7K FTA Overclaims, DOT OIG Referral & $9.77M Post-Audit Grants), Vermont Seniors (5-Yr $610K HUD Reserve Shortfall) & Wilshire House ($642.5K Cured Deposit)",
            "short_title": "YoloTD ($359K -> $9.77M FTA), Vermont Seniors & Wilshire House",
            "domain": "Infrastructure & Transit",
            "taxonomy_id": "improper_payments",
            "severity_label": "GSA FAC Transit Overclaims, DOT OIG Priority Referral & HUD Reserve Compliance",
            "agency": "Yolo County Transportation District (32-0262241), Vermont Seniors (51-0428852) & Santa Monica RHF / Wilshire House (33-0234678)",
            "amount_low_usd": 358691,
            "amount_high_usd": 9773842,
            "amount_display": "$358.7K YoloTD QC -> $9.77M FTA · $610K Vermont · $642.5K Wilshire (Resolved)",
            "amount_basis": (
                "Strictly non-additive: YoloTD exact known FTA overclaims ($358,691; separate from $546,636 stripped "
                "post-period claims, $1,106,389 prior SEFA adjustment & $9,773,842 in 9 post-audit FTA formula grants); "
                "Vermont Seniors $610,030 cumulative 5-year HUD reserve shortfall (counted once); Wilshire House $642,483 "
                "late HUD residual-receipts deposit cured June 9, 2025 (Resolved)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2021–2026",
            "era": "2018–2026",
            "region": "Yolo County & Los Angeles County",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive. WILSHIRE HOUSE CAVEAT: Finding 2025-001 explicitly states 'Finding resolution status: "
                "Resolved' — management made the required $642,483 residual-receipts deposit on June 9, 2025 (5-month late "
                "deposit, NOT missing or diverted funds). YOLOTD CAVEAT: The 9 post-audit FTA grants ($9.77M) are Section 5307 "
                "formula transit grants supporting routine public transit operations. VERMONT SENIORS CAVEAT: $610,030 is "
                "counted ONCE across FY21–FY25 (chronic cash-flow/regulatory compliance failure, not proof of theft)."
            ),
            "summary": (
                "Three previously unreported California GSA FAC Single Audit clusters highlight transit grant overclaims and "
                "HUD reserve compliance gaps: (1) Yolo County Transportation District (Woodland, UEI L2GTUNHW81V1; Richardson "
                "& Company LLP; 2024-06-GSAFAC-0000363590 accepted 2025-03-28) overclaimed $358,691 on FTA Section 5307 "
                "fixed-route grants ($183,548 Sacramento + $175,143 Woodland), had auditors strip $546,636 in post-period "
                "claims before submission, recorded a $1,106,389 ($1.11M) prior-overclaim SEFA adjustment, and drew a May 21, "
                "2025 U.S. DOT OIG priority referral for missing bid evaluations and SAM debarment checks — yet USASpending "
                "confirms 9 subsequent Section 5307 formula transit grants totaling $9,773,842 ($9.77M; FY25 audit notes "
                "ongoing remediation); (2) Los Angeles HUD senior housing nonprofit Vermont Seniors (EIN 51-0428852; "
                "CohnReznick LLP; $28.70M FY25 SEFA) left a $610,030 cumulative HUD replacement-reserve shortfall unfunded "
                "for 5 consecutive fiscal years (FY2021–FY2025, counted once) alongside chronic multi-year late audit filings; "
                "and (3) Santa Monica RHF Housing dba Wilshire House (EIN 33-0234678; 2025-09-GSAFAC-0000391173) drew a "
                "Modified Opinion and $642,483 known QC for missing the 90-day HUD residual-receipts deposit deadline — "
                "explicitly resolved when management made the full $642,483 deposit on June 9, 2025 (Resolved, NOT missing funds)."
            ),
            "where_money_went": [
                {
                    "entity": "Yolo County Transportation District (Woodland — FTA Section 5307 ALN 20.507)",
                    "role": "Public Transit Special District",
                    "amount_note": "$358,691 known QC + $546,636 stripped post-period claims + $1.11M prior SEFA adjustment; DOT OIG referral; 9 post-audit FTA formula grants ($9.77M).",
                    "entity_type": "Local Agency",
                },
                {
                    "entity": "Vermont Seniors (Los Angeles — HUD Multifamily Senior Housing)",
                    "role": "HUD-Assisted Senior Housing Nonprofit ($28.70M FY25 SEFA)",
                    "amount_note": "$610,030 cumulative HUD replacement-reserve shortfall unfunded across 5 consecutive years (FY21–FY25, counted once).",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Santa Monica RHF Housing, Inc. dba Wilshire House (EIN 33-0234678)",
                    "role": "HUD Section 8 PBRA Senior Housing (Resolved June 9, 2025)",
                    "amount_note": "$642,483 late residual-receipts deposit cured June 9, 2025 ('Finding resolution status: Resolved'; not missing funds).",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Live FAC reports (2024-06-GSAFAC-0000363590, 2025-06-GSAFAC-0000408970, 2025-12-GSAFAC-0000423853, 2025-09-GSAFAC-0000391173) verified.",
                "U.S. DOT OIG May 21, 2025 Summary Report independently cited YoloTD's missing bid/debarment checks; USASpending verified 9 FTA grants ($9,773,842).",
            ],
            "agency_response": (
                "YoloTD updated procurement recordkeeping and GFOA training; Wilshire House cured its $642,483 deposit on "
                "June 9, 2025 (Resolved); Vermont Seniors' auditor recommended working with HUD to resolve the 5-year shortfall."
            ),
            "reforms_status": "In Progress",
            "sources": [
                {
                    "title": "GSA FAC FY2024 Single Audit — Yolo County Transportation District (2024-06-GSAFAC-0000363590)",
                    "url": "https://app.fac.gov/dissemination/summary/2024-06-GSAFAC-0000363590",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2025-03-28",
                },
                {
                    "title": "GSA FAC FY2025 Single Audit — Vermont Seniors (2025-12-GSAFAC-0000423853)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-12-GSAFAC-0000423853",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2026-07-16",
                },
                {
                    "title": "GSA FAC FY2025 Single Audit — Santa Monica RHF Housing / Wilshire House (2025-09-GSAFAC-0000391173)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-09-GSAFAC-0000391173",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2026-01-13",
                },
            ],
        },
    ]

    assert len(cases) == 12
    for c in cases:
        assert c["taxonomy_id"] in {"improper_payments", "unverified_spending"}, (
            f"Wave 19 case {c['id']} has disallowed taxonomy {c['taxonomy_id']}"
        )
    _assert_hygiene_clean(cases, "wave19_cases")
    return cases


def build_wave19_entities() -> list[dict[str, Any]]:
    """Build 18 clean, non-overlapping Wave 19 cross-audit entities."""
    entities = [
        {
            "id": "ent-provider-link-hospice",
            "name": "Provider Link Hospice and Palliative Care Inc (CCN B51601)",
            "type": "Healthcare Provider",
            "role": "North Hollywood Medicare Hospice (Vanished Q4 2026; 0 OIG Exclusions)",
            "exposure_spend_note": "$7.57M FY24 ($9.40M FY22–24), 98.86% live-discharge rate (261 LD vs 3 deaths), 98.7% nursing gaps, HCI 5.0/10; uncharged statistical anomaly.",
            "political_activity_note": None,
            "case_ids": ["w19-north-hollywood-10999-riverside-vanished-hospice-pair-2022-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-trustbridge-hospice-north-hollywood",
            "name": "Trustbridge Hospice Care LLC (CCN A11551, North Hollywood)",
            "type": "Healthcare Provider",
            "role": "North Hollywood Medicare Hospice (Distinct from Florida Trustbridge / Empath Health)",
            "exposure_spend_note": "$3.98M FY24 ($8.15M FY22–24), 97.35% live-discharge rate (110 LD vs 3 deaths), CMS FY24 APU non-compliant, vanished Q4 2026; 0 OIG exclusions.",
            "political_activity_note": None,
            "case_ids": ["w19-north-hollywood-10999-riverside-vanished-hospice-pair-2022-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-on-call-home-care-gevorgyan",
            "name": "On Call Home Care, Elevate & Ares Home Health (John H. Gevorgyan 3-CCN Network)",
            "type": "Healthcare Provider",
            "role": "San Fernando Valley Shared-Owner Medicare HHA Network (559635 / 753116 / 559412)",
            "exposure_spend_note": "$20.98M CY24 ($49.18M [$49,184,411] CY22–24), all 3 CCNs at 9.7%–10.1% statutory outlier cap ($2.08M outlier); uncharged statistical anomaly, 0 OIG exclusions.",
            "political_activity_note": None,
            "case_ids": ["w19-gevorgyan-3ccn-hha-outlier-cap-migration-chain-2022-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-gmm-home-health-3800-burbank",
            "name": "GMM, M.A., Vida & MMA Home Health (3800 W Burbank Blvd 4-HHA Cluster)",
            "type": "Healthcare Provider",
            "role": "Burbank Shared-Address Medicare HHA Cluster (Distinct PECOS Owners)",
            "exposure_spend_note": "$11.82M CY24 ($26.33M CY22–24); houses CA #1 (757029 GMM, 8.17 ep/b) & #2 (559156 M.A., 8.12 ep/b) HHAs; all 4 at 9.6%–10.1% outlier cap; 0 OIG exclusions.",
            "political_activity_note": None,
            "case_ids": ["w19-burbank-3800-w-burbank-4hha-cluster-2022-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-pro-choice-hospice-tarzana",
            "name": "Pro-Choice Hospice Inc (CCN B31659) & 19634 Ventura Blvd Cluster",
            "type": "Healthcare Provider",
            "role": "Active Q4 2026 Tarzana Medicare Hospice Cluster (0 OIG Exclusions)",
            "exposure_spend_note": "$7.72M FY24 (+917% YoY); Pro-Choice 95.1% LD / HCI 5.0; co-tenant Diamond Key (B31573) holds HCI 10.0/10; uncharged statistical anomaly.",
            "political_activity_note": None,
            "case_ids": ["w19-active-hospice-94-97pct-ld-clusters-tarzana-glendale-oc-2022-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-warm-care-hospice-garden-grove",
            "name": "Warm Care Hospice & Palliative Care (CCN A01692, Garden Grove)",
            "type": "Healthcare Provider",
            "role": "Active Q4 2026 Orange County Medicare Hospice (0 OIG Exclusions)",
            "exposure_spend_note": "$2.60M FY24 ($6.40M FY22–24), 96.77% live-discharge rate (60 LD vs 2 deaths, CA #1 active >=$1.5M), 188.8-day ALOS, HCI 6.0/10; uncharged anomaly.",
            "political_activity_note": None,
            "case_ids": ["w19-active-hospice-94-97pct-ld-clusters-tarzana-glendale-oc-2022-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-alzheimers-services-east-bay",
            "name": "Alzheimer's Services of the East Bay (ASEB)",
            "type": "Nonprofit",
            "role": "Berkeley Dementia Adult Day Care Nonprofit (EIN 94-3081330; Closed Dec. 2024)",
            "exposure_spend_note": "Sworn TY21 Form 990 Part VI Line 5 disclosure of 9-month PayPal payroll diversion to accountant's home address ($713K gov grants, -$112K net assets; loss omitted).",
            "political_activity_note": None,
            "case_ids": ["w19-alzheimers-services-east-bay-paypal-payroll-diversion-2021-2023"],
            "corruption_ids": [],
        },
        {
            "id": "ent-human-biomolecular-research-institute",
            "name": "Human BioMolecular Research Institute (HBRI)",
            "type": "Nonprofit",
            "role": "San Diego Biomedical Research Institute (EIN 91-1875177; 94.5% Gov-Funded)",
            "exposure_spend_note": "$1,276,376 in Schedule L Part II loans to President John Cashman ($940K) & ChemRegen ($336K) = 90.4% of net assets; FY25 revenue collapsed to $8,820.",
            "political_activity_note": None,
            "case_ids": ["w19-hbri-insider-loans-90pct-net-assets-and-burbank-housing-default-2022-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-burbank-housing-dev-corp",
            "name": "Burbank Housing Development Corporation",
            "type": "Nonprofit Affordable Housing Developer",
            "role": "Santa Rosa Affordable Housing Nonprofit (EIN 94-2837785; $35.64M Gov Grants)",
            "exposure_spend_note": "Sworn TY22 Form 990 Schedule L Part II disclosed $128,288 defaulted loan (DefaultInd=1, board-approved) to officer Ben Wickham (post-TY22 cure unverified).",
            "political_activity_note": None,
            "case_ids": ["w19-hbri-insider-loans-90pct-net-assets-and-burbank-housing-default-2022-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-caritas-corporation",
            "name": "The Caritas Corporation (Irvine)",
            "type": "Nonprofit Affordable Housing Developer",
            "role": "Irvine Mobile Home Park Affordable Housing Nonprofit (EIN 33-0694603)",
            "exposure_spend_note": "Lawfully disclosed $1.85M TY22 Schedule L Part IV contracts (CEO/VP Finance take $0 Form 990 salary; -$11.17M net assets reflect non-cash real-estate depreciation).",
            "political_activity_note": None,
            "case_ids": ["w19-caritas-health-access-st-anthony-schedule-l-clusters-2021-2023"],
            "corruption_ids": [],
        },
        {
            "id": "ent-health-access-for-all",
            "name": "Health Access for All Inc. (Angeles Community Health Center)",
            "type": "Nonprofit Community Health System (FQHC)",
            "role": "Los Angeles FQHC (EIN 46-2972741; Clean FY22–FY25 Single Audits)",
            "exposure_spend_note": "Lawfully disclosed $1.82M TY22 Schedule L Part IV clinic leases to CEO/Dental-Director LLCs + $41K loan; clean FY22–FY25 Single Audits (0 findings).",
            "political_activity_note": None,
            "case_ids": ["w19-caritas-health-access-st-anthony-schedule-l-clusters-2021-2023"],
            "corruption_ids": [],
        },
        {
            "id": "ent-raincross-boxing-academy",
            "name": "Raincross Boxing Academy (CT0211146)",
            "type": "Nonprofit Contractor",
            "role": "Riverside County Probation JJCPA Grantee (EIN 47-1301237; Currently OAG Delinquent)",
            "exposure_spend_note": "$927,586.58 FY22–FY27 Probation payments (active through Nov. 23, 2026) while currently CA OAG Delinquent (blank FEIN in raw OAG CSV; § 312 != fraud).",
            "political_activity_note": None,
            "case_ids": ["w19-riverside-county-active-payments-oag-delinquent-nonprofits-2022-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-open-arms-and-immanuel-riverside",
            "name": "Open Arms Housing (CT0288740) & Immanuel Sobriety Inc. (CT0294411)",
            "type": "Nonprofit Behavioral Health Contractor",
            "role": "Riverside County Behavioral Health Contractors (Currently CA OAG Delinquent)",
            "exposure_spend_note": "Open Arms $638.7K (through Nov. 18, 2026) & Immanuel Sobriety $494.0K (ramping to $264.6K early FY27 alongside 2023 bankruptcy); § 312 != fraud.",
            "political_activity_note": None,
            "case_ids": ["w19-riverside-county-active-payments-oag-delinquent-nonprofits-2022-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-haclb-city-of-long-beach",
            "name": "Housing Authority of the City of Long Beach (HACLB)",
            "type": "Local Agency",
            "role": "Public Housing Authority / City of Long Beach (UEI RXK8HCFVLS49; $346.5M SEFA)",
            "exposure_spend_note": "FY25 Single Audit repeat Material Weaknesses: 18.86% late HCV re-exams ($29.6K known / $1.13M likely QC) & $9.3M HOME loans under developer falsified-doc litigation.",
            "political_activity_note": None,
            "case_ids": ["w19-haclb-long-beach-sec8-hcv-qc-and-home-falsified-docs-2024-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-adjoin-san-diego",
            "name": "Adjoin (San Diego VA SSVF Grantee)",
            "type": "Nonprofit",
            "role": "Veterans Housing & Supportive Services Nonprofit (EIN 33-0008269; UEI HZLNZKX3R233)",
            "exposure_spend_note": "$939,294 exact known VA SSVF questioned costs (unremediated until Nov. 2025; disputed) followed 6 weeks after audit acceptance by a new $10.36M VA grant.",
            "political_activity_note": None,
            "case_ids": ["w19-adjoin-va-ssvf-and-opening-doors-fac-post-audit-grants-2024-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-opening-doors-sacramento",
            "name": "Opening Doors, Inc. (Sacramento)",
            "type": "Nonprofit",
            "role": "Refugee Resettlement & Housing Nonprofit (EIN 37-1417129; UEI DBL5ZPBLQC11)",
            "exposure_spend_note": "$14,112 exact known QC strictly separated from $553,607 nonstatistical likely QC (missing wage-rate forms), FY25 reporting MW & $812K post-audit HUD grant.",
            "political_activity_note": None,
            "case_ids": ["w19-adjoin-va-ssvf-and-opening-doors-fac-post-audit-grants-2024-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-yolo-county-transportation-district",
            "name": "Yolo County Transportation District (YoloTD)",
            "type": "Special District",
            "role": "Yolo County Public Transit Special District (UEI L2GTUNHW81V1; EIN 32-0262241)",
            "exposure_spend_note": "$358.7K known FTA overclaims + $546.6K stripped post-period claims + $1.11M prior SEFA adjustment; May 2025 DOT OIG referral; 9 post-audit FTA grants ($9.77M).",
            "political_activity_note": None,
            "case_ids": ["w19-yolotd-fta-overclaims-vermont-seniors-and-wilshire-house-2021-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-vermont-seniors-los-angeles",
            "name": "Vermont Seniors (Los Angeles HUD Multifamily)",
            "type": "Nonprofit",
            "role": "HUD-Assisted Senior Housing Nonprofit (EIN 51-0428852; $28.70M FY25 SEFA)",
            "exposure_spend_note": "$610,030 cumulative HUD replacement-reserve shortfall left unfunded for 5 consecutive fiscal years (FY21–FY25, counted once) amid chronic late filings.",
            "political_activity_note": None,
            "case_ids": ["w19-yolotd-fta-overclaims-vermont-seniors-and-wilshire-house-2021-2026"],
            "corruption_ids": [],
        },
    ]
    _assert_hygiene_clean(entities, "wave19_entities")
    return entities


def build_wave19_timeline_events() -> list[dict[str, Any]]:
    """Build 8 chronological Wave 19 timeline milestones (all <= 2026-12-26)."""
    events = [
        {
            "id": "tl-w19-aseb-paypal-990-2023-05",
            "date": "2023-05-15",
            "year": 2023,
            "track": "fraud",
            "title": "Alzheimer's Services of the East Bay Swears to 9-Month Payroll-to-PayPal Diversion",
            "amount_display": "$713K gov grants (loss omitted)",
            "summary": (
                "Berkeley nonprofit ASEB (63.1% government-funded) files TY21 Form 990 disclosing regular payroll-date "
                "PayPal transfers (Jul 2021–Mar 2022) to an unidentifiable PayPal account set up to its accountant's home address."
            ),
            "linked_case_ids": ["w19-alzheimers-services-east-bay-paypal-payroll-diversion-2021-2023"],
            "linked_corruption_ids": [],
            "source_url": "https://apps.irs.gov/pub/epostcard/990/xml/2023/2023_TEOS_XML_05A.zip",
            "source_label": "IRS 2023 TEOS Form 990 XML",
        },
        {
            "id": "tl-w19-hbri-burbank-990-2023-11",
            "date": "2023-11-15",
            "year": 2023,
            "track": "waste",
            "title": "2023 IRS 990 XMLs Disclose HBRI $1.28M Insider Loans & Burbank Housing Defaulted Officer Loan",
            "amount_display": "$1.28M HBRI · $128K Burbank",
            "summary": (
                "San Diego's HBRI reports $1.28M in Schedule L loans to its President & startup ChemRegen (90.4% of net "
                "assets), while Burbank Housing Development Corp. discloses a $128,288 defaulted officer loan (DefaultInd=1)."
            ),
            "linked_case_ids": ["w19-hbri-insider-loans-90pct-net-assets-and-burbank-housing-default-2022-2025"],
            "linked_corruption_ids": [],
            "source_url": "https://apps.irs.gov/pub/epostcard/990/xml/2023/2023_TEOS_XML_11A.zip",
            "source_label": "IRS 2023 TEOS Form 990 XML",
        },
        {
            "id": "tl-w19-marin-lcw-contracts-2024-04",
            "date": "2024-04-01",
            "year": 2024,
            "track": "waste",
            "title": "Marin County HR Issues Three Brand-New $50,000 Delegated Contracts to Liebert Cassidy Whitmore in 60 Days",
            "amount_display": "3 × $50,000 ($150K)",
            "summary": (
                "Following a Feb. 2024 amendment pushing prior contract 32201064 to the $50K cap, Marin County HR executes "
                "three brand-new $50,000 delegated contracts (32401561, 32401591, 32401789) with LCW in March–April 2024."
            ),
            "linked_case_ids": ["w19-pasadena-dual-po-cliffs-and-marin-lcw-contracts-2023-2027"],
            "linked_corruption_ids": [],
            "source_url": "https://data.marincounty.gov/d/rp6f-b7dy",
            "source_label": "County of Marin Open Data",
        },
        {
            "id": "tl-w19-pasadena-meyers-contract-2024-08",
            "date": "2024-08-26",
            "year": 2024,
            "track": "waste",
            "title": "Pasadena Awards $554.5K Formal Contract After Six Consecutive $24,999 Finance POs to Robert Meyers Studio",
            "amount_display": "6 × $24,999 -> $554.5K",
            "summary": (
                "City of Pasadena awards formal contract 33054 ($554,500) to Robert Meyers Studio following six consecutive "
                "$24,999 Finance POs ($149,994) for identical 'Oversized Printing' amid 23-to-0 ($75K) & 5.5-to-1 ($25K) cliffs."
            ),
            "linked_case_ids": ["w19-pasadena-dual-po-cliffs-and-marin-lcw-contracts-2023-2027"],
            "linked_corruption_ids": [],
            "source_url": "https://services2.arcgis.com/zNjnZafDYCAJAbN0/arcgis/rest/services/Purchase_Orders_and_Contracts_(3_years)/FeatureServer/0",
            "source_label": "City of Pasadena Open Data",
        },
        {
            "id": "tl-w19-yolotd-dot-oig-2025-05",
            "date": "2025-05-21",
            "year": 2025,
            "track": "waste",
            "title": "U.S. DOT OIG Flags Yolo County Transportation District Overclaims & Missing Debarment Checks",
            "amount_display": "$358.7K QC -> $9.77M FTA",
            "summary": (
                "U.S. DOT OIG cites YoloTD's FY24 FTA overclaims ($358,691) and missing bid/SAM debarment controls for "
                "priority FTA follow-up; YoloTD subsequently receives 9 Section 5307 formula transit grants totaling $9.77M."
            ),
            "linked_case_ids": ["w19-yolotd-fta-overclaims-vermont-seniors-and-wilshire-house-2021-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2024-06-GSAFAC-0000363590",
            "source_label": "GSA FAC & U.S. DOT OIG",
        },
        {
            "id": "tl-w19-adjoin-va-award-2025-10",
            "date": "2025-10-01",
            "year": 2025,
            "track": "waste",
            "title": "VA Obligates $10.36M SSVF Grant to Adjoin Six Weeks After $939.3K Questioned-Costs Audit",
            "amount_display": "$10.36M VA grant",
            "summary": (
                "VA obligates brand-new $10,357,322 SSVF grant (2022-CA-019-26) to San Diego nonprofit Adjoin six weeks "
                "after FAC accepted its $939,294 questioned-costs audit and one month before Nov. 2025 remediation."
            ),
            "linked_case_ids": ["w19-adjoin-va-ssvf-and-opening-doors-fac-post-audit-grants-2024-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2024-12-GSAFAC-0000378262",
            "source_label": "GSA FAC & USASpending.gov",
        },
        {
            "id": "tl-w19-haclb-long-beach-fac-2026-06",
            "date": "2026-06-29",
            "year": 2026,
            "track": "waste",
            "title": "Long Beach FY25 Single Audit Flags 1,363 Late Section 8 Re-Exams & $9.3M HOME Falsified-Doc Litigation",
            "amount_display": "$1.13M likely QC · $9.3M HOME",
            "summary": (
                "FAC accepts Long Beach / HACLB's FY25 Single Audit ($346.5M SEFA) reporting repeat Material Weaknesses: "
                "18.86% late HCV re-exams ($29.6K known / $1.13M likely QC) and 18 HOME loans ($9.3M) under HUD litigation."
            ),
            "linked_case_ids": ["w19-haclb-long-beach-sec8-hcv-qc-and-home-falsified-docs-2024-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2025-09-GSAFAC-0000422141",
            "source_label": "GSA Federal Audit Clearinghouse",
        },
        {
            "id": "tl-w19-riverside-oag-delinquent-2026-11",
            "date": "2026-11-23",
            "year": 2026,
            "track": "waste",
            "title": "Riverside County Disburses Active Late-2026 Payments to Three Nonprofits Currently CA OAG-Delinquent",
            "amount_display": "$2.06M across 3 nonprofits",
            "summary": (
                "Riverside County checkbook records active Oct.–Nov. 2026 disbursements to Raincross Boxing ($927.6K), "
                "Open Arms Housing ($638.7K), and Immanuel Sobriety ($494.0K) while listed Delinquent on the CA OAG registry."
            ),
            "linked_case_ids": ["w19-riverside-county-active-payments-oag-delinquent-nonprofits-2022-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://data.countyofriverside.us/Administrative-and-Fiscal-Services/Check-Book/swwh-4ka9",
            "source_label": "Riverside County Check Book & CA OAG",
        },
    ]
    for ev in events:
        assert ev["date"] <= AS_OF_DATE, f"Timeline date exceeds cutoff: {ev['date']}"
    _assert_hygiene_clean(events, "wave19_timeline_events")
    return events


def build_wave19_forensics() -> dict[str, Any]:
    """Assemble and assertion-verify the complete Wave 19 forensic output payload."""
    verdict_data = _load(VERDICT_PATH)
    cms_data = _load(CMS_PATH)
    irs_data = _load(IRS_PATH)
    cb_data = _load(CHECKBOOK_PATH)
    fac_data = _load(FAC_PATH)

    counts = verdict_data["summary_counts"]
    assert counts["total_audited"] == 23
    assert counts["CONFIRMED_UNREPORTED_BREAKTHROUGH"] == 13
    assert counts["CONFIRMED_WITH_CAVEAT"] == 10
    assert counts["REJECT"] == 0
    assert counts["dataset_overlaps_found"] == 0
    assert counts["oig_leie_exclusions_found_among_cms_hits"] == 0

    verdicts_by_id = {v["id"]: v for v in verdict_data["verdicts"]}
    assert len(verdicts_by_id) == 23

    track1 = compute_track1_cms_hospice_hha(cms_data, verdicts_by_id)
    track2 = compute_track2_irs_2023_xml(irs_data, verdicts_by_id)
    track3 = compute_track3_ca_checkbooks(cb_data, verdicts_by_id)
    track4 = compute_track4_fac_housing_transit(fac_data, verdicts_by_id)
    headline_discoveries = build_wave19_headline_discoveries()
    assert len(headline_discoveries) == 4

    payload = {
        "metadata": {
            "script": "scripts/forensic_wave19_breakthroughs.py",
            "wave": 19,
            "as_of_date": AS_OF_DATE,
            "generated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "aggregation_policy": "non_additive",
            "skeptic_verdict_summary": {
                "total_audited": 23,
                "confirmed_unreported_breakthrough": 13,
                "confirmed_with_caveat": 10,
                "rejected": 0,
                "dataset_overlaps_found": 0,
                "oig_leie_exclusions_among_17_cms_ccns": 0,
            },
            "skeptic_fixes_applied": [
                "CMS Gevorgyan 3-CCN HHA CY 2022–2024 sum verified at exact $49,184,411 ($49.18M), fixing a $2.22M prose arithmetic typo.",
                "Marin County rp6f-b7dy truncation artifact stripped (dataset contains delegated contracts <= $50K by design); framed strictly on LCW's 3 brand-new $50K HR contracts in 60 days (Mar–Apr 2024) after amended 32201064 hit $50K cap.",
                "Riverside County CA OAG Current Issuance Date fixed per Aug. 25, 2026 Data Legend (initial registration approval date, NOT delinquency start date); framed strictly as currently Delinquent in Dec. 2026 while receiving active late-2026 payments.",
                "Wilshire House $642,483 late residual-receipts deposit explicitly marked cured June 9, 2025 (Resolved, not missing funds); Opening Doors $14,112 known QC strictly separated from $553,607 nonstatistical projection.",
                "Lawful Schedule L caveats preserved for Caritas ($0 CEO/VP salary, depreciation-driven negative net assets), Health Access for All (clean FY22–FY25 Single Audits), and St. Anthony ($325,380 CEO/spouse loans TO clinic).",
            ],
        },
        "headline_discoveries": headline_discoveries,
        "cms_hospice_hha_clusters": track1,
        "irs_2023_xml_diversions_and_insider_loans": track2,
        "ca_pasadena_marin_riverside_checkbooks": track3,
        "fac_housing_transit_post_audit_grants": track4,
        "methodology_and_ethics_disclaimer": (
            "All 23 Wave 19 discoveries were independently re-verified against live data.cms.gov Hospice/HHA/Care Compare/"
            "PECOS APIs + HHS OIG LEIE, raw 2023 IRS TEOS Form 990 XMLs + ProPublica API v2, live Pasadena ArcGIS, Marin "
            "Socrata rp6f-b7dy, Riverside County Check Book swwh-4ka9 + CA OAG Registry, and live GSA FAC bulk tables + "
            "USASpending.gov + U.S. DOT OIG by breakthrough-skeptic-19. Strict non-additive discipline applies across all "
            "tracks and measure types. All 12 integrated Wave 19 cases are classified strictly as improper_payments or "
            "unverified_spending (0 confirmed_fraud). All 17 CMS Medicare CCNs have 0 criminal charges and 0 OIG LEIE exclusions."
        ),
    }
    _assert_hygiene_clean(payload, "wave19_forensics_payload")
    return payload


def main() -> None:
    payload = build_wave19_forensics()
    OUT_JSON.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    cases = build_wave19_cases()
    entities = build_wave19_entities()
    events = build_wave19_timeline_events()
    print(
        f"Generated {OUT_JSON.relative_to(REPO_ROOT)} "
        f"({OUT_JSON.stat().st_size:,} B) — 4 featured discoveries, "
        f"{len(cases)} cases, {len(entities)} entities, {len(events)} timeline events "
        f"(23/23 skeptic-verified, all skeptic fixes enforced, 0 hygiene artifacts)."
    )


if __name__ == "__main__":
    main()
