# Dossier 21: California SDI Fraud, Subsidized Child Care, Foster Care (STRTPs & DCFS), State Hospitals (DSH/CCHCS) & Nutrition (WIC/SNAP) Audits (2000–2026)

**As-of Date:** December 23, 2026  
**Author Agent:** `county-welfare-hunter`  
**Scope:** Five deduplicated California public-benefit, health-facility, and child-welfare accountability cases (`new_cases[5]`) plus two verified public-employee insider benefit-fraud convictions (`new_corruption_cases[2]`), strictly separated from existing EDD UI, CalFresh EBT skimming/PER, and CDCR prison-cost entries in `src/data/audit-dataset.json`.

---

## Executive Summary

| Case ID | Program / Agency | Taxonomy | Verified Exposure / Scope | Era |
| --- | --- | --- | --- | --- |
| `edd-sdi-doctor-impersonation-fraud-wave` | EDD State Disability Insurance (SDI) | `estimated_fraud` | **$60.0M–$111.0M** DOJ-documented SDI schemes; **345,000 claims & 27,000 provider accounts frozen** (98% fraudulent; total paid loss undisclosed by EDD) | 2018–2026 |
| `ca-subsidized-child-care-fraud-oversight` | CDSS / CDE / Local APPs (CDA, YMCA, 4Cs) | `improper_payments` | **$10.0M+** alleged San Diego "ghost" home-daycare subsidy schemes (12 charged Sept. 2026, pending); **81%** of 4Cs reviewed admin costs unsupported (CSA 2017-116) | 2018–2026 |
| `ca-foster-care-strtp-dcfs-contracting-audits` | CDSS, LA County DCFS & Alameda County DCFS | `unverified_spending` | **$11.0M+** LA County foster nonprofit questioned costs (~10% recovered) to **$116.0M** projected 5-yr CDSS FFA savings (CSA 2015-502); chronic STRTP & DCFS oversight lapses | 2018–2026 |
| `ca-dsh-cchcs-registry-staffing-ist-waitlist` | DSH, CCHCS (CDCR) & DDS | `cost_overruns` | **$239.0M** contract-registry staffing spend & **$592.0M** unspent vacancy savings across 3 facilities (CSA 2024-114); **$175M+/yr** ongoing DSH IST solutions | 2018–2026 |
| `ca-wic-snap-retailer-nutrition-fraud` | CDPH WIC, USDA FNS & USDA OIG | `confirmed_fraud` | **$5.17M+** Fresno bakery SNAP trafficking restitution (convicted Jan. 2026) + **$90.0M+** first-year WIC overcharging savings after 2012 USDA moratorium | 2018–2026 |

---

## 1. EDD State Disability Insurance (SDI) Doctor-Impersonation & Sham-Clinic Fraud Wave (2019–2024)

- **Key Findings:** After federal pandemic unemployment programs expired, identity-theft rings shifted to California's employee-payroll-funded SDI trust fund (~$150M/week in legitimate payouts). Exploiting publicly available California Medical Board names and license numbers, fraudsters registered bogus medical-provider accounts on SDI Online. In January 2022, EDD froze **345,000 suspicious SDI claims** linked to **27,000 medical-provider accounts**; on January 27, 2022 ([EDD News Release 22-04](https://edd.ca.gov/en/about_edd/archived-news-releases-2022/news-22-04/)), EDD confirmed only **485 providers** verified their identities—indicating **~98% of the 27,000 flagged provider accounts were likely fraudulent**. EDD stated it could not quantify total pre-freeze payouts.
- **DOJ Criminal Cases:**
  - *U.S. v. Sohail Mamdani* ([USAO-EDCA, Oct. 27, 2022](https://www.justice.gov/usao-edca/pr/merced-county-doctor-indicted-multimillion-dollar-disability-insurance-fraud-scheme)): Los Banos clinic physician indicted on mail fraud and money laundering charges alleging >6,000 fraudulent SDI claims (Feb. 2020–Mar. 2022) causing **$53M+ actual** and up to **$99M intended** losses *(pending indictment; defendant presumed innocent unless proven guilty)*.
  - *U.S. v. Nguyen* ([USAO-NDCA, July 2, 2020](https://www.justice.gov/usao-ndca/pr/bay-area-resident-sentenced-two-years-prison-conspiring-commit-mail-fraud-connection)): Sentenced to 2 years in federal prison for paying a physician to sign fraudulent SDI certifications (**$3.5M–$9.5M** estimated loss).
  - *U.S. v. Letts* ([USAO-CDCA, Apr. 29, 2016](https://www.justice.gov/usao-cdca/pr/couple-sentenced-years-prison-scheme-used-stolen-identities-steal-over-900000)): Couple sentenced for 127 forged-doctor SDI claims (**$900K+** actual / $1.5M intended loss).
- **Root-Cause Audit:** [CA State Auditor Report 2020-502](https://information.auditor.ca.gov/reports/2020-502/index.html) (Nov. 19, 2020) documented that EDD continued mailing full Social Security numbers on **38 million** UI/DI documents (Mar.–Oct. 2020) despite a prior 2019 audit warning.
- **Agency Response & Reforms:** EDD mandated ID.me identity verification for medical providers certifying SDI Online claims beginning January 2022 and folded SDI upgrades into the $1.26B EDDNext modernization portfolio, though EDD remained on the State Auditor High-Risk List through December 2025.

---

## 2. California Subsidized Child Care & Preschool Provider Fraud Charges, Administrative Misuse & CCDF Oversight (2017–2026)

- **Key Findings:**
  - **San Diego $10M+ Home-Daycare Takedown (Pending):** On September 15, 2026, [DOJ OPA](https://www.justice.gov/opa/pr/twelve-individuals-charged-10m-home-daycare-fraud-schemes) and [USAO-SDCA](https://www.justice.gov/usao-sdca/pr/twelve-people-charged-10-million-home-daycare-fraud-schemes) arrested and charged 12 individuals in 12 separate federal complaints alleging more than **$10 million** in "ghost" home-daycare subsidy fraud (**$538K–$1.2M** per defendant) via falsified monthly attendance sheets submitted under penalty of perjury to Child Development Associates (CDA) and the YMCA—including claims billed while a provider was outside the United States *(all 12 defendants are presumed innocent unless proven guilty)*.
  - **CSA 2017-116 (4Cs of Santa Clara County):** [CA State Auditor Report 2017-116](https://information.auditor.ca.gov/pdfs/factsheets/2017-116.pdf) (Apr. 5, 2018) found 4Cs could not justify **81%** of reviewed administrative costs (missing records or discrepancies), charged unallowable expenses on nearly one-third of 69 travel items (including union-negotiation legal fees and personal amenities), and previously posted a **13%** APP error rate—concluding CDE's annual audits did not review administrative costs.
  - **2026 Federal CCDF Freeze Litigation:** In January 2026, HHS attempted to freeze ~$5B in California CCDF, TANF, and SSBG funds ($10B across five states) over broad fraud allegations; on February 6, 2026, U.S. District Judge Vernon Broderick granted a preliminary injunction blocking the freeze ([CA OAG Press Release](https://oag.ca.gov/news/press-releases/attorney-general-bonta-defeats-trump-administration-court-again-continues)).
- **Agency Response & Reforms:** California transitioned most subsidized child-care administration from CDE to CDSS in July 2021, maintains rotational 3-year federal ACF-404 CCDF error-rate reviews ([HHS ACF OCC](https://acf.gov/occ/policy-guidance/program-integrity-and-accountability-improper-payments-error-rate-review)), and faces expanded DOJ/IRS-CI enforcement into provider attendance-sheet falsification.

---

## 3. California Foster Care, STRTP/Group-Home Contracting & County DCFS Oversight Audits (2011–2026)

- **Key Findings:**
  - **LA County Auditor-Controller Contract Reviews:** Between 2000 and 2010, LA County auditors identified more than **$11 million** in inappropriate expenditures at contracted foster-care nonprofits, with only ~10% recovered ([LA Times, Sept. 18, 2014](https://www.latimes.com/local/countygovernment/la-me-foster-care-embezzle-20140919-story.html)). Individual reviews documented **$2.3 million** shifted to affiliated organizations by [Trinity Youth Services (June 2013)](https://file.lacounty.gov/SDSInter/auditor/cmr/1016637_2013-06-05TrinityYouthServices-AFosterFamilyAgencyandGroupHomeFosterCareContractProvider-FiscalandAllegationReview.pdf), **82%** questioned non-payroll sample costs ($37,365 of $45,481) at [Childhelp Inc. (Feb. 2022)](https://file.lacounty.gov/SDSInter/auditor/cmr/1120067_2022-02-24Childhelp_Inc._ADepartmentofChildrenandFamilyServicesandProbationDepartmentProgramsProvider-FiscalComplianceReview.pdf), and **59%** questioned sample costs ($96,874 of $163,244) at [Casa Ladera STRTP (Aug. 2022)](https://file.lacounty.gov/SDSInter/auditor/cmr/1128125_2022-08-02LaderaEducationInstitutedbaCasaLadera-ADCFSandProbDeptSTRTPProvider-FiscalComplianceReview.pdf), which failed to file a corrective action plan.
  - **Statewide CDSS Rate & Safety Audits:** [CSA Report 2015-502](https://information.auditor.ca.gov/reports/2015-502/auditresults.html) (July 2015) found CDSS still lacked support for Foster Family Agency (FFA) rates—estimating **$116 million** in 5-year county savings from full reform implementation (on top of $69M saved 2010–2014)—and lacked documented outcomes on 8,600 of 25,000 sex-offender address matches.
  - **County DCFS Safety Audits:** [CSA Report 2018-126](https://information.auditor.ca.gov/reports/2018-126/response.html) (May 2019, LA County DCFS) found flawed safety assessments in over one-third of reviewed cases, while [CSA Report 2024-108](https://www.auditor.ca.gov/reports/2024-108/) (Sept. 23, 2025, Alameda County DCFS) found worker vacancies doubled (17% to 34%) and 51%–75% of investigations closed past the 30-day statutory deadline (averaging up to 407 days late in FY 2021–22).
- **Agency Response & Reforms:** AB 403 (2015) replaced group homes with accredited STRTPs; LA County DCFS created a 28-position CQI division and expanded CARD sanctions, though 2022–2025 audits show persistent billing and caseload-oversight gaps.

---

## 4. Department of State Hospitals (DSH), Prison Healthcare (CCHCS) & DDS Registry Staffing & Felony IST Waitlist Audits (2017–2026)

- **Key Findings:**
  - **CSA Report 2024-114 (Dec. 4, 2025):** Auditing Atascadero State Hospital (DSH), Salinas Valley State Prison (CDCR/CCHCS), and Porterville Developmental Center (DDS), [CSA Report 2024-114](https://www.auditor.ca.gov/reports/2024-114/) found the state spent **$239 million** on higher-cost contract/registry healthcare workers from FY 2019–20 through FY 2024–25 (contract usage surged +79% at Atascadero, +46% at Salinas Valley, and +172% at Porterville). Meanwhile, clinical vacancy rates hit >30% at Atascadero, 36% at Porterville, and >50% at Salinas Valley—generating **$592 million** in unspent vacancy salary savings ($247M Atascadero, $188M Salinas Valley, $157M Porterville)—while neither DSH nor DDS required annual staffing-need reviews and none of the three agencies formally tracked legally required shift-staffing minimums ([CalMatters, Dec. 15, 2025](https://calmatters.org/health/2025/12/prison-health-jobs-vacant-state-audit/)).
  - **Felony IST Waitlist Crisis:** [LAO Reports 4154 (2020)](https://lao.ca.gov/Publications/Report/4154) and [4569 (2022)](https://lao.ca.gov/Publications/Report/4569) tracked DSH's felony IST waitlist rising from ~350 (2013) to >1,700 (Dec. 2021, >100-day average wait). In *Stiavetti v. Clendenin* (2021, cited in [*In re Chunn*, 2022](https://law.justia.com/cases/california/court-of-appeal/2022/a162583.html)), California appellate courts mandated a 28-day constitutional admission limit, triggering **$175M+/yr** in ongoing emergency IST funding. [Disability Rights California (July 2025)](https://www.disabilityrightsca.org/drc-advocacy/investigations/a-half-measure-solution-to-a-long-standing-crisis) found DSH's jail-based EASS contractor program restored fewer than 5% of participants to competency in 2024–2025.
- **Agency Response & Reforms:** DSH and DDS partially agreed with CSA 2024-114, noting pandemic impacts on vacancies; by late 2025, DSH met the 28-day *Stiavetti* timeline, allowing FY 2025–26 IST budget reductions ([LAO Report 5075](https://lao.ca.gov/Publications/Report/5075)).

---

## 5. California WIC Small-Vendor Overcharging Moratorium & SNAP Retailer Trafficking Rings (2011–2026)

- **Key Findings:**
  - **El Ranchito Bakery (Fresno) SNAP Trafficking Conviction:** On January 26, 2026, [DOJ USAO-EDCA](https://www.justice.gov/usao-edca/pr/fresno-baker-sentenced-3-years-prison-snap-fraud) announced that owner Jorge Luis Rivera was sentenced to 3 years in federal prison and ordered to pay **$3,499,999** in restitution for a 2011–2018 SNAP cash-trafficking ring with an estimated **$5M+** federal loss ([USAO-EDCA arrest release, May 2023](https://www.justice.gov/usao-edca/pr/fresno-resident-arrested-food-stamp-trafficking-scheme-el-ranchito-bakery)). Per [USDA OIG's FY 2026 1st Half Semiannual Report](https://www.oig.usda.gov/sites/default/files/reports/2026-07/SARC%20FY%202026%201st%20HALF_508.pdf), two co-conspirators were ordered to pay over **$1.1 million** and **$668,000** in restitution (**$5.17M+** combined court-ordered restitution).
  - **California WIC Small-Vendor Overcharging Crisis (2011–2014):** Following a surge of small 1–4 register stores charging inflated maximum reimbursement prices on paper WIC vouchers (pushing California WIC food costs up ~5% while Western peers fell ~8%), USDA imposed a 2012 federal vendor moratorium and CDPH lowered small-vendor reimbursement caps by 11%–15%, saving **over $90 million in the first 12 months** ([California WIC Association / CDPH summary](https://calwic.org/wp-content/uploads/2018/11/Summary_of_WIC_Vendor_Rules.pdf); [SFGate, May 2014](https://www.sfgate.com/nation/article/needy-families-hit-roadblock-to-using-wic-food-5482223.php)).
  - **Southern California SNAP Trafficking Indictments (Aug. 2026, Pending):** [DOJ USAO-CDCA (Aug. 6, 2026)](https://www.justice.gov/usao-cdca/pr/owner-santa-ana-based-fruits-and-vegetables-food-truck-indicted-charges-she-committed) indicted a Santa Ana produce-truck owner and arrested a downtown LA store operator (Escamex) for alleged SNAP cash trafficking *(presumed innocent unless proven guilty)*.

---

## 6. Verified Public-Employee Insider Benefit-Fraud Convictions (`new_corruption_cases[2]`)

1. **`CA-CORR-WELF-01` — Former EDD Employee (Gregory):** Sentenced Oct. 3, 2014 to **2.5 years in federal prison** for disabling EDD internal checks and reassigning innocent workers' legitimate wage records to issue **>$360,000** in fraudulent SDI benefits ([DOJ USAO-EDCA](https://www.justice.gov/usao-edca/pr/edd-employee-sentenced-25-years-prison-disability-fraud)).
2. **`CA-CORR-WELF-02` — Former Madera County Welfare Benefits Employee (Mariscal):** Pleaded guilty Jan. 20, 2026 (mandatory 2-year prison term) to stealing 15+ county residents' identities—including coercing non-citizen recipients with false immigration-record threats—to secretly approve and spend **>$40,000** in CalFresh EBT benefits ([DOJ USAO-EDCA](https://www.justice.gov/usao-edca/pr/former-madera-county-welfare-benefits-employee-pleads-guilty-stealing-identities-and)).
