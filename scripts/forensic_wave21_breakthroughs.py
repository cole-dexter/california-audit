#!/usr/bin/env python3
"""
Reproducible Forensic Wave 21 Original Unreported Breakthroughs Script (2000–2026):
Programmatically validates, applies all mandatory skeptic caveats, and assertion-verifies
all 22 skeptic-approved Wave 21 original unreported discoveries across four live
primary-record miners, strictly governed by research/wave21_skeptic_verdict.json:

  - 24 candidate hits audited by breakthrough-skeptic-21:
      * 4 CONFIRMED_UNREPORTED_BREAKTHROUGH
      * 18 CONFIRMED_WITH_CAVEAT
      * 2 REJECTED and STRICTLY EXCLUDED:
          - w21-usa-04 (Loma Linda Veterans Association for Research and Education / LLVARE)
          - w21-usa-06 (Molecular Medicine Research Institute / MMRI)
      * 22 approved for integration
      * 0 case overlaps with src/data/audit-dataset.json (342 cases)
      * 0 HHS OIG LEIE exclusions and 0 DOJ/OIG charges across all 6 CMS practitioners

Mandatory Skeptic Caveats Enforced Programmatically (Board #342):
  1. STRICT EXCLUSION of rejected w21-usa-04 (LLVARE) and w21-usa-06 (MMRI) from all
     output JSON, cases, entities, and timeline events.
  2. CA OAG 'Current Issuance Date' Fix (Wave 19 repeat lesson): NEVER claim "35 years
     revoked", "12 years revoked", "20 years delinquent", or "100% post-revocation/
     post-delinquency" based on CA OAG Current Issuance Date (which is the initial
     registration approval date, NOT the sanction start date).
     - w21-usa-02 (MBAO) & w21-usa-03 (CVCR): framed as CURRENT Dec. 2026 CA OAG Revoked
       status overlapping active 2026 federal grants (USDA Apr. 29, 2026; IRS VITA Mar. 18,
       2026) + federal-state screening gap (federal agencies check SAM.gov/IRS, not CA OAG).
     - w21-usa-05 (Sunrise Community Counseling Center): anchored on verified FY2024 Form 990
       red flags (33% program ratio, 46% officer pay, 0/1 independent board, unaudited
       statements, 75.5% asset drop) + current Dec. 2026 CA OAG Delinquency.
     - w21-la-checkbook-... (City of LA Checkbook): $286,093.43 (11 CD14 payments) to
       Antioch Mentor Program is 100% proven post-IRS-auto-revocation (2019-04-15,
       unreinstated, also currently CA OAG Suspended); $1,512,402.96 cumulative (FY2018–FY2027
       through Oct. 22, 2026) went to 9 charities CURRENTLY listed on the Dec. 2026 CA OAG
       May Not Operate CSV (incl. 2026 payments to Hurting & Hungry $100K Oct. 22, 2026,
       Granada Hills CF, Revoked Union de Vecinos, and Just Who I Am).
  3. CMS Practice-Arrangement & KOL Context (w21-cms-01..06, OIG LEIE = 0, 0 DOJ charges):
     - w21-cms-06 (Ilze Mungovan, NP): MUST disclose Infusion4Health (NPI 1508262213)
       ambulatory infusion clinic affiliation; MUST NOT imply a solo NP runs a $12.44M
       biologic clinic from a residential condo.
     - w21-cms-05 (Shane Manalang, PA): MUST disclose Vortex Mental Health (12-provider
       multi-SNF psychiatric group) context alongside the 24,003 SNF-visit / $7.04M
       Ingrezza single-NPI outlier.
     - w21-cms-01..04 (Nguyen, Thakkar, Jacob, London): framed strictly as legal, disclosed
       Open Payments financial-relationship / prescribing-concentration correlation among
       high-volume specialists and clinical-trial PIs — NEVER kickbacks or fraud.
  4. IRS 990, USAspending & FAC Caveats:
     - w21-usa-01 (One Nation Dream Makers): distinguish pre-revocation $2.0M HHS obligation
       (2023-08-30) from mid-grant IRS auto-revocation (2025-05-15), and specify Sept. 9, 2025
       Alameda County District 1 agenda allocation was $1,500.
     - w21-irs-02 (Cal Western School of Law): external wire-fraud victim ($299K gross,
       $218K insurance recovery, $81K net loss, zero insider wrongdoing).
     - w21-irs-05 (Christ-Centered Ministries): note May 15, 2024 IRS auto-revocation was
       retroactively reinstated to May 15, 2024 + TY24 growth to $26.16M rev / +$1.20M net assets.
     - w21-fac-laccd-... (LACCD): preserve GC=Yes FAC clerical artifact caveat (NO Going
       Concern warning in PDF) AND link to existing ent-laccd-buildlaccd (no duplicate entity).
     - w21-fac-el-bethel, w21-fac-hollywood-west, w21-fac-mariposa, w21-fac-csula-uas:
       preserve exact management responses, $0 / <$25K QC notes, and GASB 84 Fiduciary-Fund
       scope on Mariposa.

Generates:
  - src/data/forensic_wave21_output.json

Strict non-additive rule: Dollar figures across tracks and measure types (CMS Open Payments,
Medicare Part D/Part B utilization, IRS Form 990 diversions/loans/Schedule L transactions,
USAspending obligations/outlays, LA Checkbook disbursements, SEFA expenditures, and FAC
questioned costs) are NEVER summed into a single composite total.
"""

from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
RESEARCH_DIR = REPO_ROOT / "research"
OUT_JSON = REPO_ROOT / "src" / "data" / "forensic_wave21_output.json"
AS_OF_DATE = "2026-12-26"

VERDICT_PATH = RESEARCH_DIR / "wave21_skeptic_verdict.json"
CMS_PATH = RESEARCH_DIR / "wave21_cms_wound_openpay_hits.json"
IRS_PATH = RESEARCH_DIR / "wave21_irs_xml_hits.json"
USA_PATH = RESEARCH_DIR / "wave21_usaspending_ca_hits.json"
FAC_PATH = RESEARCH_DIR / "wave21_ca_local_fac_hits.json"

REJECTED_IDS = frozenset({"w21-usa-04", "w21-usa-06"})


def _load(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _assert_hygiene_clean(obj: Any, label: str) -> None:
    """Guarantee zero shell artifacts, zero rejected entities, and zero forbidden overclaiming."""
    serialized = json.dumps(obj, ensure_ascii=False)
    assert "/bin/bash" not in serialized, f"Shell artifact '/bin/bash' found in {label}"
    forbidden_patterns = (
        r"\(\,[0-9]{3}",
        r"\s\,[0-9]{3}",
        r"35(?:\.3)?\s+years?\s+revoked",
        r"12(?:\.2)?\s+years?\s+revoked",
        r"20\s+years?\s+delinquent",
        r"100%\s+post-(?:ca-oag-)?(?:revocation|delinquency)",
        r"strictly\s+post-(?:oag-)?(?:delinquency|suspension|revocation)",
        r"Loma Linda Veterans Association",
        r"\bLLVARE\b",
        r"33-0305099",
        r"Molecular Medicine Research Institute",
        r"\bMMRI\b",
        r"94-3254623",
        r"w21-usa-04",
        r"w21-usa-06",
        r"illegal kickback",
        r"kickback scheme",
        r"solo NP running a \$12\.44M",
    )
    for pat in forbidden_patterns:
        assert not re.search(pat, serialized, re.IGNORECASE), (
            f"Forbidden/rejected/overclaiming pattern {pat!r} leaked into {label}"
        )


def compute_track1_cms_open_payments_and_outliers(
    cms_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 1: Live CMS Open Payments (2023–2025) x Part D/B (CY24) & Practice-Context Outliers (6 NPIs)."""
    by_id = {d["id"]: d for d in cms_data["discoveries"]}
    assert len(by_id) == 6

    nguyen = by_id["w21-cms-01"]
    thakkar = by_id["w21-cms-02"]
    jacob = by_id["w21-cms-03"]
    london = by_id["w21-cms-04"]
    manalang = by_id["w21-cms-05"]
    mungovan = by_id["w21-cms-06"]

    # Verify OIG LEIE = 0 and 0 overlap on all 6 practitioners
    for cid, d in by_id.items():
        assert d["novelty_and_press_check"]["oig_leie_excluded"] is False
        assert d["novelty_and_press_check"]["audit_dataset_overlap"] is False
        assert verdicts_by_id[cid]["verdict"] == "CONFIRMED_WITH_CAVEAT"

    # Penny-exact verification of Open Payments 2023-2025 for top 4 KOL specialists
    op_top4 = round(
        nguyen["metrics"]["open_payments_2023_2025_usd"]
        + thakkar["metrics"]["open_payments_2023_2025_usd"]
        + jacob["metrics"]["open_payments_2023_2025_usd"]
        + london["metrics"]["open_payments_2023_2025_usd"],
        2,
    )
    assert op_top4 == 2_509_092.94
    assert nguyen["metrics"]["open_payments_2023_2025_usd"] == 811_231.50
    assert thakkar["metrics"]["open_payments_2023_2025_usd"] == 868_354.40
    assert jacob["metrics"]["open_payments_2023_2025_usd"] == 594_880.05
    assert london["metrics"]["open_payments_2023_2025_usd"] == 234_626.99

    # Penny-exact verification of CY24 Medicare Part D / Part B totals
    assert nguyen["metrics"]["partd_cy2024_total_drug_cost_usd"] == 7_244_212.78
    assert nguyen["metrics"]["partb_cy2024_medicare_payment_usd"] == 709_363.57
    assert thakkar["metrics"]["partd_cy2024_total_drug_cost_usd"] == 5_559_944.76
    assert thakkar["metrics"]["partb_cy2024_medicare_payment_usd"] == 1_511_113.93
    assert jacob["metrics"]["partd_cy2024_total_drug_cost_usd"] == 3_166_410.27
    assert jacob["metrics"]["partb_cy2024_medicare_payment_usd"] == 275_414.53
    assert london["metrics"]["partb_cy2024_total_medicare_payment_usd"] == 8_315_598.27
    assert manalang["metrics"]["partd_cy2024_total_drug_cost_usd"] == 8_830_469.51
    assert manalang["metrics"]["partb_cy2024_medicare_payment_usd"] == 1_619_336.59
    assert manalang["metrics"]["ingrezza_cy2024_usd"] == 7_043_532.00
    assert manalang["metrics"]["partb_snf_visits_cy2024_total"] == 24_003
    assert mungovan["metrics"]["partb_cy2023_medicare_payment_usd"] == 2_329_569.11
    assert mungovan["metrics"]["partb_cy2024_medicare_payment_usd"] == 12_437_472.13
    assert mungovan["metrics"]["partb_15mo_cumulative_usd"] == 14_767_041.24

    result = {
        "aggregation_policy": "non_additive",
        "practitioner_count": 6,
        "oig_leie_exclusions_count": 0,
        "doj_or_oig_charges_count": 0,
        "open_payments_kol_specialists_2023_2025": {
            "count": 4,
            "combined_open_payments_2023_2025_usd": 2_509_092.94,
            "framing_caveat": (
                "All four physicians are legitimate high-volume specialists and clinical-trial investigators "
                "with 0 HHS OIG LEIE exclusions and 0 DOJ/OIG charges. Open Payments speaking and consulting "
                "compensation is legal when disclosed under the Sunshine Act; findings document verifiable "
                "financial-relationship and prescribing-concentration correlations, NOT kickbacks or fraud."
            ),
            "practitioners": [
                {
                    "id": "w21-cms-01",
                    "npi": "1396741351",
                    "name": "Tien Q. Nguyen, MD (First OC Dermatology)",
                    "city": "Fountain Valley",
                    "specialty": "Dermatology",
                    "open_payments_2023_2025_usd": 811_231.50,
                    "open_payments_tx_count": 1346,
                    "non_ce_speaker_usd": 643_494.97,
                    "partd_cy2024_usd": 7_244_212.78,
                    "partb_cy2024_usd": 709_363.57,
                    "key_overlap": "#1 CA Skyrizi Pen ($1.20M, 4.01x median) & Dupixent Pen ($1.10M); Taltz ($1.56M, 13.53x median)",
                    "clinical_context": "44-year board-certified dermatologist, active clinical-trial PI (5 trials incl. Dupilumab PROSE, Baricitinib, Tralokinumab TRACE), MediFind Distinguished expert for Plaque Psoriasis; OIG LEIE = 0.",
                    "verdict": "CONFIRMED_WITH_CAVEAT",
                },
                {
                    "id": "w21-cms-02",
                    "npi": "1740454586",
                    "name": "Sandeep K. Thakkar, DO",
                    "city": "Irvine",
                    "specialty": "Neurology (Movement Disorders)",
                    "open_payments_2023_2025_usd": 868_354.40,
                    "open_payments_tx_count": 1398,
                    "non_ce_speaker_usd": 571_461.30,
                    "partd_cy2024_usd": 5_559_944.76,
                    "partb_cy2024_usd": 1_511_113.93,
                    "key_overlap": "#2 CA Nuplazid ($1.97M, 23.05x median); Ingrezza ($632K, 5.36x median); Neurocrine $280K / Medtronic $147K / AbbVie $143K",
                    "clinical_context": "Movement-disorders neurologist at Parkinson's Disease and Movement Disorders Center of Orange County; active clinical-trial PI (incl. NCT08001721, Enroll-HD), 6 peer-reviewed articles, MediFind Distinguished expert; OIG LEIE = 0.",
                    "verdict": "CONFIRMED_WITH_CAVEAT",
                },
                {
                    "id": "w21-cms-03",
                    "npi": "1528128949",
                    "name": "Said I. Jacob, MD",
                    "city": "Glendora",
                    "specialty": "Psychiatry",
                    "open_payments_2023_2025_usd": 594_880.05,
                    "open_payments_tx_count": 1294,
                    "non_ce_speaker_usd": 495_124.40,
                    "partd_cy2024_usd": 3_166_410.27,
                    "partb_cy2024_usd": 275_414.53,
                    "key_overlap": "#2 CA Ingrezza ($1.82M, 15.41x median); 77.3% ($2.45M) of Part D in 5 exact sponsored drugs (Ingrezza, Austedo XR, Austedo, Vraylar, Rexulti)",
                    "clinical_context": "Disclosed speaking/consulting is legal; OIG LEIE = 0, 0 DOJ/OIG charges. An unrelated 1993 Medical Board of California 3-year probation stipulation (license restored) is 33 years old and must not be conflated with current Medicare prescribing.",
                    "verdict": "CONFIRMED_WITH_CAVEAT",
                },
                {
                    "id": "w21-cms-04",
                    "npi": "1730418849",
                    "name": "Nikolas J. London, MD (Retina Consultants San Diego)",
                    "city": "San Diego",
                    "specialty": "Ophthalmology",
                    "open_payments_2023_2025_usd": 234_626.99,
                    "open_payments_tx_count": 138,
                    "partb_cy2024_usd": 8_315_598.27,
                    "partb_cy2024_drugs_usd": 7_119_883.00,
                    "key_overlap": "3-for-3 manufacturer match (94.8% Open Payments from Roche/Genentech, Apellis & Astellas; $6.37M = 89.4% Part B drugs: #1 CA Vabysmo $4.46M, #2 CA Syfovre $1.62M, Izervay $291K)",
                    "clinical_context": "Vitreoretinal surgeon at Retina Consultants San Diego (Wills Eye fellowship) and PI on TENAYA/LUCERNE & AdaptDx Pro clinical trials; high intravitreal biologic spend is clinically expected for a major retina practice; OIG LEIE = 0.",
                    "verdict": "CONFIRMED_WITH_CAVEAT",
                },
            ],
        },
        "high_velocity_practice_context_outliers": {
            "count": 2,
            "practitioners": [
                {
                    "id": "w21-cms-05",
                    "npi": "1558648550",
                    "name": "Shane Manalang, PA",
                    "practice_affiliation": "Vortex Mental Health (12-provider Southern California multi-SNF psychiatric group in Long Beach/Lynwood/Torrance)",
                    "city": "Lynwood",
                    "partd_cy2024_usd": 8_830_469.51,
                    "partd_cy2023_usd": 2_274_247.60,
                    "partd_yoy_multiple": 3.88,
                    "ingrezza_cy2024_usd": 7_043_532.00,
                    "ingrezza_vs_ca_median": 59.77,
                    "partb_cy2024_usd": 1_619_336.59,
                    "partb_snf_visits_cy2024": 24_003,
                    "snf_visits_per_calendar_day": 65.8,
                    "open_payments_2023_2025_usd": 740.34,
                    "mandatory_context": (
                        "CMS Medicare Revalidation records show Manalang practices within Vortex Mental Health "
                        "(a 12-provider Southern California multi-SNF psychiatric group). This multi-SNF group-practice "
                        "context may reflect group-wide prescribing/billing concentration or supervisory billing under "
                        "one PA NPI alongside the extreme 24,003 SNF-visit and $7.04M Ingrezza (#1 CA, 59.8x median) "
                        "statistical outlier; OIG LEIE = 0 exclusions, no allegation of fraud."
                    ),
                    "verdict": "CONFIRMED_WITH_CAVEAT",
                },
                {
                    "id": "w21-cms-06",
                    "npi": "1952181596",
                    "name": "Ilze Mungovan, NP",
                    "practice_affiliation": "Infusion4Health (NPI 1508262213, Thousand Oaks multi-specialty ambulatory infusion therapy clinic)",
                    "city": "Thousand Oaks",
                    "nppes_enumeration_date": "2023-10-02",
                    "partb_cy2023_usd": 2_329_569.11,
                    "partb_cy2024_usd": 12_437_472.13,
                    "partb_15mo_cumulative_usd": 14_767_041.24,
                    "partb_yoy_multiple": 5.34,
                    "partb_cy2024_drugs_usd": 12_293_620.83,
                    "partb_cy2024_drug_share_pct": 98.8,
                    "biologic_count": 26,
                    "mandatory_context": (
                        "Live NPI cross-referencing links Ilze Mungovan, FNP-C directly to Infusion4Health "
                        "(NPI 1508262213), a multi-specialty ambulatory infusion therapy clinic in Thousand Oaks, CA. "
                        "This affiliation explains why 26 multi-specialty biologics across 6 specialties (incl. #1 CA "
                        "Leqvio $1.66M, Gamunex-C IVIG $1.05M, Ocrevus $967K) are billed under a single NP NPI whose "
                        "personal NPPES profile still lists her residential condo address (159 Greenmeadow Dr). Framed "
                        "strictly as an extreme single-NPI infusion-center billing concentration and NPPES "
                        "practice-location accuracy anomaly — NOT a solo NP operating out of a condo; OIG LEIE = 0, no allegation of fraud."
                    ),
                    "verdict": "CONFIRMED_WITH_CAVEAT",
                },
            ],
        },
    }
    _assert_hygiene_clean(result, "track1_cms_open_payments_and_outliers")
    return result


def compute_track2_irs_2021_2022_xml(
    irs_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 2: Untapped 2021 & 2022 IRS TEOS Form 990 XML Archives (1,023,433 Returns, 6 Verified Hits)."""
    by_id = {d["id"]: d for d in irs_data["discoveries"]}
    assert len(by_id) == 6

    iila = by_id["w21-irs-01"]
    cwsl = by_id["w21-irs-02"]
    icohs = by_id["w21-irs-03"]
    kyjo = by_id["w21-irs-04"]
    ccm = by_id["w21-irs-05"]
    cads = by_id["w21-irs-06"]

    assert iila["headline_metric_usd"] == 1_190_000
    assert iila["exact_xml_fields"]["GovernmentGrantsAmt"] == 12_803_623
    assert cwsl["headline_metric_usd"] == 299_000
    assert cwsl["exact_xml_fields"]["GovernmentGrantsAmt"] == 2_058_886
    assert icohs["headline_metric_usd"] == 1_650_030
    assert icohs["exact_xml_fields"]["VotingMembersIndependentCnt"] == 0
    assert kyjo["headline_metric_usd"] == 87_600
    assert kyjo["exact_xml_fields"]["NetAssetsOrFundBalancesEOYAmt"] == 4_266
    assert ccm["headline_metric_usd"] == 3_096_900
    assert ccm["exact_xml_fields"]["NetAssetsOrFundBalancesEOYAmt"] == -39_291
    assert cads["headline_metric_usd"] == 444_408
    assert cads["exact_xml_fields"]["GovernmentGrantsAmt"] == 2_473_030

    for cid in by_id:
        assert verdicts_by_id[cid]["verdict"] in {
            "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            "CONFIRMED_WITH_CAVEAT",
        }

    result = {
        "aggregation_policy": "non_additive",
        "archives_scanned": ["2022_TEOS_XML_01A.zip", "2021_TEOS_XML_01A.zip"],
        "total_xml_returns_scanned": 1_023_433,
        "ca_gov_funded_filings_scanned": 16_231,
        "discoveries_count": 6,
        "records": [
            {
                "id": "w21-irs-01",
                "org_name": "International Institute of Los Angeles",
                "ein": "95-1641446",
                "tax_yr": "2020",
                "xml_object_id": "202211159349302081",
                "category": "Sworn Part VI Line 5 Material Diversion of Public Funds",
                "diverted_amount_usd": 1_190_000,
                "gov_grants_usd": 12_803_623,
                "total_revenue_usd": 14_413_283,
                "ty2024_recovery_note": "ProPublica TY2024 confirms recovery to $24.24M revenue and $8.94M ending net assets.",
                "caveat": "Verbatim Schedule O notes management stated the ~$1,190,000 in unauthorized disbursements of contractually held public funds 'may be recoverable under existing insurance coverages'; no allegation regarding specific perpetrators.",
                "verdict": verdicts_by_id["w21-irs-01"]["verdict"],
            },
            {
                "id": "w21-irs-02",
                "org_name": "California Western School of Law",
                "ein": "95-2944594",
                "tax_yr": "2020",
                "xml_object_id": "202211539349300741",
                "category": "Sworn Part VI Line 5 External Wire-Fraud Victimhood",
                "gross_wire_fraud_usd": 299_000,
                "insurance_recovery_usd": 218_000,
                "net_unrecovered_loss_usd": 81_000,
                "gov_grants_usd": 2_058_886,
                "usaspending_sampled_usd": 13_516_274.09,
                "caveat": "VICTIM OF EXTERNAL WIRE FRAUD: The School reported a single Sept. 2020 external wire fraud of $299,000, hired an outside investigative firm, took corrective action, and recovered $218,000 (72.9%) via insurance leaving an $81,000 net unrecovered loss; zero insider wrongdoing.",
                "verdict": verdicts_by_id["w21-irs-02"]["verdict"],
            },
            {
                "id": "w21-irs-03",
                "org_name": "ICOHS College",
                "ein": "27-2176329",
                "tax_yr": "2021",
                "xml_object_id": "202212449349301681",
                "category": "Schedule L Part II/IV Insider Loan & Lease (0/3 -> 0/6 Independent Board)",
                "loan_original_principal_usd": 1_650_030,
                "loan_balance_due_usd": 1_446_442,
                "annual_building_lease_usd": 312_000,
                "gov_grants_usd": 422_467,
                "usaspending_ed_grants_usd": 829_428.00,
                "board_independence_ty21": "0 of 3",
                "board_independence_fy25": "0 of 6",
                "coi_policy_ty21": False,
                "caveat": "Sworn TY2021 Schedule L reported the $1,650,030 Executive Director building-financing loan as board-approved, written, and not in default. Follow-up IRS/FAC filings confirm 0/6 independent directors persisted through FY2025 alongside FY2024 (4 findings, material weakness) and FY2025 (2 findings) FAC Single Audit control weaknesses; no allegation of illegality.",
                "verdict": verdicts_by_id["w21-irs-03"]["verdict"],
            },
            {
                "id": "w21-irs-04",
                "org_name": "Kyjo Enterprises Inc.",
                "ein": "16-1772058",
                "tax_yr": "2021",
                "xml_object_id": "202232429349301563",
                "category": "Unwritten Schedule L Part II Insider Loans (2,053.4% of Net Assets) & Operational Collapse",
                "unwritten_insider_loans_usd": 87_600,
                "ed_home_rent_usd": 22_200,
                "gov_grants_usd": 1_731_809,
                "net_assets_ty21_usd": 4_266,
                "fy2025_collapse_note": "Revenue fell from $4.24M (TY21) to $762K (TY24) and $0 revenue / $55K expenses in FY2025 (filed Nov. 16, 2026).",
                "caveat": "Sworn TY2021 Schedule L marked both unwritten (WrittenAgreementInd=false) cash-flow loans ($65,000 to Shirley Jordan; $22,600 to Believe Inspre Gr) as board-approved and not in default; no allegation of illegality.",
                "verdict": verdicts_by_id["w21-irs-04"]["verdict"],
            },
            {
                "id": "w21-irs-05",
                "org_name": "Christ-Centered Ministries",
                "ein": "95-4712641",
                "tax_yr": "2020",
                "xml_object_id": "202123199349324137",
                "category": "Schedule L Part IV Related-Party LLC Payments ($3.10M) & Retroactively Reinstated IRS Revocation",
                "schedule_l_part_iv_usd": 3_096_900,
                "gov_grants_usd": 2_175_000,
                "net_assets_ty20_usd": -39_291,
                "ty2024_growth_note": "Revenue grew to $26.16M with +$1.20M net assets by TY2024.",
                "irs_reinstatement_note": "May 15, 2024 IRS auto-revocation (posted Aug. 12, 2024) was RETROACTIVELY REINSTATED to May 15, 2024 (active 501(c)(3), ruling date Oct. 2024).",
                "caveat": "All TY2020 related-party transactions to CEO Troy Vaughn / Arise Global LLC / Manna Feast LLC were disclosed on Schedule L, Manna Feast describes itself as a connected social enterprise, the May 15, 2024 IRS auto-revocation was retroactively reinstated to May 15, 2024, and no allegation of illegality is made.",
                "verdict": verdicts_by_id["w21-irs-05"]["verdict"],
            },
            {
                "id": "w21-irs-06",
                "org_name": "CADS Inc.",
                "ein": "77-0426004",
                "tax_yr": "2020",
                "xml_object_id": "202123129349305152",
                "category": "Schedule L Part IV Related-Party Rent (97.5% Gov-Funded, 2/5 Independent Board, No COI)",
                "schedule_l_rent_usd": 444_408,
                "gov_grants_usd": 2_473_030,
                "gov_grant_share_pct": 97.5,
                "net_assets_ty20_usd": 2_525,
                "ty2021_trough_usd": -100_473,
                "ty2024_recovery_usd": 88_372,
                "caveat": "The $444,408 lease to President Robert Norton's BDN Properties LLC was disclosed on Schedule L for residential/sober-living program buildings; net assets recovered to +$88,372 by TY2024; no allegation of illegality.",
                "verdict": verdicts_by_id["w21-irs-06"]["verdict"],
            },
        ],
    }
    _assert_hygiene_clean(result, "track2_irs_2021_2022_xml")
    return result


def compute_track3_usaspending_and_oag_gap(
    usa_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 3: Live USAspending.gov (2021–2026) x IRS Auto-Revocation & CA OAG Screening Gap (4 Approved; 2 Rejected Excluded)."""
    by_id = {h["id"]: h for h in usa_data["hits"]}
    assert len(by_id) == 6

    # Confirm the two rejected candidates are explicitly rejected in the skeptic verdict and excluded here
    for rid in REJECTED_IDS:
        assert verdicts_by_id[rid]["verdict"] == "REJECT"

    approved_ids = ["w21-usa-01", "w21-usa-02", "w21-usa-03", "w21-usa-05"]
    for aid in approved_ids:
        assert verdicts_by_id[aid]["verdict"] == "CONFIRMED_WITH_CAVEAT"

    ondm = by_id["w21-usa-01"]
    mbao = by_id["w21-usa-02"]
    cvcr = by_id["w21-usa-03"]
    sunrise = by_id["w21-usa-05"]

    assert ondm["public_funds_verified"]["total_obligated_usd"] == 2_000_000.0
    assert ondm["public_funds_verified"]["total_outlaid_usd"] == 2_000_000.0
    assert mbao["public_funds_verified"]["total_obligated_usd"] == 225_000.0
    assert mbao["public_funds_verified"]["total_outlaid_usd"] == 188_302.5
    assert cvcr["public_funds_verified"]["total_obligated_usd"] == 315_500.0
    assert cvcr["public_funds_verified"]["total_outlaid_usd"] == 315_500.0
    assert sunrise["public_funds_verified"]["total_obligated_usd"] == 2_992_750.0
    assert sunrise["public_funds_verified"]["total_outlaid_usd"] == 1_100_000.0

    result = {
        "aggregation_policy": "non_additive",
        "approved_hit_count": 4,
        "rejected_and_excluded_count": 2,
        "ca_oag_data_legend_correction": (
            "Per the California Attorney General's official Charity Registration Reports Data Legend "
            "(Aug. 25, 2026), 'Current Issuance Date' is the initial registration approval date, NOT "
            "the date a charity became Delinquent, Suspended, or Revoked. Two candidates whose latest "
            "obligations occurred in 2023 were therefore rejected and strictly excluded from Wave 21, "
            "and all remaining CA OAG x USAspending hits are framed strictly around CURRENT Dec. 2026 "
            "CA OAG registry status overlapping active 2025–2026 federal grants or verified FY2024 Form 990 "
            "governance anomalies, reflecting a federal-state screening gap (federal agencies check "
            "SAM.gov and IRS 501(c)(3) status, not CA OAG)."
        ),
        "records": [
            {
                "id": "w21-usa-01",
                "entity_name": "One Nation Dream Makers",
                "ein": "82-2267805",
                "uei": "PCRMBQJGZ186",
                "city": "Livermore",
                "fain": "90XP0592",
                "obligated_usd": 2_000_000.0,
                "outlaid_usd": 2_000_000.0,
                "obligation_date": "2023-08-30",
                "period_of_performance": "2023-08-31 to 2025-08-30",
                "irs_auto_revocation_date": "2025-05-15",
                "irs_revocation_posted_date": "2025-08-12",
                "irs_reinstated": False,
                "alameda_county_agenda_date": "2025-09-09",
                "alameda_county_allocation_usd": 1_500.0,
                "caveat": (
                    "The $2,000,000 HHS/ACF Congressional Directive earmark was obligated Aug. 30, 2023 "
                    "(PRE-revocation); IRS auto-revocation occurred mid-grant on May 15, 2025 (3.5 months "
                    "before grant end) after 3 consecutive unfiled Form 990s (TY2022–TY2024). The subsequent "
                    "Sept. 9, 2025 Alameda County District 1 agenda allocation was exactly $1,500; no allegation of fraud."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w21-usa-02",
                "entity_name": "Methyl Bromide Alternatives Outreach",
                "ein": "77-0383997",
                "uei": "NDXNQPPT96S9",
                "city": "Fresno",
                "ca_oag_reg_number": "095515",
                "ca_oag_current_status_dec_2026": "Revoked (May Not Operate or Solicit)",
                "irs_501c3_status": "Active IRS 501(c)(3) (TY2024 Form 990 filed)",
                "obligated_usd": 225_000.0,
                "outlaid_usd": 188_302.5,
                "latest_obligation_date": "2026-04-29",
                "latest_obligation_usd": 50_000.0,
                "caveat": (
                    "Currently listed as 'Revoked' on the Dec. 2026 CA OAG May Not Operate CSV while "
                    "receiving active 2023–2026 USDA/ARS conference grants (incl. $50,000 obligated Apr. 29, 2026). "
                    "MBAO is an active IRS 501(c)(3), and federal agencies check SAM.gov/IRS standing rather than "
                    "CA OAG — framed strictly as a federal-state charity oversight gap, NOT illegal federal awarding."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w21-usa-03",
                "entity_name": "Central Valley Community Resources, Inc.",
                "ein": "45-4819445",
                "uei": "LG7LD2LLJLZ9",
                "city": "Riverbank / Modesto",
                "ca_oag_reg_number": "CT0202788",
                "ca_oag_current_status_dec_2026": "Revoked (May Not Operate or Solicit)",
                "irs_501c3_status": "Active IRS 501(c)(3)",
                "obligated_usd": 315_500.0,
                "outlaid_usd": 315_500.0,
                "award_count": 6,
                "latest_obligation_date": "2026-03-18",
                "latest_obligation_usd": 60_000.0,
                "caveat": (
                    "Currently listed as 'Revoked' on the Dec. 2026 CA OAG May Not Operate CSV while "
                    "receiving 6 consecutive annual IRS VITA grants (2021–2026, incl. $60,000 on Mar. 18, 2026). "
                    "CVCR is an active IRS 501(c)(3), and IRS VITA checks federal SAM.gov/IRS status rather than "
                    "state charity registries — framed strictly as a federal-state charity oversight gap, NOT illegal federal awarding."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w21-usa-05",
                "entity_name": "Sunrise Community Counseling Center",
                "ein": "95-3128532",
                "uei": "RG9QDSH62131",
                "city": "Los Angeles",
                "ca_oag_reg_number": "020781",
                "ca_oag_current_status_dec_2026": "Delinquent (May Not Operate or Solicit)",
                "irs_501c3_status": "Active IRS 501(c)(3) (TY2024 Form 990 filed)",
                "samhsa_obligated_usd": 2_992_750.0,
                "samhsa_outlaid_usd": 1_100_000.0,
                "fy2024_990_program_ratio_pct": 33,
                "fy2024_990_officer_pay_pct": 46,
                "fy2024_990_officer_pay_usd": 276_000,
                "fy2024_990_total_expenses_usd": 601_689,
                "fy2024_990_independent_board": "0 of 1",
                "fy2024_990_unaudited_statements": True,
                "asset_drop_ty22_to_ty24_pct": 75.5,
                "caveat": (
                    "Anchored on verified FY2024 Form 990 governance/efficiency red flags (33% program-expense "
                    "ratio, 46% officer/key-staff pay [$276K of $602K], 0/1 independent voting board member, "
                    "unaudited financial statements, 75.5% asset drop from $357K to $87.4K) paired with current "
                    "Dec. 2026 CA OAG Delinquency following $2.99M in SAMHSA awards (mod through June 2025). "
                    "Active IRS 501(c)(3); federal agencies do not screen CA OAG."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
        ],
    }
    _assert_hygiene_clean(result, "track3_usaspending_and_oag_gap")
    return result


def compute_track4_la_checkbook_and_fac(
    fac_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 4: City of LA Checkbook x IRS/CA OAG Charities & 5 GSA FAC FY2025 Untapped-Sector Audits (6 Hits)."""
    by_id = {d["id"]: d for d in fac_data["discoveries"]}
    assert len(by_id) == 6

    la_cb = by_id["w21-la-checkbook-oag-delinquent-suspended-revoked-charities-2018-2026"]
    laccd = by_id["w21-fac-laccd-fy25-297k-extrapolated-qc-100pct-missing-time-effort"]
    el_bethel = by_id["w21-fac-el-bethel-terrace-sf-hud-260k-unauthorized-prepayments-fy25"]
    hw_tac = by_id["w21-fac-hollywood-west-tac-la-hud-5-mod-opinions-130k-qc-fy25"]
    mariposa = by_id["w21-fac-mariposa-county-4yr-qualified-gaap-233m-sefa-error-fy22-25"]
    csula = by_id["w21-fac-csula-uas-fy25-qualified-opinion-six-major-programs"]

    for cid in by_id:
        assert verdicts_by_id[cid]["verdict"] == "CONFIRMED_WITH_CAVEAT"

    assert len(la_cb["cohort_entities"]) == 9
    assert laccd["amount_low_usd"] == 86_783 and laccd["amount_high_usd"] == 296_741
    assert el_bethel["amount_low_usd"] == 220_000 and el_bethel["amount_high_usd"] == 260_000
    assert hw_tac["amount_low_usd"] == 130_300 and hw_tac["amount_high_usd"] == 130_300
    assert mariposa["amount_low_usd"] == 2_330_246 and mariposa["amount_high_usd"] == 14_491_448
    assert csula["amount_low_usd"] == 25_624_193

    result = {
        "aggregation_policy": "non_additive",
        "discoveries_count": 6,
        "la_checkbook_sanctioned_charities": {
            "id": "w21-la-checkbook-oag-delinquent-suspended-revoked-charities-2018-2026",
            "charity_count": 9,
            "proven_post_irs_revocation_usd": 286_093.43,
            "proven_post_irs_revocation_entity": "Antioch Mentor Program (EIN 47-2266265; IRS auto-revoked 2019-04-15, unreinstated; 11 CD14 payments Apr. 25, 2019–Oct. 29, 2024; also currently CA OAG Suspended)",
            "cumulative_currently_oag_listed_usd": 1_512_402.96,
            "payment_window": "FY2018–FY2027 (through Oct. 22, 2026)",
            "contemporaneous_2026_disbursements": [
                "Hurting and Hungry Charity (CT0275020, Delinquent): $100,000 paid Oct. 22, 2026 ($480,000 cumulative)",
                "Granada Hills Community Foundation (CT0230537, Delinquent): paid through Apr. 8, 2026 ($158,400 cumulative)",
                "Union de Vecinos (125285, Revoked): $24,000 paid Apr. 8, 2026",
                "Just Who I Am (CT0286620, Delinquent): $20,000 paid Aug. 7, 2026",
            ],
            "caveat": (
                "Because CA OAG 'Current Issuance Date' is the initial registration approval date (not the "
                "sanction start date), only the $286,093.43 paid to Antioch Mentor Program is 100% proven "
                "post-IRS-auto-revocation (revoked Apr. 15, 2019, unreinstated). The $1,512,402.96 cumulative "
                "total represents FY2018–FY2027 payments to 9 charities CURRENTLY listed on the Dec. 2026 CA "
                "OAG May Not Operate CSV (including contemporaneous 2026 disbursements). OAG delinquency does "
                "not by itself prove fraud or non-delivery of services."
            ),
            "verdict": "CONFIRMED_WITH_CAVEAT",
        },
        "fac_fy2025_single_audits": [
            {
                "id": "w21-fac-laccd-fy25-297k-extrapolated-qc-100pct-missing-time-effort",
                "auditee_name": "Los Angeles Community College District",
                "existing_entity_id": "ent-laccd-buildlaccd",
                "report_id": "2025-06-GSAFAC-0000405185",
                "fac_accepted_date": "2026-03-17",
                "sefa_usd": 279_506_130,
                "known_qc_usd": 86_783,
                "extrapolated_qc_usd": 296_741,
                "findings_count": 8,
                "caveat": (
                    "GC=Yes FAC CLERICAL ARTIFACT: FAC metadata lists is_going_concern_included=Yes, but "
                    "verbatim PDF review confirms NO Going Concern emphasis-of-matter paragraph exists (only "
                    "standard boilerplate) — NOT claimed as a going-concern warning. Linked to existing entity "
                    "ent-laccd-buildlaccd; distinct FY2025 federal grant audit vs. 2001–2017 bond case."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w21-fac-el-bethel-terrace-sf-hud-260k-unauthorized-prepayments-fy25",
                "auditee_name": "El Bethel Terrace, Inc.",
                "report_id": "2025-06-GSAFAC-0000407210",
                "fac_accepted_date": "2026-03-09",
                "sefa_usd": 8_962_507,
                "fy25_qc_usd": 220_000,
                "cumulative_cap_usd": 260_000,
                "opinion": "Qualified Opinion + Material Weakness on ALN 14.155 ($5,363,063)",
                "caveat": (
                    "Management agreed with Finding 2025-001 (Code H), ended the unauthorized mortgage "
                    "principal prepayments in Aug. 2025, and is requesting retroactive HUD authorization to "
                    "disburse $260,000 from Residual Receipts; regulatory noncompliance, NOT personal enrichment or fraud."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w21-fac-hollywood-west-tac-la-hud-5-mod-opinions-130k-qc-fy25",
                "auditee_name": "Hollywood West Tenant Action Committee",
                "report_id": "2025-06-GSAFAC-0000427905",
                "fac_accepted_date": "2026-11-06",
                "sefa_usd": 9_917_775,
                "questioned_costs_usd": 130_300,
                "opinion": "Qualified Opinions on BOTH ALN 14.122 & 14.135 across 5 modified-opinion findings + Material Weakness",
                "caveat": (
                    "Management formally disagreed with Finding 2025-001 (contending the $122,312 transfer "
                    "followed a Dec. 2024 $17.9M FHA loan closing that established a separate $84,000 replacement "
                    "reserve with Lument Real Estate Capital); the auditor maintained the Qualified Opinion "
                    "because management failed to produce signed written HUD consent."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w21-fac-mariposa-county-4yr-qualified-gaap-233m-sefa-error-fy22-25",
                "auditee_name": "County of Mariposa",
                "report_id": "2025-06-GSAFAC-0000418029",
                "fac_accepted_date": "2026-05-11",
                "sefa_fy25_usd": 14_491_448,
                "sefa_4yr_usd": 60_733_238,
                "gross_sefa_misstatement_usd": 2_330_246,
                "questioned_costs_usd": 0,
                "caveat": (
                    "Formal questioned costs = $0, major federal programs received Unmodified compliance "
                    "opinions after auditor-assisted SEFA corrections, and the 4th consecutive Qualified GAAP "
                    "opinion applies specifically to Aggregate Remaining Fund Information (Fiduciary Funds — "
                    "non-implementation of GASB Statement No. 84), while Governmental and Business-Type "
                    "Activities received Unmodified opinions. Liability Risk Management ISF deficit improved to -$100,149."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w21-fac-csula-uas-fy25-qualified-opinion-six-major-programs",
                "auditee_name": "Cal State L.A. University Auxiliary Services, Inc.",
                "report_id": "2025-06-GSAFAC-0000412057",
                "fac_accepted_date": "2026-03-30",
                "sefa_fy25_usd": 25_624_193,
                "sefa_yoy_growth_pct": 49.4,
                "qualified_major_programs_count": 6,
                "known_qc_threshold_note": "Formal known questioned costs did not exceed the $25,000 reporting threshold",
                "caveat": (
                    "Formal known questioned costs did not exceed the $25,000 reporting threshold (though "
                    "auditors warned questioned costs may exist due to lack of subrecipient monitoring); "
                    "findings reflect grant-administration and internal-control breakdowns during a +49.4% "
                    "federal funding surge, NOT confirmed fraud."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
        ],
    }
    _assert_hygiene_clean(result, "track4_la_checkbook_and_fac")
    return result


def build_wave21_headline_discoveries() -> list[dict[str, Any]]:
    """Build 4 featured Wave 21 forensic discoveries (bringing featured total 95 -> 99)."""
    discoveries = [
        {
            "id": "fd-wave21-cms-open-payments-and-biologic-outliers",
            "module": "hidden_blindspots",
            "kicker": "Wave 21 · CMS Open Payments (2023–2025) × Medicare Part D/B (CY24) & Group-Practice Outliers",
            "stat_display": "$2.51M Open Payments (4 KOLs) · $7.04M Ingrezza (Vortex) · $12.44M Infusion4Health",
            "title": "CMS Open Payments × Medicare Prescribing Concentration (4 Specialists, $2.51M), Vortex Mental Health PA ($7.04M Ingrezza / 24,003 SNF Visits) & Infusion4Health NP ($12.44M Part B)",
            "summary": (
                "Live cross-referencing of CMS Open Payments (2023–2025), Medicare Part D/B (CY2024), NPPES v2.1, "
                "and HHS OIG LEIE (0 exclusions, 0 DOJ/OIG charges) surfaced 6 unreported practitioner-level "
                "concentration patterns with full practice-arrangement context: (1) Four legitimate high-volume "
                "specialists and clinical-trial PIs — Dr. Tien Q. Nguyen ($811.2K Open Payments; #1 CA Skyrizi Pen "
                "$1.20M & Dupixent Pen $1.10M), Dr. Sandeep K. Thakkar ($868.4K; #2 CA Nuplazid $1.97M), Dr. Said "
                "I. Jacob ($594.9K; #2 CA Ingrezza $1.82M; 77.3% in 5 sponsored drugs), and Dr. Nikolas J. London "
                "($234.6K; 3-for-3 match on $6.37M Vabysmo/Syfovre/Izervay) — illustrate legal, disclosed Sunshine "
                "Act financial-relationship and prescribing-concentration correlations (NOT kickbacks or fraud); "
                "(2) Lynwood PA Shane Manalang (practicing within 12-provider multi-SNF psychiatric group Vortex "
                "Mental Health) logged $8.83M Part D (#1 CA Ingrezza $7.04M = 59.8x median) and 24,003 CY24 SNF "
                "visits under one PA NPI; and (3) Thousand Oaks NP Ilze Mungovan (affiliated with multi-specialty "
                "ambulatory infusion clinic Infusion4Health, NPI 1508262213) billed $12.44M CY24 Part B ($14.77M "
                "over 15 mos) across 26 biologics while NPPES still listed her residential condo address (single-NPI "
                "infusion-center concentration and NPPES accuracy anomaly, NOT a condo clinic). Strictly non-additive."
            ),
            "ethics_tag": "Strictly Non-Additive · 0 OIG LEIE Exclusions · 0 DOJ Charges (Practice Context Disclosed)",
            "source_url": "https://openpaymentsdata.cms.gov/",
            "source_label": "CMS Open Payments (2023–2025), CMS Part D/B CY24 APIs, NPPES v2.1 & HHS OIG LEIE",
        },
        {
            "id": "fd-wave21-irs-2021-2022-xml-diversions-and-self-dealing",
            "module": "nonprofit_990",
            "kicker": "Wave 21 · Untapped 2021 & 2022 IRS TEOS Form 990 XML Archives (1,023,433 Returns)",
            "stat_display": "$1.19M IILA · $299K Cal Western (Victim) · $1.65M ICOHS · $3.10M CCM · $444K CADS",
            "title": "Untapped 2021–2022 IRS 990 XMLs: IILA $1.19M Public-Funds Diversion, Cal Western $299K Wire-Fraud Victim, ICOHS $1.65M ED Loan (0/6 Indep. Board), Kyjo Unwritten Loans & CCM/CADS Related-Party LLCs",
            "summary": (
                "Bulk mining of 1,023,433 XML returns across previously untapped 2022_TEOS_XML_01A.zip and "
                "2021_TEOS_XML_01A.zip (16,231 CA government-funded filings) surfaced 6 unreported sworn disclosures: "
                "(1) International Institute of Los Angeles (EIN 95-1641446; $12.80M GovGrants) disclosed ~$1,190,000 "
                "in unauthorized disbursements of contractually held public funds ('may be recoverable under existing "
                "insurance coverages'; recovered to $8.94M net assets by TY24); (2) California Western School of Law "
                "(EIN 95-2944594) was a VICTIM of external wire fraud ($299,000 gross, $218,000 insurance recovery, "
                "$81,000 net loss, zero insider wrongdoing); (3) ICOHS College (EIN 27-2176329) reported a $1,650,030 "
                "board-approved written loan ($1.45M balance = 71.7% of net assets) + $312K lease to its Executive "
                "Director under a 0/3 independent board (persisting at 0/6 through FY25 alongside FY24–FY25 FAC control "
                "findings); (4) Kyjo Enterprises (EIN 16-1772058) reported $87,600 in 2 unwritten insider cash-flow "
                "loans (2,053.4% of $4,266 net assets) before collapsing to $0 revenue in FY25; (5) Christ-Centered "
                "Ministries (EIN 95-4712641) disclosed $3,096,900 to CEO Troy Vaughn's LLCs during a -$39K net-assets "
                "year (May 15, 2024 IRS auto-revocation was retroactively reinstated to May 15, 2024; grew to $26.16M "
                "rev / +$1.20M net assets in TY24); and (6) CADS Inc. (EIN 77-0426004; 97.5% gov-funded) disclosed "
                "$444,408 rent to President Robert Norton's LLC under a 2/5 non-independent board with no COI policy. "
                "Strictly non-additive."
            ),
            "ethics_tag": "Strictly Non-Additive · Raw 2021–2022 IRS TEOS XML Verified (Victimhood & Reinstatement Noted)",
            "source_url": "https://apps.irs.gov/pub/epostcard/990/xml/2022/2022_TEOS_XML_01A.zip",
            "source_label": "IRS 2021–2022 TEOS Form 990 XMLs, IRS Auto-Revocation Zip, ProPublica & USAspending.gov",
        },
        {
            "id": "fd-wave21-usaspending-revocation-and-oag-screening-gap",
            "module": "payroll_it",
            "kicker": "Wave 21 · Live USAspending.gov (2021–2026) × IRS Auto-Revocation & CA OAG Screening Gap",
            "stat_display": "$2.0M ONDM (Mid-Grant Revoked) · $225K MBAO · $315.5K CVCR · $2.99M Sunrise (33% Prog.)",
            "title": "Federal-State Charity Oversight Gap: One Nation Dream Makers Mid-Grant IRS Revocation ($2.0M HHS + $1,500 Alameda Allocation), Revoked CA Charities Holding 2026 USDA/IRS Grants & Sunrise 33% Program Ratio",
            "summary": (
                "Cross-matching 5,000+ live USAspending.gov California awards against IRS Auto-Revocation and Dec. "
                "2026 CA OAG May Not Operate records (strictly excluding 2 rejected 2023-award candidates whose CA "
                "OAG 'Current Issuance Date' reflected initial registration, not sanction start) verified 4 federal-state "
                "oversight gaps: (1) One Nation Dream Makers (EIN 82-2267805) received a $2,000,000 HHS/ACF earmark "
                "BEFORE revocation (signed Aug. 30, 2023; 100% outlaid), was IRS auto-revoked mid-grant on May 15, "
                "2025 (unreinstated), and still appeared on the Sept. 9, 2025 Alameda County District 1 agenda for a "
                "$1,500 allocation; (2) Methyl Bromide Alternatives Outreach (EIN 77-0383997, active IRS 501(c)(3)) "
                "and (3) Central Valley Community Resources (EIN 45-4819445, active IRS 501(c)(3)) are CURRENTLY "
                "listed as 'Revoked' on CA OAG's Dec. 2026 registry while holding active 2026 federal grants (USDA "
                "$50K Apr. 29, 2026 / $225K total; IRS VITA $60K Mar. 18, 2026 / $315.5K across 6 years) — exposing "
                "that federal agencies screen SAM.gov/IRS rather than state charity registries; and (4) Sunrise "
                "Community Counseling Center (EIN 95-3128532, $2.99M SAMHSA, current Dec. 2026 CA OAG Delinquency) "
                "showed severe FY24 Form 990 red flags (33% program ratio, 46% officer pay, 0/1 independent board, "
                "unaudited statements, 75.5% asset drop). Strictly non-additive."
            ),
            "ethics_tag": "Strictly Non-Additive · Federal-State Screening Gap (No Illegal Federal Awarding Claimed)",
            "source_url": "https://www.usaspending.gov/award/ASST_NON_90XP0592_075",
            "source_label": "USAspending.gov API v2, IRS Auto-Revocation Zip, CA OAG Registry & Alameda County BOS",
        },
        {
            "id": "fd-wave21-la-checkbook-and-fac-fy25-audits",
            "module": "nonprofit_990",
            "kicker": "Wave 21 · City of LA Checkbook & GSA FAC FY2025 Untapped-Sector Single Audits",
            "stat_display": "$286K Post-IRS-Revocation LA · $297K LACCD · $220K/$130K HUD QC · $25.6M CSULA UAS",
            "title": "City of LA Checkbook ($286K Proven Post-IRS-Revocation / $1.51M to 9 OAG-Listed Charities) & Five Unreported FY2025 GSA FAC Audits (LACCD, El Bethel, Hollywood West, Mariposa & CSULA UAS)",
            "summary": (
                "Live mining of Checkbook L.A. (pggv-e4fn) and FY2025 GSA FAC primary audit PDFs surfaced 6 "
                "unreported accountability findings with full skeptic caveats: (1) City of Los Angeles paid "
                "$286,093.43 (11 CD14 payments, Apr. 2019–Oct. 2024) to Antioch Mentor Program 100% AFTER its "
                "unreinstated Apr. 15, 2019 IRS auto-revocation (also currently CA OAG Suspended), and $1,512,402.96 "
                "cumulative (FY2018–FY2027 through Oct. 22, 2026) to 9 charities currently on CA OAG's Dec. 2026 "
                "May Not Operate list (incl. 2026 payments to Hurting & Hungry $100K Oct. 22, 2026, Granada Hills "
                "CF, Revoked Union de Vecinos, and Just Who I Am); (2) LACCD ($279.51M SEFA, linked to existing "
                "ent-laccd-buildlaccd) logged $296,741 extrapolated ($86,783 known) QC incl. 100% missing time-and-"
                "effort (22/22) at LA Southwest College (FAC GC=Yes flag confirmed clerical artifact — NO Going "
                "Concern in PDF); (3) SF HUD nonprofit El Bethel Terrace ($220K FY25 / $260K cumulative unauthorized "
                "mortgage prepayments, ended Aug. 2025) and (4) LA HUD nonprofit Hollywood West TAC ($130.3K QC, "
                "Qualified Opinions on both major HUD programs, management disagreed on 2025-001) drew Modified "
                "Opinions; (5) Mariposa County logged its 4th consecutive GASB 84 Fiduciary-Fund Qualified GAAP "
                "Opinion & $2.33M SEFA misstatement ($0 QC); and (6) Cal State L.A. UAS ($25.62M SEFA, +49.4%) drew "
                "Qualified GAAP + 6-program Qualified Compliance Opinions (known QC <$25K). Strictly non-additive."
            ),
            "ethics_tag": "Strictly Non-Additive · Live Checkbook L.A., IRS Revocation Zip & Verbatim FAC FY25 PDFs",
            "source_url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000405185",
            "source_label": "Checkbook L.A. (Socrata pggv-e4fn), CA OAG, IRS & GSA Federal Audit Clearinghouse",
        },
    ]
    assert len(discoveries) == 4
    _assert_hygiene_clean(discoveries, "wave21_headline_discoveries")
    return discoveries


def build_wave21_cases() -> list[dict[str, Any]]:
    """Build 12 skeptic-approved Wave 21 audited cases (strictly improper_payments or unverified_spending; 0 confirmed_fraud)."""
    cases: list[dict[str, Any]] = [
        # 1. CMS Open Payments x Prescribing Concentration (4 KOL Specialists)
        {
            "id": "w21-cms-open-payments-prescribing-concentration-four-ca-specialists-2023-2025",
            "title": "CMS Open Payments × Medicare Prescribing Concentration (4 CA Specialists): $2.51M in Legal Disclosed Industry Compensation Overlapping $26.78M CY2024 Part D/B Spend",
            "short_title": "4 CA Specialists: $2.51M Open Payments × $26.78M CY24",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Disclosed Sunshine Act Financial-Relationship & Prescribing Correlation (0 OIG Exclusions / 0 DOJ Charges)",
            "agency": "CMS Open Payments (2023–2025) & Medicare Part D / Part B (CY2024) — 4 California Specialists",
            "amount_low_usd": 2_509_093,
            "amount_high_usd": 26_782_058,
            "amount_display": "$2.51M Open Payments · $26.78M CY24",
            "amount_basis": (
                "Low bound = combined 2023–2025 CMS Open Payments general transfers across 4 California specialists "
                "($2,509,092.94: Nguyen $811,231.50; Thakkar $868,354.40; Jacob $594,880.05; London $234,626.99); "
                "High bound = combined CY2024 Medicare Part D + Part B utilization across the same 4 NPIs ($26,782,058.11). "
                "Strictly non-additive across payment types."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2023–2025",
            "era": "2018–2026",
            "region": "Southern California (Orange, Los Angeles & San Diego Counties)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive Sunshine Act transparency and Medicare utilization correlation. All four "
                "physicians are legitimate high-volume specialists and clinical-trial Principal Investigators with "
                "0 HHS OIG LEIE exclusions and 0 DOJ/OIG charges. Disclosed speaking and consulting compensation is "
                "legal; this entry documents verified financial-relationship and prescribing-concentration overlap, "
                "NOT kickbacks or fraud."
            ),
            "summary": (
                "Live cross-referencing of CMS Open Payments (2023–2025) and Medicare Part D/Part B (CY2024) "
                "identifies four previously unreported California specialist prescribing-concentration correlations "
                "(0 OIG LEIE exclusions, 0 DOJ/OIG charges): (1) Fountain Valley dermatologist Dr. Tien Q. Nguyen "
                "(NPI 1396741351, First OC Dermatology; 44-year specialist & 5-trial clinical-trial PI) received "
                "$811,231.50 in Open Payments (79.3% non-CE speaking) while generating $7.24M Part D + $709K Part B "
                "(#1 CA Skyrizi Pen $1.20M = 4.01x median; #1 CA Dupixent Pen $1.10M; Taltz $1.56M = 13.53x median); "
                "(2) Irvine movement-disorders neurologist Dr. Sandeep K. Thakkar (NPI 1740454586; Parkinson's "
                "Center of OC & clinical-trial PI on NCT08001721/Enroll-HD) received $868,354.40 (+58.8% to $370.2K "
                "in 2025) while generating $5.56M Part D + $1.51M Part B (#2 CA Nuplazid $1.97M = 23.05x median; "
                "Ingrezza $632K); (3) Glendora psychiatrist Dr. Said I. Jacob (NPI 1528128949; unrelated 1993 MBC "
                "3-year probation restored 33 years ago, not conflated) received $594,880.05 (83.2% non-CE speaking) "
                "with 77.3% ($2.45M) of his $3.17M CY24 Part D spend in 5 exact sponsored drugs (#2 CA Ingrezza "
                "$1.82M = 15.41x median); and (4) San Diego vitreoretinal surgeon Dr. Nikolas J. London (NPI "
                "1730418849, Retina Consultants San Diego; Wills Eye fellowship, TENAYA/LUCERNE PI) received "
                "$234,626.99 (94.8% from Roche/Genentech, Apellis & Astellas) while billing $8.32M Part B ($6.37M "
                "= 89.4% of Part B drugs in their exact 3 eye biologics: #1 CA Vabysmo $4.46M, #2 CA Syfovre $1.62M, "
                "Izervay $291K). Open Payments speaking/consulting is legal when disclosed; framed strictly as a "
                "documented financial-relationship and prescribing-concentration correlation."
            ),
            "where_money_went": [
                {
                    "entity": "Tien Q. Nguyen, MD (First OC Dermatology, NPI 1396741351)",
                    "role": "Dermatologist & Clinical-Trial PI (0 OIG Exclusions / 0 Charges)",
                    "amount_note": "$811,231.50 Open Payments (1,346 tx, 2023–2025); $7,244,213 CY24 Part D + $709,364 Part B (#1 CA Skyrizi Pen & Dupixent Pen).",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "Sandeep K. Thakkar, DO (NPI 1740454586)",
                    "role": "Movement-Disorders Neurologist & Trial PI (0 OIG Exclusions / 0 Charges)",
                    "amount_note": "$868,354.40 Open Payments (1,398 tx, 2023–2025); $5,559,945 CY24 Part D + $1,511,114 Part B (#2 CA Nuplazid $1.97M).",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "Said I. Jacob, MD (NPI 1528128949)",
                    "role": "Psychiatrist (0 OIG Exclusions / 0 Charges)",
                    "amount_note": "$594,880.05 Open Payments (1,294 tx, 2023–2025); $3,166,410 CY24 Part D (+46.7% YoY; 77.3% in 5 sponsored drugs; #2 CA Ingrezza).",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "Nikolas J. London, MD (Retina Consultants San Diego, NPI 1730418849)",
                    "role": "Vitreoretinal Surgeon & Clinical-Trial PI (0 OIG Exclusions / 0 Charges)",
                    "amount_note": "$234,626.99 Open Payments (138 tx, 94.8% Roche/Genentech, Apellis & Astellas); $8,315,598 CY24 Part B ($6.37M in Vabysmo/Syfovre/Izervay).",
                    "entity_type": "Healthcare Provider",
                },
            ],
            "oversight_findings": [
                "Live CMS Open Payments (2023–2025) & Part D/B CY2024 APIs verified every dollar to the penny across all 4 NPIs.",
                "Live HHS OIG LEIE check confirmed 0 exclusions and 0 DOJ/OIG enforcement actions across all 4 physicians.",
                "All 4 practitioners have legitimate high-volume subspecialty or clinical-trial PI credentials; Sunshine Act payments are legal when disclosed.",
            ],
            "agency_response": "No public enforcement action or OIG LEIE exclusion as of Dec. 26, 2026; public Sunshine Act transparency data.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "CMS Open Payments General Payments API (Program Years 2023–2025)",
                    "url": "https://openpaymentsdata.cms.gov/",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-26",
                },
                {
                    "title": "CMS Medicare Part D & Part B Provider Utilization APIs (CY 2024)",
                    "url": "https://data.cms.gov/provider-summary-by-type-of-service/medicare-part-d-prescribers",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-26",
                },
            ],
        },
        # 2. CMS High-Velocity Group-Practice / Infusion-Center Single-NPI Outliers (Manalang & Mungovan)
        {
            "id": "w21-cms-manalang-vortex-snf-ingrezza-and-mungovan-infusion4health-biologics-2023-2024",
            "title": "CMS Single-NPI Group-Practice & Infusion-Center Outliers: Vortex Mental Health PA Shane Manalang ($8.83M Part D / 24,003 SNF Visits) & Infusion4Health NP Ilze Mungovan ($12.44M Part B)",
            "short_title": "Manalang (Vortex) & Mungovan (Infusion4Health) Outliers",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Uncharged Single-NPI Utilization & NPPES Accuracy Outliers (0 OIG Exclusions / 0 DOJ Charges)",
            "agency": "CMS Medicare Part D & Part B (CY2023–CY2024) — Vortex Mental Health PA & Infusion4Health NP",
            "amount_low_usd": 10_449_806,
            "amount_high_usd": 14_767_041,
            "amount_display": "$10.45M Manalang · $14.77M Mungovan (15 Mos)",
            "amount_basis": (
                "Low bound = Shane Manalang, PA CY2024 combined Medicare Part D ($8,830,469.51) + Part B "
                "($1,619,336.59) = $10,449,806.10; High bound = Ilze Mungovan, NP 15-month cumulative Part B "
                "($2,329,569.11 CY23 + $12,437,472.13 CY24 = $14,767,041.24). Strictly non-additive across practitioners."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2023–2024",
            "era": "2018–2026",
            "region": "Los Angeles & Ventura Counties (Lynwood & Thousand Oaks)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive uncharged CMS statistical utilization and NPPES practice-location anomalies "
                "(0 OIG LEIE exclusions, 0 DOJ/OIG charges). Mandatory practice-arrangement disclosures: Shane "
                "Manalang, PA practices within Vortex Mental Health (12-provider multi-SNF psychiatric group); "
                "Ilze Mungovan, NP is affiliated with Infusion4Health (NPI 1508262213, Thousand Oaks ambulatory "
                "infusion therapy clinic) — NOT an independent residential-condo clinic."
            ),
            "summary": (
                "Live CMS Medicare Part D, Part B, NPPES v2.1, and Medicare Revalidation records identify two "
                "extreme single-NPI billing-concentration outliers in Southern California (0 OIG LEIE exclusions, "
                "0 DOJ charges): (1) Lynwood Physician Assistant Shane Manalang (NPI 1558648550) — who practices "
                "within Vortex Mental Health, a 12-provider Southern California multi-SNF psychiatric group in Long "
                "Beach/Lynwood/Torrance — surged 3.88x YoY in Part D to $8,830,469.51 in CY2024 ($7,043,532.00 = "
                "79.8% in Ingrezza alone: #1 in CA at 59.77x CA median and 5.63% of statewide Ingrezza spend) while "
                "billing $1,619,336.59 in Part B across 24,003 skilled-nursing-facility visits (65.8 visits/calendar "
                "day), a pattern that may reflect multi-SNF group-wide prescribing or supervisory billing under one "
                "PA NPI; and (2) Thousand Oaks Nurse Practitioner Ilze Mungovan (NPI 1952181596, enumerated Oct. 2, "
                "2023) — whom live NPI cross-referencing links directly to Infusion4Health (NPI 1508262213), a "
                "multi-specialty ambulatory infusion therapy clinic in Thousand Oaks — surged 5.34x from $2.33M "
                "(Oct.–Dec. CY23) to $12,437,472.13 in CY24 ($14.77M in 15 months; 98.8% = $12.29M across 26 "
                "multi-specialty biologics, #1 CA in Leqvio $1.66M, Gamunex-C IVIG $1.05M, and Ocrevus $967K) while "
                "her personal NPPES profile still listed her residential condo address (159 Greenmeadow Dr). Framed "
                "strictly as single-NPI group/infusion-center billing concentration and NPPES address-accuracy "
                "anomalies warranting CMS administrative review, NOT allegations of fraud."
            ),
            "where_money_went": [
                {
                    "entity": "Shane Manalang, PA (Vortex Mental Health, NPI 1558648550)",
                    "role": "Physician Assistant in 12-Provider Multi-SNF Psychiatric Group (0 OIG Exclusions)",
                    "amount_note": "$8,830,470 CY24 Part D (3.88x YoY; #1 CA Ingrezza $7.04M = 59.8x median) + $1,619,337 Part B (24,003 SNF visits).",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "Ilze Mungovan, NP (Infusion4Health Affiliation, NPI 1952181596 / 1508262213)",
                    "role": "Nurse Practitioner Affiliated with Thousand Oaks Ambulatory Infusion Clinic (0 OIG Exclusions)",
                    "amount_note": "$12,437,472 CY24 Part B ($14.77M over 15 mos; 98.8% across 26 biologics); NPPES lists residential condo address.",
                    "entity_type": "Healthcare Provider",
                },
            ],
            "oversight_findings": [
                "Live CMS Part D/B CY23–CY24 APIs verified all figures to the penny; HHS OIG LEIE confirmed 0 exclusions.",
                "Skeptic cross-check identified Vortex Mental Health (12-provider group) for Manalang and Infusion4Health (NPI 1508262213) for Mungovan.",
                "Highlights CMS's lack of automated group-vs-individual NPI attribution transparency and NPPES practice-location verification.",
            ],
            "agency_response": "No public enforcement action or OIG LEIE exclusion as of Dec. 26, 2026; warrants CMS NPPES/billing-attribution review.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "CMS Medicare Part B & Part D Provider Utilization APIs (CY 2023–2024)",
                    "url": "https://data.cms.gov/provider-summary-by-type-of-service/medicare-physician-other-practitioners",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-26",
                },
                {
                    "title": "CMS NPPES NPI Registry API v2.1 (NPIs 1558648550, 1952181596 & 1508262213)",
                    "url": "https://npiregistry.cms.hhs.gov/api/",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-26",
                },
            ],
        },
        # 3. IRS 2022 TEOS XML Sworn Diversions: IILA & Cal Western School of Law
        {
            "id": "w21-irs-iila-public-funds-diversion-and-cal-western-wire-fraud-2020-2024",
            "title": "Untapped 2022 IRS 990 XML Diversions: International Institute of LA ($1.19M Unauthorized Public-Funds Disbursements) & Cal Western School of Law ($299K External Wire-Fraud Victim / $81K Net)",
            "short_title": "IILA ($1.19M) & Cal Western ($299K Victim) 990 Diversions",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "improper_payments",
            "severity_label": "Sworn IRS Form 990 Part VI Line 5 Material Diversions (External Victimhood Distinguished)",
            "agency": "IRS Form 990 Filers — International Institute of Los Angeles & California Western School of Law",
            "amount_low_usd": 299_000,
            "amount_high_usd": 1_190_000,
            "amount_display": "$1.19M IILA · $299K Cal Western ($81K Net)",
            "amount_basis": (
                "Low bound = California Western School of Law TY2020 sworn external wire-fraud gross loss ($299,000; "
                "$218,000 recovered via insurance, $81,000 net unrecovered loss); High bound = International Institute "
                "of Los Angeles TY2020 sworn unauthorized disbursements of contractually held public funds (~$1,190,000). "
                "Strictly non-additive across independent nonprofits."
            ),
            "original_estimate_usd": None,
            "recovered_usd": 218_000,
            "timeframe": "2020–2024",
            "era": "2018–2026",
            "region": "Los Angeles & San Diego Counties",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive across two unrelated nonprofits. California Western School of Law is explicitly "
                "framed as a VICTIM of external wire fraud ($299,000 gross, $218,000 insurance recovery, $81,000 net "
                "loss, zero insider wrongdoing). IILA's verbatim Schedule O noted the ~$1,190,000 'may be recoverable "
                "under existing insurance coverages,' and no allegation is made regarding specific perpetrators."
            ),
            "summary": (
                "Programmatic mining of untapped IRS archive 2022_TEOS_XML_01A.zip (433,529 returns) surfaced two "
                "previously unreported sworn Form 990 Part VI Line 5 (MaterialDiversionOrMisuseInd=true) disclosures "
                "at government-funded California nonprofits: (1) International Institute of Los Angeles (EIN 95-1641446; "
                "88.8% government-funded with $12,803,623 GovernmentGrantsAmt on $14.41M TY2020 revenue) disclosed "
                "verbatim in Schedule O that management became aware of 'certain unauthorized disbursements of public "
                "funds that IILA held in accordance with contractual terms and conditions totaling approximately "
                "$1,190,000 which may be recoverable under existing insurance coverages' (ProPublica confirms IILA "
                "subsequently recovered to $24.24M revenue and $8.94M net assets in TY2024); and (2) San Diego's "
                "California Western School of Law (EIN 95-2944594; $2,058,886 TY2020 GovGrants; $13.52M USAspending) "
                "disclosed being a VICTIM of a single September 2020 external wire fraud of $299,000 — hiring an "
                "outside investigative firm, taking corrective action, and recovering $218,000 (72.9%) via insurance "
                "claims, leaving an $81,000 net unrecovered loss with zero insider wrongdoing."
            ),
            "where_money_went": [
                {
                    "entity": "International Institute of Los Angeles (EIN 95-1641446)",
                    "role": "88.8% Government-Funded LA Refugee & Child-Development Nonprofit",
                    "amount_note": "~$1,190,000 sworn TY2020 unauthorized disbursements of contractually held public funds ('may be recoverable under existing insurance coverages'); $12.80M GovGrants.",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "California Western School of Law (EIN 95-2944594)",
                    "role": "San Diego Law School — External Wire-Fraud Victim (Zero Insider Wrongdoing)",
                    "amount_note": "$299,000 gross Sept. 2020 external wire fraud; $218,000 (72.9%) insurance recovery; $81,000 net unrecovered loss; $2.06M TY20 GovGrants.",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Verified verbatim from raw IRS XMLs 202211159349302081_public.xml (IILA) and 202211539349300741_public.xml (CWSL) in 2022_TEOS_XML_01A.zip.",
                "Zero prior investigative press reporting on either sworn MaterialDiversionOrMisuseInd=true filing.",
            ],
            "agency_response": "CWSL hired an outside investigative firm, took corrective action, and recovered $218K via insurance; IILA grew to $8.94M net assets by TY2024.",
            "reforms_status": "Partial",
            "sources": [
                {
                    "title": "IRS 2022 TEOS Form 990 XML Archive (2022_TEOS_XML_01A.zip)",
                    "url": "https://apps.irs.gov/pub/epostcard/990/xml/2022/2022_TEOS_XML_01A.zip",
                    "publisher": "Internal Revenue Service",
                    "date": "2026-12-26",
                },
                {
                    "title": "ProPublica Nonprofit Explorer — IILA (95-1641446) & Cal Western (95-2944594)",
                    "url": "https://projects.propublica.org/nonprofits/organizations/951641446",
                    "publisher": "ProPublica",
                    "date": "2026-12-26",
                },
            ],
        },
        # 4. IRS 2022 TEOS XML Insider Loans: ICOHS College & Kyjo Enterprises
        {
            "id": "w21-irs-icohs-college-and-kyjo-enterprises-insider-loans-2021-2026",
            "title": "Untapped 2022 IRS 990 XML Insider Loans: ICOHS College ($1.65M ED Loan + $312K Lease Under 0/3→0/6 Independent Board) & Kyjo Enterprises ($87.6K Unwritten Loans Before $0 FY25 Revenue Collapse)",
            "short_title": "ICOHS ($1.65M Loan) & Kyjo ($87.6K Unwritten Loans)",
            "domain": "IT & Procurement",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Sworn IRS Form 990 Schedule L Insider Loans & Governance Control Weaknesses",
            "agency": "IRS Form 990 Filers — ICOHS College (San Diego) & Kyjo Enterprises Inc. (Fresno)",
            "amount_low_usd": 87_600,
            "amount_high_usd": 1_650_030,
            "amount_display": "$1.65M ICOHS · $87.6K Kyjo (Unwritten)",
            "amount_basis": (
                "Low bound = Kyjo Enterprises Inc. TY2021 sum of two unwritten Schedule L Part II insider loans "
                "($65,000 + $22,600 = $87,600; 2,053.4% of $4,266 net assets); High bound = ICOHS College TY2021 "
                "Schedule L Part II loan original principal ($1,650,030; $1,446,442 balance due = 71.7% of net assets). "
                "Strictly non-additive across independent nonprofits and separate rent/lease lines."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2021–2026",
            "era": "2018–2026",
            "region": "San Diego & Fresno Counties",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive across two unrelated nonprofits. Both organizations' sworn TY2021 Schedule L "
                "filings reported their loans as board-approved and not in default (ICOHS marked written; Kyjo marked "
                "WrittenAgreementInd=false); no allegation of illegality is made."
            ),
            "summary": (
                "Mining untapped 2022_TEOS_XML_01A.zip surfaced two previously unreported government-funded "
                "California nonprofit insider-loan disclosures with severe follow-up governance signals: (1) San "
                "Diego vocational school ICOHS College (EIN 27-2176329; $422,467 TY21 GovGrants; $829,428 U.S. Dept. "
                "of Education grants) reported a $1,650,030 Schedule L Part II loan ($1,446,442 balance due = 71.7% "
                "of $2,016,211 net assets; marked board-approved, written, not in default) to its Executive Director "
                "(Kieu L. Vo) for building financing plus a separate $312,000 Part IV annual building lease (15.5% "
                "of revenue) under a 3-member board with 0 independent directors and no conflict-of-interest policy — "
                "and follow-up FY2024–FY2025 filings confirm 0 of 6 independent directors persisted through FY2025 "
                "alongside FY2024 (4 findings, material weakness) and FY2025 (2 findings) FAC Single Audit control "
                "weaknesses; and (2) Fresno child-care nonprofit Kyjo Enterprises Inc. (EIN 16-1772058; $1,731,809 "
                "TY21 GovGrants) reported $87,600 in two UNWRITTEN (WrittenAgreementInd=false; marked board-approved, "
                "not in default) insider cash-flow loans ($65,000 to relative Shirley Jordan; $22,600 to ED-owned "
                "Believe Inspre Gr = 2,053.4% of $4,266 net assets) plus $22,200 home rent to ED Kevin Jordan before "
                "suffering an operational collapse to $762K revenue (TY24) and $0 revenue / $55K expenses in FY2025 "
                "(filed Nov. 16, 2026)."
            ),
            "where_money_went": [
                {
                    "entity": "ICOHS College (EIN 27-2176329)",
                    "role": "San Diego Vocational College ($829K ED Grants; 0/3→0/6 Independent Board)",
                    "amount_note": "$1,650,030 ED building-financing loan ($1,446,442 balance due) + $312,000 annual building lease (TY21 Schedule L); FY24–FY25 FAC control findings.",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Kyjo Enterprises Inc. (EIN 16-1772058)",
                    "role": "Fresno Residential Child-Care Nonprofit ($1.73M GovGrants; Collapsed to $0 FY25 Rev)",
                    "amount_note": "$87,600 in 2 unwritten insider loans ($65K Shirley Jordan + $22.6K Believe Inspre Gr) + $22,200 home rent to ED Kevin Jordan.",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Verified verbatim from raw IRS XMLs 202212449349301681_public.xml (ICOHS) and 202232429349301563_public.xml (Kyjo).",
                "Skeptic follow-up confirmed ICOHS kept 0/6 independent directors through FY2025 + FY24/FY25 FAC control weaknesses, and Kyjo collapsed to $0 revenue in FY2025.",
            ],
            "agency_response": "Sworn Form 990 Schedule L disclosures only; no public regulatory enforcement action identified.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "IRS 2022 TEOS Form 990 XML Archive (2022_TEOS_XML_01A.zip)",
                    "url": "https://apps.irs.gov/pub/epostcard/990/xml/2022/2022_TEOS_XML_01A.zip",
                    "publisher": "Internal Revenue Service",
                    "date": "2026-12-26",
                },
                {
                    "title": "ProPublica Nonprofit Explorer — ICOHS College (27-2176329) & Kyjo (16-1772058)",
                    "url": "https://projects.propublica.org/nonprofits/organizations/272176329",
                    "publisher": "ProPublica",
                    "date": "2026-12-26",
                },
            ],
        },
        # 5. IRS 2021 TEOS XML Related-Party LLCs: Christ-Centered Ministries & CADS Inc.
        {
            "id": "w21-irs-christ-centered-ministries-and-cads-related-party-llcs-2020-2024",
            "title": "Untapped 2021 IRS 990 XML Related-Party LLCs: Christ-Centered Ministries ($3.10M to CEO LLCs + Retroactively Reinstated IRS Revocation) & CADS Inc. ($444K Rent, 97.5% Gov-Funded, 2/5 Indep. Board)",
            "short_title": "CCM ($3.10M LLCs) & CADS ($444K Rent) Schedule L",
            "domain": "Homelessness & Housing",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Disclosed IRS Form 990 Schedule L Related-Party Transactions & Governance Risk",
            "agency": "IRS Form 990 Filers — Christ-Centered Ministries (Inglewood) & CADS Inc. (San Jose)",
            "amount_low_usd": 444_408,
            "amount_high_usd": 3_096_900,
            "amount_display": "$3.10M CCM · $444.4K CADS",
            "amount_basis": (
                "Low bound = CADS Inc. TY2020 Schedule L Part IV rent to President Robert Norton's BDN Properties LLC "
                "($444,408 = 17.5% of revenue, 176.0x net assets); High bound = Christ-Centered Ministries TY2020 "
                "Schedule L Part IV total paid to CEO Troy Vaughn and his LLCs ($3,096,900 = 23.0% of revenue). "
                "Strictly non-additive across independent nonprofits."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2020–2024",
            "era": "2018–2026",
            "region": "Los Angeles & Santa Clara Counties (Inglewood & San Jose)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive across two unrelated nonprofits. All transactions were transparently disclosed "
                "on Form 990 Schedule L Part IV; Manna Feast describes itself as a connected social enterprise; CCM's "
                "May 15, 2024 IRS auto-revocation was retroactively reinstated to May 15, 2024 (active 501(c)(3), "
                "ruling date Oct. 2024); both organizations recovered financially by TY2024; no allegation of illegality."
            ),
            "summary": (
                "Mining untapped IRS archive 2021_TEOS_XML_01A.zip (589,904 returns) surfaced two unreported "
                "Schedule L Part IV related-party concentrations at government-funded California nonprofits: "
                "(1) Inglewood reentry/homelessness nonprofit Christ-Centered Ministries (EIN 95-4712641; $2,175,000 "
                "TY2020 GovGrants) disclosed $3,096,900 (23.0% of $13.46M revenue) paid to President/CEO Troy Vaughn "
                "and his 100%- and 50%-owned LLCs — Arise Global LLC ($1,517,000 rent + $339,900 construction), "
                "Manna Feast LLC ($1,186,000 food/kitchen supplies; describes itself as a connected social enterprise), "
                "and Troy Vaughn ($54,000 office rent) — during a -$1.26M deficit / -$39,291 negative net-assets year "
                "(4 of 7 independent voting directors). Separate IRS Auto-Revocation records show CCM was auto-revoked "
                "May 15, 2024 (posted Aug. 12, 2024) and RETROACTIVELY REINSTATED to May 15, 2024 (active 501(c)(3), "
                "Oct. 2024 ruling date), while ProPublica confirms subsequent growth to $26.16M revenue and +$1.20M "
                "net assets in TY2024; and (2) San Jose drug/alcohol rehab nonprofit CADS Inc. (EIN 77-0426004; 97.5% "
                "government-funded with $2,473,030 GovGrants) disclosed $444,408 (17.5% of revenue; 176.0x its $2,525 "
                "ending net assets) in residential/sober-living building rent to President Robert Norton's BDN "
                "Properties LLC under a 2-of-5 non-independent board majority with no written COI policy (sliding to "
                "-$100,473 net assets in TY2021 before recovering to +$88,372 in TY2024)."
            ),
            "where_money_went": [
                {
                    "entity": "Christ-Centered Ministries (EIN 95-4712641) -> Arise Global LLC / Manna Feast LLC",
                    "role": "Inglewood Reentry/Homelessness Nonprofit ($2.18M GovGrants; Retroactively Reinstated 501(c)(3))",
                    "amount_note": "$3,096,900 TY2020 disclosed Schedule L Part IV to CEO Troy Vaughn & LLCs; May 15, 2024 IRS auto-revocation retroactively reinstated; TY24 grew to $26.16M rev / +$1.20M net assets.",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "CADS Inc. (EIN 77-0426004) -> BDN Properties LLC",
                    "role": "San Jose Behavioral-Health Nonprofit (97.5% Gov-Funded; 2/5 Indep. Board; No COI Policy)",
                    "amount_note": "$444,408 TY2020 disclosed residential/sober-living building rent to President Robert Norton's LLC; net assets recovered from -$100K (TY21) to +$88.4K (TY24).",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Verified verbatim from raw IRS XMLs 202123199349324137_public.xml (CCM) and 202123129349305152_public.xml (CADS) in 2021_TEOS_XML_01A.zip.",
                "IRS data-download-revocation.zip confirmed CCM's May 15, 2024 auto-revocation and retroactive reinstatement to May 15, 2024.",
            ],
            "agency_response": "Disclosed on sworn Form 990 Schedule L filings; CCM obtained retroactive IRS reinstatement; both showed positive TY2024 net assets.",
            "reforms_status": "Partial",
            "sources": [
                {
                    "title": "IRS 2021 TEOS Form 990 XML Archive (2021_TEOS_XML_01A.zip)",
                    "url": "https://apps.irs.gov/pub/epostcard/990/xml/2021/2021_TEOS_XML_01A.zip",
                    "publisher": "Internal Revenue Service",
                    "date": "2026-12-26",
                },
                {
                    "title": "IRS Exempt Organizations Auto-Revocation List & ProPublica Nonprofit Explorer",
                    "url": "https://projects.propublica.org/nonprofits/organizations/954712641",
                    "publisher": "IRS / ProPublica",
                    "date": "2026-12-26",
                },
            ],
        },
        # 6. USAspending: One Nation Dream Makers Mid-Grant IRS Revocation
        {
            "id": "w21-usaspending-one-nation-dream-makers-mid-grant-revocation-2023-2026",
            "title": "One Nation Dream Makers (Livermore): $2.0M Pre-Revocation HHS Earmark (4x Revenue) Followed by Mid-Grant May 15, 2025 IRS Auto-Revocation & Sept. 2025 $1,500 Alameda County Allocation",
            "short_title": "One Nation Dream Makers ($2.0M HHS; Mid-Grant Revoked)",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Mid-Grant IRS 501(c)(3) Auto-Revocation & Post-Revocation Local Agenda Allocation",
            "agency": "HHS Administration for Children and Families (90XP0592) & Alameda County Board of Supervisors",
            "amount_low_usd": 1_500,
            "amount_high_usd": 2_000_000,
            "amount_display": "$2.00M HHS (Pre-Rev.) · $1,500 County (Post-Rev.)",
            "amount_basis": (
                "Low bound = $1,500 post-revocation Alameda County District 1 agenda allocation (Sept. 9, 2025, "
                "nearly 4 months after May 15, 2025 IRS auto-revocation); High bound = $2,000,000.00 pre-revocation "
                "HHS/ACF Congressional Directive earmark (obligated Aug. 30, 2023; 100% outlaid; PoP through Aug. 30, 2025)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2023–2026",
            "era": "2018–2026",
            "region": "Bay Area (Alameda County — Livermore)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly distinguishes pre-revocation federal award obligation (Aug. 30, 2023) from mid-grant "
                "statutory IRS auto-revocation (May 15, 2025 for 3 consecutive unfiled Form 990s after TY2021) and "
                "the exact $1,500 Sept. 9, 2025 Alameda County District 1 agenda allocation; no allegation of fraud."
            ),
            "summary": (
                "Livermore food-distribution charity One Nation Dream Makers (EIN 82-2267805, UEI PCRMBQJGZ186) "
                "received a PRE-revocation $2,000,000.00 HHS/ACF Congressional Directive earmark (FAIN 90XP0592, "
                "CFDA 93.493) signed August 30, 2023 — 4.0x its last reported annual revenue ($505,005) and 27.5x "
                "its total assets ($72,848) on its TY2021 Form 990 — and drew down 100% ($2,000,000.00 outlaid) "
                "during its Aug. 31, 2023–Aug. 30, 2025 performance window (Mod 02 recorded Apr. 30, 2026). Despite "
                "holding $2.0M in federal funds, the organization failed to file Form 990 for TY2022, TY2023, and "
                "TY2024, triggering automatic IRS 501(c)(3) revocation effective May 15, 2025 (posted Aug. 12, 2025, "
                "unreinstated) — 3.5 months before the federal grant ended. Nearly four months after revocation, on "
                "September 9, 2025, Alameda County Board of Supervisors item xii (President Haubert_391872.pdf) "
                "recommended a $1,500 District 1 prior-year-savings allocation to One Nation Dream Makers without "
                "flagging its unreinstated IRS revocation."
            ),
            "where_money_went": [
                {
                    "entity": "One Nation Dream Makers (EIN 82-2267805, UEI PCRMBQJGZ186)",
                    "role": "Livermore Food-Distribution Nonprofit (IRS Auto-Revoked May 15, 2025, Unreinstated)",
                    "amount_note": "$2,000,000.00 HHS/ACF earmark obligated Aug. 30, 2023 (pre-revocation, 100% outlaid); $1,500 Alameda County D1 agenda allocation Sept. 9, 2025 (post-revocation).",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Live USAspending.gov API (ASST_NON_90XP0592_075) verified $2,000,000.00 obligated & outlaid; IRS revocation zip verified May 15, 2025 auto-revocation (unreinstated).",
                "Alameda County BOS Sept. 9, 2025 agenda PDF (President Haubert_391872.pdf) verified verbatim $1,500 District 1 allocation.",
            ],
            "agency_response": "No public federal or county clawback or reinstatement recorded as of Dec. 26, 2026.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "USAspending.gov Award ASST_NON_90XP0592_075 (HHS/ACF — One Nation Dream Makers)",
                    "url": "https://www.usaspending.gov/award/ASST_NON_90XP0592_075",
                    "publisher": "USAspending.gov",
                    "date": "2026-12-26",
                },
                {
                    "title": "Alameda County BOS Sept. 9, 2025 Regular Calendar (President Haubert_391872.pdf)",
                    "url": "https://www.acgov.org/board/bos_calendar/documents/DocsAgendaReg_09_09_25/GENERAL%20ADMINISTRATION/Regular%20Calendar/President%20Haubert_391872.pdf",
                    "publisher": "Alameda County Board of Supervisors",
                    "date": "2025-09-09",
                },
            ],
        },
        # 7. USAspending x CA OAG Federal-State Screening Gap: MBAO, CVCR & Sunrise
        {
            "id": "w21-usaspending-ca-oag-screening-gap-mbao-cvcr-sunrise-2021-2026",
            "title": "Federal-State Charity Screening Gap: Currently CA OAG Revoked Grantees Receiving 2026 USDA ($225K) & IRS VITA ($315.5K) Awards Plus Sunrise Counseling's FY24 990 Red Flags ($2.99M SAMHSA)",
            "short_title": "Federal-State OAG Gap: MBAO, CVCR & Sunrise ($3.53M)",
            "domain": "IT & Procurement",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Federal-State Charity Registry Screening Gap & FY2024 Form 990 Governance Flags",
            "agency": "USDA/ARS, IRS VITA & HHS/SAMHSA vs. CA OAG Registry of Charities (3 Active IRS 501(c)(3)s)",
            "amount_low_usd": 540_500,
            "amount_high_usd": 2_992_750,
            "amount_display": "$225K USDA · $315.5K IRS VITA · $2.99M SAMHSA",
            "amount_basis": (
                "Low bound = combined federal obligations to the two currently CA OAG Revoked 2026 grantees "
                "(MBAO $225,000 + CVCR $315,500 = $540,500); High bound = Sunrise Community Counseling Center "
                "SAMHSA obligations ($2,992,750; $1.10M tracked outlays). Strictly non-additive; excludes rejected "
                "2023-only candidates."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2021–2026",
            "era": "2018–2026",
            "region": "Fresno, Stanislaus & Los Angeles Counties",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive federal-state charity oversight gap. All three organizations are active IRS "
                "501(c)(3)s; federal agencies verify SAM.gov and IRS status rather than CA OAG, so these awards are "
                "NOT alleged to be illegal federal awarding. Per CA OAG's Data Legend, 'Current Issuance Date' is "
                "initial registration approval date (not sanction start date); only current Dec. 2026 CA OAG status "
                "and verified FY2024 Form 990 metrics are cited."
            ),
            "summary": (
                "Live cross-referencing of USAspending.gov (2021–2026), Dec. 2026 CA OAG 'May Not Operate or Solicit' "
                "records, and ProPublica Form 990s exposes a structural federal-state charity screening gap — because "
                "federal grantmakers verify SAM.gov and IRS 501(c)(3) standing rather than California's state charity "
                "registry: (1) Fresno nonprofit Methyl Bromide Alternatives Outreach (EIN 77-0383997, active IRS "
                "501(c)(3)) is currently listed as 'Revoked' on CA OAG's Dec. 2026 registry (Reg. 095515) while "
                "receiving $225,000 ($188,302.50 outlaid) in 2023–2026 USDA/ARS conference grants including $50,000 "
                "obligated April 29, 2026; (2) Riverbank/Modesto nonprofit Central Valley Community Resources, Inc. "
                "(EIN 45-4819445, active IRS 501(c)(3)) is currently listed as 'Revoked' on CA OAG's Dec. 2026 "
                "registry (CT0202788) while receiving 6 consecutive annual IRS VITA tax-preparation grants totaling "
                "$315,500 (100% outlaid, 2021–2026), including $60,000 signed March 18, 2026 (26VITA0274); and "
                "(3) Los Angeles behavioral-health nonprofit Sunrise Community Counseling Center (EIN 95-3128532, "
                "active IRS 501(c)(3), $2,992,750 SAMHSA awards / $1.10M outlays, mod through June 2025) combines "
                "current Dec. 2026 CA OAG 'Delinquent' status (Reg. 020781) with severe verified FY2024 Form 990 "
                "governance and efficiency anomalies: only 33% program-expense ratio, 46% of total spending ($276K "
                "of $602K) paid to officers/key staff, 0 of 1 voting board members independent, unaudited financial "
                "statements, and a 75.5% asset drop ($357K to $87.4K)."
            ),
            "where_money_went": [
                {
                    "entity": "Methyl Bromide Alternatives Outreach (EIN 77-0383997)",
                    "role": "Active IRS 501(c)(3) / Currently CA OAG Revoked (Reg. 095515)",
                    "amount_note": "$225,000 USDA/ARS obligated ($188,302.50 outlaid), incl. $50,000 on Apr. 29, 2026; federal-state screening gap.",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Central Valley Community Resources, Inc. (EIN 45-4819445)",
                    "role": "Active IRS 501(c)(3) / Currently CA OAG Revoked (CT0202788)",
                    "amount_note": "$315,500 across 6 consecutive IRS VITA grants (100% outlaid, 2021–2026), incl. $60,000 on Mar. 18, 2026; federal-state screening gap.",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Sunrise Community Counseling Center (EIN 95-3128532)",
                    "role": "Active IRS 501(c)(3) / Currently CA OAG Delinquent (Reg. 020781)",
                    "amount_note": "$2,992,750 SAMHSA obligated ($1.10M outlaid); FY24 990 shows 33% program ratio, 46% officer pay, 0/1 independent board, unaudited statements, 75.5% asset drop.",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Live USAspending.gov API v2 verified active 2026 USDA/ARS and IRS VITA obligations alongside Dec. 2026 CA OAG Revoked listings.",
                "ProPublica & Philanthropy.org independently verified Sunrise's FY2024 Form 990 red flags (33% program ratio, 46% officer pay, 0/1 independent board, unaudited statements).",
                "Demonstrates that SAM.gov/IRS-only federal screening misses California state charity revocations and delinquencies.",
            ],
            "agency_response": "Federal agencies rely on SAM.gov and IRS EO BMF status rather than CA OAG state charity registries.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "USAspending.gov Award ASST_NON_26VITA0274_020 (IRS VITA — Central Valley Community Resources)",
                    "url": "https://www.usaspending.gov/award/ASST_NON_26VITA0274_020",
                    "publisher": "USAspending.gov",
                    "date": "2026-12-26",
                },
                {
                    "title": "CA OAG Registry of Charities May Not Operate CSV & ProPublica Form 990s",
                    "url": "https://oag.ca.gov/sites/all/files/agweb/pdfs/charities/reports/charities-may-not-operate.csv",
                    "publisher": "California Attorney General / ProPublica",
                    "date": "2026-12-26",
                },
            ],
        },
        # 8. City of Los Angeles Checkbook x IRS-Revoked & CA OAG Listed Charities
        {
            "id": "w21-la-checkbook-irs-revoked-and-ca-oag-charities-2018-2026",
            "title": "City of Los Angeles Checkbook: $286.1K Proven Post-IRS-Revocation to Antioch Mentor Program (CD14) & $1.51M Cumulative (FY18–FY27) to Nine Currently CA OAG May-Not-Operate Charities",
            "short_title": "City of LA Checkbook: $286K Post-IRS-Rev. / $1.51M OAG",
            "domain": "IT & Procurement",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Municipal Pre-Payment Vetting Gap (IRS Auto-Revocation & CA OAG Registry)",
            "agency": "City of Los Angeles (Council Districts 9, 12, 13, 14, 15; City Clerk; EWDD; Non-Departmental)",
            "amount_low_usd": 286_093,
            "amount_high_usd": 1_512_403,
            "amount_display": "$286.1K Post-IRS-Rev. · $1.51M (9 OAG Charities)",
            "amount_basis": (
                "Low bound = $286,093.43 (11 CD14 payments Apr. 25, 2019–Oct. 29, 2024) to Antioch Mentor Program, "
                "100% proven post-IRS-auto-revocation (revoked Apr. 15, 2019, unreinstated, also currently CA OAG "
                "Suspended); High bound = $1,512,402.96 cumulative FY2018–FY2027 disbursements (through Oct. 22, 2026) "
                "to 9 charities currently listed on CA OAG's Dec. 2026 May Not Operate CSV."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2017–2026",
            "era": "2018–2026",
            "region": "Los Angeles County (City of Los Angeles)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Enforces CA OAG Data Legend timing discipline: ONLY the $286,093.43 to Antioch Mentor Program is "
                "claimed as 100% proven post-IRS-auto-revocation; the $1,512,402.96 cumulative total reflects "
                "FY2018–FY2027 payments to 9 charities CURRENTLY listed on the Dec. 2026 CA OAG May Not Operate CSV "
                "(including contemporaneous 2026 payments). CA OAG delinquency does not by itself prove fraud or non-delivery."
            ),
            "summary": (
                "Live cross-referencing of the City of Los Angeles Controller Checkbook API (pggv-e4fn, updated Dec. "
                "25, 2026) against the IRS Auto-Revocation bulk list and Dec. 2026 CA OAG 'May Not Operate or Solicit' "
                "CSV exposes a persistent municipal charity-vetting gap: (1) Council District 14 disbursed $286,093.43 "
                "across 11 payments (Apr. 25, 2019–Oct. 29, 2024, incl. $99,516.81 on Apr. 26, 2024) to Antioch "
                "Mentor Program (EIN 47-2266265, 0 Form 990s on ProPublica) — 100% proven AFTER its unreinstated "
                "April 15, 2019 IRS 501(c)(3) auto-revocation (and currently CA OAG Suspended); and (2) $1,512,402.96 "
                "cumulative across FY2018–FY2027 went to 9 ZIP-verified charities currently listed on CA OAG's Dec. "
                "2026 May Not Operate CSV, including contemporaneous 2026 payments: Hurting and Hungry Charity ($480,000 "
                "total, incl. $100,000 paid Oct. 22, 2026; Delinquent), Granada Hills Community Foundation ($158,400 "
                "through Apr. 8, 2026; Delinquent), Revoked Union de Vecinos ($24,000 paid Apr. 8, 2026), and Just Who "
                "I Am ($20,000 paid Aug. 7, 2026; Delinquent, 0 Form 990s), alongside Holman CDC ($342,409.87 EWDD), "
                "Basta Universal ($100,000 CD13), People for Community Improvement ($76,500 CD15), and Veteran Social "
                "Services ($24,999.66 CD9). OAG delinquency reflects unfiled RRF-1 renewals and does not by itself prove fraud."
            ),
            "where_money_went": [
                {
                    "entity": "Antioch Mentor Program (EIN 47-2266265, CT0276723)",
                    "role": "IRS Auto-Revoked Apr. 15, 2019 (Unreinstated) & Currently CA OAG Suspended",
                    "amount_note": "$286,093.43 across 11 CD14 payments (Apr. 2019–Oct. 2024) — 100% proven post-IRS-auto-revocation.",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Hurting and Hungry Charity (EIN 83-4040063, CT0275020)",
                    "role": "Currently CA OAG Delinquent (CD9 / City Clerk Contract C-200923)",
                    "amount_note": "$480,000.00 cumulative (Oct. 2021–Oct. 22, 2026), including $100,000 paid Oct. 22, 2026.",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Holman CDC ($342.4K), Granada Hills CF ($158.4K) & 5 Other Currently OAG-Listed Charities",
                    "role": "Currently CA OAG Delinquent or Revoked City of LA Payees",
                    "amount_note": "$746,309.53 combined across Holman CDC, Granada Hills CF, Basta Universal, PCI, Veteran Social Services, Revoked Union de Vecinos ($24K Apr. 2026), and Just Who I Am ($20K Aug. 2026).",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Live Checkbook L.A. Socrata API (pggv-e4fn) confirmed exact totals and payment dates through Oct. 22, 2026.",
                "IRS data-download-revocation.zip confirmed Antioch Mentor Program was auto-revoked Apr. 15, 2019 (unreinstated) prior to all 11 CD14 payments.",
            ],
            "agency_response": "No automated pre-payment IRS Auto-Revocation or CA OAG May Not Operate block confirmed in Checkbook L.A. disbursements.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "City of Los Angeles Controller Checkbook API (pggv-e4fn)",
                    "url": "https://controllerdata.lacity.org/resource/pggv-e4fn.json",
                    "publisher": "Los Angeles City Controller",
                    "date": "2026-12-25",
                },
                {
                    "title": "IRS Auto-Revocation List & CA OAG Registry of Charities May Not Operate CSV",
                    "url": "https://oag.ca.gov/sites/all/files/agweb/pdfs/charities/reports/charities-may-not-operate.csv",
                    "publisher": "IRS / California Attorney General",
                    "date": "2026-12-26",
                },
            ],
        },
        # 9. GSA FAC FY2025: Los Angeles Community College District (links to existing ent-laccd-buildlaccd)
        {
            "id": "w21-fac-laccd-fy25-297k-extrapolated-qc-time-effort-2025-2026",
            "title": "Los Angeles Community College District (FY2025 Single Audit, $279.51M SEFA): $296,741 Extrapolated Questioned Costs Incl. 100% Missing Time-and-Effort (22/22) at LA Southwest College",
            "short_title": "LACCD FY25 Single Audit ($296.7K Extrapolated QC)",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "improper_payments",
            "severity_label": "GSA FAC FY2025 Federal Questioned Costs & 3rd Consecutive Title IV Repeat Finding",
            "agency": "Los Angeles Community College District (U.S. Dept. of Education Title IV / TRIO / FIPSE)",
            "amount_low_usd": 86_783,
            "amount_high_usd": 296_741,
            "amount_display": "$86.8K Known · $296.7K Extrapolated QC",
            "amount_basis": (
                "Low bound = $86,783 known sampled questioned costs ($81,659 FA 2025-007 + $4,211 FA 2025-004 + "
                "$913 FA 2025-002); High bound = $296,741 extrapolated/projected questioned costs ($201,014 FA "
                "2025-007 + $65,782 FA 2025-004 + $29,945 FA 2025-002) per FY2025 Single Audit PDF."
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
                "Distinct FY2025 federal grant Single Audit (Title IV, TRIO, FIPSE) separate from LACCD's historical "
                "2001–2017 bond-construction case (laccd-5-7b-bond-construction-waste-overruns); linked to existing "
                "entity ent-laccd-buildlaccd. Critical FAC verification note: while FAC metadata lists "
                "is_going_concern_included=Yes, verbatim PDF review confirms NO Going Concern emphasis-of-matter "
                "paragraph exists (FAC clerical artifact — NOT claimed as a going-concern warning)."
            ),
            "summary": (
                "California's largest community college district, Los Angeles Community College District (UEI "
                "Y9SWL6BWDM85, EIN 95-2587353; $279,506,130 FY2025 federal SEFA; audited by Vasquez & Company, LLP, "
                "FAC accepted March 17, 2026 as 2025-06-GSAFAC-0000405185), drew 8 federal compliance findings "
                "(FA 2025-001 through FA 2025-008) and $296,741 in extrapolated/projected questioned costs ($86,783 "
                "known): (1) FA 2025-007 ($201,014 extrapolated / $81,659 known) where 100% of 22 sampled time-and-"
                "effort certifications for 7 employees were missing at Los Angeles Southwest College (ALN 84.116 "
                "FIPSE); (2) FA 2025-004 ($65,782 total / $4,211 known) for TRIO Cluster salary allocation errors "
                "(ALN 84.042/84.044); and (3) FA 2025-002 ($29,945 projected / $913 known across 7 of 75 sampled "
                "students at East, Harbor, Mission, and Pierce Colleges) marking the 3rd consecutive year of Pell "
                "Return of Title IV Funds errors (repeat of FA 2023-002 and FA 2024-002). Verbatim PDF review also "
                "confirmed that FAC's is_going_concern_included=Yes metadata flag is a clerical data-entry artifact "
                "with NO Going Concern warning in the auditor's report (and LACCD misspelled its own name as "
                "'Ditrict' in the FAC submission)."
            ),
            "where_money_went": [
                {
                    "entity": "Los Angeles Community College District (LA Southwest, East, Harbor, Mission & Pierce Colleges)",
                    "role": "Nine-Campus Community College District ($279.51M FY25 Federal SEFA)",
                    "amount_note": "$296,741 extrapolated ($86,783 known) federal questioned costs across FIPSE ($201K), TRIO ($65.8K), and Title IV Pell Return ($29.9K).",
                    "entity_type": "Public Agency",
                },
            ],
            "oversight_findings": [
                "Verified verbatim from official FY2025 Single Audit PDF (2025-06-GSAFAC-0000405185, accepted Mar. 17, 2026).",
                "Verbatim PDF audit caught FAC GC=Yes clerical artifact (no Going Concern paragraph exists in the report).",
            ],
            "agency_response": "LACCD submitted corrective action plans for FA 2025-001..008; no FY2026 Single Audit on file yet.",
            "reforms_status": "Partial",
            "sources": [
                {
                    "title": "GSA FAC FY2025 Single Audit — Los Angeles Community College District (2025-06-GSAFAC-0000405185)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000405185",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2026-03-17",
                },
            ],
        },
        # 10. GSA FAC FY2025 HUD Multifamily Pair: El Bethel Terrace & Hollywood West TAC
        {
            "id": "w21-fac-el-bethel-terrace-and-hollywood-west-hud-qualified-opinions-2025-2026",
            "title": "FY2025 HUD Multifamily Qualified Opinions: El Bethel Terrace SF ($220K/$260K Unauthorized Prepayments) & Hollywood West TAC LA ($130.3K QC, 5 Modified-Opinion Findings Across Both HUD Programs)",
            "short_title": "El Bethel ($260K) & Hollywood West ($130.3K) HUD Audits",
            "domain": "Homelessness & Housing",
            "taxonomy_id": "improper_payments",
            "severity_label": "GSA FAC FY2025 HUD Qualified Opinions, Material Weaknesses & Questioned Costs",
            "agency": "U.S. HUD Multifamily Nonprofits — El Bethel Terrace, Inc. (SF) & Hollywood West TAC (LA)",
            "amount_low_usd": 130_300,
            "amount_high_usd": 260_000,
            "amount_display": "$220K/$260K El Bethel · $130.3K Hollywood West",
            "amount_basis": (
                "Low bound = Hollywood West Tenant Action Committee FY2025 questioned costs ($122,312 Finding "
                "2025-001 + $7,988 Finding 2025-002 = $130,300); High bound = El Bethel Terrace cumulative "
                "unauthorized mortgage principal prepayments Aug. 2024–Aug. 2025 ($260,000 CAP; $220,000 FY25 QC). "
                "Strictly non-additive across independent HUD nonprofits."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2024–2026",
            "era": "2018–2026",
            "region": "Bay Area (San Francisco) & Los Angeles County",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive across two unrelated HUD multifamily housing nonprofits. Preserves exact "
                "management responses: El Bethel Terrace agreed, stopped unauthorized mortgage principal prepayments "
                "in Aug. 2025, and is requesting retroactive HUD Residual Receipts approval (regulatory noncompliance, "
                "NOT personal enrichment or fraud); Hollywood West TAC formally disagreed with Finding 2025-001 over "
                "its Dec. 2024 $17.9M FHA loan closing and $84,000 Lument replacement reserve, though auditors "
                "maintained the Qualified Opinion for lack of signed written HUD consent."
            ),
            "summary": (
                "Primary-PDF review of FY2025 GSA FAC Single Audits surfaced two unreported California HUD "
                "multifamily housing nonprofits hit with Qualified Compliance Opinions and formal questioned costs: "
                "(1) San Francisco's El Bethel Terrace, Inc. (UEI JBBMWRJC25H4, EIN 94-2650714; $8,962,507 SEFA; "
                "2025-06-GSAFAC-0000407210, accepted Mar. 9, 2026 after switching auditors to Aprio LLP) drew a "
                "Qualified Opinion, Material Weakness, and $220,000 in FY2025 questioned costs ($260,000 cumulative "
                "Aug. 2024–Aug. 2025 in CAP) under Finding 2025-001 (Code H — Unauthorized distribution of project "
                "assets) on ALN 14.155 ($5.36M) for prepaying mortgage principal without HUD approval; management "
                "agreed, ended the prepayments in Aug. 2025, and requested retroactive HUD Residual Receipts "
                "reimbursement (regulatory noncompliance, NOT personal enrichment or fraud); and (2) Los Angeles's "
                "Hollywood West Tenant Action Committee (UEI H6ESYY49HJ65, EIN 55-4516616; $9,917,775 SEFA, +3.08x "
                "YoY; 2025-06-GSAFAC-0000427905, accepted Nov. 6, 2026, Dauby O'Connor & Zaleski) drew Qualified "
                "Opinions on BOTH major HUD programs (ALN 14.122 & ALN 14.135) across 5 modified-opinion findings "
                "(2025-001..005), a Material Weakness over accounting books/records, repeat late FAC/HUD filings, "
                "and $130,300 in questioned costs ($122,312 reserve withdrawal + $7,988 prepaid management fees); "
                "management formally disagreed with 2025-001 citing a Dec. 2024 $17.9M FHA loan closing and separate "
                "$84,000 Lument reserve, but the auditor maintained the Qualified Opinion absent signed written HUD consent."
            ),
            "where_money_went": [
                {
                    "entity": "El Bethel Terrace, Inc. (San Francisco, EIN 94-2650714)",
                    "role": "HUD Multifamily Nonprofit ($8.96M SEFA; Qualified Opinion on ALN 14.155)",
                    "amount_note": "$220,000 FY25 QC ($260,000 cumulative Aug. 2024–Aug. 2025) unauthorized mortgage principal prepayments; ended Aug. 2025, requesting retroactive HUD consent.",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Hollywood West Tenant Action Committee (Los Angeles, EIN 55-4516616)",
                    "role": "HUD Multifamily Nonprofit ($9.92M SEFA; Dual Qualified Opinions ALN 14.122 & 14.135)",
                    "amount_note": "$130,300 FY25 QC ($122,312 reserve withdrawal + $7,988 management fees) across 5 modified-opinion findings; management formally disagreed on 2025-001.",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Verified verbatim from official FY2025 FAC PDFs 2025-06-GSAFAC-0000407210 (El Bethel) and 2025-06-GSAFAC-0000427905 (Hollywood West).",
                "Neither entity has a FY2026 Single Audit on file as of Dec. 26, 2026.",
            ],
            "agency_response": "El Bethel stopped prepayments Aug. 2025 and sought retroactive HUD consent; Hollywood West disputed 2025-001 citing its Dec. 2024 FHA refinancing.",
            "reforms_status": "Partial",
            "sources": [
                {
                    "title": "GSA FAC FY2025 Single Audit — El Bethel Terrace, Inc. (2025-06-GSAFAC-0000407210)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000407210",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2026-03-09",
                },
                {
                    "title": "GSA FAC FY2025 Single Audit — Hollywood West TAC (2025-06-GSAFAC-0000427905)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000427905",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2026-11-06",
                },
            ],
        },
        # 11. GSA FAC FY2022–FY2025: County of Mariposa 4-Yr Qualified GAAP & $2.33M SEFA Misstatement
        {
            "id": "w21-fac-mariposa-county-4yr-qualified-gaap-sefa-error-2022-2026",
            "title": "County of Mariposa (FY2022–FY2025 Single Audits, $60.73M 4-Yr SEFA): 4th Consecutive GASB 84 Fiduciary-Fund Qualified GAAP Opinion & $2.33M FY25 SEFA Misstatement ($0 Questioned Costs)",
            "short_title": "Mariposa County 4-Yr Qualified GAAP & $2.33M SEFA Error",
            "domain": "IT & Procurement",
            "taxonomy_id": "unverified_spending",
            "severity_label": "4-Year Consecutive Fiduciary-Fund Qualified GAAP Opinion & $2.33M SEFA Reporting Error ($0 QC)",
            "agency": "County of Mariposa (DOT Highway ALN 20.205 & HHS Medicaid ALN 93.778)",
            "amount_low_usd": 2_330_246,
            "amount_high_usd": 14_491_448,
            "amount_display": "$2.33M SEFA Error · $14.49M FY25 SEFA ($0 QC)",
            "amount_basis": (
                "Low bound = $2,330,246 gross FY2025 SEFA misstatement ($521,254 DOT ALN 20.205 overstatement + "
                "$1,808,992 HHS Medicaid ALN 93.778 understatement in Finding 2025-001); High bound = $14,491,448 "
                "total FY2025 federal SEFA ($60,733,238 4-year FY22–FY25 total). Formal questioned costs = $0."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2022–2026",
            "era": "2018–2026",
            "region": "Central Valley / Sierra (Mariposa County)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Formal federal questioned costs = $0, major federal programs received Unmodified compliance "
                "opinions after auditor-assisted SEFA corrections, and the 4th consecutive Qualified GAAP opinion "
                "applies specifically to Aggregate Remaining Fund Information (Fiduciary Funds — non-implementation "
                "of GASB Statement No. 84), while Governmental and Business-Type Activities received Unmodified opinions."
            ),
            "summary": (
                "County of Mariposa (UEI PNG4LUYEKK53, EIN 94-6000880; audited by Smith & Newell, CPAs) received its "
                "fourth consecutive fiscal year (FY2022–FY2025, $60,733,238 cumulative SEFA; FY2025 report "
                "2025-06-GSAFAC-0000418029 accepted May 11, 2026) of Qualified GAAP Opinions on Aggregate Remaining "
                "Fund Information (Fiduciary Funds, due to continued non-implementation of GASB Statement No. 84; "
                "Governmental and Business-Type Activities received Unmodified opinions), alongside repeat Material "
                "Weaknesses and Material Noncompliance. In FY2025 Finding 2025-001 (repeat of 2024-001), the County's "
                "initial SEFA misstated federal expenditures by $2,330,246 gross (16.1% of its $14,491,448 SEFA: "
                "overstating DOT Highway ALN 20.205 by $521,254 and omitting $1,808,992 of HHS Medicaid ALN 93.778), "
                "alongside repeat late filing of the State Controller Financial Transactions Report (2025-002, filed "
                "Mar. 25, 2026 past Jan. 31 deadline), unrecorded audit adjustments (2025-003), and an underfunded "
                "Liability Risk Management ISF (2025-004, deficit improved from -$679,224 to -$100,149). Formal "
                "questioned costs = $0, and major federal programs received Unmodified compliance opinions after "
                "auditor-assisted SEFA corrections."
            ),
            "where_money_went": [
                {
                    "entity": "County of Mariposa (EIN 94-6000880)",
                    "role": "Sierra County Government ($14.49M FY25 SEFA; $60.73M 4-Yr SEFA)",
                    "amount_note": "4th consecutive GASB 84 Fiduciary-Fund Qualified GAAP Opinion + $2,330,246 gross FY25 SEFA misstatement ($0 formal questioned costs).",
                    "entity_type": "Local Agency",
                },
            ],
            "oversight_findings": [
                "Verified verbatim from official FY2025 FAC PDF (2025-06-GSAFAC-0000418029, accepted May 11, 2026) and prior FY22–FY24 FAC records.",
                "Liability Risk Management ISF deficit improved to -$100,149, but all 4 findings remained uncured repeats.",
            ],
            "agency_response": "Management attributed late State Controller FTR filing to staff turnover and accepted auditor-assisted SEFA adjustments.",
            "reforms_status": "Partial",
            "sources": [
                {
                    "title": "GSA FAC FY2025 Single Audit — County of Mariposa (2025-06-GSAFAC-0000418029)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000418029",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2026-05-11",
                },
            ],
        },
        # 12. GSA FAC FY2025: Cal State L.A. University Auxiliary Services, Inc.
        {
            "id": "w21-fac-csula-uas-fy25-six-program-qualified-opinion-2025-2026",
            "title": "Cal State L.A. University Auxiliary Services, Inc. (FY2025 Single Audit, $25.62M SEFA +49.4%): Degraded to Qualified GAAP & Simultaneous 6-Program Qualified Compliance Opinions (<$25K Known QC)",
            "short_title": "Cal State LA UAS: Qualified GAAP & 6-Program Compliance",
            "domain": "IT & Procurement",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Qualified GAAP & 6-Program Federal Compliance Opinions (Known QC <$25K Threshold)",
            "agency": "Cal State L.A. University Auxiliary Services, Inc. (6 Federal Programs: SLFRF, AmeriCorps, ED, DOJ & R&D)",
            "amount_low_usd": 25_624_193,
            "amount_high_usd": 25_624_193,
            "amount_display": "$25.62M SEFA (+49.4% · 6 Qualified Programs)",
            "amount_basis": (
                "$25,624,193 total FY2025 federal SEFA audited under a Qualified GAAP Opinion and simultaneous "
                "Qualified Compliance Opinions across 6 major federal programs (2025-06-GSAFAC-0000412057). Formal "
                "known questioned costs did not exceed the $25,000 reporting threshold."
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
                "Formal known questioned costs did not exceed the $25,000 federal reporting threshold (though "
                "auditors warned questioned costs may exist due to lack of subrecipient monitoring); findings "
                "reflect grant-administration and internal-control breakdowns during a +49.4% federal funding "
                "surge, NOT confirmed fraud."
            ),
            "summary": (
                "Following a +49.4% YoY surge in federal grant expenditures from $17,149,624 (FY2024) to $25,624,193 "
                "(FY2025), Cal State L.A. University Auxiliary Services, Inc. (UEI C1ABLRAQTB48, EIN 95-4016653; "
                "audited by Aldrich CPAs + Advisors LLP; 2025-06-GSAFAC-0000412057 accepted March 30, 2026) was "
                "degraded from an Unmodified to a Qualified GAAP Opinion and issued simultaneous Qualified Compliance "
                "Opinions across SIX major federal programs — ALN 21.027 SLFRF, ALN 84.336 Teacher Quality "
                "Partnership, ALN 94.006 AmeriCorps, ALN 84.325 Special Education, ALN 16.812 Second Chance Act "
                "Reentry Initiative, and the Research & Development Cluster — tied to Findings 2025-003 (SEFA "
                "completeness/cutoff Material Weakness) and 2025-004 (systemic failure to monitor subrecipients), "
                "alongside Findings 2025-001 (Financial Close Material Weakness), 2025-002 (Capitalization), "
                "2025-005 (Report Submission Delay), and 2025-006 (Level of Effort failures on 2 of 9 Special "
                "Education awards). Formal known questioned costs did not exceed the $25,000 reporting threshold, "
                "and management agreed with all findings."
            ),
            "where_money_went": [
                {
                    "entity": "Cal State L.A. University Auxiliary Services, Inc. (EIN 95-4016653)",
                    "role": "CSU Campus Auxiliary Nonprofit ($25.62M FY25 Federal SEFA; +49.4% YoY)",
                    "amount_note": "Qualified GAAP Opinion + simultaneous Qualified Compliance Opinions across 6 major federal programs (SLFRF, AmeriCorps, Special Ed, Teacher Quality, Second Chance Act, R&D); known QC <$25K.",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Verified verbatim from official FY2025 Single Audit PDF (2025-06-GSAFAC-0000412057, accepted Mar. 30, 2026).",
                "Auditors warned in Finding 2025-004 that questioned costs may exist due to lack of subrecipient monitoring, while formal known QC did not exceed $25,000.",
            ],
            "agency_response": "Management agreed with all 6 findings and committed to strengthening internal controls over financial close and subrecipient monitoring.",
            "reforms_status": "Partial",
            "sources": [
                {
                    "title": "GSA FAC FY2025 Single Audit — Cal State L.A. University Auxiliary Services (2025-06-GSAFAC-0000412057)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000412057",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2026-03-30",
                },
            ],
        },
    ]
    assert len(cases) == 12
    for c in cases:
        assert c["taxonomy_id"] in {"improper_payments", "unverified_spending"}
        assert c["taxonomy_id"] != "confirmed_fraud"
    _assert_hygiene_clean(cases, "wave21_cases")
    return cases


def build_wave21_entities() -> list[dict[str, Any]]:
    """Build 18 new Wave 21 entities + 1 reuse entry for existing ent-laccd-buildlaccd (0 duplicates)."""
    entities = [
        # CMS Track (6 practitioners -> 4 clean entity cards)
        {
            "id": "ent-w21-nguyen-and-thakkar-oc-specialists",
            "name": "Tien Q. Nguyen, MD & Sandeep K. Thakkar, DO (Orange County Specialists)",
            "type": "Healthcare Provider",
            "role": "High-Volume Dermatology & Movement-Disorders Specialists / Clinical-Trial PIs (0 OIG Exclusions)",
            "exposure_spend_note": "$811.2K (Nguyen) & $868.4K (Thakkar) in legal, disclosed 2023–2025 Open Payments overlapping $7.95M & $7.07M CY24 Medicare Part D/B; 0 OIG LEIE exclusions, 0 DOJ charges.",
            "political_activity_note": None,
            "case_ids": ["w21-cms-open-payments-prescribing-concentration-four-ca-specialists-2023-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w21-jacob-and-london-specialists",
            "name": "Said I. Jacob, MD & Nikolas J. London, MD (Retina Consultants San Diego)",
            "type": "Healthcare Provider",
            "role": "Psychiatry & Vitreoretinal Surgery Specialists (0 OIG Exclusions / 0 DOJ Charges)",
            "exposure_spend_note": "$594.9K (Jacob; 77.3% Part D in 5 sponsored drugs) & $234.6K (London; 3-for-3 match on $6.37M Vabysmo/Syfovre/Izervay) in legal, disclosed Open Payments; 0 OIG LEIE exclusions.",
            "political_activity_note": None,
            "case_ids": ["w21-cms-open-payments-prescribing-concentration-four-ca-specialists-2023-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w21-shane-manalang-vortex-mental-health",
            "name": "Shane Manalang, PA (Vortex Mental Health — NPI 1558648550)",
            "type": "Healthcare Provider",
            "role": "Physician Assistant in 12-Provider Multi-SNF Psychiatric Group (0 OIG Exclusions)",
            "exposure_spend_note": "$8.83M CY24 Part D (3.88x YoY; #1 CA Ingrezza $7.04M = 59.8x median) + 24,003 SNF visits ($1.62M Part B); Vortex Mental Health multi-SNF group context disclosed; 0 DOJ charges.",
            "political_activity_note": None,
            "case_ids": ["w21-cms-manalang-vortex-snf-ingrezza-and-mungovan-infusion4health-biologics-2023-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w21-ilze-mungovan-infusion4health",
            "name": "Ilze Mungovan, NP (Infusion4Health Affiliation — NPI 1952181596 / 1508262213)",
            "type": "Healthcare Provider",
            "role": "Nurse Practitioner Affiliated with Thousand Oaks Ambulatory Infusion Clinic (0 OIG Exclusions)",
            "exposure_spend_note": "$12.44M CY24 Part B ($14.77M in 15 mos; 98.8% across 26 biologics) billed under single NP NPI linked to Infusion4Health while NPPES lists residential condo; 0 OIG LEIE exclusions.",
            "political_activity_note": None,
            "case_ids": ["w21-cms-manalang-vortex-snf-ingrezza-and-mungovan-infusion4health-biologics-2023-2024"],
            "corruption_ids": [],
        },
        # IRS 990 Track (6 nonprofits)
        {
            "id": "ent-w21-iila-los-angeles",
            "name": "International Institute of Los Angeles (EIN 95-1641446)",
            "type": "Nonprofit",
            "role": "88.8% Government-Funded LA Refugee, Preschool & Legal Services Nonprofit",
            "exposure_spend_note": "Sworn TY2020 Form 990 Part VI Line 5 & Schedule O disclosed ~$1,190,000 in unauthorized disbursements of contractually held public funds ($12.80M GovGrants); grew to $8.94M net assets by TY24.",
            "political_activity_note": None,
            "case_ids": ["w21-irs-iila-public-funds-diversion-and-cal-western-wire-fraud-2020-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w21-cal-western-school-of-law",
            "name": "California Western School of Law (EIN 95-2944594)",
            "type": "Nonprofit",
            "role": "San Diego Law School — External Wire-Fraud Victim (Zero Insider Wrongdoing)",
            "exposure_spend_note": "Sworn TY2020 Form 990 disclosed external Sept. 2020 wire-fraud victimhood ($299,000 gross, $218,000 insurance recovery, $81,000 net loss); $2.06M TY20 GovGrants ($13.52M USAspending).",
            "political_activity_note": None,
            "case_ids": ["w21-irs-iila-public-funds-diversion-and-cal-western-wire-fraud-2020-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w21-icohs-college",
            "name": "ICOHS College (EIN 27-2176329)",
            "type": "Nonprofit",
            "role": "San Diego Vocational College ($829K ED Grants; 0/3→0/6 Independent Board)",
            "exposure_spend_note": "$1,650,030 TY21 Schedule L loan ($1.45M balance = 71.7% of net assets) + $312K lease to Exec Dir under 0/3 independent board & no COI policy; 0/6 indep. directors & FAC control findings persisted in FY24–FY25.",
            "political_activity_note": None,
            "case_ids": ["w21-irs-icohs-college-and-kyjo-enterprises-insider-loans-2021-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w21-kyjo-enterprises",
            "name": "Kyjo Enterprises Inc. (EIN 16-1772058)",
            "type": "Nonprofit",
            "role": "Fresno Residential Child-Care Nonprofit ($1.73M GovGrants; Collapsed to $0 FY25 Rev)",
            "exposure_spend_note": "$87,600 in 2 unwritten TY21 insider cash-flow loans (2,053.4% of $4,266 net assets) + $22,200 home rent to ED Kevin Jordan; revenue fell to $0 in FY2025.",
            "political_activity_note": None,
            "case_ids": ["w21-irs-icohs-college-and-kyjo-enterprises-insider-loans-2021-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w21-christ-centered-ministries",
            "name": "Christ-Centered Ministries (EIN 95-4712641)",
            "type": "Nonprofit",
            "role": "Inglewood Reentry & Homelessness Nonprofit ($2.18M GovGrants; Retroactively Reinstated 501(c)(3))",
            "exposure_spend_note": "$3,096,900 TY2020 disclosed Schedule L Part IV to CEO Troy Vaughn's LLCs (Arise Global, Manna Feast) during -$39K net-assets year; May 15, 2024 IRS auto-revocation retroactively reinstated; TY24 grew to $26.16M rev / +$1.20M net assets.",
            "political_activity_note": None,
            "case_ids": ["w21-irs-christ-centered-ministries-and-cads-related-party-llcs-2020-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w21-cads-inc-san-jose",
            "name": "CADS Inc. (EIN 77-0426004)",
            "type": "Nonprofit",
            "role": "San Jose Drug/Alcohol Rehab Nonprofit (97.5% Gov-Funded; 2/5 Indep. Board; No COI)",
            "exposure_spend_note": "$444,408 TY2020 disclosed building rent to President Robert Norton's BDN Properties LLC (176x net assets); recovered from -$100K (TY21) to +$88.4K net assets (TY24).",
            "political_activity_note": None,
            "case_ids": ["w21-irs-christ-centered-ministries-and-cads-related-party-llcs-2020-2024"],
            "corruption_ids": [],
        },
        # USAspending Track (4 approved nonprofits; LLVARE & MMRI strictly excluded)
        {
            "id": "ent-w21-one-nation-dream-makers",
            "name": "One Nation Dream Makers (EIN 82-2267805)",
            "type": "Nonprofit",
            "role": "Livermore Food-Distribution Nonprofit (IRS Auto-Revoked May 15, 2025, Unreinstated)",
            "exposure_spend_note": "$2.0M pre-revocation HHS/ACF earmark (signed Aug. 30, 2023; 100% outlaid); IRS auto-revoked mid-grant May 15, 2025; recommended for $1,500 Alameda County D1 allocation Sept. 9, 2025.",
            "political_activity_note": None,
            "case_ids": ["w21-usaspending-one-nation-dream-makers-mid-grant-revocation-2023-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w21-mbao-and-cvcr-oag-revoked",
            "name": "Methyl Bromide Alternatives Outreach & Central Valley Community Resources",
            "type": "Nonprofit",
            "role": "Active IRS 501(c)(3)s Currently Listed as CA OAG Revoked Holding 2026 Federal Grants",
            "exposure_spend_note": "MBAO ($225K USDA/ARS, incl. $50K Apr. 2026) & CVCR ($315.5K across 6 IRS VITA grants, incl. $60K Mar. 2026) illustrate federal-state charity registry screening gap.",
            "political_activity_note": None,
            "case_ids": ["w21-usaspending-ca-oag-screening-gap-mbao-cvcr-sunrise-2021-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w21-sunrise-community-counseling",
            "name": "Sunrise Community Counseling Center (EIN 95-3128532)",
            "type": "Nonprofit",
            "role": "LA Behavioral-Health Nonprofit ($2.99M SAMHSA; Currently CA OAG Delinquent)",
            "exposure_spend_note": "Verified FY2024 Form 990 shows 33% program ratio, 46% officer pay ($276K of $602K), 0/1 independent board, unaudited statements & 75.5% asset drop alongside Dec. 2026 CA OAG Delinquency.",
            "political_activity_note": None,
            "case_ids": ["w21-usaspending-ca-oag-screening-gap-mbao-cvcr-sunrise-2021-2026"],
            "corruption_ids": [],
        },
        # LA Checkbook & FAC Track (5 new + 1 reuse of ent-laccd-buildlaccd)
        {
            "id": "ent-w21-la-checkbook-sanctioned-charities",
            "name": "Antioch Mentor Program, Hurting & Hungry Charity & 7 CA OAG-Listed LA Payees",
            "type": "Nonprofit",
            "role": "Nine City of LA Charity Payees (1 IRS-Revoked & OAG-Suspended; 8 Currently OAG-Listed)",
            "exposure_spend_note": "$286,093.43 to Antioch Mentor Program 100% proven post-IRS-auto-revocation (2019-04-15); $1,512,402.96 cumulative (FY18–FY27 through Oct. 22, 2026) across 9 currently OAG-listed charities.",
            "political_activity_note": None,
            "case_ids": ["w21-la-checkbook-irs-revoked-and-ca-oag-charities-2018-2026"],
            "corruption_ids": [],
        },
        # REUSE EXISTING LACCD ENTITY (auto-merged by build_entity_directory without creating a duplicate)
        {
            "id": "ent-laccd-buildlaccd",
            "name": "Los Angeles Community College District (LACCD / BuildLACCD)",
            "type": "Public Agency",
            "role": "Nine-campus community college district administering $5.725B+ construction bonds & $279.5M/yr federal education grants",
            "exposure_spend_note": "Historical 2011 bond audit + FY2025 Single Audit ($296,741 extrapolated / $86,783 known QC incl. 100% missing time-and-effort at LA Southwest College; GC=Yes clerical artifact).",
            "political_activity_note": None,
            "case_ids": ["w21-fac-laccd-fy25-297k-extrapolated-qc-time-effort-2025-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w21-el-bethel-terrace-sf",
            "name": "El Bethel Terrace, Inc. (EIN 94-2650714)",
            "type": "Nonprofit",
            "role": "San Francisco HUD Multifamily Housing Nonprofit ($8.96M FY25 SEFA)",
            "exposure_spend_note": "FY2025 Qualified Opinion, Material Weakness & $220K QC ($260K cumulative Aug. 2024–Aug. 2025) for unauthorized mortgage principal prepayments; ended Aug. 2025, requesting retroactive HUD consent.",
            "political_activity_note": None,
            "case_ids": ["w21-fac-el-bethel-terrace-and-hollywood-west-hud-qualified-opinions-2025-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w21-hollywood-west-tac-la",
            "name": "Hollywood West Tenant Action Committee (EIN 55-4516616)",
            "type": "Nonprofit",
            "role": "Los Angeles HUD Multifamily Housing Nonprofit ($9.92M FY25 SEFA, +3.08x YoY)",
            "exposure_spend_note": "FY2025 Dual Qualified Opinions (ALN 14.122 & 14.135), 5 modified-opinion findings, Material Weakness & $130.3K QC; management formally disagreed on Finding 2025-001.",
            "political_activity_note": None,
            "case_ids": ["w21-fac-el-bethel-terrace-and-hollywood-west-hud-qualified-opinions-2025-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w21-mariposa-county",
            "name": "County of Mariposa (EIN 94-6000880)",
            "type": "Local Agency",
            "role": "Sierra County Government ($14.49M FY25 SEFA; $60.73M 4-Yr SEFA)",
            "exposure_spend_note": "4th consecutive GASB 84 Fiduciary-Fund Qualified GAAP Opinion & $2.33M gross FY25 SEFA misstatement ($0 formal questioned costs; Unmodified major-program compliance after adjustments).",
            "political_activity_note": None,
            "case_ids": ["w21-fac-mariposa-county-4yr-qualified-gaap-sefa-error-2022-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w21-csula-uas",
            "name": "Cal State L.A. University Auxiliary Services, Inc. (EIN 95-4016653)",
            "type": "Nonprofit",
            "role": "CSU Campus Auxiliary Nonprofit ($25.62M FY25 Federal SEFA, +49.4% YoY)",
            "exposure_spend_note": "FY2025 Qualified GAAP Opinion + simultaneous Qualified Compliance Opinions across 6 major federal programs (SLFRF, AmeriCorps, Special Ed, Teacher Quality, Second Chance Act, R&D); known QC <$25K.",
            "political_activity_note": None,
            "case_ids": ["w21-fac-csula-uas-fy25-six-program-qualified-opinion-2025-2026"],
            "corruption_ids": [],
        },
    ]
    assert len(entities) == 19  # 18 new + 1 merge into existing ent-laccd-buildlaccd
    _assert_hygiene_clean(entities, "wave21_entities")
    return entities


def build_wave21_timeline_events() -> list[dict[str, Any]]:
    """Build 8 chronological Wave 21 timeline milestones (all <= 2026-12-26)."""
    events = [
        {
            "id": "tl-w21-antioch-irs-revocation-2019-04",
            "date": "2019-04-15",
            "year": 2019,
            "track": "waste",
            "title": "Antioch Mentor Program IRS Auto-Revoked Before Receiving $286.1K Across 11 City of LA CD14 Payments",
            "amount_display": "$286,093 post-revocation",
            "summary": (
                "IRS auto-revokes Antioch Mentor Program (EIN 47-2266265, unreinstated); starting 10 days later "
                "(Apr. 25, 2019–Oct. 29, 2024), City of LA Council District 14 disburses $286,093.43 across 11 payments."
            ),
            "linked_case_ids": ["w21-la-checkbook-irs-revoked-and-ca-oag-charities-2018-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://controllerdata.lacity.org/resource/pggv-e4fn.json",
            "source_label": "Checkbook L.A. & IRS Auto-Revocation List",
        },
        {
            "id": "tl-w21-iila-cwsl-xml-diversions-2022-06",
            "date": "2022-06-02",
            "year": 2022,
            "track": "waste",
            "title": "IILA (~$1.19M Public Funds) & Cal Western ($299K Wire-Fraud Victim) File Sworn TY2020 990 Diversions",
            "amount_display": "$1.19M IILA · $299K CWSL",
            "summary": (
                "Untapped 2022_TEOS_XML_01A.zip filings document IILA's ~$1.19M unauthorized public-funds "
                "disbursements and California Western School of Law's $299K external wire-fraud victimhood "
                "($218K insurance recovery, $81K net loss, zero insider wrongdoing)."
            ),
            "linked_case_ids": ["w21-irs-iila-public-funds-diversion-and-cal-western-wire-fraud-2020-2024"],
            "linked_corruption_ids": [],
            "source_url": "https://apps.irs.gov/pub/epostcard/990/xml/2022/2022_TEOS_XML_01A.zip",
            "source_label": "IRS 2022 TEOS Form 990 XML",
        },
        {
            "id": "tl-w21-ccm-retroactive-reinstatement-2024-08",
            "date": "2024-08-12",
            "year": 2024,
            "track": "reforms",
            "title": "IRS Posts May 15 Auto-Revocation of Christ-Centered Ministries (Later Retroactively Reinstated)",
            "amount_display": "$3.10M TY20 Sch. L · $26.2M TY24",
            "summary": (
                "IRS posts May 15, 2024 auto-revocation of Inglewood nonprofit Christ-Centered Ministries (which "
                "disclosed $3.10M to CEO Troy Vaughn's LLCs in TY20); IRS subsequently grants retroactive "
                "reinstatement to May 15, 2024 as TY24 revenue reaches $26.16M (+$1.20M net assets)."
            ),
            "linked_case_ids": ["w21-irs-christ-centered-ministries-and-cads-related-party-llcs-2020-2024"],
            "linked_corruption_ids": [],
            "source_url": "https://projects.propublica.org/nonprofits/organizations/954712641",
            "source_label": "IRS Auto-Revocation List & ProPublica",
        },
        {
            "id": "tl-w21-ondm-mid-grant-revocation-2025-09",
            "date": "2025-09-09",
            "year": 2025,
            "track": "waste",
            "title": "Alameda County Agenda Lists $1,500 for One Nation Dream Makers After Mid-Grant IRS Revocation",
            "amount_display": "$2.0M HHS · $1,500 County",
            "summary": (
                "Nearly four months after IRS auto-revoked One Nation Dream Makers mid-grant (May 15, 2025) on its "
                "pre-revocation $2.0M HHS earmark (90XP0592), Alameda County D1 places a $1,500 allocation on its "
                "Sept. 9, 2025 agenda."
            ),
            "linked_case_ids": ["w21-usaspending-one-nation-dream-makers-mid-grant-revocation-2023-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://www.usaspending.gov/award/ASST_NON_90XP0592_075",
            "source_label": "USAspending.gov & Alameda County BOS",
        },
        {
            "id": "tl-w21-laccd-el-bethel-csula-fac-2026-03",
            "date": "2026-03-30",
            "year": 2026,
            "track": "waste",
            "title": "GSA FAC Accepts FY25 Audits for El Bethel ($220K QC), LACCD ($297K Extrap. QC) & CSULA UAS (6 Programs)",
            "amount_display": "$297K LACCD · $220K El Bethel",
            "summary": (
                "March 2026 FAC filings reveal El Bethel Terrace's Qualified Opinion ($220K/$260K unauthorized HUD "
                "prepayments), LACCD's $296.7K extrapolated QC (100% missing time-and-effort at LA Southwest; GC=Yes "
                "clerical artifact), and Cal State LA UAS's Qualified GAAP + 6-program compliance qualifications."
            ),
            "linked_case_ids": [
                "w21-fac-laccd-fy25-297k-extrapolated-qc-time-effort-2025-2026",
                "w21-fac-el-bethel-terrace-and-hollywood-west-hud-qualified-opinions-2025-2026",
                "w21-fac-csula-uas-fy25-six-program-qualified-opinion-2025-2026",
            ],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000405185",
            "source_label": "GSA Federal Audit Clearinghouse",
        },
        {
            "id": "tl-w21-cvcr-mbao-federal-oag-gap-2026-04",
            "date": "2026-04-29",
            "year": 2026,
            "track": "waste",
            "title": "USDA ($50K) & IRS VITA ($60K) Obligate 2026 Grants to Charities Listed as CA OAG Revoked",
            "amount_display": "$225K MBAO · $315.5K CVCR",
            "summary": (
                "IRS VITA (Mar. 18, 2026) and USDA/ARS (Apr. 29, 2026) obligate active 2026 grants to active IRS "
                "501(c)(3)s CVCR and MBAO that appear as 'Revoked' on CA OAG's Dec. 2026 registry, exposing the "
                "federal-state charity screening gap."
            ),
            "linked_case_ids": ["w21-usaspending-ca-oag-screening-gap-mbao-cvcr-sunrise-2021-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://www.usaspending.gov/award/ASST_NON_26VITA0274_020",
            "source_label": "USAspending.gov & CA OAG Registry",
        },
        {
            "id": "tl-w21-mariposa-4yr-qualified-gaap-2026-05",
            "date": "2026-05-11",
            "year": 2026,
            "track": "waste",
            "title": "GSA FAC Accepts County of Mariposa's 4th Consecutive GASB 84 Fiduciary-Fund Qualified GAAP Audit",
            "amount_display": "$2.33M SEFA Error ($0 QC)",
            "summary": (
                "Smith & Newell issues Mariposa County's 4th consecutive Qualified GAAP Opinion on Fiduciary Funds "
                "(GASB 84) alongside a $2.33M gross FY25 SEFA misstatement ($0 formal questioned costs; Unmodified "
                "major-program compliance after adjustments)."
            ),
            "linked_case_ids": ["w21-fac-mariposa-county-4yr-qualified-gaap-sefa-error-2022-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000418029",
            "source_label": "GSA Federal Audit Clearinghouse",
        },
        {
            "id": "tl-w21-la-checkbook-hollywood-west-2026-11",
            "date": "2026-11-06",
            "year": 2026,
            "track": "waste",
            "title": "City of LA Pays $100K to OAG-Delinquent Charity (Oct. 22); FAC Accepts Hollywood West Dual Qualified Audit (Nov. 6)",
            "amount_display": "$100K LA · $130.3K HUD QC",
            "summary": (
                "City of LA disburses $100K to currently OAG-Delinquent Hurting & Hungry Charity (Oct. 22, 2026, "
                "$480K cumulative), and GSA FAC accepts Hollywood West TAC's FY25 audit citing Dual Qualified HUD "
                "Opinions and $130,300 questioned costs (Nov. 6, 2026)."
            ),
            "linked_case_ids": [
                "w21-la-checkbook-irs-revoked-and-ca-oag-charities-2018-2026",
                "w21-fac-el-bethel-terrace-and-hollywood-west-hud-qualified-opinions-2025-2026",
            ],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000427905",
            "source_label": "Checkbook L.A. & GSA Federal Audit Clearinghouse",
        },
    ]
    assert len(events) == 8
    for ev in events:
        assert ev["date"] <= AS_OF_DATE, f"Timeline date exceeds cutoff: {ev['date']}"
    _assert_hygiene_clean(events, "wave21_timeline_events")
    return events


def build_wave21_forensics() -> dict[str, Any]:
    """Assemble and assertion-verify the complete Wave 21 forensic output payload."""
    verdict_data = _load(VERDICT_PATH)
    cms_data = _load(CMS_PATH)
    irs_data = _load(IRS_PATH)
    usa_data = _load(USA_PATH)
    fac_data = _load(FAC_PATH)

    meta = verdict_data["metadata"]
    sc = meta["summary_counts"]
    assert meta["candidates_evaluated"] == 24
    assert sc["CONFIRMED_UNREPORTED_BREAKTHROUGH"] == 4
    assert sc["CONFIRMED_WITH_CAVEAT"] == 18
    assert sc["REJECT"] == 2
    assert sc["approved_for_integration"] == 22
    assert meta["zero_overlap_audit"]["case_overlaps_found"] == 0
    assert meta["zero_overlap_audit"]["cross_wave21_overlaps_found"] == 0

    verdicts_by_id = {v["id"]: v for v in verdict_data["verdicts"]}
    assert len(verdicts_by_id) == 24

    track1 = compute_track1_cms_open_payments_and_outliers(cms_data, verdicts_by_id)
    track2 = compute_track2_irs_2021_2022_xml(irs_data, verdicts_by_id)
    track3 = compute_track3_usaspending_and_oag_gap(usa_data, verdicts_by_id)
    track4 = compute_track4_la_checkbook_and_fac(fac_data, verdicts_by_id)
    headline_discoveries = build_wave21_headline_discoveries()
    assert len(headline_discoveries) == 4

    payload = {
        "metadata": {
            "script": "scripts/forensic_wave21_breakthroughs.py",
            "wave": 21,
            "as_of_date": AS_OF_DATE,
            "generated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "aggregation_policy": "non_additive",
            "skeptic_verdict_summary": {
                "total_audited": 24,
                "confirmed_unreported_breakthrough": 4,
                "confirmed_with_caveat": 18,
                "rejected_and_excluded": 2,
                "approved_for_integration": 22,
                "dataset_overlaps_found": 0,
                "oig_leie_exclusions_among_6_cms_practitioners": 0,
                "doj_charges_among_6_cms_practitioners": 0,
            },
            "skeptic_caveats_enforced": [
                "Two rejected 2023-award USAspending candidates (failed CA OAG Current Issuance Date timing premise) are STRICTLY EXCLUDED from all Wave 21 outputs, cases, entities, and timeline events.",
                "CA OAG 'Current Issuance Date' Data Legend fix enforced: ZERO claims of multi-decade revocation/delinquency or 100% post-CA-OAG-sanction payouts; MBAO & CVCR framed as current Dec. 2026 CA OAG Revoked status overlapping active 2026 federal grants + federal-state screening gap; Sunrise anchored on verified FY24 Form 990 red flags (33% program ratio, 46% officer pay, 0/1 independent board, unaudited statements) + current Dec. 2026 CA OAG Delinquency; LA Checkbook distinguishes $286,093.43 proven post-IRS-auto-revocation (Antioch Mentor Program) from $1,512,402.96 cumulative to 9 currently CA OAG-listed charities.",
                "CMS practice-arrangement & KOL context enforced: Ilze Mungovan, NP explicitly linked to Infusion4Health (NPI 1508262213) ambulatory infusion clinic (NOT a condo clinic); Shane Manalang, PA explicitly linked to Vortex Mental Health (12-provider multi-SNF psychiatric group); Nguyen, Thakkar, Jacob & London framed strictly as legal, disclosed Sunshine Act financial-relationship/prescribing-concentration correlations (0 OIG LEIE exclusions, 0 DOJ charges).",
                "IRS 990, USAspending & FAC caveats enforced: One Nation Dream Makers distinguishes pre-revocation $2.0M HHS obligation (Aug. 2023) from mid-grant May 15, 2025 IRS revocation and exact $1,500 Sept. 9, 2025 Alameda County allocation; Cal Western framed as external wire-fraud victim ($299K gross / $218K insurance / $81K net, zero insider wrongdoing); Christ-Centered Ministries notes retroactive May 15, 2024 IRS reinstatement + TY24 growth ($26.16M rev / +$1.20M net assets); LACCD preserves GC=Yes FAC clerical artifact caveat and reuses existing entity ent-laccd-buildlaccd; El Bethel, Hollywood West, Mariposa (GASB 84 Fiduciary-Fund scope, $0 QC), and CSULA UAS (<$25K known QC) preserve all management responses and scope limits.",
            ],
        },
        "headline_discoveries": headline_discoveries,
        "cms_open_payments_and_biologic_outliers": track1,
        "irs_2021_2022_xml_diversions_and_self_dealing": track2,
        "usaspending_revocation_and_oag_screening_gap": track3,
        "la_checkbook_and_fac_fy25_audits": track4,
        "methodology_and_ethics_disclaimer": (
            "All 24 Wave 21 candidates were adversarially audited by breakthrough-skeptic-21 against live CMS Open "
            "Payments (2023–2025), CMS Part D/B CY23–CY24, NPPES v2.1, HHS OIG LEIE, raw 2021–2022 IRS TEOS XML "
            "archives (2022_TEOS_XML_01A.zip & 2021_TEOS_XML_01A.zip), IRS Auto-Revocation Zip, USAspending.gov API "
            "v2, CA OAG Registry of Charities CSV & Data Legend, Checkbook L.A. Socrata API (pggv-e4fn), and verbatim "
            "FY2025 GSA FAC Single Audit PDFs. Two candidates failed the CA OAG timing audit and were strictly excluded; "
            "all 22 approved discoveries are integrated across 12 cases classified strictly as improper_payments or "
            "unverified_spending (0 confirmed_fraud) under a strict non-additive policy."
        ),
    }
    _assert_hygiene_clean(payload, "wave21_forensics_payload")
    return payload


def main() -> None:
    payload = build_wave21_forensics()
    OUT_JSON.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    cases = build_wave21_cases()
    entities = build_wave21_entities()
    events = build_wave21_timeline_events()
    print(
        f"Generated {OUT_JSON.relative_to(REPO_ROOT)} "
        f"({OUT_JSON.stat().st_size:,} B) — 4 featured discoveries, "
        f"{len(cases)} cases, {len(entities) - 1} new entities (+1 LACCD reuse), {len(events)} timeline events "
        f"(22/24 skeptic-approved, 2 rejected strictly excluded, all #342 caveats enforced, 0 hygiene artifacts)."
    )


if __name__ == "__main__":
    main()
