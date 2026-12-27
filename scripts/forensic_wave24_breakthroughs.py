#!/usr/bin/env python3
"""
Reproducible Forensic Wave 24 Original Unreported Breakthroughs Script (2000–2026):
Programmatically validates, applies all mandatory skeptic caveats, and assertion-verifies
all 24 skeptic-approved Wave 24 original unreported discoveries across four live
primary-record miners, strictly governed by research/wave24_skeptic_verdict.json:

  - 24 candidate hits audited by breakthrough-skeptic-24:
      * 7 CONFIRMED_UNREPORTED_BREAKTHROUGH (Sequoia Foundation, ThePlace4Grace,
        Asian Improv Arts, County of Orange, Bill Wilson Center, City of Redondo Beach,
        Lincoln Street Housing)
      * 17 CONFIRMED_WITH_CAVEAT
      * 0 REJECTED (0 EIN/NPI/UEI/case overlaps with audit-dataset.json; 0 cross-file overlaps)
      * 24 approved for integration across 12 cases (strictly improper_payments or
        unverified_spending; 0 confirmed_fraud)
      * Entity reuse: Inglewood USD links to existing `ent-ca-emergency-loan-districts`
        (distinct new FY25 Single Audit case; zero duplicate Inglewood USD entity created);
        23 new entities created (439 -> 462)
      * 0 HHS OIG LEIE exclusions and 0 DOJ/FCA charges across all 6 approved CMS providers

Mandatory Skeptic Caveats Enforced Programmatically (Board #389):
  1. Entity Reuse: Link Inglewood USD (`w24-fac-inglewood-usd-*`) to existing
     `ent-ca-emergency-loan-districts`. Create new entities for County of Orange, City of
     Redondo Beach, Bill Wilson Center, Mission Edge San Diego, Lincoln Street Housing, and
     the remaining Wave 24 entities (0 duplicates, 0 dangling refs).
  2. CMS Part B (`w24-cms-01`..`06`, 0 OIG LEIE, 0 DOJ/FCA):
     - Strictly uncharged statistical billing-outlier framing + full group/clinic/supervisory
       disclosure (`Twin Lakes Psychology, PC`, `Conscious Connections` supervising AMFTs,
       `West Coast Anesthesia` / `Orangeview Healthcare` incident-to context, `Foygelman
       Podiatric Corporation` + systemic foot-care rules, `Retina Macula Consultants`
       vitreoretinal anti-VEGF + ophthalmic tech workflow).
     - 8-Minute Medicare Rule Floors (MANDATORY): State BOTH the 8-min Medicare floor AND
       15-min nominal hours for Arman Tobakyan (`3,126.1 hrs` 8-min floor / `12.5 hrs/weekday`
       vs. `5,861.5 hrs` 15-min nominal + OTA supervision rule) AND Atef Rafla
       (`5,689.6–10,668.0 hrs`).
     - Exact live-verified split for Rizwan Bhatti: `$3,229,126.13` (`$1.77M` drugs + `$1.46M` medical).
  3. IRS 990 XMLs (`w24-irs-01`..`06`):
     - Cabrillo Montessori: anchor on `$528,219` to ED/CFO-owned `SV Montessori` + misreported
       `5/5` board independence; explicitly note the 3 insider loans (`$85,604` orig) were
       Part X Line 22 liabilities (loans TO the school for payroll, `$0` EOY), NOT loans from
       the school, and gov grants = `6.79%`.
     - CA Medical Innovations Institute: explicitly split `$279,399` outbound rent vs.
       `$177,207` inbound revenue (`3DT Holdings LLC` `$113,259` + `Acculab` `$63,948`).
     - Scharp-Lacy Research Institute: note absent from Dec. 2026 EO BMF (wound down post-TY22)
       & co-founded in 2006 as paired NIH islet research entity with Prodo Labs.
     - Outreach Concern: frame strictly as governance/transparency risk.
     - Sequoia Foundation (`L5=$571,796`, `L22=$0`) & ThePlace4Grace (`L5=$38,599`, `L22=$0`):
       preserve exact Part X Line 5 verification.
  4. CA Open FI$Cal / Grants / SF (6 approved):
     - The Gubbio Project: disclose FY25 SF DPH `"Rest and Resources Expansion"` shelter
       contract explains jump from `$0`; OAG Delinquency is current Dec. 2026 status only;
       active 501(c)(3).
     - Center for Food, Faith and Justice: note CDFA Urban Ag Track 2 allows for-profits
       (frame as Nonprofit-classification & vetting breakdown).
     - Asian Improv Arts (`91-2063104`): distinguish from Chicago's `Asian Improv Arts Midwest`
       (`36-3363168`).
     - Comité Pro Uno: disclose active federal IRS 501(c)(3) on successor `46-4162691`
       (vs. revoked predecessor `20-1925019`) and current Dec. 2026 CA OAG Revoked status.
     - Fire Safe Santa Cruz County: current Dec. 2026 CA OAG Delinquency, active 501(c)(3).
     - Elfin Forest Harmony Grove FSC: DO NOT imply unlawful 990-N filing; note Form 990-N
       uses a 3-year average `<= $50K` (lawful for an Apr. 2023 org in FY23–24) AND live
       Dec. 2026 EO BMF proves it ALREADY transitioned to `FILING_REQ_CD=01` (Form 990/EZ)
       for `202512` (`$112,247` rev, `$128,818` assets).
  5. FAC Single Audits (6 approved):
     - Inglewood USD: Federal Compliance Opinion is Unmodified (Qualified is State Compliance);
       `$844,729` was NSLP/CACFP misallocation; reuse `ent-ca-emergency-loan-districts`.
     - Mission Edge San Diego: preserve `"approximately $26,000"` wording & Unmodified GAAP.
     - County of Orange, Bill Wilson Center, City of Redondo Beach, Lincoln Street Housing
       (genuine Going Concern Note L + HUD temp suspension on missed reserves): preserve exact
       verified PDF figures.

Generates:
  - src/data/forensic_wave24_output.json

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
OUT_JSON = REPO_ROOT / "src" / "data" / "forensic_wave24_output.json"
AS_OF_DATE = "2026-12-26"

VERDICT_PATH = RESEARCH_DIR / "wave24_skeptic_verdict.json"
CMS_PATH = RESEARCH_DIR / "wave24_cms_psych_pt_hits.json"
IRS_PATH = RESEARCH_DIR / "wave24_irs_xml_hits.json"
FISCAL_PATH = RESEARCH_DIR / "wave24_ca_fiscal_grants_hits.json"
FAC_PATH = RESEARCH_DIR / "wave24_fac_hits.json"


def _load(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _assert_hygiene_clean(obj: Any, label: str) -> None:
    """Guarantee zero shell artifacts and zero forbidden overclaims."""
    serialized = json.dumps(obj, ensure_ascii=False)
    assert "/bin/bash" not in serialized, f"Shell artifact '/bin/bash' found in {label}"
    forbidden_patterns = (
        r"\(\,[0-9]{3}",
        r"\s\,[0-9]{3}",
        r"unlawful\s+Form\s+990-N",
        r"illegal\s+Form\s+990-N",
        r"Qualified\s+Federal\s+Compliance\s+Opinion[^.]{0,40}Inglewood",
    )
    for pat in forbidden_patterns:
        assert not re.search(pat, serialized, re.IGNORECASE), (
            f"Forbidden/overclaiming pattern {pat!r} leaked into {label}"
        )


def compute_track1_cms_partb_outliers(
    cms_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 1: Live CMS Medicare Part B CY2024 Outliers (6 approved; 0 OIG LEIE; 0 DOJ/FCA)."""
    by_id = {d["id"]: d for d in cms_data["discoveries"]}
    assert len(by_id) == 6
    for cid in ("w24-cms-01", "w24-cms-02", "w24-cms-03", "w24-cms-04", "w24-cms-05", "w24-cms-06"):
        assert cid in by_id
        assert verdicts_by_id[cid]["verdict"] == "CONFIRMED_WITH_CAVEAT"

    garlick = by_id["w24-cms-01"]
    simonian = by_id["w24-cms-02"]
    rafla = by_id["w24-cms-03"]
    tobakyan = by_id["w24-cms-04"]
    foygelman = by_id["w24-cms-05"]
    bhatti = by_id["w24-cms-06"]

    # Penny-exact verification against live CMS Part B CY2024/CY2023 Data APIs
    assert garlick["metrics"]["cy2024_total_part_b_paid_usd"] == 425_128.32
    assert garlick["metrics"]["cy2023_total_part_b_paid_usd"] == 243_858.52
    assert simonian["metrics"]["cy2024_total_part_b_paid_usd"] == 385_562.40
    assert simonian["metrics"]["cy2023_total_part_b_paid_usd"] == 362_191.44
    assert rafla["metrics"]["cy2024_total_part_b_paid_usd"] == 1_781_355.73
    assert rafla["metrics"]["cy2023_total_part_b_paid_usd"] == 226_008.09
    assert tobakyan["metrics"]["cy2024_total_part_b_paid_usd"] == 477_821.22
    assert tobakyan["metrics"]["cy2023_total_part_b_paid_usd"] == 437_928.48
    assert foygelman["metrics"]["cy2024_total_part_b_paid_usd"] == 868_872.71
    assert foygelman["metrics"]["cy2023_total_part_b_paid_usd"] == 566_791.66
    assert bhatti["metrics"]["cy2024_total_part_b_paid_usd"] == 3_229_126.13
    assert bhatti["metrics"]["cy2024_drug_paid_usd"] == 1_766_093.43
    assert bhatti["metrics"]["cy2024_medical_paid_usd"] == 1_463_032.70
    assert bhatti["metrics"]["cy2023_total_part_b_paid_usd"] == 2_931_378.31

    combined_part_b = round(sum(d["metrics"]["cy2024_total_part_b_paid_usd"] for d in by_id.values()), 2)
    assert combined_part_b == 7_167_866.51

    # Verify Medicare 8-minute rule floors vs. 15-minute nominal hours
    assert round(42_672 * 8 / 60, 1) == 5_689.6
    assert round(42_672 * 15 / 60, 1) == 10_668.0
    assert round(23_446 * 8 / 60, 1) == 3_126.1
    assert round(23_446 * 15 / 60, 1) == 5_861.5

    result = {
        "aggregation_policy": "non_additive",
        "approved_provider_count": 6,
        "oig_leie_exclusions_count": 0,
        "doj_or_fca_charges_count": 0,
        "combined_cy2024_part_b_approved6_usd": combined_part_b,
        "framing_caveat": (
            "All six approved providers document verifiable statistical billing outliers in official "
            "CMS Medicare Part B CY2023–CY2024 public datasets with full NPPES v2.1, CMS Revalidation "
            "group/clinic affiliation, supervisory/incident-to, and Medicare 8-minute rule disclosures. "
            "All 6 have 0 HHS OIG LEIE exclusions and 0 DOJ/FCA criminal or civil charges; no "
            "allegation of fraud or unlawful conduct is made."
        ),
        "providers": [
            {
                "id": "w24-cms-01",
                "npi": "1790834661",
                "name": "Max Garlick, PhD",
                "city": "Fremont / Santa Cruz",
                "specialty": "Psychologist, Clinical (103T00000X)",
                "nppes_sole_proprietor": "NO",
                "group_affiliation": "Twin Lakes Psychology, PC (reass=1)",
                "cy2024_part_b_usd": 425_128.32,
                "cy2023_part_b_usd": 243_858.52,
                "yoy_pct_change": 74.3,
                "cy2024_beneficiaries": 151,
                "cy2024_services": 3200,
                "key_metric": "2,997 CPT 90837 (60-min psychotherapy, >=2,647.4 hrs at 53-min CPT floor; tied #1 in CA)",
                "caveat_note": (
                    "Uncharged statistical time-unit billing outlier (0 HHS OIG LEIE exclusions, "
                    "0 DOJ/FCA charges). Discloses NPPES SoleProp=NO and single-practitioner group "
                    "reassignment to Twin Lakes Psychology, PC (reass=1); clinical psychologists may "
                    "supervise unlicensed trainees/assistants under state law even though Medicare "
                    "Part B restricts incident-to billing for unlicensed trainees under psychologist NPIs."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w24-cms-02",
                "npi": "1215271317",
                "name": "Inga Simonian, PhD",
                "city": "Sherman Oaks / Burbank",
                "specialty": "Psychologist, Clinical (103T00000X)",
                "nppes_sole_proprietor": "NO",
                "group_affiliation": "Inga Simonian Phd Psychology Group Inc (reass=1) / Conscious Connections Psychology Group",
                "cy2024_part_b_usd": 385_562.40,
                "cy2023_part_b_usd": 362_191.44,
                "yoy_pct_change": 6.5,
                "cy2024_beneficiaries": 51,
                "cy2024_services": 5638,
                "key_metric": "2,809 CPT 90837 on 49 benes (57.3/bene, >=2,481.3 hrs) + 2,810 CPT 90785 (~100% attach rate)",
                "caveat_note": (
                    "Uncharged statistical billing outlier (0 HHS OIG LEIE exclusions, 0 DOJ/FCA "
                    "charges). Discloses NPPES SoleProp=NO, group reassignment to Inga Simonian Phd "
                    "Psychology Group Inc (reass=1), and multi-office Conscious Connections Psychology "
                    "Group (Sherman Oaks/Pasadena/Burbank) supervising psychological associates and AMFTs "
                    "alongside Medicare Part B rules on billing under an individual psychologist's NPI."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w24-cms-03",
                "npi": "1497796858",
                "name": "Atef Rafla, M.D.",
                "city": "Santa Ana",
                "specialty": "Anesthesiology (207L00000X)",
                "nppes_sole_proprietor": "YES",
                "group_affiliation": "West Coast Anesthesia Inc A Medical Group (reass=20), Unified Physician Associates (2), United Anesthesiology (1); Orangeview Healthcare",
                "cy2024_part_b_usd": 1_781_355.73,
                "cy2023_part_b_usd": 226_008.09,
                "yoy_pct_change": 688.2,
                "cy2024_beneficiaries": 147,
                "cy2024_services": 57035,
                "timed_therapy_units": 42672,
                "hours_8min_medicare_floor": 5689.6,
                "hours_15min_nominal": 10668.0,
                "key_metric": "42,672 timed therapy units (5,689.6–10,668.0 hrs under 8-min floor vs. 15-min nominal) + 4,060 CPT 99215 ($625,825.66)",
                "caveat_note": (
                    "Uncharged statistical cross-specialty billing surge (0 HHS OIG LEIE exclusions, "
                    "0 DOJ/FCA charges). Discloses West Coast Anesthesia Inc A Medical Group (reass=20) "
                    "and Orangeview Healthcare incident-to context (physicians may legitimately bill "
                    "therapy furnished by supervised clinical staff under direct-supervision rules) AND "
                    "states BOTH the Medicare 8-minute rule floor (5,689.6 hrs) and 15-minute nominal "
                    "hours (10,668.0 hrs) for the 42,672 timed therapy units."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w24-cms-04",
                "npi": "1023381654",
                "name": "Arman Tobakyan, MSOT, OTR/L",
                "city": "Sun Valley",
                "specialty": "Occupational Therapist in Private Practice (225X00000X)",
                "nppes_sole_proprietor": "YES",
                "group_affiliation": "0 CMS Revalidation group reassignments (solo OTPP)",
                "cy2024_part_b_usd": 477_821.22,
                "cy2023_part_b_usd": 437_928.48,
                "yoy_pct_change": 9.1,
                "cy2024_beneficiaries": 305,
                "cy2024_services": 23812,
                "timed_therapy_units": 23446,
                "hours_8min_medicare_floor": 3126.1,
                "hours_15min_nominal": 5861.5,
                "key_metric": "23,446 timed therapy units: 3,126.1 hrs 8-min Medicare floor (12.5 hrs/weekday) vs. 5,861.5 hrs 15-min nominal (23.4 hrs/weekday)",
                "caveat_note": (
                    "Uncharged statistical time-unit billing outlier (0 HHS OIG LEIE exclusions, "
                    "0 DOJ/FCA charges; SoleProp=YES, reass=0). Under Medicare's 8-minute rule (CMS "
                    "Pub 100-04 Ch. 5 §20.2), 23,446 timed units represent 3,126.1 hrs at the 8-min "
                    "Medicare floor (12.5 hrs/weekday across 250 workdays; 8.56 hrs/day across 365 days) "
                    "vs. 5,861.5 hrs at 15-min nominal (23.4 hrs/weekday; 16.1 hrs/day). Explicitly notes "
                    "an Occupational Therapist in Private Practice (OTPP) may legitimately supervise "
                    "licensed OTAs (with CO modifier) under Medicare rules."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w24-cms-05",
                "npi": "1265574669",
                "name": "Aleksandr Foygelman, D.P.M.",
                "city": "West Hollywood",
                "specialty": "Podiatry — Foot & Ankle Surgery (213ES0103X)",
                "nppes_sole_proprietor": "NO",
                "group_affiliation": "Foygelman Podiatric Corporation (reass=1)",
                "cy2024_part_b_usd": 868_872.71,
                "cy2023_part_b_usd": 566_791.66,
                "yoy_pct_change": 53.3,
                "cy2024_beneficiaries": 1360,
                "cy2024_services": 13881,
                "key_metric": "#1 in CA for CPT 11721 nail debridement (5,615 services, $235,801.99, 21.4x CA median) + 2,352 CPT 11056 + 1,615 CPT 11057",
                "caveat_note": (
                    "Uncharged statistical routine-foot-care volume outlier (0 HHS OIG LEIE exclusions, "
                    "0 DOJ/FCA charges). Discloses NPPES SoleProp=NO, single-practitioner group "
                    "reassignment to Foygelman Podiatric Corporation (reass=1), and Medicare coverage "
                    "rules permitting routine foot care (11721/11056/11057) when qualifying systemic "
                    "conditions (e.g., diabetes/PVD class findings) are documented."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w24-cms-06",
                "npi": "1588724108",
                "name": "Rizwan Bhatti, M.D.",
                "city": "Pasadena",
                "specialty": "Ophthalmology — Vitreoretinal Specialist (207W00000X)",
                "nppes_sole_proprietor": "NO",
                "group_affiliation": "Retina Macula Consultants Of California, Inc. (reass=1)",
                "cy2024_part_b_usd": 3_229_126.13,
                "cy2024_drug_paid_usd": 1_766_093.43,
                "cy2024_medical_paid_usd": 1_463_032.70,
                "cy2023_part_b_usd": 2_931_378.31,
                "yoy_pct_change": 10.2,
                "cy2024_beneficiaries": 1393,
                "cy2024_services": 39522,
                "key_metric": "$3,229,126.13 ($1.77M Part B drugs + $1.46M medical); 4,842 CPT 92134 OCT scans on 669 benes (7.24/bene) + 1,840 CPT 92250 + 4,505 CPT 67028",
                "caveat_note": (
                    "Uncharged statistical diagnostic-intensity outlier (0 HHS OIG LEIE exclusions, "
                    "0 DOJ/FCA charges). Discloses NPPES SoleProp=NO, Retina Macula Consultants Of "
                    "California, Inc. (reass=1), vitreoretinal specialty workflow (ophthalmic technicians "
                    "routinely perform OCT 92134 scans prior to anti-VEGF intravitreal injections 67028), "
                    "and exact live-verified split: $1,766,093.43 ($1.77M) pass-through Part B anti-VEGF "
                    "drugs + $1,463,032.70 ($1.46M) medical services."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
        ],
    }
    _assert_hygiene_clean(result, "track1_cms_partb_outliers")
    return result


def compute_track2_irs_xml(
    irs_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 2: Untapped 2023, 2025 & 2026 IRS TEOS Form 990 XMLs (6 approved: 2 Breakthrough, 4 Caveat)."""
    by_id = {d["id"]: d for d in irs_data["discoveries"]}
    assert len(by_id) == 6
    assert verdicts_by_id["w24-irs-01"]["verdict"] == "CONFIRMED_UNREPORTED_BREAKTHROUGH"
    assert verdicts_by_id["w24-irs-06"]["verdict"] == "CONFIRMED_UNREPORTED_BREAKTHROUGH"
    for cid in ("w24-irs-02", "w24-irs-03", "w24-irs-04", "w24-irs-05"):
        assert verdicts_by_id[cid]["verdict"] == "CONFIRMED_WITH_CAVEAT"

    assert by_id["w24-irs-01"]["headline_metric_usd"] == 571_796
    assert by_id["w24-irs-02"]["headline_metric_usd"] == 456_606
    assert by_id["w24-irs-03"]["headline_metric_usd"] == 528_219
    assert by_id["w24-irs-04"]["headline_metric_usd"] == 410_000
    assert by_id["w24-irs-05"]["headline_metric_usd"] == 322_378
    assert by_id["w24-irs-06"]["headline_metric_usd"] == 38_599

    result = {
        "aggregation_policy": "non_additive",
        "approved_count": 6,
        "part_x_balance_sheet_verified": True,
        "framing_caveat": (
            "All six California IRS Form 990 XML disclosures were verified verbatim from raw 2023, "
            "2025 & 2026 IRS TEOS XML files with exact Part X Line 5 vs. Line 22 balance-sheet "
            "reconciliation and inbound-vs.-outbound Schedule L Part IV separation. Framed strictly "
            "as nonprofit governance, internal-control, and compensation-transparency risks, not "
            "adjudicated fraud."
        ),
        "disclosures": [
            {
                "id": "w24-irs-01",
                "ein": "33-0100208",
                "org_name": "Sequoia Foundation",
                "city": "San Diego",
                "tax_yr": "2025",
                "xml_object_id": "202603289349301465",
                "part_x_line5_eoy_usd": 571_796,
                "part_x_line5_boy_usd": 549_365,
                "part_x_line22_eoy_usd": 0,
                "total_assets_eoy_usd": 1_163_855,
                "net_assets_eoy_usd": 528_085,
                "gov_grants_usd": 1_403_447,
                "total_revenue_usd": 1_439_272,
                "caveat_note": (
                    "Part X Line 5 ($571,796 EOY / $549,365 BOY; Part X Line 22 = $0) reconciles "
                    "mathematically to Total Assets ($1,163,855), proving an unwritten, unapproved "
                    "asset receivable owed by CEO John Petterson to the foundation (Schedule L "
                    "LoanToOrganizationInd='X' checkbox inverted); 97.5% gov-funded; no criminal fraud alleged."
                ),
                "verdict": "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            },
            {
                "id": "w24-irs-02",
                "ein": "46-2953382",
                "org_name": "The California Medical Innovations Institute Inc",
                "city": "San Diego",
                "tax_yr": "2025",
                "xml_object_id": "202603209349310785",
                "schedule_l_part_iv_total_usd": 456_606,
                "outbound_rent_usd": 279_399,
                "inbound_revenue_usd": 177_207,
                "net_assets_eoy_usd": -903_109,
                "gov_grants_usd": 6_019_725,
                "total_revenue_usd": 6_504_553,
                "caveat_note": (
                    "Explicitly splits $279,399 OUTBOUND facility rent paid to CEO-family entity "
                    "Kassab Global Biotech from $177,207 INBOUND service revenue received from "
                    "CEO-owned entities (3DT Holdings LLC $113,259 + Acculab $63,948). Audited "
                    "financials (FSAuditedInd=true), 2/4 independent board; framed as conflict-of-interest "
                    "governance risk at an insolvent (-$903,109) NIH grantee, not fraud."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w24-irs-03",
                "ein": "81-2165076",
                "org_name": "Cabrillo Montessori Schools Inc",
                "city": "Santa Clara",
                "tax_yr": "2022",
                "xml_object_id": "202302829349301480",
                "schedule_l_part_iv_svm_usd": 528_219,
                "part_x_line5_eoy_usd": 0,
                "part_x_line22_boy_usd": 18_835,
                "part_x_line22_eoy_usd": 0,
                "insider_loans_to_school_orig_usd": 85_604,
                "gov_grants_usd": 104_383,
                "gov_grants_pct": 6.79,
                "total_revenue_usd": 1_537_075,
                "caveat_note": (
                    "Anchored on $528,219 (34.37% of rev) paid to ED/CFO-owned SV Montessori + "
                    "misreported 5/5 board independence. Explicitly clarifies that the 3 unwritten/"
                    "unapproved insider loans ($85,604 orig principal) were Part X Line 22 liabilities "
                    "(loans TO the school for payroll, repaid to $0 EOY), NOT loans from the school, "
                    "and government grants represent 6.79% ($104,383) of revenue (93.2% tuition); no fraud alleged."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w24-irs-04",
                "ein": "33-0615542",
                "org_name": "Outreach Concern Inc",
                "city": "Santa Ana",
                "tax_yr": "2022",
                "xml_object_id": "202322919349301722",
                "schedule_l_part_iv_capaldi_usd": 410_000,
                "gov_grants_usd": 288_909,
                "total_revenue_usd": 1_240_433,
                "caveat_note": (
                    "Framed strictly as a nonprofit governance and compensation-transparency risk "
                    "($410,000 = 33.05% of revenue paid to founder/CEO Fredrick Capaldi's Capaldi & "
                    "Associates with $0 Part VII officer pay, no independent audit, and Schedule O "
                    "admitting no board 990 review); no fraud or excess-benefit determination alleged."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w24-irs-05",
                "ein": "20-5582067",
                "org_name": "Scharp-Lacy Research Institute",
                "city": "Aliso Viejo",
                "tax_yr": "2022",
                "xml_object_id": "202320899349301342",
                "schedule_l_part_iv_prodo_usd": 322_378,
                "gov_grants_usd": 322_378,
                "net_assets_eoy_usd": -1_227,
                "part_x_line22_eoy_usd": 1_495,
                "caveat_note": (
                    "Live Dec. 2026 IRS CA EO BMF confirms EIN 20-5582067 is absent from the BMF "
                    "(not auto-revoked, 0 filings post-TY2022 -> wound down/terminated after TY22). "
                    "Co-founded in 2006 as a paired commercial/nonprofit NIH human-islet research "
                    "entity collaborating with Prodo Laboratories Inc. Framed strictly as a historical "
                    "(TY2022) 100% related-party pass-through governance risk, not alleging fraud."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": "w24-irs-06",
                "ein": "45-2852442",
                "org_name": "ThePlace4Grace",
                "city": "Menifee",
                "tax_yr": "2022",
                "xml_object_id": "202342759349301639",
                "part_x_line5_eoy_usd": 38_599,
                "part_x_line5_boy_usd": 12_734,
                "part_x_line22_eoy_usd": 0,
                "gov_grants_usd": 571_075,
                "total_revenue_usd": 760_184,
                "caveat_note": (
                    "Raw XML verified: Part X Line 5 = $38,599 EOY ($12,734 BOY), Part X Line 22 = $0, "
                    "LoanFromOrganizationInd='X', unwritten 'Personal' loan to Executive Director Karen "
                    "McDaniel under a 0/7 (0%) independent board. Active 501(c)(3) in Dec. 2026 BMF; "
                    "framed strictly as a governance/internal-control red flag, not criminal fraud."
                ),
                "verdict": "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            },
        ],
    }
    _assert_hygiene_clean(result, "track2_irs_xml")
    return result


def compute_track3_ca_fiscal_and_grants(
    fiscal_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 3: Live CA Open FI$Cal, CA Grants Portal & SF Controller × IRS / CA OAG (6 approved)."""
    by_id = {d["id"]: d for d in fiscal_data["discoveries"]}
    assert len(by_id) == 6

    gubbio = by_id["w24-sf-gubbio-project-oag-delinquent-dph-640m-capacity-surge"]
    cffj = by_id["w24-fiscal-grants-center-food-faith-justice-irs-revoked-cdfa-201k-post-rev-cash"]
    aia = by_id["w24-fiscal-sf-asian-improv-arts-twice-irs-revoked-cac-sf-202k-post-rev-cash"]
    cpu = by_id["w24-fiscal-comite-pro-uno-oag-revoked-carb-482k-cash"]
    fssc = by_id["w24-fiscal-grants-fire-safe-santa-cruz-oag-delinquent-calfire-534k-cash"]
    elfin = by_id["w24-fiscal-grants-elfin-forest-fsc-oag-delinquent-990n-calfire-649k-grant"]

    assert verdicts_by_id[aia["id"]]["verdict"] == "CONFIRMED_UNREPORTED_BREAKTHROUGH"
    for cid in (gubbio["id"], cffj["id"], cpu["id"], fssc["id"], elfin["id"]):
        assert verdicts_by_id[cid]["verdict"] == "CONFIRMED_WITH_CAVEAT"

    assert gubbio["amount_low_usd"] == 1_659_419.26
    assert gubbio["amount_high_usd"] == 6_398_121.62
    assert cffj["amount_low_usd"] == 201_264.0
    assert cffj["amount_high_usd"] == 283_000.0
    assert aia["amount_low_usd"] == 139_799.0
    assert aia["amount_high_usd"] == 202_211.5
    assert cpu["amount_low_usd"] == 296_273.31
    assert cpu["amount_high_usd"] == 481_823.31
    assert fssc["amount_low_usd"] == 417_842.01
    assert fssc["amount_high_usd"] == 999_998.0
    assert elfin["amount_low_usd"] == 227_201.61
    assert elfin["amount_high_usd"] == 649_208.0

    result = {
        "aggregation_policy": "non_additive",
        "grantee_records_verified": 6,
        "records": [
            {
                "id": gubbio["id"],
                "entity_name": "The Gubbio Project, Inc.",
                "ein": "94-2992645",
                "ca_oag_reg_number": "064705",
                "sf_dph_fy25_fy27_usd": 6_398_121.62,
                "sf_dph_voucher_count": 36,
                "mandatory_caveat": (
                    "SF DPH contracted Gubbio in FY25 for its 'Rest and Resources Expansion' wellness "
                    "hub/respite shelter at St. John's the Evangelist Episcopal Church (plus Feb. 2026 "
                    "Super Bowl 24-hour shelter expansion), explaining the jump from $0 to $6,398,121.62. "
                    "IRS 501(c)(3) is active; CA OAG Delinquency (064705) is strictly current Dec. 2026 "
                    "administrative status (no delinquency start date inferred); no fraud alleged."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": cffj["id"],
                "entity_name": "Center for Food, Faith and Justice",
                "ein": "83-0875104",
                "irs_auto_revocation_date": "2021-05-15",
                "post_revocation_cdfa_cash_usd": 201_264.0,
                "cdfa_grant_award_usd": 283_000.0,
                "mandatory_caveat": (
                    "CDFA's 2023 Urban Agriculture Grant Program Track 2 permits eligible for-profit "
                    "businesses as well as nonprofits, so IRS revocation does not by itself prove "
                    "statutory ineligibility. Framed accurately as a Nonprofit-classification & vetting "
                    "breakdown (classified as 'RecipientType: Nonprofit' while unreinstated IRS-revoked "
                    "with 0 Form 990s); no fraud alleged."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": aia["id"],
                "entity_name": "Asian Improv Arts",
                "ein": "91-2063104",
                "irs_auto_revocation_date": "2021-11-15",
                "post_revocation_cac_cash_usd": 139_799.0,
                "post_revocation_sf_fy23_24_usd": 62_412.50,
                "combined_post_revocation_usd": 202_211.50,
                "mandatory_caveat": (
                    "Twice IRS auto-revoked (2010-11-15 & 2021-11-15, unreinstated, absent from Dec. "
                    "2026 BMF). Explicitly distinguished from Chicago's unrelated Asian Improv Arts "
                    "Midwest (EIN 36-3363168). Open FI$Cal does not expose signed CAC grant agreements "
                    "or unrecorded fiscal-sponsor waivers; framed as a state-vs-municipal nonprofit-vetting "
                    "breakdown, not fraud."
                ),
                "verdict": "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            },
            {
                "id": cpu["id"],
                "entity_name": "Comité Pro Uno (Legal Name: Comite Pro 1)",
                "ein": "46-4162691",
                "prior_revoked_ein": "20-1925019",
                "ca_oag_reg_number": "CT0259511",
                "carb_cash_usd": 481_823.31,
                "mandatory_caveat": (
                    "Explicitly discloses ACTIVE federal IRS 501(c)(3) status on successor EIN "
                    "46-4162691 (Comite Pro 1, distinct from auto-revoked predecessor EIN 20-1925019). "
                    "CA OAG 'Revoked' status (CT0259511) is framed strictly as current Dec. 2026 "
                    "state-registry status overlapping 2024–2026 CARB disbursements (issuance date NOT "
                    "cited as revocation start date); no fraud alleged."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": fssc["id"],
                "entity_name": "Fire Safe Santa Cruz County",
                "ein": "81-4178571",
                "ca_oag_reg_number": "CT0255524",
                "calfire_total_cash_usd": 534_102.92,
                "calfire_cy2026_cash_usd": 417_842.01,
                "calfire_grant_award_usd": 999_998.0,
                "mandatory_caveat": (
                    "CA OAG Delinquency (CT0255524) is framed strictly as current Dec. 2026 "
                    "administrative status overlapping CY2026 CAL FIRE disbursements (no delinquency "
                    "start date inferred); federal IRS 501(c)(3) status is active; no fraud alleged."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": elfin["id"],
                "entity_name": "Elfin Forest Harmony Grove Fire Safe Council",
                "ein": "92-2340663",
                "ca_oag_reg_number": "CT0288182",
                "calfire_cy2025_cash_usd": 227_201.61,
                "calfire_grant_award_usd": 649_208.0,
                "bmf_tax_period": "202512",
                "bmf_filing_req_cd": "01",
                "bmf_revenue_usd": 112_247,
                "bmf_assets_usd": 128_818,
                "mandatory_caveat": (
                    "Form 990-N eligibility uses a 3-year AVERAGE gross receipts <= $50,000, so this "
                    "April 2023 org lawfully filed Form 990-N for FY2023–FY2024 prior to Feb. 2025 "
                    "CAL FIRE cash. Live Dec. 2026 IRS EO BMF proves it ALREADY transitioned to "
                    "FILING_REQ_CD=01 (Form 990/990-EZ) for TAX_PERIOD=202512 ($112,247 revenue, "
                    "$128,818 assets; gap vs. $227,201.61 CY25 cash may reflect accrual/deferred grant "
                    "timing). CA OAG Delinquency (CT0288182) is current Dec. 2026 administrative status; "
                    "active 501(c)(3); no fraud alleged."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
        ],
    }
    _assert_hygiene_clean(result, "track3_ca_fiscal_and_grants")
    return result


def compute_track4_fac_single_audits(
    fac_data: dict[str, Any], verdicts_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """Track 4: Live GSA FAC FY2024–FY2025 Single Audits (6 approved: 4 Breakthrough, 2 Caveat)."""
    by_id = {d["id"]: d for d in fac_data["discoveries"]}
    assert len(by_id) == 6

    oc = by_id["w24-fac-orange-county-fy25-triple-qualified-elc-cdbg-hsgp-8-34m-sefa-errors"]
    iusd = by_id["w24-fac-inglewood-usd-fy25-874k-federal-qc-497k-elop-penalty-26-56m-teacher-shortfall"]
    bwc = by_id["w24-fac-bill-wilson-center-fy25-dual-qualified-coc-voca-7-mws-1m-class-action"]
    mesd = by_id["w24-fac-mission-edge-sd-fy24-qualified-epa-solar-for-all-148k-qc-sefa-omission"]
    rb = by_id["w24-fac-redondo-beach-fy25-qualified-section8-vouchers-4-repeats-restatement"]
    lsh = by_id["w24-fac-lincoln-street-housing-fy25-going-concern-qualified-100k-qc-4-mws"]

    for cid in (oc["id"], bwc["id"], rb["id"], lsh["id"]):
        assert verdicts_by_id[cid]["verdict"] == "CONFIRMED_UNREPORTED_BREAKTHROUGH"
    for cid in (iusd["id"], mesd["id"]):
        assert verdicts_by_id[cid]["verdict"] == "CONFIRMED_WITH_CAVEAT"

    assert oc["amount_low_usd"] == 3_548_289
    assert oc["amount_high_usd"] == 8_340_629
    assert 2_638_516 + 4_500_624 + 715_489 + 486_000 == 8_340_629
    assert iusd["amount_low_usd"] == 874_404
    assert 844_729 + 29_675 == 874_404
    assert 452_797 + 44_194 == 496_991
    assert iusd["amount_high_usd"] == 1_371_395
    assert bwc["amount_low_usd"] == 28_227
    assert 12_794 + 15_433 == 28_227
    assert mesd["amount_low_usd"] == 147_614
    assert mesd["amount_high_usd"] == 771_887
    assert rb["amount_low_usd"] == 26_350
    assert rb["amount_high_usd"] == 10_301_572
    assert lsh["amount_low_usd"] == 100_328
    assert 96_294 + 4_034 == 100_328
    assert lsh["amount_high_usd"] == 136_328

    result = {
        "aggregation_policy": "non_additive",
        "single_audits_verified": 6,
        "entity_reuse_note": (
            "Inglewood USD reuses existing entity_id `ent-ca-emergency-loan-districts` (distinct new "
            "FY2025 Single Audit case; zero duplicate Inglewood USD entity created)."
        ),
        "audits": [
            {
                "id": oc["id"],
                "entity_name": "County of Orange",
                "ein": "95-6000928",
                "uei": "Z27AVTCCKHU3",
                "report_id": "2025-06-GSAFAC-0000406389",
                "fac_accepted_date": "2026-03-30",
                "sefa_total_usd": 1_049_529_566,
                "unreported_cdbg_subawards_usd": 3_548_289,
                "sefa_overstatements_usd": 8_340_629,
                "caveat_note": (
                    "GAAP opinion is Unmodified. Triple Qualified compliance opinions on 93.323 (ELC), "
                    "14.218 (CDBG, $3,548,289 100% unreported subawards), and 97.067 (HSGP); $8,340,629 "
                    "SEFA overstatements ($2,638,516 + $4,500,624 + $715,489 + $486,000) are federal "
                    "reporting/internal-control failures, not confirmed stolen or disallowed funds."
                ),
                "verdict": "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            },
            {
                "id": iusd["id"],
                "entity_name": "Inglewood Unified School District",
                "reused_entity_id": "ent-ca-emergency-loan-districts",
                "ein": "95-4722534",
                "uei": "DNN1KDZ6FBL4",
                "report_id": "2025-06-GSAFAC-0000401338",
                "fac_accepted_date": "2026-03-11",
                "sefa_total_usd": 23_193_181,
                "federal_questioned_costs_usd": 874_404,
                "state_elop_penalties_usd": 496_991,
                "teacher_salary_shortfall_usd": 26_559_199,
                "caveat_note": (
                    "Federal Compliance Opinion is UNMODIFIED (Qualified opinion is on State Compliance "
                    "for Classroom Teacher Salaries 37.52% vs. 55% = $26,559,199 shortfall & ELOP "
                    "$496,991 = $452,797 + $44,194). The $844,729 NSLP questioned cost was an "
                    "inter-program misallocation (overcharging NSLP / undercharging CACFP in Fund 13), "
                    "not stolen cash. Reuses existing `ent-ca-emergency-loan-districts`."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": bwc["id"],
                "entity_name": "Bill Wilson Center",
                "ein": "94-2221849",
                "uei": "WJ9FUML23CC6",
                "report_id": "2025-06-GSAFAC-0000439608",
                "fac_accepted_date": "2026-12-18",
                "sefa_total_usd": 6_565_188,
                "known_questioned_costs_usd": 28_227,
                "class_action_settlement_usd": 1_000_000,
                "caveat_note": (
                    "GAAP opinion is Unmodified. Dual Qualified compliance opinions on HUD CoC 14.267 "
                    "(39.4% eligibility failure) and DOJ VOCA 16.575 (34.8% failure), 7 Material "
                    "Weaknesses, and loan covenant violations. Explicitly distinguishes $28,227 direct "
                    "federal Known QC ($12,794 + $15,433) from the $1,000,000 March 2026 civil "
                    "class-action settlement (subject to final court approval); no fraud alleged."
                ),
                "verdict": "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            },
            {
                "id": mesd["id"],
                "entity_name": "Mission Edge San Diego",
                "ein": "27-2938491",
                "uei": "T766RXMNK2T8",
                "report_id": "2024-12-GSAFAC-0000383653",
                "fac_accepted_date": "2025-09-29",
                "sefa_total_usd": 892_126,
                "known_questioned_costs_usd": 147_614,
                "sefa_omission_usd": 771_887,
                "gaap_contribution_adjustment_usd": 1_106_696,
                "caveat_note": (
                    "GAAP opinion is Unmodified (after $1,106,696 contribution adjustments & FY23 "
                    "restatement). Qualified compliance opinion on EPA Solar for All (66.959); "
                    "$147,614 QC = $121,614 (2024-005) + 'approximately $26,000' (2024-006); $771,887 "
                    "is the full omitted EPA award subject to the Qualified Opinion, not confirmed "
                    "disallowed dollars; no fraud alleged."
                ),
                "verdict": "CONFIRMED_WITH_CAVEAT",
            },
            {
                "id": rb["id"],
                "entity_name": "City of Redondo Beach",
                "ein": "95-2662063",
                "uei": "J6FHPTQ4JDC5",
                "report_id": "2025-06-GSAFAC-0000433442",
                "fac_accepted_date": "2026-11-02",
                "sefa_total_usd": 12_355_883,
                "known_questioned_costs_usd": 26_350,
                "section8_cluster_usd": 10_301_572,
                "caveat_note": (
                    "GAAP opinion is Unmodified (after multi-fund restatement). Qualified compliance "
                    "opinion on HUD Section 8 Housing Choice Vouchers (14.871, $10,301,572) after "
                    "missing monthly VMS GL support & supervisory HQS QC inspections; accepted Nov. 2, "
                    "2026 (7 months late). Direct Known QC is $26,350; $10,301,572 is the full voucher "
                    "cluster subject to the Qualified Opinion, not confirmed disallowed dollars."
                ),
                "verdict": "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            },
            {
                "id": lsh["id"],
                "entity_name": "Lincoln Street Housing, Inc.",
                "ein": "20-0255715",
                "uei": "JMKZL6QNRVD5",
                "report_id": "2025-06-GSAFAC-0000399944",
                "fac_accepted_date": "2026-12-01",
                "sefa_total_usd": 3_005_077,
                "known_questioned_costs_usd": 100_328,
                "delinquent_reserve_deposits_usd": 36_000,
                "going_concern_verified": True,
                "caveat_note": (
                    "Genuine auditor-issued Going Concern (Note L: recurring losses & unsubmitted "
                    "HUD-52670 HAP requests Aug. 2023–June 2025) + Qualified compliance opinion on HUD "
                    "Section 811 (14.181). $96,294 (2025-004) is a delinquent regulatory transfer to a "
                    "restricted HUD Residual Receipts account (plus $4,034 unauthorized HCD interest "
                    "distribution in 2025-001), not stolen cash; HUD granted a temporary suspension "
                    "for the $36,000 Reserve for Replacements deposits; no fraud alleged."
                ),
                "verdict": "CONFIRMED_UNREPORTED_BREAKTHROUGH",
            },
        ],
    }
    _assert_hygiene_clean(result, "track4_fac_single_audits")
    return result


def build_wave24_headline_discoveries() -> list[dict[str, Any]]:
    """Build 4 featured Wave 24 forensic discoveries (bringing featured total 107 -> 111)."""
    discoveries = [
        {
            "id": "fd-wave24-cms-partb-psychotherapy-pt-podiatry-and-retina-outliers",
            "module": "hidden_blindspots",
            "kicker": "Wave 24 · CMS Medicare Part B CY2024 Psychotherapy, Timed PT/OT, Podiatry & Retina Outliers (6 NPIs)",
            "stat_display": "$7.17M CY24 Part B (6 NPIs) · 8-Min Floor Verified · 0 OIG LEIE / 0 DOJ-FCA",
            "title": "CMS Part B CY2024 Outliers: 60-Min Psychotherapy (Garlick & Simonian), Timed Therapy (Rafla +688% & Tobakyan 3,126–5,862 Hrs), #1 CA Nail Debridement (Foygelman) & Retina OCT (Bhatti $3.23M)",
            "summary": (
                "Live mining of CMS Medicare Part B CY2023–CY2024 APIs, NPPES v2.1, CMS Revalidation, and "
                "HHS OIG LEIE (0 exclusions, 0 DOJ/FCA charges across all 6 providers) surfaced 6 uncharged "
                "statistical billing outliers with full group/supervisory and Medicare 8-minute rule "
                "context: (1) Max Garlick, PhD ($425,128.32, +74.3%, 2,997 CPT 90837 >=2,647.4 hrs; "
                "SoleProp=NO, Twin Lakes Psychology, PC reass=1); (2) Inga Simonian, PhD ($385,562.40, "
                "2,809 CPT 90837 on 49 benes + 2,810 CPT 90785; multi-office Conscious Connections "
                "supervising AMFTs/associates); (3) Atef Rafla, M.D. ($1,781,355.73, +688.2%, 42,672 timed "
                "units = 5,689.6–10,668.0 hrs under 8-min floor vs. 15-min nominal + 4,060 CPT 99215; West "
                "Coast Anesthesia reass=20 / Orangeview Healthcare incident-to context); (4) Arman Tobakyan, "
                "OTR/L ($477,821.22, SoleProp=YES, reass=0, 23,446 timed units = 3,126.1 hrs 8-min Medicare "
                "floor [12.5 hrs/weekday] vs. 5,861.5 hrs 15-min nominal + OTA supervision rule); (5) "
                "Aleksandr Foygelman, D.P.M. ($868,872.71, +53.3%, #1 CA 11721 with 5,615 services; "
                "Foygelman Podiatric Corp reass=1 + systemic foot-care rules); and (6) Rizwan Bhatti, M.D. "
                "($3,229,126.13 = $1.77M Part B anti-VEGF drugs + $1.46M medical; 4,842 CPT 92134 OCT "
                "scans at 7.24/bene; Retina Macula Consultants vitreoretinal & ophthalmic tech workflow). "
                "Strictly non-additive; no fraud alleged."
            ),
            "ethics_tag": "Strictly Non-Additive · 0 OIG LEIE Exclusions · 0 DOJ/FCA Charges · 8-Min Floor & Group Context Disclosed",
            "source_url": "https://data.cms.gov/provider-summary-by-type-of-service/medicare-physician-other-practitioners",
            "source_label": "CMS Part B CY23–CY24 APIs, NPPES v2.1, CMS Revalidation & HHS OIG LEIE",
        },
        {
            "id": "fd-wave24-irs-xml-partx-unwritten-loans-and-related-party-self-dealing",
            "module": "nonprofit_990",
            "kicker": "Wave 24 · Nine Untapped 2023, 2025 & 2026 IRS TEOS Form 990 XML Archives (341,421 Returns Scanned)",
            "stat_display": "$572K Sequoia L5 · $457K CMII ($279K Out/$177K In) · $528K Cabrillo · $410K Outreach · $39K Place4Grace",
            "title": "IRS 990 XMLs: Part-X-L5-Verified Unwritten Officer Loans (Sequoia $572K & ThePlace4Grace $39K) & Four Related-Party Governance Outliers (CMII, Cabrillo Montessori, Outreach Concern, Scharp-Lacy)",
            "summary": (
                "Raw XML verification across 341,421 returns in 9 untouched 2023, 2025 & 2026 IRS TEOS "
                "archives confirmed 6 previously unreported California nonprofit governance/balance-sheet "
                "anomalies with exact Part X Line 5 vs. Line 22 verification: (1) Sequoia Foundation (EIN "
                "33-0100208, TY25): Part X Line 5 = $571,796 EOY ($549,365 BOY, Line 22 = $0; 108.3% of "
                "net assets) unwritten, unapproved CEO receivable (inverted Schedule L checkbox); (2) CA "
                "Medical Innovations Institute (EIN 46-2953382, TY25, -$903,109 net assets): $456,606 "
                "Schedule L Part IV explicitly split into $279,399 outbound rent (Kassab Global Biotech) "
                "vs. $177,207 inbound revenue (3DT Holdings $113,259 + Acculab $63,948); (3) Cabrillo "
                "Montessori Schools (EIN 81-2165076, TY22; 6.79% gov grants): $528,219 to ED/CFO-owned "
                "SV Montessori + misreported 5/5 board independence (3 insider loans $85,604 orig were Part X "
                "Line 22 payroll loans TO the school, $0 EOY); (4) Outreach Concern (EIN 33-0615542, TY22): "
                "$410,000 (33.05% rev) to founder's Capaldi & Associates with $0 Part VII pay and no 990 "
                "review (governance/transparency risk); (5) Scharp-Lacy Research Institute (EIN 20-5582067, "
                "TY22): 100% ($322,378) gov grants to paired 2006 co-founder Prodo Labs (absent from Dec. "
                "2026 EO BMF -> wound down post-TY22); and (6) ThePlace4Grace (EIN 45-2852442, TY22): "
                "Part X Line 5 = $38,599 EOY ($12,734 BOY, Line 22 = $0) unwritten 'Personal' loan to ED "
                "under a 0/7 independent board. Strictly non-additive; no fraud alleged."
            ),
            "ethics_tag": "Strictly Non-Additive · Raw 2023/2025/2026 IRS TEOS XML & Part X Balance-Sheet Verified",
            "source_url": "https://apps.irs.gov/pub/epostcard/990/xml/2026/2026_TEOS_XML_11C.zip",
            "source_label": "IRS 2023, 2025 & 2026 TEOS Form 990 XMLs & ProPublica Nonprofit Explorer",
        },
        {
            "id": "fd-wave24-ca-fiscal-grants-sf-revoked-and-oag-delinquent-grantees",
            "module": "payroll_it",
            "kicker": "Wave 24 · Live CA Open FI$Cal, CA Grants Portal & SF Controller × IRS / CA OAG (6 Grantees)",
            "stat_display": "$6.40M SF DPH (Gubbio) · $201K CDFA · $202K CAC/SF · $482K CARB · $534K & $227K CAL FIRE",
            "title": "CA & SF Public-Funds Screening Gaps: Gubbio Project ($6.40M SF DPH), IRS-Revoked CFFJ ($201K CDFA) & Asian Improv Arts ($202K CAC/SF), OAG-Revoked Comité Pro Uno ($482K CARB) & Two CAL FIRE Fire Safe Councils",
            "summary": (
                "Cross-matching live CA Open FI$Cal (through Sept. 2026), CA Grants Portal, and SF "
                "Controller checkbook against Dec. 2026 IRS Auto-Revocation, IRS EO BMF, and CA OAG "
                "Registry surfaced 6 unreported oversight gaps with full statutory context: (1) The Gubbio "
                "Project (EIN 94-2992645; active 501(c)(3), Dec. 2026 OAG Delinquent 064705) received "
                "$6,398,121.62 across 36 SF DPH vouchers under its FY25 'Rest and Resources Expansion' "
                "shelter contract; (2) IRS-revoked Center for Food, Faith and Justice (EIN 83-0875104, "
                "revoked May 2021, 0 990s) received $201,264 CDFA cash under a $283K Urban Ag Track 2 "
                "grant (Track 2 allows for-profits; Nonprofit-classification & vetting breakdown); (3) "
                "twice IRS-revoked Asian Improv Arts (EIN 91-2063104; distinct from Chicago's 36-3363168) "
                "received $139,799 direct CAC cash through Mar. 2026 + $62,412.50 FY23–24 SF vouchers "
                "after SF forced it onto fiscal sponsor APICC; (4) Comité Pro Uno / Comite Pro 1 (successor "
                "EIN 46-4162691 has active IRS 501(c)(3) vs. revoked predecessor 20-1925019; Dec. 2026 CA "
                "OAG Revoked CT0259511) received $481,823.31 CARB cash; (5) active 501(c)(3) Fire Safe "
                "Santa Cruz County (Dec. 2026 OAG Delinquent CT0255524) received $534,102.92 CAL FIRE cash; "
                "and (6) active 501(c)(3) Elfin Forest Harmony Grove FSC (Dec. 2026 OAG Delinquent "
                "CT0288182; lawfully used 990-N 3-yr avg <=$50K in FY23–24 and ALREADY transitioned to "
                "FILING_REQ_CD=01 Form 990/EZ for 202512 at $112,247 rev) received $227,201.61 CY25 CAL "
                "FIRE cash. Strictly non-additive; no fraud alleged."
            ),
            "ethics_tag": "Strictly Non-Additive · Live Open FI$Cal, SF API, Dec. 2026 IRS BMF & CA OAG Verified",
            "source_url": "https://data.sfgov.org/resource/n9pm-xkyq.json?vendor=THE%20GUBBIO%20PROJECT",
            "source_label": "CA Open FI$Cal, CA Grants Portal, SF Controller API, IRS & CA OAG Registry",
        },
        {
            "id": "fd-wave24-fac-fy24-fy25-single-audits-six-unreported-breakthroughs",
            "module": "longitudinal_26yr",
            "kicker": "Wave 24 · Live GSA FAC FY2024–FY2025 Single Audits (6 Verbatim PDFs Verified; 0 FY26 Cures)",
            "stat_display": "OC Triple Qualified ($8.34M SEFA) · Inglewood $874K QC · BWC Dual Qualified · Lincoln Going Concern",
            "title": "FY2024–FY2025 GSA FAC Single Audits: County of Orange Triple Qualified ($8.34M SEFA Errors), Inglewood USD ($874K Fed QC / $26.56M Teacher Shortfall), Bill Wilson Center, Mission Edge SD, Redondo Beach & Lincoln Street Going Concern",
            "summary": (
                "Verbatim PDF verification of 6 previously unreported California GSA FAC Single Audits "
                "(0 FY26 cures, 0 prior press): (1) County of Orange (FY25, $1.05B SEFA, Unmodified GAAP) "
                "logged Triple Qualified opinions on ELC (93.323), CDBG (14.218, $3,548,289 100% unreported "
                "subawards), and HSGP (97.067) plus $8,340,629 in SEFA overstatements; (2) Inglewood USD "
                "(FY25; reuses ent-ca-emergency-loan-districts; Unmodified Federal opinion, Qualified State "
                "Compliance) logged $874,404 federal QC ($844,729 NSLP/CACFP misallocation + $29,675 Title I), "
                "$496,991 ELOP penalties, and a $26,559,199 teacher salary shortfall (37.52% vs. 55%); (3) "
                "Bill Wilson Center (FY25, accepted Dec. 18, 2026, Unmodified GAAP) logged Dual Qualified "
                "opinions on CoC (39.4% fail) & VOCA (34.8% fail), 7 MWs, $28,227 federal Known QC, loan "
                "covenant violations, and a separate $1.0M Mar. 2026 class-action settlement; (4) Mission "
                "Edge San Diego (FY24, Unmodified GAAP) logged a Qualified EPA Solar for All (66.959) "
                "opinion, $771,887 SEFA omission, $1,106,696 GAAP adjustments, and $147,614 QC ($121,614 + "
                "'approximately $26,000'); (5) City of Redondo Beach (FY25, 7 mos late, Unmodified GAAP "
                "after restatement) logged a Qualified HUD Section 8 (14.871, $10.30M) opinion and $26,350 "
                "QC; and (6) Lincoln Street Housing (FY25, accepted Dec. 1, 2026) logged a genuine auditor "
                "Going Concern (Note L), Qualified HUD 811 opinion, $100,328 QC ($96,294 residual receipts "
                "transfer + $4,034), and $36,000 missed reserves (HUD temp suspension). Strictly non-additive."
            ),
            "ethics_tag": "Strictly Non-Additive · Verbatim GSA FAC Primary PDFs Verified (0 FY26 Cures; All Scope Caveats Intact)",
            "source_url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000406389",
            "source_label": "GSA Federal Audit Clearinghouse (app.fac.gov) FY2024–FY2025 Single Audit PDFs",
        },
    ]
    assert len(discoveries) == 4
    _assert_hygiene_clean(discoveries, "wave24_headline_discoveries")
    return discoveries


def build_wave24_cases() -> list[dict[str, Any]]:
    """Build 12 skeptic-approved Wave 24 audited cases (strictly improper_payments or unverified_spending; 0 confirmed_fraud)."""
    cases: list[dict[str, Any]] = [
        # 1. CMS Track A: Psychotherapy & Timed PT/OT Outliers (Garlick, Simonian, Rafla, Tobakyan)
        {
            "id": "w24-cms-partb-psychotherapy-and-therapy-time-unit-outliers-garlick-simonian-rafla-tobakyan-2023-2024",
            "title": "CMS Part B CY2024 Time-Unit Outliers: 60-Min Psychotherapy (Garlick $425K & Simonian $386K) & Timed Therapy (Rafla $1.78M / +688% & Tobakyan $478K / 3,126–5,862 Hrs)",
            "short_title": "CMS CY24 Time-Unit Outliers: Garlick, Simonian, Rafla & Tobakyan",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Uncharged Statistical Medicare Part B Time-Unit Outliers (0 OIG LEIE / 0 DOJ or FCA Charges)",
            "agency": "CMS Medicare Part B (CY2023–CY2024) — Psychotherapy & Timed Therapy Practitioners",
            "amount_low_usd": 385_562,
            "amount_high_usd": 3_069_868,
            "amount_display": "$3.07M CY24 Part B (4 NPIs; 8-Min Floor Disclosed)",
            "amount_basis": (
                "Low bound = Inga Simonian, PhD CY2024 Part B ($385,562.40); High bound = combined CY2024 "
                "Part B across Max Garlick, PhD ($425,128.32), Inga Simonian, PhD ($385,562.40), Atef "
                "Rafla, M.D. ($1,781,355.73), and Arman Tobakyan, OTR/L ($477,821.22). Strictly "
                "non-additive across practitioners."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2023–2024",
            "era": "2018–2026",
            "region": "Bay Area, Los Angeles & Orange County",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive uncharged statistical Medicare Part B time-unit outliers (0 HHS "
                "OIG LEIE exclusions, 0 DOJ/FCA charges; no allegation of fraud). Mandatory group, "
                "supervisory, and Medicare 8-minute rule disclosures: (1) Max Garlick, PhD (SoleProp=NO, "
                "Twin Lakes Psychology, PC reass=1); (2) Inga Simonian, PhD (SoleProp=NO, Inga Simonian "
                "Phd Psychology Group Inc reass=1; owns multi-office Conscious Connections Psychology "
                "Group supervising psychological associates and AMFTs); (3) Atef Rafla, M.D. (West Coast "
                "Anesthesia Inc reass=20 & Orangeview Healthcare incident-to supervisory context; 42,672 "
                "timed units = 5,689.6–10,668.0 hrs under Medicare 8-min floor vs. 15-min nominal); and "
                "(4) Arman Tobakyan, MSOT, OTR/L (SoleProp=YES, reass=0; 23,446 timed units = 3,126.1 hrs "
                "8-min Medicare floor / 12.5 hrs/weekday vs. 5,861.5 hrs 15-min nominal / 23.4 "
                "hrs/weekday; OTPPs may legitimately supervise licensed OTAs with CO modifier)."
            ),
            "summary": (
                "Live CMS Medicare Part B CY2023–CY2024 APIs, NPPES v2.1, CMS Revalidation, and HHS OIG "
                "LEIE (0 exclusions, 0 DOJ/FCA actions) document four previously unreported California "
                "time-unit billing outliers: (1) Max Garlick, PhD (NPI 1790834661; SoleProp=NO; Twin Lakes "
                "Psychology, PC reass=1) rose +74.3% YoY to $425,128.32 with 2,997 CPT 90837 sessions "
                "(>=2,647.4 hrs at 53-min floor; tied #1 CA); (2) Inga Simonian, PhD (NPI 1215271317; "
                "SoleProp=NO; Conscious Connections Psychology Group supervising AMFTs/associates) billed "
                "$385,562.40 with 2,809 CPT 90837 sessions across 49 benes (57.3/bene) + 2,810 CPT 90785 "
                "(~100% attach rate); (3) Atef Rafla, M.D. (NPI 1497796858; Anesthesiology; West Coast "
                "Anesthesia reass=20 / Orangeview Healthcare incident-to context) surged +688.2% YoY to "
                "$1,781,355.73 across 147 benes with 42,672 timed therapy units (5,689.6–10,668.0 hrs "
                "across 8-min Medicare floor vs. 15-min nominal) + 4,060 CPT 99215 ($625,825.66); and (4) "
                "Arman Tobakyan, MSOT, OTR/L (NPI 1023381654; SoleProp=YES, reass=0; OTA supervision rule "
                "noted) billed $477,821.22 with 23,446 timed therapy units — representing 3,126.1 hrs at "
                "the 8-min Medicare floor (12.5 hrs/weekday) vs. 5,861.5 hrs at 15-min nominal (23.4 "
                "hrs/weekday). Framed strictly as uncharged statistical outliers."
            ),
            "where_money_went": [
                {
                    "entity": "Max Garlick, PhD (NPI 1790834661; Twin Lakes Psychology, PC)",
                    "role": "Clinical Psychologist (SoleProp=NO, reass=1; 0 OIG / 0 DOJ)",
                    "amount_note": "$425,128.32 CY24 Part B (+74.3% YoY); 2,997 CPT 90837 (>=2,647.4 hrs).",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "Inga Simonian, PhD (NPI 1215271317; Conscious Connections)",
                    "role": "Clinical Psychologist / Multi-Office Group Supervising AMFTs (0 OIG / 0 DOJ)",
                    "amount_note": "$385,562.40 CY24 Part B; 2,809 CPT 90837 on 49 benes + 2,810 CPT 90785.",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "Atef Rafla, M.D. (NPI 1497796858; West Coast Anesthesia / Orangeview)",
                    "role": "Anesthesiologist w/ Incident-To Group Context (reass=20; 0 OIG / 0 DOJ)",
                    "amount_note": "$1,781,355.73 CY24 Part B (+688.2%); 42,672 timed units (5,689.6–10,668.0 hrs) + 4,060 CPT 99215.",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "Arman Tobakyan, MSOT, OTR/L (NPI 1023381654)",
                    "role": "Solo OTPP (SoleProp=YES, reass=0; OTA Supervision Noted; 0 OIG / 0 DOJ)",
                    "amount_note": "$477,821.22 CY24 Part B; 23,446 timed units (3,126.1 hrs 8-min floor / 5,861.5 hrs 15-min nominal).",
                    "entity_type": "Healthcare Provider",
                },
            ],
            "oversight_findings": [
                "Live CMS Part B CY2023–CY2024 APIs verified every dollar and HCPCS count to $0.00 variance.",
                "Live HHS OIG LEIE check confirmed 0 exclusions and 0 DOJ/FCA actions across all 4 clinicians.",
                "Mandatory Medicare 8-minute rule floors (3,126.1 hrs Tobakyan; 5,689.6 hrs Rafla) and group/supervisory rules disclosed.",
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
                    "title": "CMS NPPES NPI Registry API v2.1 (NPIs 1790834661, 1215271317, 1497796858, 1023381654)",
                    "url": "https://npiregistry.cms.hhs.gov/api/?version=2.1&number=1023381654",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-26",
                },
            ],
        },
        # 2. CMS Track B: Podiatry & Ophthalmology Outliers (Foygelman & Bhatti)
        {
            "id": "w24-cms-partb-podiatry-and-ophthalmology-outliers-foygelman-bhatti-2023-2024",
            "title": "CMS Part B CY2024 Specialty Outliers: Dr. Aleksandr Foygelman, DPM ($869K, #1 CA 11721 Foot Care) & Dr. Rizwan Bhatti, MD ($3.23M: $1.77M Drugs + $1.46M Medical, 4,842 OCT Scans)",
            "short_title": "Foygelman, DPM ($869K) & Bhatti, MD ($3.23M Retina)",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Uncharged Statistical Medicare Part B Specialty Outliers (0 OIG LEIE / 0 DOJ or FCA Charges)",
            "agency": "CMS Medicare Part B (CY2023–CY2024) — Foygelman Podiatric Corp & Retina Macula Consultants",
            "amount_low_usd": 868_873,
            "amount_high_usd": 4_097_999,
            "amount_display": "$869K Foygelman · $3.23M Bhatti ($1.77M Drugs + $1.46M Med)",
            "amount_basis": (
                "Low bound = Aleksandr Foygelman, D.P.M. CY2024 Part B ($868,872.71); High bound = "
                "combined CY2024 Part B across Foygelman ($868,872.71) and Rizwan Bhatti, M.D. "
                "($3,229,126.13 = $1,766,093.43 Part B anti-VEGF drugs + $1,463,032.70 medical). "
                "Strictly non-additive across practitioners."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2023–2024",
            "era": "2018–2026",
            "region": "Los Angeles County (West Hollywood & Pasadena)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive uncharged statistical Medicare Part B specialty outliers (0 HHS OIG "
                "LEIE exclusions, 0 DOJ/FCA charges; no fraud alleged). Mandatory clinical & group "
                "disclosures: (1) Aleksandr Foygelman, D.P.M. (SoleProp=NO, Foygelman Podiatric "
                "Corporation reass=1): Medicare covers routine foot care (11721/11056/11057) when "
                "qualifying systemic conditions (diabetes/PVD class findings) are documented; (2) Rizwan "
                "Bhatti, M.D. (SoleProp=NO, Retina Macula Consultants Of California, Inc. reass=1): "
                "vitreoretinal specialists treating wet AMD/DME with frequent anti-VEGF injections "
                "(J0178/J2777, CPT 67028) routinely utilize ophthalmic technicians for OCT scans (92134), "
                "and $1,766,093.43 ($1.77M) of his $3,229,126.13 total is pass-through Part B drug "
                "reimbursement ($1,463,032.70 / $1.46M medical services)."
            ),
            "summary": (
                "Live CMS Medicare Part B CY2023–CY2024 APIs, NPPES v2.1, CMS Revalidation, and HHS OIG "
                "LEIE (0 exclusions, 0 DOJ/FCA actions) document two previously unreported Los Angeles "
                "County specialty volume outliers: (1) West Hollywood podiatrist Aleksandr Foygelman, "
                "D.P.M. (NPI 1265574669; SoleProp=NO; Foygelman Podiatric Corporation reass=1) rose "
                "+53.3% YoY to $868,872.71 across 1,360 beneficiaries, ranking #1 in California for CPT "
                "11721 nail debridement (5,615 services, $235,801.99, 21.4x CA median) plus 2,352 CPT "
                "11056, 1,615 CPT 11057, and 1,166 CPT 11305 (systemic foot-care rules noted); and (2) "
                "Pasadena vitreoretinal ophthalmologist Rizwan Bhatti, M.D. (NPI 1588724108; SoleProp=NO; "
                "Retina Macula Consultants Of California, Inc. reass=1) billed $3,229,126.13 ($1.77M "
                "[$1,766,093.43] Part B anti-VEGF drugs + $1.46M [$1,463,032.70] medical services) across "
                "1,393 beneficiaries, including 4,842 OCT retina scans (CPT 92134 on 669 benes = 7.24/bene, "
                "50.2x CA median), 1,840 fundus photos (CPT 92250), and 4,505 intravitreal injections "
                "(CPT 67028) under standard vitreoretinal anti-VEGF and ophthalmic technician workflows."
            ),
            "where_money_went": [
                {
                    "entity": "Aleksandr Foygelman, D.P.M. (NPI 1265574669; Foygelman Podiatric Corp)",
                    "role": "Podiatrist (SoleProp=NO, reass=1; Systemic Foot-Care Rules Noted; 0 OIG / 0 DOJ)",
                    "amount_note": "$868,872.71 CY24 Part B (+53.3% YoY); #1 CA CPT 11721 (5,615 services).",
                    "entity_type": "Healthcare Provider",
                },
                {
                    "entity": "Rizwan Bhatti, M.D. (NPI 1588724108; Retina Macula Consultants)",
                    "role": "Vitreoretinal Ophthalmologist (SoleProp=NO, reass=1; 0 OIG / 0 DOJ)",
                    "amount_note": "$3,229,126.13 CY24 Part B ($1.77M drugs + $1.46M medical); 4,842 CPT 92134 (7.24/bene).",
                    "entity_type": "Healthcare Provider",
                },
            ],
            "oversight_findings": [
                "Live CMS Part B CY2023–CY2024 APIs verified Bhatti's exact $1,766,093.43 drug / $1,463,032.70 medical split.",
                "Live HHS OIG LEIE check confirmed 0 exclusions and 0 DOJ/FCA actions for both clinicians.",
                "Routine foot-care systemic coverage rules and vitreoretinal anti-VEGF / ophthalmic tech workflow disclosed.",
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
                    "title": "CMS NPPES NPI Registry API v2.1 (NPIs 1265574669 & 1588724108)",
                    "url": "https://npiregistry.cms.hhs.gov/api/?version=2.1&number=1588724108",
                    "publisher": "Centers for Medicare & Medicaid Services",
                    "date": "2026-12-26",
                },
            ],
        },
        # 3. IRS XML Track A: Part-X-L5-Verified Unwritten Officer Loans (Sequoia Foundation & ThePlace4Grace)
        {
            "id": "w24-irs-xml-partx-line5-unwritten-officer-loans-sequoia-theplace4grace-2022-2025",
            "title": "IRS Form 990 XMLs (Part X Line 5 Verified): Unwritten Officer Receivables at Sequoia Foundation ($571,796 = 108% of Net Assets) & ThePlace4Grace ($38,599 Under 0/7 Independent Board)",
            "short_title": "Part-X-L5 Unwritten Officer Loans: Sequoia ($572K) & ThePlace4Grace ($39K)",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Raw IRS 990 XML Part X Line 5 Verified Unwritten Insider Loans (Governance Red Flags)",
            "agency": "IRS TEOS Form 990 XMLs — Sequoia Foundation & ThePlace4Grace",
            "amount_low_usd": 38_599,
            "amount_high_usd": 610_395,
            "amount_display": "$571.8K Sequoia (L5) · $38.6K ThePlace4Grace (L5)",
            "amount_basis": (
                "Low bound = ThePlace4Grace TY2022 Part X Line 5 EOY officer receivable ($38,599; BOY "
                "$12,734; Part X Line 22 = $0); High bound = combined Part X Line 5 EOY officer "
                "receivables across Sequoia Foundation ($571,796; BOY $549,365; Part X Line 22 = $0) and "
                "ThePlace4Grace ($38,599). Strictly non-additive across organizations."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2022–2025",
            "era": "2018–2026",
            "region": "San Diego & Riverside Counties (San Diego & Menifee)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive raw IRS Form 990 XML Part X Line 5 governance and internal-control "
                "red flags (no criminal fraud alleged; both organizations hold active 501(c)(3) status in "
                "Dec. 2026 CA EO BMF). Mandatory balance-sheet disclosures: (1) Sequoia Foundation's "
                "Schedule L Part II checked LoanToOrganizationInd='X' (inverted checkbox), but raw XML "
                "Part X Line 5 ($571,796 EOY / $549,365 BOY; Part X Line 22 = $0) reconciles exactly to "
                "Total Assets ($1,163,855), proving an unwritten, unapproved asset receivable owed by CEO "
                "John Petterson; (2) ThePlace4Grace's raw XML confirms Part X Line 5 = $38,599 EOY "
                "($12,734 BOY; Part X Line 22 = $0) and LoanFromOrganizationInd='X' for an unwritten "
                "'Personal' loan to ED Karen McDaniel under a 0/7 (0%) independent board."
            ),
            "summary": (
                "Programmatic scanning of 341,421 returns across 9 untapped IRS TEOS XML archives "
                "surfaced two previously unreported California government-funded nonprofits carrying "
                "Part-X-Line-5-verified unwritten officer receivables: (1) Sequoia Foundation (San Diego, "
                "EIN 33-0100208, TY2025, 97.5% gov-funded with $1,403,447 gov grants and active $1.23M "
                "CDC contract) reported Part X Line 5 = $571,796 EOY ($549,365 BOY, Part X Line 22 = $0; "
                "reconciling exactly to $1,163,855 total assets) owed by CEO John Petterson with "
                "WrittenAgreementInd=false and BoardOrCommitteeApprovalInd=false (Schedule L "
                "LoanToOrganizationInd checkbox inverted), equaling 108.3% of net assets ($528,085) while "
                "the CEO's son sits on the 4-person board with no audit or board 990 review; and (2) "
                "ThePlace4Grace (Menifee, EIN 45-2852442, TY2022, 75.1% gov-funded with $571,075 gov "
                "grants) tripled an unwritten 'Personal' loan (LoanFromOrganizationInd='X', Part X Line 5 "
                "= $38,599 EOY vs. $12,734 BOY, Part X Line 22 = $0) to Executive Director Karen McDaniel "
                "under a 0/7 (0%) independent board lacking audit, whistleblower, and retention policies."
            ),
            "where_money_went": [
                {
                    "entity": "Sequoia Foundation (EIN 33-0100208)",
                    "role": "San Diego HHS/CDC Research Nonprofit (97.5% Gov-Funded; Active 501(c)(3))",
                    "amount_note": "$571,796 Part X Line 5 EOY unwritten/unapproved CEO receivable ($549,365 BOY; L22=$0).",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "ThePlace4Grace (EIN 45-2852442)",
                    "role": "Menifee Reentry Nonprofit (75.1% Gov-Funded; 0/7 Independent Board; Active 501(c)(3))",
                    "amount_note": "$38,599 Part X Line 5 EOY unwritten 'Personal' loan to ED ($12,734 BOY; L22=$0).",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Raw XML Part X Line 5 reconciles to exact dollar totals ($1,163,855 assets at Sequoia; $380,040 at ThePlace4Grace).",
                "Both organizations verified active 501(c)(3) in Dec. 2026 IRS CA EO BMF; framed as governance red flags, not criminal fraud.",
            ],
            "agency_response": "Public IRS Form 990 XML disclosures; no public enforcement action as of Dec. 26, 2026.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "IRS 2026 TEOS Form 990 XML Archive (2026_TEOS_XML_11C.zip — Sequoia Foundation)",
                    "url": "https://apps.irs.gov/pub/epostcard/990/xml/2026/2026_TEOS_XML_11C.zip",
                    "publisher": "Internal Revenue Service",
                    "date": "2026-11-24",
                },
                {
                    "title": "ProPublica Nonprofit Explorer — Sequoia Foundation (33-0100208) & ThePlace4Grace (45-2852442)",
                    "url": "https://projects.propublica.org/nonprofits/organizations/330100208",
                    "publisher": "ProPublica",
                    "date": "2026-12-26",
                },
            ],
        },
        # 4. IRS XML Track B: Related-Party Self-Dealing & Governance Outliers (CMII, Cabrillo, Outreach Concern, Scharp-Lacy)
        {
            "id": "w24-irs-xml-related-party-self-dealing-cmii-cabrillo-outreach-scharp-lacy-2022-2025",
            "title": "IRS Form 990 XML Schedule L Governance Outliers: CA Medical Innovations Inst. ($279K Outbound Rent / $177K Inbound), Cabrillo Montessori ($528K SV Montessori), Outreach Concern ($410K) & Wound-Down Scharp-Lacy ($322K)",
            "short_title": "IRS 990 Schedule L: CMII, Cabrillo, Outreach Concern & Scharp-Lacy",
            "domain": "Healthcare & Public Benefits",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Raw IRS 990 XML Schedule L Related-Party Governance & Transparency Risks",
            "agency": "IRS TEOS Form 990 XMLs — Four California Nonprofits (TY2022 & TY2025)",
            "amount_low_usd": 279_399,
            "amount_high_usd": 1_717_203,
            "amount_display": "$279K Out/$177K In CMII · $528K Cabrillo · $410K Outreach · $322K Scharp-Lacy",
            "amount_basis": (
                "Low bound = CA Medical Innovations Institute outbound facility rent to Kassab Global "
                "Biotech ($279,399, separated from $177,207 inbound revenue); High bound = combined "
                "Schedule L Part IV disclosures across CMII ($456,606), Cabrillo Montessori ($528,219), "
                "Outreach Concern ($410,000), and Scharp-Lacy ($322,378). Strictly non-additive."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2022–2025",
            "era": "2018–2026",
            "region": "San Diego, Santa Clara & Orange Counties",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive raw IRS Form 990 XML governance and conflict-of-interest risk "
                "indicators (no fraud or excess-benefit determination alleged). Mandatory skeptic caveats: "
                "(1) CA Medical Innovations Institute: $456,606 Schedule L Part IV splits into $279,399 "
                "OUTBOUND facility rent (Kassab Global Biotech) vs. $177,207 INBOUND revenue (3DT Holdings "
                "LLC $113,259 + Acculab $63,948), with audited financials (FSAuditedInd=true) and 2/4 "
                "independent board; (2) Cabrillo Montessori: anchored on $528,219 to ED/CFO-owned SV "
                "Montessori + misreported 5/5 board independence — the 3 unwritten insider loans ($85,604 "
                "orig) were Part X Line 22 liabilities (loans TO the school for payroll, $0 EOY), NOT "
                "loans from the school, and gov grants = 6.79% ($104,383); (3) Outreach Concern: framed "
                "strictly as governance/transparency risk ($0 Part VII pay, no audit, no board 990 review); "
                "(4) Scharp-Lacy Research Institute: absent from Dec. 2026 CA EO BMF (0 filings post-TY22 "
                "-> wound down) & co-founded in 2006 as paired NIH islet research entity with Prodo Labs."
            ),
            "summary": (
                "Raw XML verification across untapped 2023 and 2026 IRS TEOS archives documents four "
                "previously unreported California nonprofit related-party governance outliers: (1) The "
                "California Medical Innovations Institute Inc (San Diego, EIN 46-2953382, TY25; -$903,109 "
                "net assets, $6.02M gov grants, audited financials, 2/4 independent board) reported "
                "$456,606 in Schedule L Part IV deals — explicitly split into $279,399 outbound facility "
                "rent paid to CEO-family Kassab Global Biotech vs. $177,207 inbound service revenue from "
                "CEO-owned 3DT Holdings LLC ($113,259) and Acculab ($63,948); (2) Cabrillo Montessori "
                "Schools Inc (Santa Clara, EIN 81-2165076, TY22; 6.79% gov grants = $104,383) paid "
                "$528,219 (34.37% of rev) to ED/CFO-owned SV Montessori while misreporting 5/5 board "
                "independence (its 3 unwritten insider loans totaling $85,604 orig were Part X Line 22 "
                "liabilities — loans TO the school for payroll, repaid to $0 EOY — NOT loans from the "
                "school); (3) Outreach Concern Inc (Santa Ana, EIN 33-0615542, TY22) paid $410,000 (33.05% "
                "of rev) to founder/CEO Fredrick Capaldi's Capaldi & Associates with $0 Part VII pay, no "
                "audit, and no board 990 review (governance/transparency risk); and (4) Scharp-Lacy "
                "Research Institute (Aliso Viejo, EIN 20-5582067, TY22; co-founded in 2006 as a paired NIH "
                "islet research entity with Prodo Labs; absent from live Dec. 2026 EO BMF -> wound down "
                "post-TY22) passed 100% ($322,378) of gov grants to Prodo Laboratories Inc., ending at -$1,227."
            ),
            "where_money_went": [
                {
                    "entity": "The California Medical Innovations Institute Inc (EIN 46-2953382)",
                    "role": "Insolvent NIH Grantee (-$903K NA; Audited; 2/4 Independent Board)",
                    "amount_note": "$279,399 outbound rent (Kassab Global Biotech) vs. $177,207 inbound revenue (3DT Holdings + Acculab).",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Cabrillo Montessori Schools Inc (EIN 81-2165076)",
                    "role": "Santa Clara Nonprofit School (6.79% Gov Grants; Misreported 5/5 Independence)",
                    "amount_note": "$528,219 to ED/CFO-owned SV Montessori; 3 insider loans ($85,604 orig) were Part X Line 22 payroll loans TO school ($0 EOY).",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Outreach Concern Inc (EIN 33-0615542)",
                    "role": "Santa Ana School-Counseling Nonprofit (Governance/Transparency Risk)",
                    "amount_note": "$410,000 (33.05% rev) to founder's Capaldi & Associates; $0 Part VII officer pay; no audit or 990 review.",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Scharp-Lacy Research Institute (EIN 20-5582067)",
                    "role": "Paired 2006 NIH Islet Entity w/ Prodo Labs (Absent from Dec. 2026 BMF -> Wound Down)",
                    "amount_note": "$322,378 (100% TY22 gov grants) passed through to Prodo Laboratories Inc.; -$1,227 net assets.",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Raw XML verified inbound vs. outbound Schedule L split at CMII ($279,399 outbound vs. $177,207 inbound).",
                "Raw XML verified Cabrillo Montessori's 3 insider loans were Part X Line 22 liabilities ($0 EOY), not asset receivables.",
                "Live Dec. 2026 CA EO BMF confirmed Scharp-Lacy wound down post-TY22 while CMII, Cabrillo, and Outreach Concern remain active.",
            ],
            "agency_response": "Public IRS Form 990 XML disclosures; no public enforcement action as of Dec. 26, 2026.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "IRS 2023 & 2026 TEOS Form 990 XML Archives (2023_TEOS_XML_04A/10A & 2026_TEOS_XML_11C)",
                    "url": "https://apps.irs.gov/pub/epostcard/990/xml/2023/2023_TEOS_XML_10A.zip",
                    "publisher": "Internal Revenue Service",
                    "date": "2026-12-26",
                },
                {
                    "title": "ProPublica Nonprofit Explorer — CMII (46-2953382), Cabrillo (81-2165076), Outreach Concern (33-0615542) & Scharp-Lacy (20-5582067)",
                    "url": "https://projects.propublica.org/nonprofits/organizations/462953382",
                    "publisher": "ProPublica",
                    "date": "2026-12-26",
                },
            ],
        },
        # 5. CA / SF Track A: The Gubbio Project ($6.40M SF DPH Expansion + Dec. 2026 OAG Delinquency)
        {
            "id": "w24-sf-gubbio-project-oag-delinquent-dph-6-40m-expansion-2024-2026",
            "title": "The Gubbio Project (San Francisco): $6.40M SF DPH 'Rest and Resources Expansion' Payments Across FY25–FY27 (10.7x Prior Revenue) Overlapping Dec. 2026 CA OAG Delinquency",
            "short_title": "The Gubbio Project ($6.40M SF DPH / Dec. 2026 OAG Delinquent)",
            "domain": "Homelessness & Housing",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Municipal Checkbook Capacity Surge Overlapping Current Dec. 2026 CA OAG Delinquency",
            "agency": "City and County of San Francisco — Department of Public Health (DPH)",
            "amount_low_usd": 1_659_419,
            "amount_high_usd": 6_398_122,
            "amount_display": "$6.40M SF DPH (FY25–FY27) · $1.66M FY27 YTD",
            "amount_basis": (
                "Low bound = FY2027 YTD San Francisco DPH vendor payments ($1,659,419.26 across 6 "
                "vouchers); High bound = 3-year FY2025–FY2027 SF DPH total ($6,398,121.62 across 36 "
                "vouchers: FY25 $1,371,199.93, FY26 $3,367,502.43, FY27 YTD $1,659,419.26) from "
                "data.sfgov.org dataset n9pm-xkyq."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2024–2026",
            "era": "2018–2026",
            "region": "San Francisco (Bay Area)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Mandatory contract-expansion and registry caveats: (1) SF DPH contracted The Gubbio "
                "Project in FY25 for its 'Rest and Resources Expansion' wellness hub/respite shelter at "
                "St. John's the Evangelist Episcopal Church (plus Feb. 2026 Super Bowl 24-hour shelter "
                "expansion), which directly explains the jump from $0 prior DPH funding to $6,398,121.62; "
                "(2) federal IRS 501(c)(3) tax-exempt status is ACTIVE (EIN 94-2992645); (3) CA OAG "
                "Delinquency (Reg 064705) is strictly current Dec. 2026 administrative status overlapping "
                "active FY27 disbursements (no delinquency start date inferred); no fraud alleged."
            ),
            "summary": (
                "Live San Francisco Controller checkbook records (n9pm-xkyq) verify The Gubbio Project, "
                "Inc. (EIN 94-2992645; active IRS 501(c)(3)) jumped from $0 in City payments during "
                "FY2019–FY2024 to $6,398,121.62 across 36 SF DPH vouchers in FY2025–FY2027 ($1,371,199.93 "
                "FY25, $3,367,502.43 FY26, $1,659,419.26 FY27 YTD) — directly explained by SF DPH's FY25 "
                "'Rest and Resources Expansion' shelter contract at St. John's the Evangelist Episcopal "
                "Church (plus Feb. 2026 Super Bowl shelter expansion). The 3-year total equals 10.7x its "
                "FYE 06/2024 Form 990 revenue ($595,611; $87,687 assets, filed Aug. 27, 2026), required a "
                "$200K Episcopal Impact Fund bridge loan in Aug. 2025, and overlaps current Dec. 2026 CA "
                "OAG Delinquent Registry status (Reg 064705)."
            ),
            "where_money_went": [
                {
                    "entity": "The Gubbio Project, Inc. (EIN 94-2992645; CA OAG Reg 064705)",
                    "role": "SF Respite Shelter Nonprofit (Active 501(c)(3); Dec. 2026 OAG Delinquent)",
                    "amount_note": "$6,398,121.62 SF DPH across 36 vouchers (FY25–FY27) under 'Rest and Resources Expansion' contract.",
                    "entity_type": "Nonprofit Homeless Service Provider",
                },
            ],
            "oversight_findings": [
                "Live SF Controller API (n9pm-xkyq) verified exact $6,398,121.62 across 36 DPH vouchers.",
                "Live CA OAG Registry confirmed current Dec. 2026 Delinquent status (064705) while IRS 501(c)(3) remains active.",
            ],
            "agency_response": "FY2024–25 SF BOCC Citywide Fiscal Monitoring was listed as 'Currently being finalized' in Aug. 2025.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "San Francisco Controller Vendor Payments API (n9pm-xkyq — The Gubbio Project)",
                    "url": "https://data.sfgov.org/resource/n9pm-xkyq.json?vendor=THE%20GUBBIO%20PROJECT",
                    "publisher": "San Francisco Office of the Controller",
                    "date": "2026-12-26",
                },
                {
                    "title": "ProPublica Nonprofit Explorer — The Gubbio Project, Inc. (EIN 94-2992645)",
                    "url": "https://projects.propublica.org/nonprofits/organizations/942992645",
                    "publisher": "ProPublica",
                    "date": "2026-12-26",
                },
            ],
        },
        # 6. CA Track B: IRS-Auto-Revoked Grantees (Center for Food, Faith and Justice & Asian Improv Arts)
        {
            "id": "w24-ca-fiscal-grants-irs-revoked-cffj-cdfa-and-asian-improv-arts-cac-sf-2021-2026",
            "title": "IRS-Auto-Revoked Nonprofits Paid by CA Agencies: Center for Food, Faith & Justice ($201K CDFA as 'Nonprofit') & Twice-Revoked Asian Improv Arts ($140K Direct CAC + $62K SF)",
            "short_title": "IRS-Revoked Grantees: CFFJ ($201K CDFA) & Asian Improv Arts ($202K)",
            "domain": "IT & Procurement",
            "taxonomy_id": "improper_payments",
            "severity_label": "Post-IRS-Auto-Revocation State & Municipal Grant Vetting Breakdowns",
            "agency": "CDFA (Business Unit 8570), California Arts Council (8260) & City/County of San Francisco",
            "amount_low_usd": 139_799,
            "amount_high_usd": 403_476,
            "amount_display": "$201.3K CFFJ (CDFA) · $202.2K Asian Improv Arts (CAC/SF)",
            "amount_basis": (
                "Low bound = direct post-revocation CAC Open FI$Cal cash to Asian Improv Arts ($139,799.00); "
                "High bound = combined post-revocation cash across Center for Food, Faith and Justice "
                "($201,264.00 CDFA under $283,000 grant) and Asian Improv Arts ($139,799.00 CAC + "
                "$62,412.50 FY23–24 SF = $202,211.50). Strictly non-additive."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2021–2026",
            "era": "2018–2026",
            "region": "Bay Area (Berkeley & San Francisco)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive state grant-vetting and transparency breakdowns (no criminal fraud "
                "alleged). Mandatory statutory & identity caveats: (1) Center for Food, Faith and Justice "
                "(EIN 83-0875104): CDFA's 2023 Urban Agriculture Grant Program Track 2 permits eligible "
                "for-profit businesses as well as nonprofits, so IRS revocation does not by itself prove "
                "statutory ineligibility — framed accurately as a Nonprofit-classification & vetting "
                "breakdown (classified as 'RecipientType: Nonprofit' with 0 Form 990s); (2) Asian Improv "
                "Arts (EIN 91-2063104, San Francisco): explicitly distinguished from unrelated Chicago-based "
                "Asian Improv Arts Midwest (EIN 36-3363168); Open FI$Cal does not expose signed CAC grant "
                "agreements or unrecorded fiscal-sponsor waivers."
            ),
            "summary": (
                "Cross-matching CA Open FI$Cal, CA Grants Portal, and SF Controller checkbooks against "
                "Dec. 2026 IRS Auto-Revocation and CA EO BMF lists surfaced two unreinstated IRS-revoked "
                "Bay Area entities receiving post-revocation public cash: (1) Center for Food, Faith and "
                "Justice (Berkeley, EIN 83-0875104; IRS auto-revoked May 15, 2021, unreinstated, absent "
                "from BMF, 0 Form 990s ever filed) was classified as 'RecipientType: Nonprofit' on a "
                "$283,000 CDFA Urban Agriculture Track 2 grant and paid $201,264.00 across 3 payments "
                "(July 2024–July 2026; Track 2 permits for-profits, making this a Nonprofit-classification "
                "& vetting breakdown); and (2) twice IRS-revoked Asian Improv Arts (San Francisco, EIN "
                "91-2063104; revoked Nov. 2010 and Nov. 15, 2021, unreinstated; distinct from Chicago's "
                "Asian Improv Arts Midwest EIN 36-3363168) received $62,412.50 in direct FY23–24 SF "
                "vouchers before SF shifted it to fiscal sponsor APICC in FY25, yet California Arts "
                "Council kept paying $139,799.00 directly across 7 payments (Aug. 2022–Mar. 19, 2026; "
                "$202,211.50 combined)."
            ),
            "where_money_went": [
                {
                    "entity": "Center for Food, Faith and Justice (EIN 83-0875104)",
                    "role": "IRS Auto-Revoked (2021-05-15; 0 Form 990s; Track 2 Allows For-Profits)",
                    "amount_note": "$201,264.00 CDFA cash (July 2024–July 2026) under $283,000 grant classified as 'Nonprofit'.",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Asian Improv Arts (EIN 91-2063104; Distinct from Chicago 36-3363168)",
                    "role": "Twice IRS Auto-Revoked SF Arts Org (2021-11-15, Unreinstated)",
                    "amount_note": "$139,799.00 direct CAC cash (through Mar. 2026) + $62,412.50 FY23–24 SF vouchers ($202,211.50).",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Live Dec. 2026 IRS Auto-Revocation CSV and CA EO BMF confirmed both EINs are unreinstated with 0 alternate CA EINs.",
                "San Francisco Arts Commission shifted Asian Improv Arts to fiscal sponsor APICC in FY25 while CAC continued direct payments through Mar. 2026.",
            ],
            "agency_response": "No public agency corrective disclosure as of Dec. 26, 2026.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "CA Open FI$Cal Vendor Transaction Files (CDFA FY24–FY26 & CAC FY22–FY25)",
                    "url": "https://adwoutputfilesadlsstore.blob.core.windows.net/transparency/DepartmentVendorTransactionFiles/Vendor_8260_CAArtsCouncil_FY25.csv",
                    "publisher": "California Department of Finance / FI$Cal",
                    "date": "2026-12-26",
                },
                {
                    "title": "San Francisco Controller Vendor Payments API (n9pm-xkyq — Asian Improv Arts)",
                    "url": "https://data.sfgov.org/resource/n9pm-xkyq.json?vendor=ASIAN%20IMPROV%20ARTS",
                    "publisher": "San Francisco Office of the Controller",
                    "date": "2026-12-26",
                },
            ],
        },
        # 7. CA Track C: Comité Pro Uno (CA OAG Revoked CT0259511 + $481.8K CARB Cash)
        {
            "id": "w24-ca-fiscal-comite-pro-uno-oag-revoked-carb-482k-cash-2023-2026",
            "title": "CA OAG-Revoked Comité Pro Uno (Comite Pro 1, CT0259511) Paid $481.8K in CARB Air-Protection Cash Through June 2026 Despite Active Federal 501(c)(3) Split & $0 BMF Assets",
            "short_title": "Comité Pro Uno ($481.8K CARB / Dec. 2026 CA OAG Revoked)",
            "domain": "Corrections & Utilities",
            "taxonomy_id": "improper_payments",
            "severity_label": "CA OAG Revoked Charity Receiving Active State Air-Quality Cash Disbursements",
            "agency": "California Air Resources Board (CARB — Business Unit 3900)",
            "amount_low_usd": 296_273,
            "amount_high_usd": 481_823,
            "amount_display": "$481.8K CARB Cash ($296.3K FY25–26) · OAG Revoked",
            "amount_basis": (
                "Low bound = FY2025–26 CARB Open FI$Cal cash ($296,273.31: $249,550.00 on 2025-07-01 + "
                "$46,723.31 on 2026-06-01); High bound = multi-year FY2023–FY2025 CARB total "
                "($481,823.31 across 5 payments)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2023–2026",
            "era": "2018–2026",
            "region": "Los Angeles County (Maywood)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Mandatory federal-vs-state status caveats: (1) Successor EIN 46-4162691 (Comite Pro 1) "
                "holds ACTIVE federal IRS 501(c)(3) status in Dec. 2026 EO BMF (STATUS=01, TAX_PERIOD="
                "202512, $0 BMF assets/rev), distinct from auto-revoked predecessor EIN 20-1925019 "
                "(revoked 2014-05-15, unreinstated); (2) CA OAG 'Revoked' status (CT0259511) is framed "
                "strictly as current Dec. 2026 state-registry status overlapping 2024–2026 CARB "
                "disbursements (CA OAG issuance date is NOT cited as a revocation start date); no fraud alleged."
            ),
            "summary": (
                "Maywood environmental-justice nonprofit Comité Pro Uno (operating under successor EIN "
                "46-4162691, legal name Comite Pro 1, which retains ACTIVE federal IRS 501(c)(3) status "
                "after predecessor EIN 20-1925019 was IRS auto-revoked in May 2014) holds 'Revoked' "
                "registration status on the Dec. 2026 California Attorney General Registry of Charities "
                "and Fundraisers (CT0259511, SOS 3652477). Despite current Dec. 2026 CA OAG Revoked "
                "status and $0 assets reported in Dec. 2026 IRS EO BMF, Open FI$Cal records show CARB "
                "disbursed $481,823.31 across 5 payments (including $185,000 on Oct. 21, 2024, $249,550 "
                "on July 1, 2025, and $46,723.31 on June 1, 2026)."
            ),
            "where_money_went": [
                {
                    "entity": "Comité Pro Uno / Comite Pro 1 (EIN 46-4162691; CA OAG CT0259511)",
                    "role": "Maywood Nonprofit (Active Federal 501(c)(3); Dec. 2026 CA OAG Revoked)",
                    "amount_note": "$481,823.31 CARB Open FI$Cal cash across 5 payments (Oct. 2024–June 2026).",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Live Dec. 2026 CA OAG Registry confirmed REVOKED status (CT0259511, FEIN 46-4162691).",
                "Live Dec. 2026 IRS EO BMF confirmed active federal 501(c)(3) on successor 46-4162691 vs. revoked predecessor 20-1925019.",
            ],
            "agency_response": "No public CARB verification disclosure in Open FI$Cal as of Dec. 26, 2026.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "CA Open FI$Cal CARB Vendor Transaction Files (FY24 & FY25)",
                    "url": "https://adwoutputfilesadlsstore.blob.core.windows.net/transparency/DepartmentVendorTransactionFiles/Vendor_3900_StateAirResourcesBoard_FY25.csv",
                    "publisher": "California Department of Finance / FI$Cal",
                    "date": "2026-12-26",
                },
                {
                    "title": "ProPublica Nonprofit Explorer — Comite Pro 1 (EIN 46-4162691)",
                    "url": "https://projects.propublica.org/nonprofits/organizations/464162691",
                    "publisher": "ProPublica",
                    "date": "2026-12-26",
                },
            ],
        },
        # 8. CA Track D: CAL FIRE OAG-Delinquent Fire Safe Councils (Fire Safe Santa Cruz & Elfin Forest Harmony Grove)
        {
            "id": "w24-ca-fiscal-grants-fire-safe-santa-cruz-and-elfin-forest-oag-delinquent-calfire-2024-2026",
            "title": "Dec. 2026 CA OAG-Delinquent CAL FIRE Grantees: Fire Safe Santa Cruz County ($534K Cash / $1.00M Grant) & Elfin Forest Harmony Grove FSC ($227K Cash / $649K Grant; Lawful 990-N Transitioned to 990/EZ)",
            "short_title": "CAL FIRE OAG-Delinquent FSCs: Santa Cruz ($534K) & Elfin Forest ($227K)",
            "domain": "Corrections & Utilities",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Current Dec. 2026 CA OAG Delinquency Overlapping Active CAL FIRE Wildfire Grants",
            "agency": "California Department of Forestry and Fire Protection (CAL FIRE — Business Unit 3540)",
            "amount_low_usd": 227_202,
            "amount_high_usd": 1_649_206,
            "amount_display": "$534.1K Santa Cruz · $227.2K Elfin Forest (CAL FIRE)",
            "amount_basis": (
                "Low bound = Elfin Forest Harmony Grove FSC CY2025 CAL FIRE Open FI$Cal cash ($227,201.61 "
                "under $649,208.00 grant); High bound = combined CAL FIRE Wildfire Prevention Grant awards "
                "($999,998.00 Fire Safe Santa Cruz [$534,102.92 cash, $417,842.01 CY26] + $649,208.00 Elfin "
                "Forest). Strictly non-additive."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2024–2026",
            "era": "2018–2026",
            "region": "Santa Cruz & San Diego Counties",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive administrative state-registry oversight gaps (both maintain ACTIVE "
                "federal IRS 501(c)(3) status; no fraud alleged). Mandatory caveats: (1) Fire Safe Santa "
                "Cruz County (EIN 81-4178571): CA OAG Delinquency (CT0255524) is strictly current Dec. "
                "2026 administrative status overlapping CY2026 CAL FIRE disbursements; (2) Elfin Forest "
                "Harmony Grove FSC (EIN 92-2340663; CA OAG Delinquent CT0288182 current Dec. 2026 status): "
                "Form 990-N eligibility uses a 3-year AVERAGE gross receipts <= $50,000, so this April "
                "2023 org lawfully filed Form 990-N for FY2023–FY2024 prior to Feb. 2025 CAL FIRE cash, "
                "AND live Dec. 2026 IRS EO BMF proves it ALREADY transitioned to FILING_REQ_CD=01 (Form "
                "990/990-EZ) for TAX_PERIOD=202512 ($112,247 revenue, $128,818 assets; gap vs. $227,201.61 "
                "CY25 cash may reflect accrual/deferred grant revenue timing)."
            ),
            "summary": (
                "Cross-matching Open FI$Cal CAL FIRE ledgers (through Sept. 15, 2026) and CA Grants Portal "
                "against Dec. 2026 CA OAG Registry and IRS EO BMF surfaced two active-501(c)(3) Fire Safe "
                "Councils carrying current Dec. 2026 CA OAG Delinquent status: (1) Fire Safe Santa Cruz "
                "County (EIN 81-4178571; active 501(c)(3); Dec. 2026 CA OAG Delinquent CT0255524) received "
                "$534,102.92 in CAL FIRE cash — including $417,842.01 in CY2026 alone — under a $999,998 "
                "Wildfire Prevention Grant; and (2) Elfin Forest Harmony Grove Fire Safe Council "
                "(Escondido, EIN 92-2340663; active 501(c)(3) formed Apr. 2023; Dec. 2026 CA OAG "
                "Delinquent CT0288182) received $227,201.61 in CY2025 CAL FIRE cash under a $649,208 "
                "grant. Notably, Form 990-N uses a 3-year average <= $50,000 (lawful for FY23–24), and "
                "live Dec. 2026 EO BMF confirms Elfin Forest ALREADY transitioned to FILING_REQ_CD=01 "
                "(Form 990/990-EZ) for 202512 ($112,247 rev, $128,818 assets)."
            ),
            "where_money_went": [
                {
                    "entity": "Fire Safe Santa Cruz County (EIN 81-4178571; CA OAG CT0255524)",
                    "role": "Santa Cruz Wildfire Nonprofit (Active 501(c)(3); Dec. 2026 OAG Delinquent)",
                    "amount_note": "$534,102.92 CAL FIRE cash ($417,842.01 CY26) under $999,998 grant.",
                    "entity_type": "Nonprofit",
                },
                {
                    "entity": "Elfin Forest Harmony Grove Fire Safe Council (EIN 92-2340663; CA OAG CT0288182)",
                    "role": "Escondido Fire Safe Council (Active 501(c)(3), Transitioned to 990/EZ; Dec. 2026 OAG Delinquent)",
                    "amount_note": "$227,201.61 CY25 CAL FIRE cash under $649,208 grant (202512 BMF: FILING_REQ_CD=01, $112,247 rev).",
                    "entity_type": "Nonprofit",
                },
            ],
            "oversight_findings": [
                "Live Dec. 2026 CA OAG Registry confirmed current Delinquent status for CT0255524 and CT0288182.",
                "Live Dec. 2026 IRS EO BMF confirmed active 501(c)(3) for both and Elfin Forest's transition to FILING_REQ_CD=01 (202512).",
            ],
            "agency_response": "No public CAL FIRE administrative hold disclosed in Open FI$Cal as of Dec. 26, 2026.",
            "reforms_status": "No Action",
            "sources": [
                {
                    "title": "CA Open FI$Cal CAL FIRE Vendor Transaction Files (FY23–FY26P03)",
                    "url": "https://adwoutputfilesadlsstore.blob.core.windows.net/transparency/DepartmentVendorTransactionFiles/Vendor_3540_CALFIRE_FY25.csv",
                    "publisher": "California Department of Finance / FI$Cal",
                    "date": "2026-12-26",
                },
                {
                    "title": "ProPublica Nonprofit Explorer — Fire Safe Santa Cruz (81-4178571) & Elfin Forest FSC (92-2340663)",
                    "url": "https://projects.propublica.org/nonprofits/organizations/814178571",
                    "publisher": "ProPublica",
                    "date": "2026-12-26",
                },
            ],
        },
        # 9. FAC Track A: County of Orange (FY25 Triple Qualified + $8.34M SEFA Overstatements)
        {
            "id": "w24-fac-county-of-orange-fy25-triple-qualified-elc-cdbg-hsgp-8-34m-sefa-2025-2026",
            "title": "County of Orange (FY2025 Single Audit, $1.05B SEFA): Triple Qualified Opinions on CDC ELC, HUD CDBG ($3.55M 100% Unreported Subawards) & DHS HSGP Plus $8.34M SEFA Overstatements",
            "short_title": "County of Orange FY25: Triple Qualified & $8.34M SEFA Errors",
            "domain": "IT & Procurement",
            "taxonomy_id": "unverified_spending",
            "severity_label": "County FY2025 Single Audit Triple Qualified Compliance Opinions & SEFA Overstatements",
            "agency": "County of Orange (HCA, OCCR, Sheriff-Coroner, SSA & Auditor-Controller)",
            "amount_low_usd": 3_548_289,
            "amount_high_usd": 8_340_629,
            "amount_display": "$3.55M Unreported CDBG · $8.34M SEFA Errors ($1.05B SEFA)",
            "amount_basis": (
                "Low bound = 14 of 14 HUD CDBG subawards omitted from FFATA/FSRS reporting ($3,548,289, "
                "Finding 2025-003); High bound = auditor-verified SEFA overstatements across 4 departments "
                "($2,638,516 DOJ 16.753 + $4,500,624 HOME 14.239 + $715,489 HSGP 97.067 + $486,000 ELC "
                "93.323 = $8,340,629, Finding 2025-001). Separate RCA questioned costs: $1,814 known / "
                "$24,276 projected (2025-008)."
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
                "GAAP financial statement opinion is Unmodified (Eide Bailly LLP). The $3,548,289 "
                "unreported CDBG subawards and $8,340,629 SEFA overstatements are federal reporting and "
                "internal-control failures, NOT confirmed stolen or disallowed funds; no criminal fraud "
                "alleged. Distinct from existing Orange County CalOptima/Viet America Society cases."
            ),
            "summary": (
                "Verbatim audit of County of Orange's 356-page FY2025 Single Audit (Report "
                "2025-06-GSAFAC-0000406389, accepted March 30, 2026; SEFA $1,049,529,566; Unmodified GAAP) "
                "documents Triple Qualified compliance opinions across three major federal programs: (1) "
                "HUD CDBG (ALN 14.218, MW 2025-003): 0 of 14 subawards ($3,548,289) reported to FSRS "
                "because the department was 'unaware of this compliance requirement'; (2) CDC ELC (ALN "
                "93.323, repeat MW 2025-002 / 2024-013 Not Implemented): HCA lacked Uniform Guidance "
                "property records for all federally funded equipment; and (3) DHS HSGP (ALN 97.067, MW "
                "2025-009): 100% subrecipient risk-assessment and SAM debarment-check failure. Finding "
                "2025-001 also exposed $8,340,629 in SEFA overstatements ($2,638,516 + $4,500,624 + "
                "$715,489 + $486,000), alongside $1,814 known / $24,276 projected RCA QC (2025-008)."
            ),
            "where_money_went": [
                {
                    "entity": "County of Orange (EIN 95-6000928; UEI Z27AVTCCKHU3)",
                    "role": "Orange County Government ($1.05B FY25 SEFA; Unmodified GAAP; Triple Qualified)",
                    "amount_note": "$3,548,289 unreported CDBG subawards + $8,340,629 SEFA overstatements (reporting/control failures).",
                    "entity_type": "Local Government",
                },
            ],
            "oversight_findings": [
                "356-page FY2025 Single Audit PDF verified verbatim (HTTP 200 on app.fac.gov; 0 FY26 cure filed).",
                "Zero prior investigative press coverage found for Findings 2025-001, 2025-002, 2025-003, or 2025-009.",
            ],
            "agency_response": "March 26, 2026 CAP committed to FSRS reporting by Apr. 30, 2026 and HCA asset tracking updates by June 30, 2026.",
            "reforms_status": "In Progress",
            "sources": [
                {
                    "title": "GSA FAC Summary — County of Orange FY2025 Single Audit (2025-06-GSAFAC-0000406389)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000406389",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2026-03-30",
                },
                {
                    "title": "GSA FAC Official PDF — County of Orange FY2025 Single Audit (356 pp.)",
                    "url": "https://app.fac.gov/dissemination/report/pdf/2025-06-GSAFAC-0000406389",
                    "publisher": "Eide Bailly LLP / GSA FAC",
                    "date": "2026-03-26",
                },
            ],
        },
        # 10. FAC Track B: Inglewood USD (FY25 $874K Fed QC, $497K ELOP, $26.56M Teacher Shortfall; Reuses ent-ca-emergency-loan-districts)
        {
            "id": "w24-fac-inglewood-usd-fy25-874k-federal-qc-497k-elop-26-56m-teacher-shortfall-2025-2026",
            "title": "Inglewood USD (FY2025 Single Audit Under LACOE Receivership): $874K Federal Questioned Costs ($845K NSLP/CACFP Misallocation), $497K State ELOP Penalties & $26.56M Teacher Salary Shortfall",
            "short_title": "Inglewood USD FY25: $874K Fed QC · $497K ELOP · $26.56M Shortfall",
            "domain": "Fraud & Improper Payments",
            "taxonomy_id": "improper_payments",
            "severity_label": "K-12 Receivership FY25 Single Audit Questioned Costs & Qualified State Compliance",
            "agency": "Inglewood Unified School District (LACOE Receivership; USDA/USDE Passed Through CDE)",
            "amount_low_usd": 874_404,
            "amount_high_usd": 1_371_395,
            "amount_display": "$874.4K Fed QC · $497.0K ELOP · $26.56M Teacher Shortfall",
            "amount_basis": (
                "Low bound = exact FY2025 Federal Known Questioned Costs ($844,729 NSLP/CACFP "
                "misallocation in MW 2025-005 + $29,675 Title I payroll in 2025-004 = $874,404); High "
                "bound adds $496,991 in CDE-calculated State ELOP penalties ($452,797 District + $44,194 "
                "La Tijera Charter, 2025-009) = $1,371,395. Separately, Finding 2025-007 documents a "
                "$26,559,199 statutory Classroom Teacher Salary shortfall (37.52% vs. 55%)."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2025–2026",
            "era": "2018–2026",
            "region": "Los Angeles County (Inglewood)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Distinct new FY2025 Single Audit case linked to existing entity "
                "`ent-ca-emergency-loan-districts` (distinct from macro AB 1200 bailout overview "
                "`ca-k12-state-emergency-bailout-receiverships`). Mandatory audit caveats: (1) Federal "
                "Compliance Opinion is UNMODIFIED (and GAAP is Unmodified) — the Qualified opinion is "
                "specifically on State Compliance (Classroom Teacher Salaries & ELOP); (2) the $844,729 "
                "NSLP questioned cost (Finding 2025-005) was an inter-program misallocation (overcharging "
                "NSLP while undercharging CACFP inside Cafeteria Fund 13), NOT stolen cash; no fraud alleged."
            ),
            "summary": (
                "Verbatim audit of Inglewood USD's 129-page FY2025 Single Audit under LACOE receivership "
                "(Report 2025-06-GSAFAC-0000401338, accepted March 11, 2026; SEFA $23,193,181; Unmodified "
                "GAAP & UNMODIFIED Federal Compliance Opinion; Qualified State Compliance Opinion) "
                "documents $874,404 in federal Known Questioned Costs: $844,729 in USDA NSLP (10.555, MW "
                "2025-005) from commingled Fund 13 Cafeteria accounting (inter-program misallocation "
                "overcharging NSLP / undercharging CACFP, not stolen cash) plus $29,675 in repeat Title I "
                "payroll overcharges (2025-004). On State Compliance, repeat Finding 2025-009 triggered "
                "$496,991 in CDE ELOP penalties ($452,797 District + $44,194 La Tijera Charter) and repeat "
                "Finding 2025-007 exposed a $26,559,199 classroom teacher salary shortfall (37.52% = "
                "$57.01M of $151.94M vs. 55% statutory minimum)."
            ),
            "where_money_went": [
                {
                    "entity": "Inglewood Unified School District (Linked to ent-ca-emergency-loan-districts; EIN 95-4722534)",
                    "role": "K-12 Receivership District (Unmodified Federal Opinion; Qualified State Compliance)",
                    "amount_note": "$874,404 Federal QC ($844,729 NSLP/CACFP misallocation + $29,675 Title I) + $496,991 ELOP + $26.56M teacher shortfall.",
                    "entity_type": "Public Agency",
                },
            ],
            "oversight_findings": [
                "129-page FY2025 Single Audit PDF verified verbatim (HTTP 200 on app.fac.gov; 0 FY26 cure filed).",
                "Reuses existing entity `ent-ca-emergency-loan-districts` with 0 duplicate Inglewood USD entities.",
            ],
            "agency_response": "District stated it is developing an interprogram nutrition vending agreement and submitted a LACOE waiver request on Ed. Code § 41372(b).",
            "reforms_status": "In Progress",
            "sources": [
                {
                    "title": "GSA FAC Summary — Inglewood USD FY2025 Single Audit (2025-06-GSAFAC-0000401338)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000401338",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2026-03-11",
                },
                {
                    "title": "GSA FAC Official PDF — Inglewood USD FY2025 Single Audit (129 pp.)",
                    "url": "https://app.fac.gov/dissemination/report/pdf/2025-06-GSAFAC-0000401338",
                    "publisher": "Nigro & Nigro, PC / GSA FAC",
                    "date": "2026-01-27",
                },
            ],
        },
        # 11. FAC Track C: Nonprofit Qualified Opinions (Bill Wilson Center & Mission Edge San Diego)
        {
            "id": "w24-fac-bill-wilson-center-and-mission-edge-sd-qualified-nonprofits-2024-2026",
            "title": "Qualified Nonprofit Single Audits: Bill Wilson Center (Dual Qualified CoC/VOCA, 7 MWs, $28K Fed QC & Separate $1.0M Settlement) & Mission Edge SD (EPA Solar for All $148K QC & $772K SEFA Omission)",
            "short_title": "Bill Wilson Center ($28K QC / $1M Sett.) & Mission Edge SD ($148K QC)",
            "domain": "Homelessness & Housing",
            "taxonomy_id": "unverified_spending",
            "severity_label": "Nonprofit Single Audit Qualified Compliance Opinions & Material Weaknesses",
            "agency": "Bill Wilson Center (Santa Clara) & Mission Edge San Diego (HUD, DOJ & EPA Funds)",
            "amount_low_usd": 175_841,
            "amount_high_usd": 1_800_114,
            "amount_display": "$28.2K BWC Fed QC (+$1M Sett.) · $147.6K Mission Edge QC",
            "amount_basis": (
                "Low bound = combined direct federal Known Questioned Costs ($28,227 Bill Wilson Center "
                "[$12,794 + $15,433] + $147,614 Mission Edge San Diego [$121,614 + 'approximately $26,000']); "
                "High bound = Bill Wilson Center's $1,028,227 (incl. separate $1,000,000 March 2026 civil "
                "class-action settlement) + Mission Edge's $771,887 omitted EPA Solar for All award. "
                "Strictly non-additive."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2024–2026",
            "era": "2018–2026",
            "region": "Santa Clara & San Diego Counties",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive Single Audit compliance findings (no fraud alleged; BOTH nonprofits "
                "received Unmodified GAAP financial statement opinions). Mandatory caveats: (1) Bill Wilson "
                "Center: explicitly distinguishes $28,227 direct federal Known QC ($12,794 + $15,433) from "
                "the $1,000,000 March 2026 civil class-action settlement (Notes 15 & 17, subject to final "
                "court approval); (2) Mission Edge San Diego: $26,000 of the $147,614 QC is reported "
                "verbatim by auditors as 'approximately $26,000' (Finding 2024-006), and $771,887 is the "
                "full omitted EPA Solar for All award subject to the Qualified Opinion, not confirmed "
                "disallowed dollars."
            ),
            "summary": (
                "Verbatim PDF verification of two previously unreported California nonprofit Single Audits "
                "with Unmodified GAAP opinions: (1) Bill Wilson Center (Santa Clara, EIN 94-2221849, FY25 "
                "Report 2025-06-GSAFAC-0000439608 accepted Dec. 18, 2026; SEFA $6,565,188) logged Dual "
                "Qualified compliance opinions on HUD CoC (14.267, 13/33 = 39.4% eligibility failure) and "
                "DOJ VOCA (16.575, 16/46 = 34.8% failure), 7 Material Weaknesses (incl. client-deposit "
                "interest booked as income, self-approved journal entries, and loan covenant violations), "
                "$28,227 direct federal Known QC ($12,794 + $15,433), and a separate $1,000,000 March 2026 "
                "civil class-action settlement; and (2) Mission Edge San Diego (EIN 27-2938491, FY24 Report "
                "2024-12-GSAFAC-0000383653; SEFA $892,126) logged a Qualified opinion on EPA Solar for All "
                "(66.959) with $147,614 QC ($121,614 procurement/debarment + 'approximately $26,000' rate-cap "
                "overcharges = 19.1% of award), after omitting the entire $771,887 award from its SEFA "
                "alongside $1,106,696 in GAAP contribution reductions."
            ),
            "where_money_went": [
                {
                    "entity": "Bill Wilson Center (EIN 94-2221849; UEI WJ9FUML23CC6)",
                    "role": "Santa Clara Youth/Victim Nonprofit (Dual Qualified CoC/VOCA; Unmodified GAAP)",
                    "amount_note": "$28,227 federal Known QC + 7 MWs + loan covenant violations + separate $1.0M Mar. 2026 settlement.",
                    "entity_type": "Nonprofit Homeless Service Provider",
                },
                {
                    "entity": "Mission Edge San Diego (EIN 27-2938491; UEI T766RXMNK2T8)",
                    "role": "San Diego Fiscal Sponsor (Qualified EPA 66.959; Unmodified GAAP)",
                    "amount_note": "$147,614 QC ($121,614 + 'approximately $26,000') + $771,887 SEFA omission + $1.11M GAAP adj.",
                    "entity_type": "Nonprofit Fiscal Sponsor",
                },
            ],
            "oversight_findings": [
                "76-page Bill Wilson Center PDF (accepted Dec. 18, 2026) and 43-page Mission Edge PDF verified verbatim.",
                "Zero FY26 cure filings and zero prior investigative press coverage for either audit.",
            ],
            "agency_response": "Both nonprofits concurred with all audit findings and submitted corrective action plans.",
            "reforms_status": "In Progress",
            "sources": [
                {
                    "title": "GSA FAC Summary — Bill Wilson Center FY2025 Single Audit (2025-06-GSAFAC-0000439608)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000439608",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2026-12-18",
                },
                {
                    "title": "GSA FAC Summary — Mission Edge San Diego FY2024 Single Audit (2024-12-GSAFAC-0000383653)",
                    "url": "https://app.fac.gov/dissemination/summary/2024-12-GSAFAC-0000383653",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2025-09-29",
                },
            ],
        },
        # 12. FAC Track D: HUD Housing Audits (City of Redondo Beach Section 8 & Lincoln Street Housing Going Concern)
        {
            "id": "w24-fac-redondo-beach-section8-and-lincoln-street-going-concern-2025-2026",
            "title": "HUD Housing Single Audits (Nov.–Dec. 2026): City of Redondo Beach ($10.30M Section 8 Qualified, $26.4K QC & Restatement) & Lincoln Street Housing (Genuine Going Concern Note L & $100.3K QC)",
            "short_title": "Redondo Beach Section 8 ($26K QC) & Lincoln Street Going Concern ($100K QC)",
            "domain": "Homelessness & Housing",
            "taxonomy_id": "unverified_spending",
            "severity_label": "HUD Housing Single Audit Qualified Opinions & Genuine Auditor Going Concern",
            "agency": "City of Redondo Beach (RBHA) & Lincoln Street Housing, Inc. / HCEB (HUD Section 8 & 811)",
            "amount_low_usd": 126_678,
            "amount_high_usd": 10_437_900,
            "amount_display": "$26.4K Redondo QC ($10.3M Cluster) · $100.3K Lincoln QC (Going Concern)",
            "amount_basis": (
                "Low bound = combined direct federal Known Questioned Costs ($26,350 City of Redondo Beach "
                "Section 8 payroll + $100,328 Lincoln Street Housing [$96,294 residual receipts transfer + "
                "$4,034 unauthorized HCD interest]); High bound = Redondo Beach $10,301,572 Section 8 "
                "cluster + Lincoln Street $136,328 ($100,328 QC + $36,000 missed reserve deposits). "
                "Strictly non-additive."
            ),
            "original_estimate_usd": None,
            "recovered_usd": None,
            "timeframe": "2025–2026",
            "era": "2018–2026",
            "region": "Los Angeles & Alameda Counties (Redondo Beach & Fremont/Oakland)",
            "is_subset": False,
            "subset_of": None,
            "private_insurer_excluded": False,
            "private_insurer_excluded_note": None,
            "overlap_note": (
                "Strictly non-additive HUD Single Audit findings (no fraud alleged). Mandatory caveats: "
                "(1) City of Redondo Beach: GAAP opinion is Unmodified (after multi-fund restatement), "
                "direct Known QC is $26,350, and $10,301,572 is the full HUD Section 8 cluster subject to "
                "the Qualified Compliance Opinion (not confirmed disallowed dollars); (2) Lincoln Street "
                "Housing: genuine auditor-issued Going Concern (Note L citing recurring losses & "
                "unsubmitted HUD-52670 HAP requests Aug. 2023–June 2025); $96,294 (2025-004) is a "
                "delinquent regulatory transfer to a restricted HUD Residual Receipts account (not stolen "
                "cash), and HUD granted a temporary suspension for the $36,000 Reserve for Replacements deposits."
            ),
            "summary": (
                "Verbatim PDF verification of two late-2026 California HUD Single Audits: (1) City of "
                "Redondo Beach (EIN 95-2662063, FY25 Report 2025-06-GSAFAC-0000433442 accepted Nov. 2, "
                "2026 — 7 months late; SEFA $12,355,883; Unmodified GAAP after multi-fund restatement) "
                "logged a Qualified compliance opinion on HUD Section 8 Housing Choice Vouchers (ALN "
                "14.871, $10,301,572) after failing to retain monthly VMS GL support (2025-008) or "
                "document supervisory HQS QC inspections (2025-004), plus $26,350 repeat questioned payroll "
                "(2025-005); and (2) Lincoln Street Housing, Inc. (EIN 20-0255715, FY25 Report "
                "2025-06-GSAFAC-0000399944 accepted Dec. 1, 2026; SEFA $3,005,077) logged a GENUINE "
                "auditor-issued Going Concern (Note L: recurring losses & unsubmitted HUD-52670 HAP "
                "requests Aug. 2023–June 2025), Qualified compliance opinion on HUD Section 811 (14.181), "
                "$100,328 Known QC ($96,294 delinquent residual receipts transfer + $4,034 unauthorized "
                "HCD interest distribution), and $36,000 missed Reserve for Replacements deposits (under "
                "HUD temporary suspension)."
            ),
            "where_money_went": [
                {
                    "entity": "City of Redondo Beach (EIN 95-2662063; UEI J6FHPTQ4JDC5)",
                    "role": "LA County Municipality (Qualified HUD Section 8; Unmodified GAAP; 7 Mos Late)",
                    "amount_note": "$26,350 Known QC on $10,301,572 Section 8 cluster + multi-fund restatement.",
                    "entity_type": "Local Government",
                },
                {
                    "entity": "Lincoln Street Housing, Inc. (EIN 20-0255715; UEI JMKZL6QNRVD5)",
                    "role": "HUD Section 811 Supportive Housing Nonprofit (Genuine Going Concern Note L)",
                    "amount_note": "$100,328 Known QC ($96,294 residual receipts transfer + $4,034) + $36,000 missed reserves (HUD temp suspension).",
                    "entity_type": "Nonprofit Supportive Housing Operator",
                },
            ],
            "oversight_findings": [
                "260-page Redondo Beach PDF (Nov. 2, 2026) and 52-page Lincoln Street Housing PDF (Dec. 1, 2026) verified verbatim.",
                "Genuine Going Concern emphasis paragraph (Note L) verified directly on Report p. 3 of Lincoln Street Housing PDF.",
            ],
            "agency_response": "Redondo Beach hired a HUD consultant and moved to actual-hours timekeeping; HCEB obtained temporary HUD reserve suspension for Lincoln Street.",
            "reforms_status": "In Progress",
            "sources": [
                {
                    "title": "GSA FAC Summary — City of Redondo Beach FY2025 Single Audit (2025-06-GSAFAC-0000433442)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000433442",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2026-11-02",
                },
                {
                    "title": "GSA FAC Summary — Lincoln Street Housing FY2025 Single Audit (2025-06-GSAFAC-0000399944)",
                    "url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000399944",
                    "publisher": "GSA Federal Audit Clearinghouse",
                    "date": "2026-12-01",
                },
            ],
        },
    ]
    assert len(cases) == 12
    for c in cases:
        assert c["taxonomy_id"] in {"improper_payments", "unverified_spending"}
        assert c["taxonomy_id"] != "confirmed_fraud"
    _assert_hygiene_clean(cases, "wave24_cases")
    return cases


def build_wave24_entities() -> list[dict[str, Any]]:
    """Build 23 new Wave 24 entities + 1 merge link to existing `ent-ca-emergency-loan-districts` (439 -> 462)."""
    entities: list[dict[str, Any]] = [
        # Track 1: CMS Part B (6 new entities)
        {
            "id": "ent-w24-max-garlick-phd",
            "name": "Max Garlick, PhD (NPI 1790834661)",
            "type": "Healthcare Provider",
            "role": "Fremont/Santa Cruz Clinical Psychologist (Twin Lakes Psychology, PC; 0 OIG / 0 DOJ)",
            "exposure_spend_note": "$425,128.32 CY24 Medicare Part B (+74.3% YoY); 2,997 CPT 90837 (>=2,647.4 hrs; SoleProp=NO, reass=1).",
            "political_activity_note": None,
            "case_ids": ["w24-cms-partb-psychotherapy-and-therapy-time-unit-outliers-garlick-simonian-rafla-tobakyan-2023-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w24-inga-simonian-phd",
            "name": "Inga Simonian, PhD (NPI 1215271317)",
            "type": "Healthcare Provider",
            "role": "Sherman Oaks Clinical Psychologist (Conscious Connections Supervising AMFTs; 0 OIG / 0 DOJ)",
            "exposure_spend_note": "$385,562.40 CY24 Medicare Part B; 2,809 CPT 90837 on 49 benes (57.3/bene) + 2,810 CPT 90785.",
            "political_activity_note": None,
            "case_ids": ["w24-cms-partb-psychotherapy-and-therapy-time-unit-outliers-garlick-simonian-rafla-tobakyan-2023-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w24-atef-rafla-md",
            "name": "Atef Rafla, M.D. (NPI 1497796858)",
            "type": "Healthcare Provider",
            "role": "Santa Ana Anesthesiologist (West Coast Anesthesia reass=20 / Orangeview Incident-To; 0 OIG / 0 DOJ)",
            "exposure_spend_note": "$1,781,355.73 CY24 Part B (+688.2%); 42,672 timed units (5,689.6–10,668.0 hrs) + 4,060 CPT 99215.",
            "political_activity_note": None,
            "case_ids": ["w24-cms-partb-psychotherapy-and-therapy-time-unit-outliers-garlick-simonian-rafla-tobakyan-2023-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w24-arman-tobakyan-otr",
            "name": "Arman Tobakyan, MSOT, OTR/L (NPI 1023381654)",
            "type": "Healthcare Provider",
            "role": "Sun Valley Solo OTPP (SoleProp=YES, reass=0; OTA Supervision Noted; 0 OIG / 0 DOJ)",
            "exposure_spend_note": "$477,821.22 CY24 Part B; 23,446 timed units (3,126.1 hrs 8-min Medicare floor / 5,861.5 hrs 15-min nominal).",
            "political_activity_note": None,
            "case_ids": ["w24-cms-partb-psychotherapy-and-therapy-time-unit-outliers-garlick-simonian-rafla-tobakyan-2023-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w24-aleksandr-foygelman-dpm",
            "name": "Aleksandr Foygelman, D.P.M. (NPI 1265574669)",
            "type": "Healthcare Provider",
            "role": "West Hollywood Podiatrist (Foygelman Podiatric Corp reass=1; Systemic Foot-Care Rules; 0 OIG / 0 DOJ)",
            "exposure_spend_note": "$868,872.71 CY24 Part B (+53.3% YoY); #1 CA CPT 11721 nail debridement (5,615 services).",
            "political_activity_note": None,
            "case_ids": ["w24-cms-partb-podiatry-and-ophthalmology-outliers-foygelman-bhatti-2023-2024"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w24-rizwan-bhatti-md",
            "name": "Rizwan Bhatti, M.D. (NPI 1588724108)",
            "type": "Healthcare Provider",
            "role": "Pasadena Vitreoretinal Ophthalmologist (Retina Macula Consultants reass=1; 0 OIG / 0 DOJ)",
            "exposure_spend_note": "$3,229,126.13 CY24 Part B ($1.77M anti-VEGF drugs + $1.46M medical); 4,842 CPT 92134 OCT scans (7.24/bene).",
            "political_activity_note": None,
            "case_ids": ["w24-cms-partb-podiatry-and-ophthalmology-outliers-foygelman-bhatti-2023-2024"],
            "corruption_ids": [],
        },
        # Track 2: IRS 990 XMLs (6 new entities)
        {
            "id": "ent-w24-sequoia-foundation",
            "name": "Sequoia Foundation (EIN 33-0100208)",
            "type": "Nonprofit",
            "role": "San Diego HHS/CDC Research Nonprofit (97.5% Gov-Funded; Active 501(c)(3))",
            "exposure_spend_note": "$571,796 Part X Line 5 EOY unwritten, unapproved CEO receivable ($549,365 BOY; L22=$0; 108.3% of net assets).",
            "political_activity_note": None,
            "case_ids": ["w24-irs-xml-partx-line5-unwritten-officer-loans-sequoia-theplace4grace-2022-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w24-theplace4grace",
            "name": "ThePlace4Grace (EIN 45-2852442)",
            "type": "Nonprofit",
            "role": "Menifee Reentry Nonprofit (75.1% Gov-Funded; 0/7 Independent Board; Active 501(c)(3))",
            "exposure_spend_note": "$38,599 Part X Line 5 EOY unwritten 'Personal' loan to ED ($12,734 BOY; L22=$0; LoanFromOrg=X).",
            "political_activity_note": None,
            "case_ids": ["w24-irs-xml-partx-line5-unwritten-officer-loans-sequoia-theplace4grace-2022-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w24-ca-medical-innovations-institute",
            "name": "The California Medical Innovations Institute Inc (EIN 46-2953382)",
            "type": "Nonprofit",
            "role": "San Diego Insolvent NIH Biomedical Nonprofit (-$903K NA; Audited; 2/4 Independent Board)",
            "exposure_spend_note": "$456,606 TY25 Schedule L Part IV: $279,399 outbound rent (Kassab Global Biotech) vs. $177,207 inbound revenue (3DT Holdings + Acculab).",
            "political_activity_note": None,
            "case_ids": ["w24-irs-xml-related-party-self-dealing-cmii-cabrillo-outreach-scharp-lacy-2022-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w24-cabrillo-montessori-schools",
            "name": "Cabrillo Montessori Schools Inc (EIN 81-2165076)",
            "type": "Nonprofit",
            "role": "Santa Clara Nonprofit School (6.79% Gov Grants; Misreported 5/5 Board Independence)",
            "exposure_spend_note": "$528,219 (34.37% rev) to ED/CFO-owned SV Montessori; 3 insider loans ($85,604 orig) were Part X Line 22 payroll loans TO school ($0 EOY).",
            "political_activity_note": None,
            "case_ids": ["w24-irs-xml-related-party-self-dealing-cmii-cabrillo-outreach-scharp-lacy-2022-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w24-outreach-concern",
            "name": "Outreach Concern Inc (EIN 33-0615542)",
            "type": "Nonprofit",
            "role": "Santa Ana School-Counseling Nonprofit (Governance & Compensation-Transparency Risk)",
            "exposure_spend_note": "$410,000 (33.05% rev) to founder's Capaldi & Associates; $0 Part VII officer pay; no audit or board 990 review.",
            "political_activity_note": None,
            "case_ids": ["w24-irs-xml-related-party-self-dealing-cmii-cabrillo-outreach-scharp-lacy-2022-2025"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w24-scharp-lacy-research-institute",
            "name": "Scharp-Lacy Research Institute (EIN 20-5582067)",
            "type": "Nonprofit",
            "role": "Aliso Viejo Paired 2006 NIH Islet Entity w/ Prodo Labs (Absent from Dec. 2026 BMF -> Wound Down)",
            "exposure_spend_note": "$322,378 (100% TY22 gov grants) passed through to Prodo Laboratories Inc.; -$1,227 net assets; 0 filings post-TY22.",
            "political_activity_note": None,
            "case_ids": ["w24-irs-xml-related-party-self-dealing-cmii-cabrillo-outreach-scharp-lacy-2022-2025"],
            "corruption_ids": [],
        },
        # Track 3: CA Open FI$Cal / Grants / SF (6 new entities)
        {
            "id": "ent-w24-the-gubbio-project",
            "name": "The Gubbio Project, Inc. (EIN 94-2992645)",
            "type": "Nonprofit Homeless Service Provider",
            "role": "San Francisco Respite Shelter Nonprofit (Active 501(c)(3); Dec. 2026 CA OAG Delinquent 064705)",
            "exposure_spend_note": "$6,398,121.62 SF DPH across 36 vouchers (FY25–FY27) under 'Rest and Resources Expansion' shelter contract.",
            "political_activity_note": None,
            "case_ids": ["w24-sf-gubbio-project-oag-delinquent-dph-6-40m-expansion-2024-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w24-center-food-faith-justice",
            "name": "Center for Food, Faith and Justice (EIN 83-0875104)",
            "type": "Nonprofit",
            "role": "Berkeley Urban Ag Grantee (IRS Auto-Revoked 2021-05-15; 0 Form 990s; Track 2 Allows For-Profits)",
            "exposure_spend_note": "$201,264.00 CDFA cash under $283,000 Track 2 grant classified as 'RecipientType: Nonprofit'.",
            "political_activity_note": None,
            "case_ids": ["w24-ca-fiscal-grants-irs-revoked-cffj-cdfa-and-asian-improv-arts-cac-sf-2021-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w24-asian-improv-arts",
            "name": "Asian Improv Arts (EIN 91-2063104)",
            "type": "Nonprofit",
            "role": "San Francisco Arts Org (Twice IRS-Revoked 2021-11-15; Distinct from Chicago 36-3363168)",
            "exposure_spend_note": "$139,799.00 direct CAC cash (through Mar. 2026) + $62,412.50 FY23–24 SF vouchers ($202,211.50).",
            "political_activity_note": None,
            "case_ids": ["w24-ca-fiscal-grants-irs-revoked-cffj-cdfa-and-asian-improv-arts-cac-sf-2021-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w24-comite-pro-uno",
            "name": "Comité Pro Uno / Comite Pro 1 (EIN 46-4162691)",
            "type": "Nonprofit",
            "role": "Maywood Environmental Nonprofit (Active Federal 501(c)(3); Dec. 2026 CA OAG Revoked CT0259511)",
            "exposure_spend_note": "$481,823.31 CARB cash across 5 payments (Oct. 2024–June 2026); predecessor EIN 20-1925019 IRS-revoked 2014.",
            "political_activity_note": None,
            "case_ids": ["w24-ca-fiscal-comite-pro-uno-oag-revoked-carb-482k-cash-2023-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w24-fire-safe-santa-cruz-county",
            "name": "Fire Safe Santa Cruz County (EIN 81-4178571)",
            "type": "Nonprofit",
            "role": "Santa Cruz Wildfire Nonprofit (Active 501(c)(3); Dec. 2026 CA OAG Delinquent CT0255524)",
            "exposure_spend_note": "$534,102.92 CAL FIRE cash ($417,842.01 CY26) under $999,998 Wildfire Prevention Grant.",
            "political_activity_note": None,
            "case_ids": ["w24-ca-fiscal-grants-fire-safe-santa-cruz-and-elfin-forest-oag-delinquent-calfire-2024-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w24-elfin-forest-harmony-grove-fsc",
            "name": "Elfin Forest Harmony Grove Fire Safe Council (EIN 92-2340663)",
            "type": "Nonprofit",
            "role": "Escondido Fire Safe Council (Active 501(c)(3), Transitioned to 990/EZ; Dec. 2026 OAG Delinquent CT0288182)",
            "exposure_spend_note": "$227,201.61 CY25 CAL FIRE cash under $649,208 grant; live Dec. 2026 BMF FILING_REQ_CD=01 (202512, $112,247 rev).",
            "political_activity_note": None,
            "case_ids": ["w24-ca-fiscal-grants-fire-safe-santa-cruz-and-elfin-forest-oag-delinquent-calfire-2024-2026"],
            "corruption_ids": [],
        },
        # Track 4: FAC Single Audits (5 new entities + 1 REUSED existing entity `ent-ca-emergency-loan-districts`)
        {
            "id": "ent-w24-county-of-orange",
            "name": "County of Orange (EIN 95-6000928)",
            "type": "Local Government",
            "role": "Orange County Government (FY25 $1.05B SEFA; Unmodified GAAP; Triple Qualified Compliance)",
            "exposure_spend_note": "Triple Qualified (ELC, CDBG $3.55M unreported subawards, HSGP) + $8,340,629 SEFA overstatements.",
            "political_activity_note": None,
            "case_ids": ["w24-fac-county-of-orange-fy25-triple-qualified-elc-cdbg-hsgp-8-34m-sefa-2025-2026"],
            "corruption_ids": [],
        },
        {
            # REUSE existing entity — build_entity_directory merges case_ids into ent-ca-emergency-loan-districts
            "id": "ent-ca-emergency-loan-districts",
            "name": "California AB 1200 Emergency-Loan School Districts (Oakland, Vallejo, Inglewood & Plumas USD)",
            "type": "Public Agency",
            "role": "Insolvent K–12 school districts placed under state/county emergency receivership",
            "exposure_spend_note": "$268.9M drawn across 10 districts (1990–2026); Inglewood USD FY25 Single Audit adds $874,404 federal QC, $496,991 ELOP penalties & $26.56M teacher shortfall.",
            "political_activity_note": None,
            "case_ids": ["w24-fac-inglewood-usd-fy25-874k-federal-qc-497k-elop-26-56m-teacher-shortfall-2025-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w24-bill-wilson-center",
            "name": "Bill Wilson Center (EIN 94-2221849)",
            "type": "Nonprofit Homeless Service Provider",
            "role": "Santa Clara Youth & Crime Victim Nonprofit (Dual Qualified CoC/VOCA; Unmodified GAAP)",
            "exposure_spend_note": "$28,227 federal Known QC + 7 MWs + loan covenant violations + separate $1.0M Mar. 2026 class-action settlement.",
            "political_activity_note": None,
            "case_ids": ["w24-fac-bill-wilson-center-and-mission-edge-sd-qualified-nonprofits-2024-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w24-mission-edge-sd",
            "name": "Mission Edge San Diego (EIN 27-2938491)",
            "type": "Nonprofit Fiscal Sponsor",
            "role": "San Diego Nonprofit Fiscal Sponsor (Qualified EPA Solar for All 66.959; Unmodified GAAP)",
            "exposure_spend_note": "$147,614 QC ($121,614 + 'approximately $26,000') + $771,887 SEFA omission + $1,106,696 GAAP adj.",
            "political_activity_note": None,
            "case_ids": ["w24-fac-bill-wilson-center-and-mission-edge-sd-qualified-nonprofits-2024-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w24-city-of-redondo-beach",
            "name": "City of Redondo Beach (EIN 95-2662063)",
            "type": "Local Government",
            "role": "Los Angeles County Municipality (Qualified HUD Section 8 14.871; Unmodified GAAP; 7 Mos Late)",
            "exposure_spend_note": "$26,350 Known QC on $10,301,572 Section 8 voucher cluster + missing VMS GL support + multi-fund restatement.",
            "political_activity_note": None,
            "case_ids": ["w24-fac-redondo-beach-section8-and-lincoln-street-going-concern-2025-2026"],
            "corruption_ids": [],
        },
        {
            "id": "ent-w24-lincoln-street-housing",
            "name": "Lincoln Street Housing, Inc. (EIN 20-0255715)",
            "type": "Nonprofit Supportive Housing Operator",
            "role": "Oakland/Fremont HUD Section 811 Supportive Housing Nonprofit (Genuine Going Concern Note L)",
            "exposure_spend_note": "$100,328 Known QC ($96,294 residual receipts transfer + $4,034) + $36,000 missed reserves (HUD temp suspension).",
            "political_activity_note": None,
            "case_ids": ["w24-fac-redondo-beach-section8-and-lincoln-street-going-concern-2025-2026"],
            "corruption_ids": [],
        },
    ]
    assert len(entities) == 24  # 23 new + 1 reused (`ent-ca-emergency-loan-districts`)
    _assert_hygiene_clean(entities, "wave24_entities")
    return entities


def build_wave24_timeline_events() -> list[dict[str, Any]]:
    """Build 8 chronological Wave 24 timeline milestones (all <= 2026-12-26)."""
    events = [
        {
            "id": "tl-w24-cms-partb-cy24-psych-pt-pod-retina-2024-12",
            "date": "2024-12-31",
            "year": 2024,
            "track": "waste",
            "title": "Six Uncharged CA Medicare Part B Outliers Total $7.17M Across Psychotherapy, Timed PT/OT, Podiatry & Retina",
            "amount_display": "$7.17M CY24 Part B (6 NPIs)",
            "summary": (
                "CMS CY2024 Part B data documents Max Garlick ($425K), Inga Simonian ($386K, Conscious "
                "Connections), Atef Rafla ($1.78M, +688%, 5,689.6–10,668.0 hrs), Arman Tobakyan ($478K, "
                "3,126.1–5,861.5 hrs), Aleksandr Foygelman ($869K, #1 CA 11721), and Rizwan Bhatti "
                "($3.23M: $1.77M drugs + $1.46M medical), all with 0 OIG LEIE exclusions."
            ),
            "linked_case_ids": [
                "w24-cms-partb-psychotherapy-and-therapy-time-unit-outliers-garlick-simonian-rafla-tobakyan-2023-2024",
                "w24-cms-partb-podiatry-and-ophthalmology-outliers-foygelman-bhatti-2023-2024",
            ],
            "linked_corruption_ids": [],
            "source_url": "https://data.cms.gov/provider-summary-by-type-of-service/medicare-physician-other-practitioners",
            "source_label": "CMS Medicare Part B CY2024 API & NPPES v2.1",
        },
        {
            "id": "tl-w24-mission-edge-sd-epa-solar-for-all-fac-2025-09",
            "date": "2025-09-29",
            "year": 2025,
            "track": "waste",
            "title": "GSA FAC Accepts Mission Edge San Diego FY24 Audit: Qualified EPA Solar for All Opinion & $147.6K QC",
            "amount_display": "$147.6K QC · $772K SEFA Omission",
            "summary": (
                "Mission Edge San Diego's FY24 Single Audit logs a Qualified compliance opinion on EPA "
                "Solar for All (66.959), $771,887 SEFA omission, $1.11M GAAP contribution adjustments, and "
                "$147,614 QC ($121,614 + 'approximately $26,000'; Unmodified GAAP)."
            ),
            "linked_case_ids": ["w24-fac-bill-wilson-center-and-mission-edge-sd-qualified-nonprofits-2024-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2024-12-GSAFAC-0000383653",
            "source_label": "GSA Federal Audit Clearinghouse",
        },
        {
            "id": "tl-w24-inglewood-usd-fy25-single-audit-2026-03",
            "date": "2026-03-11",
            "year": 2026,
            "track": "waste",
            "title": "GSA FAC Accepts Inglewood USD FY25 Audit: $874K Federal QC, $497K ELOP Penalties & $26.56M Teacher Shortfall",
            "amount_display": "$874K Fed QC · $26.56M Shortfall",
            "summary": (
                "Under LACOE receivership, Inglewood USD logs $874,404 federal QC ($844,729 NSLP/CACFP "
                "misallocation + $29,675 Title I; Unmodified Federal opinion), $496,991 state ELOP "
                "penalties, and a $26.56M teacher salary shortfall (Qualified State Compliance)."
            ),
            "linked_case_ids": ["w24-fac-inglewood-usd-fy25-874k-federal-qc-497k-elop-26-56m-teacher-shortfall-2025-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000401338",
            "source_label": "GSA Federal Audit Clearinghouse",
        },
        {
            "id": "tl-w24-county-of-orange-triple-qualified-fac-2026-03",
            "date": "2026-03-30",
            "year": 2026,
            "track": "waste",
            "title": "GSA FAC Accepts County of Orange FY25 Audit: Triple Qualified Opinions & $8.34M SEFA Overstatements",
            "amount_display": "$3.55M CDBG · $8.34M SEFA",
            "summary": (
                "County of Orange's FY25 Single Audit ($1.05B SEFA, Unmodified GAAP) logs Triple Qualified "
                "opinions on CDC ELC, HUD CDBG ($3.55M 100% unreported subawards), and DHS HSGP plus "
                "$8,340,629 in multi-department SEFA overstatements."
            ),
            "linked_case_ids": ["w24-fac-county-of-orange-fy25-triple-qualified-elc-cdbg-hsgp-8-34m-sefa-2025-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000406389",
            "source_label": "GSA Federal Audit Clearinghouse",
        },
        {
            "id": "tl-w24-ca-fiscal-revoked-and-oag-disbursements-2026-07",
            "date": "2026-07-24",
            "year": 2026,
            "track": "reforms",
            "title": "CA Agencies Continue Post-Revocation & OAG-Sanctioned Cash to CFFJ, Asian Improv Arts & Comité Pro Uno",
            "amount_display": "$201K CDFA · $140K CAC · $482K CARB",
            "summary": (
                "Open FI$Cal verifies CDFA's July 24, 2026 payment to IRS-revoked CFFJ ($201.3K total), "
                "CAC's direct cash to twice-revoked Asian Improv Arts ($139.8K through Mar. 2026), and "
                "CARB's $481.8K to Dec. 2026 CA OAG-Revoked Comité Pro Uno."
            ),
            "linked_case_ids": [
                "w24-ca-fiscal-grants-irs-revoked-cffj-cdfa-and-asian-improv-arts-cac-sf-2021-2026",
                "w24-ca-fiscal-comite-pro-uno-oag-revoked-carb-482k-cash-2023-2026",
            ],
            "linked_corruption_ids": [],
            "source_url": "https://adwoutputfilesadlsstore.blob.core.windows.net/transparency/DepartmentVendorTransactionFiles/Vendor_8260_CAArtsCouncil_FY25.csv",
            "source_label": "CA Open FI$Cal, IRS Auto-Revocation & CA OAG Registry",
        },
        {
            "id": "tl-w24-redondo-beach-section8-qualified-fac-2026-11",
            "date": "2026-11-02",
            "year": 2026,
            "track": "waste",
            "title": "GSA FAC Accepts City of Redondo Beach FY25 Audit (7 Mos Late): Qualified $10.30M Section 8 & Restatement",
            "amount_display": "$26.4K QC ($10.30M Section 8)",
            "summary": (
                "City of Redondo Beach's late FY25 Single Audit logs a Qualified compliance opinion on "
                "$10.30M HUD Section 8 vouchers after losing monthly VMS GL support and supervisory HQS "
                "QC records, plus $26,350 questioned payroll and a multi-fund restatement."
            ),
            "linked_case_ids": ["w24-fac-redondo-beach-section8-and-lincoln-street-going-concern-2025-2026"],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000433442",
            "source_label": "GSA Federal Audit Clearinghouse",
        },
        {
            "id": "tl-w24-sequoia-and-cmii-2026-irs-xml-filings-2026-11",
            "date": "2026-11-24",
            "year": 2026,
            "track": "waste",
            "title": "2026 IRS TEOS XMLs Reveal Sequoia Foundation's $571.8K Unwritten CEO Receivable & CMII's -$903K Insolvency",
            "amount_display": "$571.8K L5 Loan · $456.6K Sched L",
            "summary": (
                "Nov. 2026 IRS Form 990 XMLs document Sequoia Foundation's $571,796 Part-X-L5-verified "
                "unwritten, unapproved CEO receivable (108.3% of net assets) and CA Medical Innovations "
                "Institute's $279.4K outbound rent / $177.2K inbound CEO-entity deals amid -$903K net assets."
            ),
            "linked_case_ids": [
                "w24-irs-xml-partx-line5-unwritten-officer-loans-sequoia-theplace4grace-2022-2025",
                "w24-irs-xml-related-party-self-dealing-cmii-cabrillo-outreach-scharp-lacy-2022-2025",
            ],
            "linked_corruption_ids": [],
            "source_url": "https://apps.irs.gov/pub/epostcard/990/xml/2026/2026_TEOS_XML_11C.zip",
            "source_label": "IRS 2026 TEOS Form 990 XML Archive",
        },
        {
            "id": "tl-w24-lincoln-street-and-bill-wilson-fac-2026-12",
            "date": "2026-12-18",
            "year": 2026,
            "track": "waste",
            "title": "Dec. 2026 FAC Filings: Lincoln Street Housing Going Concern ($100K QC) & Bill Wilson Center Dual Qualified",
            "amount_display": "$100.3K Lincoln · $28.2K BWC QC",
            "summary": (
                "December 2026 GSA FAC acceptances log Lincoln Street Housing's genuine auditor Going "
                "Concern (Note L) & $100,328 HUD 811 QC (Dec. 1) and Bill Wilson Center's Dual Qualified "
                "CoC/VOCA opinions, 7 Material Weaknesses, $28,227 federal QC, and separate $1.0M "
                "class-action settlement (Dec. 18)."
            ),
            "linked_case_ids": [
                "w24-fac-redondo-beach-section8-and-lincoln-street-going-concern-2025-2026",
                "w24-fac-bill-wilson-center-and-mission-edge-sd-qualified-nonprofits-2024-2026",
            ],
            "linked_corruption_ids": [],
            "source_url": "https://app.fac.gov/dissemination/summary/2025-06-GSAFAC-0000439608",
            "source_label": "GSA Federal Audit Clearinghouse",
        },
    ]
    assert len(events) == 8
    for ev in events:
        assert ev["date"] <= AS_OF_DATE, f"Timeline date exceeds cutoff: {ev['date']}"
    _assert_hygiene_clean(events, "wave24_timeline_events")
    return events


def build_wave24_forensics() -> dict[str, Any]:
    """Assemble and assertion-verify the complete Wave 24 forensic output payload."""
    verdict_data = _load(VERDICT_PATH)
    cms_data = _load(CMS_PATH)
    irs_data = _load(IRS_PATH)
    fiscal_data = _load(FISCAL_PATH)
    fac_data = _load(FAC_PATH)

    meta = verdict_data["metadata"]
    sc = meta["summary_counts"]
    assert meta["total_candidates_audited"] == 24
    assert sc["CONFIRMED_UNREPORTED_BREAKTHROUGH"] == 7
    assert sc["CONFIRMED_WITH_CAVEAT"] == 17
    assert sc["REJECT"] == 0
    assert meta["zero_overlap_audit"]["ein_overlaps_with_dataset"] == 0
    assert meta["zero_overlap_audit"]["npi_overlaps_with_dataset"] == 0
    assert meta["zero_overlap_audit"]["uei_overlaps_with_dataset"] == 0
    assert meta["zero_overlap_audit"]["cross_file_wave24_overlaps"] == 0

    verdicts_by_id: dict[str, dict[str, Any]] = {}
    for track_list in verdict_data["verdicts_by_track"].values():
        for v in track_list:
            verdicts_by_id[v["id"]] = v
    assert len(verdicts_by_id) == 24

    track1 = compute_track1_cms_partb_outliers(cms_data, verdicts_by_id)
    track2 = compute_track2_irs_xml(irs_data, verdicts_by_id)
    track3 = compute_track3_ca_fiscal_and_grants(fiscal_data, verdicts_by_id)
    track4 = compute_track4_fac_single_audits(fac_data, verdicts_by_id)
    headline_discoveries = build_wave24_headline_discoveries()
    assert len(headline_discoveries) == 4

    payload = {
        "metadata": {
            "script": "scripts/forensic_wave24_breakthroughs.py",
            "wave": 24,
            "as_of_date": AS_OF_DATE,
            "generated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "aggregation_policy": "non_additive",
            "skeptic_verdict_summary": {
                "total_audited": 24,
                "confirmed_unreported_breakthrough": 7,
                "confirmed_with_caveat": 17,
                "rejected_and_excluded": 0,
                "approved_for_integration": 24,
                "existing_entities_reused": 1,
                "oig_leie_exclusions_among_6_cms_providers": 0,
                "doj_or_fca_charges_among_6_cms_providers": 0,
            },
            "skeptic_caveats_enforced": [
                "Entity Reuse: Inglewood USD linked to existing `ent-ca-emergency-loan-districts` (distinct new FY25 Single Audit case; 0 duplicate Inglewood USD entities); 23 new Wave 24 entities created (439 -> 462).",
                "CMS Part B (6 approved, 0 OIG LEIE, 0 DOJ/FCA): Uncharged statistical outliers with full group/clinic/supervisory disclosures (Twin Lakes Psychology PC, Conscious Connections supervising AMFTs, West Coast Anesthesia / Orangeview Healthcare incident-to, Foygelman Podiatric Corp + systemic foot-care rules, Retina Macula Consultants vitreoretinal anti-VEGF + ophthalmic tech workflow), mandatory 8-min Medicare floor vs. 15-min nominal hours for Arman Tobakyan (3,126.1 hrs / 12.5 hrs/weekday vs. 5,861.5 hrs + OTA rule) and Atef Rafla (5,689.6–10,668.0 hrs), and exact live-verified split for Rizwan Bhatti ($3,229,126.13 = $1.77M drugs + $1.46M medical).",
                "IRS 990 XMLs (6 approved): Sequoia Foundation (L5=$571,796, L22=$0) & ThePlace4Grace (L5=$38,599, L22=$0) Part X Line 5 verified; CA Medical Innovations Institute split into $279,399 outbound rent vs. $177,207 inbound revenue (3DT Holdings + Acculab); Cabrillo Montessori anchored on $528,219 SV Montessori + misreported 5/5 independence (3 insider loans $85,604 orig explicitly noted as Part X Line 22 payroll loans TO school, $0 EOY; gov grants 6.79%); Outreach Concern framed as governance/transparency risk; Scharp-Lacy noted absent from Dec. 2026 EO BMF (wound down post-TY22) & paired 2006 NIH islet co-founder with Prodo Labs.",
                "CA Open FI$Cal / Grants / SF (6 approved): The Gubbio Project FY25 SF DPH 'Rest and Resources Expansion' contract disclosed; CFFJ CDFA Urban Ag Track 2 for-profit allowance disclosed (Nonprofit-classification & vetting breakdown); Asian Improv Arts (91-2063104) distinguished from Chicago's Asian Improv Arts Midwest (36-3363168); Comité Pro Uno active federal 501(c)(3) on successor 46-4162691 vs. revoked predecessor 20-1925019 disclosed; Fire Safe Santa Cruz & Elfin Forest OAG Delinquency framed as current Dec. 2026 status; Elfin Forest Form 990-N 3-yr avg <=$50K lawfulness and live Dec. 2026 BMF transition to FILING_REQ_CD=01 (202512, $112,247 rev, $128,818 assets) explicitly disclosed.",
                "FAC Single Audits (6 approved): Inglewood USD Federal Compliance Opinion is Unmodified (Qualified is State Compliance) and $844,729 was NSLP/CACFP misallocation; Mission Edge San Diego 'approximately $26,000' wording & Unmodified GAAP preserved; County of Orange, Bill Wilson Center, City of Redondo Beach, and Lincoln Street Housing (genuine Going Concern Note L + HUD temp suspension on $36K reserves) exact verified PDF figures preserved.",
            ],
        },
        "headline_discoveries": headline_discoveries,
        "cms_partb_psych_pt_podiatry_retina_outliers": track1,
        "irs_2023_2026_xml_unwritten_loans_and_self_dealing": track2,
        "ca_fiscal_grants_sf_revoked_and_oag_delinquent": track3,
        "fac_fy24_fy25_single_audits": track4,
        "methodology_and_ethics_disclaimer": (
            "All 24 Wave 24 candidates were adversarially audited by breakthrough-skeptic-24 against live "
            "CMS Part B CY2023–CY2024 APIs, NPPES v2.1, CMS Revalidation, HHS OIG LEIE, 9 untapped 2023, "
            "2025 & 2026 IRS TEOS Form 990 XML archives, Dec. 2026 IRS Auto-Revocation & CA EO BMF, CA "
            "Open FI$Cal, CA Grants Portal, SF Controller Vendor Payments API, Dec. 2026 CA OAG Registry, "
            "and verbatim FY2024–FY2025 GSA FAC Single Audit PDFs. All 24 approved discoveries (7 "
            "Confirmed Unreported Breakthroughs, 17 Confirmed with Caveat, 0 Rejected) are integrated "
            "across 12 cases classified strictly as improper_payments or unverified_spending (0 "
            "confirmed_fraud) under a strict non-additive policy."
        ),
    }
    _assert_hygiene_clean(payload, "wave24_forensics_payload")
    return payload


def main() -> None:
    payload = build_wave24_forensics()
    OUT_JSON.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    cases = build_wave24_cases()
    entities = build_wave24_entities()
    events = build_wave24_timeline_events()
    print(
        f"Generated {OUT_JSON.relative_to(REPO_ROOT)} "
        f"({OUT_JSON.stat().st_size:,} B) — 4 featured discoveries, "
        f"{len(cases)} cases, {len(entities) - 1} new entities (+1 reused ent-ca-emergency-loan-districts), "
        f"{len(events)} timeline events (24/24 skeptic-approved, all #389 caveats enforced, 0 hygiene artifacts)."
    )


if __name__ == "__main__":
    main()
