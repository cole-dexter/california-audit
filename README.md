# The California Public Spending Audit (2000–2026 | 26-Year Audit)

[![Live Explorer](https://img.shields.io/badge/Live%20Site-california.co--dex.io-1a365d?style=flat-square)](https://california.co-dex.io/)
[![Coverage](https://img.shields.io/badge/Coverage-2000%E2%80%932026%20(26%20Years)-0f6b74?style=flat-square)](#dataset-coverage-srcdataaudit-datasetjson)
[![Source URLs](https://img.shields.io/badge/Source%20URLs-1%2C607-1f6f4a?style=flat-square)](./METHODOLOGY.md)
[![License](https://img.shields.io/badge/License-MIT%20%2F%20CC%20BY%204.0-475467?style=flat-square)](./LICENSE)

**Live Interactive Explorer:** [https://california.co-dex.io](https://california.co-dex.io/)

An independent, non-partisan, primary-source-verified **26-year longitudinal investigative audit (`2000–2026`)** and interactive visualization platform examining **fraud, improper payments, unaccounted spending, cost overruns, and political money flows** across California state and local government (as of December 26, 2026).

> **Public-Interest & Evidentiary Standards:** Read [`METHODOLOGY.md`](./METHODOLOGY.md) for our non-additive taxonomy, presumption-of-innocence standards, and reproducibility instructions. To report a factual correction, legal status update, or new audited case, see [`CONTRIBUTING.md`](./CONTRIBUTING.md) or open an issue.

## Evidentiary Methodology

This project strictly separates **six non-additive evidentiary categories** and never combines them into a single misleading headline total:

1. **Confirmed Criminal Fraud** — Court-adjudicated convictions, guilty pleas, civil fraud judgments, or confirmed agency reimbursement/recovery records.
2. **Estimated / Suspected Fraud** — Official agency fraud floors, external fraud estimates, and active criminal indictments (pending defendants are presumed innocent).
3. **Improper Payments & Error Exposure** — Federal/state payment-error audits (CMS PERM, USDA SNAP PER, post-pandemic UI improper payments) that combine administrative documentation errors with fraud.
4. **Unverified / Unaccounted Outcomes** — Public allocations where state or local auditors documented missing outcome tracking, weak invoicing, or unmonitored contracts (e.g., $24B homelessness audit, LAHSA).
5. **Cost Overruns & Scrapped Projects** — Capital infrastructure and state IT modernizations with documented baseline escalations or abandoned sunk spend (e.g., Bay Bridge Eastern Span, High-Speed Rail, FI$Cal, DMV DXP, MyCalPAYS, CCMS, BREDS/21st Century Project).
6. **Legal Political & Lobbying Flows** — Disclosed lobbying expenditures, ballot measure campaigns, public-budget contractor/union/industry ecosystems, and FPPC Form 803 behested payments — explicitly distinguished from criminal bribery or corruption prosecutions.

## Dataset Coverage (`src/data/audit-dataset.json`)

- **342** deduplicated audit cases across 6 domains and three historical eras (**`2000–2009`: 19**, **`2010–2017`: 65**, **`2018–2026`: 258**) with Historical Era filters across `#cases`, `#ledger`, and `#politics`, plus subset, regional pass-through, and private-insurer exclusion guards to prevent double-counting
- **78** **Public-Statement vs. Primary-Record Cross-Checks (`statement_checks[]`)** pairing dated verbatim claims from California NGOs (`20`), government agencies (`26`), public officials (`14`), and ballot-measure/municipal-bond/utility/contractor disclosures (`18`) against primary IRS Form 990s, CSA/LAO audits, SEC orders, CPUC/DOJ enforcement records, FPPC stipulations, and court records (`24` court/enforcement-verified, `26` audit-contradicted, `16` primary-data discrepancy, `12` contextual comparisons (not direct contradictions); `62` / `79.5%` previously unreported)
- **Original Forensic Discoveries Lab (`#discoveries`)** (`forensicCharts.js`, `forensicLab.js`) — **110** original, reproducible Python forensic discoveries (**95** featured cross-module discoveries) across **18** independent public-record scripts and interactive tabs:
  - **Wave 20 Skeptic-Verified Original Unreported Breakthroughs** *(18th reproducible Python module, `forensic_wave20_breakthroughs.py`)* — **4** strictly non-additive featured discoveries integrating **12** new audited cases (`330 → 342`, strictly `improper_payments` or `unverified_spending`), **18** new cross-audit entities (`361 → 379`), and **8** new timeline milestones (`293 → 301`) across **24** skeptic-verified discoveries (`11` confirmed unreported breakthroughs, `13` confirmed with caveat, `0` rejected): CMS Part B Clinical Lab Clusters & Repeat-CMP SNF Chains (`16` unreported clinical lab NPIs with `0` criminal charges & `0` OIG LEIE exclusions — strictly uncharged statistical anomalies: North Hollywood ZIP `91606` 3-building 9-lab cluster `$16.61M` CY24 `+162%` YoY all `#1` in HCPCS `87798`, Ahsan Baseer dual-NPI pair `$9.31M`, independent high-velocity SoCal trio `$13.55M` & Feb. 2023 cohort `$8.69M`; plus `3` distinct repeat-CMP SNF chains totaling `$2.57M` civil CMPs / `$795.8M` CY22–24 Medicare SNF payments: Corporate Interface Services Chain `863`, Pursue Health Chain `878`, and Pacific Healthcare Holdings Chain `792`), Untouched 2022 IRS TEOS XML Archive (`222,974` XMLs: California Deer Assoc. `$1.01M` / `37.6%` rev to employee-owned Patriot Restoration Systems + E.D. Cal. `2:2026cv01186` civil contract suit [voluntary dismissal], Homestead Schools `$1.09M` CEO publishers + `$520K` unapproved loan, Bayberry `$55K` defaulted `'Unauthorized advance'` to former CEO, New Horizon `$165K` unwritten CEO loan = `250.2%` of net assets, Inner City Law Center `$413.4K` external spear-phishing victimhood / `$132K` net after insurance, and Harmony Health `$1.54M` disclosed `12/12`-independent-board facility buyout), CA Grants Portal (AB 132) & Municipal POs (Sacramento `6.58:1` `$100K` / `5.07:1` `$50K` / `2.75:1` `$25K` PO cliffs incl. Alpha Renovation annual `'On-Call'` blanket POs across 8 trades [statistical clustering anomaly only], San Diego `$6.56M` Uptown Partnership Community Parking District pass-through POs under Council Policy 100-18 while CA OAG Delinquent, and AB 132 grantees Central Valley Empowerment Alliance [`$2.0M` awarded BEFORE May/Aug. 2026 IRS auto-revocation], Magnolia Properties [`$2.90M` CSFA + conditional `$2.0M` Res. 26-26], BABY [`$2.08M` BSCC = `36.4×` 990 rev], and Inter-City Services [`$1.87M` EDD]), and GSA FAC Transit/School/Irrigation/Tribal-Health Audits (Yuba-Sutter Transit Dec. 9, 2025 Caltrans `$300K` sanction letter 4 days after `$12.71M` FTA press release [mitigated by FTA-branch prior approval], Petaluma City Schools `$553K` IDEA QC, Taller San Jose Hope Builders `$419K` SLFRF cutoff QC, El Dorado Irrigation District `$484K` duplicate FEMA/Cal-OES claims [CURED in FY25 with `0` findings], Central California Irrigation District `3` Modified Opinions & `$1.26M` SEFA omission [`$0` formal QC; legacy 2018 procurement], and Bakersfield American Indian Health Project Qualified GAAP + `$224.5K` IHS QC)
  - **Wave 19 Skeptic-Verified Original Unreported Breakthroughs** *(17th reproducible Python module, `forensic_wave19_breakthroughs.py`)* — **4** strictly non-additive featured discoveries integrating **12** new audited cases (`318 → 330`, strictly `improper_payments` or `unverified_spending`), **18** new cross-audit entities (`343 → 361`), and **8** new timeline milestones (`285 → 293`) across **23** skeptic-verified discoveries (`13` confirmed unreported breakthroughs, `10` confirmed with caveat, `0` rejected): CMS Hospice & Home Health Clusters (`17` unreported CCNs; `0` criminal charges, `0` OIG LEIE exclusions — strictly uncharged statistical anomalies: North Hollywood `10999 Riverside Dr` vanished `98.4%`-LD hospice pair `B51601` Provider Link & `A11551` Trustbridge [`$11.55M` FY24, `371/377` live discharges, `6` total deaths; distinct from Florida Trustbridge / Empath Health], John H. Gevorgyan 3-CCN HHA outlier-cap & migration chain [`559635`/`753116`/`559412`, `$20.98M` CY24 / `$49.18M` (`$49,184,411`) CY22–24], `3800 W Burbank Blvd` 4-HHA cluster [`#1` & `#2` CA episodes/bene HHAs, `$11.82M` CY24], and `8` still-active Q4 2026 hospices across Tarzana `19634 Ventura Blvd`, Glendale/Burbank & Garden Grove [`$16.67M` FY24]), 2023 IRS TEOS XML Bulk Scan (`12` ZIP batches, `705,154` returns: Alzheimer's Services of the East Bay sworn PayPal payroll diversion to accountant's home address, Human BioMolecular Research Institute `$1.28M` insider loans = `90.4%` of net assets + Burbank Housing `DefaultInd=1` officer loan, and lawfully disclosed Schedule L clusters Caritas Corp. [`$0` CEO/VP salary & depreciation-driven negative net assets], Health Access for All [clean FY22–FY25 Single Audits], and St. Anthony Medical Centers [`$325K` CEO/spouse loans to clinic]), Untapped CA Checkbooks (Pasadena `23-to-0` sub-`$75K` & `5.5-to-1` sub-`$25K` PO cliffs incl. Robert Meyers Studio `6× $24,999`, Marin County LCW `3× $50K` brand-new HR contracts in 60 days, and Riverside County active late-2026 payments to currently CA OAG-Delinquent nonprofits Raincross Boxing `$927.6K`, Open Arms Housing `$638.7K`, and Immanuel Sobriety `$494.0K`), and GSA FAC Housing/Veterans/Transit Audits × USASpending (Long Beach HACLB `18.86%` late HCV re-exams [`$29.6K` known / `$1.13M` likely QC] & `18` HOME loans `$9.3M` under developer falsified-doc litigation, Adjoin `$939.3K` VA SSVF QC -> `$10.36M` post-audit VA grant, Opening Doors `$14.1K` known / `$553.6K` nonstatistical likely QC -> `$812K` HUD grant, YoloTD `$358.7K` FTA overclaims + DOT OIG referral -> `$9.77M` in 9 post-audit FTA grants, Vermont Seniors 5-yr `$610K` HUD reserve shortfall, and Wilshire House `$642.5K` late deposit cured June 9, 2025 [`Resolved`])
  - **Wave 18 Skeptic-Verified Original Unreported Breakthroughs** *(16th reproducible Python module, `forensic_wave18_breakthroughs.py`)* — **4** strictly non-additive featured discoveries integrating **12** new audited cases (`306 → 318`, strictly `improper_payments` or `unverified_spending`), **16** new cross-audit entities (`327 → 343`), and **8** new timeline milestones (`277 → 285`) across **24** skeptic-verified discoveries (`14` confirmed unreported breakthroughs, `10` confirmed with caveat, `0` rejected): CMS DMEPOS & Part D CY 2022–2024 Outliers (`16` unreported NPIs; `0` criminal charges, `0` OIG LEIE exclusions — strictly statistical anomalies: OC 8-Supplier Orthotic Brace Cluster `$30.80M` CY23–24 incl. Thrive Medical Supplies surging `45.0×` YoY after losing HHS DAB ALJ `CR6319`, LA 3-Physician Part D High-Cost Generic Cluster `$167.75M` [Dr. Bazel `$60.42M`, Dr. Nusinovich `$54.87M`, Dr. Barats `$52.46M`], Dr. Triet Nguyen `$39.52M` / `$84,072/claim` Acthar Gel, NP Seleaina Thomas `85.3×` 2-yr surge at Desert Valley Hospital, Dr. Sara Estrin `A4353` single-supplier referrals & Mobility Professionals `$7.34M` [unlinked in CMS data], and Coastal Care Consulting `$6.82M` `K0005` [0 complaints/sanctions]), CA Open FI$Cal & Municipal Checkbooks (City of Sacramento live ArcGIS `31.6:1` sub-`$250K` cliff [`379 vs 12`, `67` at `$249,999.00`, `13` at `$249,999.99`] lawfully delegated under City Code §§ 3.56/3.60, City of San Diego `85` non-contract sub-`$25K` POs totaling `$1.98M` incl. `4` same-day `$24,950` POs, and `$9.69M` in Open FI$Cal disbursements to CA OAG Delinquent / IRS Revoked grantees Molding Hearts `$5.48M`, Rolling Start `$2.38M`, Sunshine Academy `$1.01M` [ended `2024-12-24` during 990 non-filing window], and Families United for Equity `$818.75K` [0 Form 990s; `$106.25K` paid `71` days before IRS public posting]), 2024 IRS TEOS XML Bulk Scan (`12` ZIP batches, `728,719` returns: Feet First Foundation `$500K` inaccessible bank accounts + ED cash misappropriation, Uni Care Hospice `$2.95M` defaulted insider loans = `3.32×` net assets, San Judas CHC `$2.22M` Schedule L Part IV amid `-$830K` net assets, La Cooperativa Campesina subcontractor diversion, SAC Health `$600K` external cyber-attack loss, and United Health Centers `$8.37M` lawful non-defaulted `DefaultInd=0` board-approved executive retention split-dollar loans), and 2026 GSA FAC Single Audits (San Bernardino City USD `$1.96M` 2-yr non-overlapping QC, Upland USD `$1.55M` ESSER III OPEB trust QC, County of Tuolumne `21/25` missing adoptive-parent criminal background check records [`$914K` QC], City of Bakersfield Dec. 23, 2026 breakdown [`$63.04M` SEFA, `$0` QC, no COI/SAM.gov policy & misstated SEFA], MRCA `$1.10M` 35-day procedural ERR timing error [later certified Exempt], and LA LGBT Center `$775K` maximum potential Davis-Bacon QC [`known QC = null`])
  - **Wave 17 Skeptic-Verified Deep Breakthroughs** *(15th reproducible Python module, `forensic_wave17_deep_breakthroughs.py`)* — **4** strictly non-additive featured discoveries integrating **12** new audited cases (`294 → 306`, strictly `improper_payments` or `unverified_spending`), **14** new cross-audit entities (`313 → 327`), and **8** new timeline milestones (`269 → 277`) across **24** skeptic-verified discoveries (`15` confirmed unreported breakthroughs, `9` confirmed with caveat, `0` rejected): 2025 IRS TEOS XML Bulk Scan (`16` ZIP batches, `748,906` returns: SBCC Foundation `$850K` unapproved noncharitable trust grant reported to CA AG, SCUHS `$2.19M` defaulted president-linked Schedule L Part II loan, Unicare CHC `$3.75M` lawful C-suite Schedule L Part IV amid `-$1.98M` net assets, Kaiser Foundation Hospitals `$1.50M` / `$1.46M` net across two law-enforcement-referred thefts, WCLP `$563K` external BEC recouped to `$11` net loss, and Salinas Regional Sports Authority `$7.10M` lawful board-linked construction fee), GSA FAC Single Audit Full-Text Miner (Su Casa admitted internal approval collusion & personal expenses, Next Move compliance-officer COI & `$24.98K` missing-lease QC, Salvation Army Golden State `$4.11M` 3-yr TEFAP QC, Prime Healthcare Foundation `$3.05M` non-overlapping procurement QC [2 of 3 FY24 grants at GA subsidiary], SDCCD `$2.18M` FY24 time-and-effort QC [remediated FY25], and Trinity County partial Adverse GAAP limited to Waterworks District No. 1 + `$1.77M` FY24 CDBG/HOME QC), SF OpenBook & Checkbook L.A. Sanctions/Splitting (`637` unbid `'PROP Q AUTHORITY NOT BID'` sub-`$10K` POs totaling `$6.26M` with `146-to-0` & `87-to-1` cliffs, SF `11.00-to-1` sub-`$10M` Charter § 9.118(b) contract cliff with Health Commission & distinct-RFP caveats, and sanctioned payees The Apple Orchard `$7.22M`, Mothers-in-Action `$624.5K` during 34-mo IRS auto-revocation, Grand Hope Park `$2.30M`, and GlobalSF `$1.20M` ending >3 yrs before Nov. 2025 IRS revocation), and California CY 2024 CMS Medicare `Q4xxx` Surge (`$999.55M` visible, `+202.8%` YoY, `6.66×` since CY22) & `<11-Beneficiary` Suppression Blindspot across `10` unreported NPIs (`$149.94M` CY24; `0` criminal charges, `0` OIG LEIE exclusions — strictly statistical anomalies)
  - **Wave 16 Skeptic-Verified Original Breakthroughs** *(14th reproducible Python module, `forensic_wave16_original_breakthrough.py`)* — **4** strictly non-additive featured discoveries integrating **12** new audited cases (`282 → 294`, strictly `improper_payments` or `unverified_spending`), **14** new cross-audit entities (`299 → 313`), and **8** new timeline milestones (`261 → 269`) across four live primary-record miners (with 1 rejected candidate strictly excluded): Unreported FAC Single Audits (Hope the Mission `$1.32M` employee-owned catering vendor + `~$16.5M` undocumented Homekey SLFRF + `3.45×` surge to `$70.04M`, Lennox USD `$3.50M` 3-yr questioned costs & Disclaimer/partial Adverse GAAP, Empowered 4 Life 3-yr Total Disclaimer on `$6.42M` SEFA/CACFP, Kings County `$756K` CDBG/HOME questioned costs, Eviction Defense Collaborative `$3.59M` CDBG Disclaimer caveated for SF's `2024-07-01` award timing, and Hub Cities JPA), 15 IRS 990 XML Batches (Hebrew Home `$3.71M` phishing wire heist / `$2.05M` net loss, Ipakanni Charter `$374.7K` / `32.2%` diversion + June 2025 FCMAT audit, Elevate Hope undisclosed diversion, Men's Health Foundation `$14.39M` Schedule L Part IV CPOM non-cash reconciliation + `$4.25M` Part II insider loans, CCHC `$5.17M` & CFHE `$1.48M` clinic rent), Revoked & CA OAG Delinquent/Suspended Grantees (Del Norte Fire Safe Council dual sanction on `$3.09M` USDA grant, Inter-Tribal Council `$5.67M` HHS during 29-mo IRS gap, CAEC `$1.05M` USDA, OCT Water `$1.69M` USDA, Mission Merced `$1.51M` county contract), and LAPL Sub-`$100K` GSD Open-Order Clustering (`45` vs. `2` cliff across `315` distinct POs & `11× $99,951.50` same-day POs under GSD Open Orders like `BO202517`) & CDIAC/SCO Municipal Debt Anomalies (`$835.41M` unspent 2022 GO bonds, `$43.63B` Past-Due SB 1029 ADTRs, Calexico CFD `$4.83M` 10 straight defaults & Fairfield CFD `16.77%` itemized fees)
  - **Wave 15 Six-Track Deep Forensic Audit** *(13th reproducible Python module, `forensic_wave15_six_track_audit.py`)* — **6** strictly non-additive forensic discoveries integrating **33** new audited cases, **16** new enforcement/corruption records (`CA-CORR-W15-*`), **42** net-new cross-audit entities, **30** new timeline milestones, and **39** new verbatim statement cross-checks (`39 → 78`): Programmatic IRS TEOS 990 XML Scan (`59` new CA nonprofits, `$6.16M` Schedule L Part IV insider transactions & `$603.65M` Schedule R Part V affiliate flows), Revolving-Door & Sacramento Lobbying Asymmetry (`$631M+` lawful 2023–24 Form 625 receipts vs. `$3K–$12K` FPPC § 87406 cooling-off fines), Special Districts & Conduit JPAs (`$3.12B` / `83%` of impaired local housing bond par, `~$125M` retained issuer fees, `20×–100×` muni default rate, plus local embezzlement/FCA/Chapter 9 cases), No-Bid IT Change-Order Multipliers (`1.60×–11.33×` post-award ratchets, `13%` Marin SAP/Deloitte sunk-ERP recovery), Four-Sector Statement Expansion (`16` new checks across transit, local education bonds, utilities & `$994.4M` in CA NGO 990s), and Pension Spiking & Retired-Annuitant Loops (`27%` bonus / `19%` holiday pay error rates across `67` CalPERS OAS agencies, 5-year Broadmoor PPD detection lag, and `Alameda`/`Serrano`/`Myres` precedents)
  - **Wave 14 Public-Statement vs. Primary-Record Cross-Checks** *(12th reproducible Python module, `forensic_wave14_statement_crosschecks.py`)* — **4** quantitative forensic discoveries verifying all **39** Wave 14 statement cross-checks, **8** new audited cases, **6** new enforcement/corruption records, and **17** new cross-audit entities: NGO Public Claims vs. IRS Form 990 Reality (`9` CA NGOs, `$2.63B` annual revenue, `-$92.10M` multi-year deficits across `7` orgs / `-$75.16M` across `6` taxpayer-funded orgs), Agency Self-Certifications vs. Audit Reality (`148` overdue CSA recommendations `>1` yr across `38` entities, top `3` state agencies = `50.5%`, `30.2%` local vs. `18.1%` state non-implementation = `1.67×`), Public Official Statement Cross-Checks (`4D / 4R / 2NP`: four separate fiscal/program comparisons with their periods, measures, and limitations, and six separately documented enforcement cases; no combined loss or penalty comparison), and Ballot-Guide & Municipal-Bond Divergence (`$470.5K` SEC civil penalties on `$2.508B` municipal bonds = `0.019%`, `-34%` to `+136%` ballot-promise drift across Prop 1A/Prop 39/LA Prop HHH, and `$4.49M` CA OAG CMAS/GSA False Claims Act recoveries)
  - **Wave 13 Complete 26-Year Coverage (2000–2026)** *(11th reproducible Python module, `forensic_wave13_complete_coverage.py`)* — **4** quantitative forensic discoveries integrating **34** new audited cases and **28** court-verified corruption records across all three eras: 2000–2009 Structural Regime Shift (`18` era cases / `11` corruption entries: `0.0% → 29.8%` unverified spending share, `11.0%–12.9% → 1.8%–2.9%` recovery-rate collapse, `4` multi-decade recurring institutional hubs, with Tenet/Redding civil FCA preserved as `improper_payments`), 2010–2017 Municipal Insolvency, Community-College Bond & Tax-Governance Wave (`55` era cases / `23` corruption entries, `$6.425B` audited LACCD/Peralta bonds, `43.9%` Denti-Cal child utilization, `69.9%` Peralta FCMAT insolvency risk, `12` new convicted defendants / `198` mos prison), 9-Case Municipal, Public-Tax, Nonprofit & Federal Tax-Credit Conviction Analytics (`14` convicted defendants, `1,248` mos / `104.0` yrs prison, `$578.40M` verified loss, `$553.73M` restitution = `95.73%`, `99.27%` tax-fraud concentration, `60.8`-mo mean duration), and 9-Cluster Healthcare, Medi-Cal Rx, Lab, Hospice, Sober-Living & EBT Criminal Migration & Asset-Recovery Analysis (`78` convicted defendants, `2,429` custodial mos / `202.42` yrs, `$357.85M` public-program proven paid loss strictly separated from `$44.00M` commercial-insurer CRLA loss, `$169.97M` hard asset seizures = `58.3%` top-4 federal pre-sentencing recovery rate)
  - **Wave 12 Proven Criminal Convictions, CSA Whistleblower Attrition & FPPC Inverse Deterrence** *(10th reproducible Python module, `forensic_wave12_proven_fraud.py`)* — **6** quantitative forensic discoveries built from primary DOJ/OIG, California State Auditor, CA OAG/County DA, and California FPPC primary records: 27-defendant CA DOJ/OIG under-reported federal criminal convictions cohort (`684` mos / `57.0` yrs prison, `$47.00M` direct tax-dollar loss, `$24.99M` court-ordered restitution/fines/forfeiture, `$232.10M` tainted volume across all 4 federal districts), 9-year CSA Whistleblower Funnel (`I2018-1`–`I2026-1`: `13,193` allegations worked → `71.8%` died at intake, `2.50%` independently investigated, `-94.4%` agency-referral collapse from `89` to `5`), CSA Report `I2024-1` Disciplinary Enforcement Vacuum (`100%` of unlawful-appointment voiding/clawback orders still unfinished at 22 mos, Caltrans exit escape `"Will not implement"`, 22-mo DGS dismissal lag, memo-only CISO sanction), 8-case CA OAG & County DA conviction detection-lag analysis (`4.53`-yr mean / `54.4` mos, `75.0%` ran `≥3` yrs undetected, `3/5` public employees stripped of pensions under Gov. Code § 7522.72), 16-case FPPC Inverse Deterrence Curve (`4.40%` median fine on `≥$100K` mega-scale violations vs. `68.74%` on `<$100K` small-scale = `15.6×` gap driven by Gov. Code § 83116(c)'s flat `$5,000`/count cap), and FPPC Taxpayer Double Jeopardy (`6` local agencies diverted `$1.624M` in public funds into illegal ballot campaigns and paid `$211K` in FPPC civil fines out of public budgets with `$0` personal liability)
  - **Wave 11 Unreported Forensic Breakthroughs** *(9th reproducible Python module, `forensic_wave11_unreported.py`)* — **10** previously unreported discoveries built from live Dec 2026 federal & state APIs (CMS CY 2022–2024 Part B/DMEPOS, HHS-OIG LEIE Dec 2026, NPPES v2.1, CTCAC 2020–2026 4% LIHTC awards, SWRCB SAFER `SAFER_RA.csv` Dec 23, 2026, OpenFEMA PA v2 & HMGP v3, USASpending API v2): CA `Q4xxx` skin-substitute `6.66×` surge (`$150.1M` CY22 → `$999.55M` CY24 across `400` NPIs, `0` OIG exclusions, led by `$313.08M` across `10` unreported outliers), SoCal 6-lab independent PCR (`87798`) & drug-test (`G0483`) stacking surge (`$40.73M` CY24, `+200%` YoY, `0` OIG exclusions), CA exclusive 2-supplier DMEPOS 3-code respiratory trifecta (`$17.49M`, `1,180×` Pinnacle DME jump), 2-code CGM (`$12.74M`) & Lemon Grove `A0428` ambulance outlier (`10.4` trips/bene), CTCAC 4% LIHTC `29` awarded projects exceeding `$1.0M/unit` (`$3.05B` TDC, `89.7%` outside LA County) & Pacific West Communities `8.51%` statewide LIHTC concentration (`$3.548B`), SWRCB SAFER Dec 23, 2026 bifurcation (`422` failing water systems / `440,799` residents; `316` / `74.9%` at `$0` capital vs. `$469.02M` to still-failing systems; Oct 8, 2026 indefinite TA freeze & `$1.075B` FY 2027–29 cliff), `$8.80B` FEMA PA closeout backlog (`42.6%` unclosed; `78.4%` aged 2017–21 non-COVID open; CalRecycle `100%` unclosed `$2.037B`), `$3.59B` dual HMGP (`67.9%` unobligated) & HUD CDBG-DR (`36.7%` outlaid) bottleneck, `$613.39M` Category Z management cost concentration (Cal OES `56.4%`; recent storms `>16%`), and ECC Constructors `98.71%` single-vendor concentration on 2025 LA Wildfires (`$1.547B` / `$1.848B` 10-yr family total, `$0.00` DATA Act outlays)
  - **Wave 10 Breakthrough Unreported Discoveries** *(8th reproducible Python module, `forensic_wave10_breakthroughs.py`)* — **13** previously unreported discoveries built from live Dec 2026 federal & state APIs (CMS, HHS-OIG LEIE Dec 10, 2026, NPPES, CA SCO ByTheNumbers Dec 9–22, 2026, LA Controller & DataSF payroll, DGS SCPRS, CDIAC DebtWatch, USASpending, ProPublica 990 & IRS Auto-Revocation DB): Nov–Dec 2026 HHS-OIG CA hospice exclusion surge (`132` = `91.7%` of U.S.; `121` in Nov–Dec; `$1.481B` vanished across `911` hospices + `240` HHAs; `98.6%` still Active in NPPES; `43` active cap-proxy outliers led by Gentle Care Hospice), Non-LA border-county mega-clusters (Montclair `4959/5050 Palo Verde St` `$28.86M` / `17` agencies; Simi Valley `$12.58M` / `17` agencies; `42` active HHAs at `14545 Friar St`), `$9.12M` OIG-excluded Temecula DMEPOS biller (`NPI 1063294221`, `1.0003` claims/bene), 483-city FY 2024–25 retirement inversion (`$66.20B`, `35` cities `>100%` rev, `97.1%` / `34` off CSA High-Risk, `13` double-inversion deficits led by Bell Gardens `159.7%` & Hayward `129.4%`, `4` prematurely exited CSA cities still `>100%` led by San Gabriel `160.6%`), 9-for-9 chronic actuarial underfunders (`$7.03B` across UCRP `$5.543B`, JRS I `$1.459B` at `1,526%` of payroll & Golden Gate Transit `$29.52M`), rural county & transit OPEB inversion (`$74.56B`; `4` rural counties & `6` major transit districts `>100%` rev), live 2025–26 non-fire/non-sheriff OT multipliers (LADWP `$242.2M` up to `3.55×`, LAWA `2.04×`, SF Juvenile Probation `2.06×`, SF 911 Dispatch `1.68×`), `39.00×` SCPRS `$250K` statutory-cap cliff & `16× $249,999` CCHCS same-day split (`$4.00M`), K–12 school bond small-tranche COI fee extraction (`161` GO bonds `≥5%` COI / `$29.26M`; Isom Advisors `319` deals / `99.7%` negotiated / `11` of top `12`), post-AB 182 CABs (`$10.99B` / `213` issues) & ACTA `$48.10M` COI outliers (up to `7.27%`), Marsell Wellness Center (`$101.99M` cumulative / `$33.56M` FY25 HHS ORR awards on `$1`-asset sole 990-EZ), Pacific Clinics Head Start (`$14.49M` grants obligated after IRS auto-revocation), and rural wildfire micro-conduits (`$36.69M` USFS; Siskiyou FSC `6` yrs `$0` payroll & `-$225K` insolvency) + CMSF `+385.4%` officer pay jump on `$71.10M` NOAA grant
  - **Wave 9 Original Cross-Database Discoveries** *(7th reproducible Python module, `forensic_wave9_original.py`)* — **12** original cross-database discoveries built from live public APIs (`bythenumbers.sco.ca.gov`, ProPublica Nonprofit Explorer API v2, USASpending.gov API v2, DGS Open Data NCB XLSX Nov 30, 2026, HHS-OIG, DOJ/CA-AG, CSA, LAO, and 6 County Civil Grand Juries): 7-Portfolio Appropriation-to-Delivery Lag Index (`$24.71B` authorized; `0.0%` operational on Prop 1 WSIP & BEAD, `0.3%` open on Prop 1 BHCIP, `90.4%` unredeemed in HVIP queue), Medi-Cal/CalAIM & HHS-OIG MFCU Blind Spot (`0.9%` ECM/CS take-up on `$3.35B` incentives + `49.0%` / `$113.27M` unreported MFCU overpayments in `OAS-25-06-061`), 2026 CA Mega-FCA Wave (`$1.081B` across Global Wound Care `$525M` & Kaiser `$556M` = `15.9%` of FY25 US record), 7-Year SCO Special-District Delinquency Ledger (`6,414` delinquent filings, `+118.52%` non-filer surge, `36` chronic non-filers, `$114.68B` FY25 statewide revenues), 544-District Independent Water G&A Overhead Penalty (`2.14×` tiny-vs-large multiple, `59` districts `≥50%` G&A), 6-County 2024–2026 Grand Jury Synthesis, 114-Nonprofit Balance-Sheet Fragility Index (`$15.09B` rev, `16` orgs `≥80%` leverage, `3` technically insolvent), USASpending-to-990 Obligation Overhang (`$575.7M` across 4 conduits, `1.54%` EPA Solar for All outlay rate), Officer-Comp Divergence Under Distress (Borrego `+209.2%`, BHS `+153.1%`, Fresno EOC `+241.5%`, SDWP `2.91×` median), DGS NCB Staircase Ratcheting & `$1.73B` Double-Count Trap (`484` rows → `413` distinct contracts, `+$1.24B` post-award no-bid amendments), Post-FCA Vendor Contracting Continuity (`$408.49M` FCA settlements → `$1.20B` / `2.94×` subsequent CA awards), and DVBE Concentration (`1.8%` of firms capture `89.0%` of prime dollars) & Levine Act § 84308 Dual Oversight Paradox
  - **Wave 8 Cross-Sector Discoveries** *(6th reproducible Python module, `forensic_wave8_discoveries.py`)* — **8** cross-audit discoveries covering K–12 state bailout debt-service surcharges (`+27.18%` / `$62.88M` overhead across 8 retired CDE loans), EdTech & virtual-school cost-to-outcome divergence (UCPath `3.08×` overrun, Calbright `$2.33M`/Yr-1 grad, CAVA `-42`-pt gap), GGRF Cap-and-Invest backfill squeeze (`76.1%` of FY 2026–27 auction revenue to CAL FIRE backfill & HSR), CPUC energy-efficiency overcollection & `0.22` TRC paradox (`52.3%` spend execution on `$812M` 2022 collections), 7-project CA urban rail `$/mile` benchmark (`+$19.32B` / `+85.3%` over baseline; `$1.08B–$4.13B/mi` underground), HCD housing-bond loan (`97.5%`) vs. grant (`52.5%` / `0%`) monitoring bifurcation (`CSA 2018-037`), municipal civil liability power-law surge (`<1%` of claims drive `~70%` of `$1.27B` FY25 payouts; LA `+163%` over FY25 budget), and municipal treasury corruption restitution gap (`21.9%` combined recovery / `9.1%` ex-Beaumont)
  - **Hidden Blind Spots** — **8** verified pre-AB 182 California school district Capital Appreciation Bonds (`$146.56M → $1.405B`, `9.59×` weighted multiple, `+$818.7M` above AB 182's `4:1` statutory cap) + tiny-district charter authorizer outliers (`CSA 2016-141`), **5** sequential Medi-Cal & workers' comp healthcare fraud migration waves (`2006–2026`) alongside `CSA 2025-605` DHCS staffing dilution (`92.9%` / `26,000` top-risk providers uninvestigated), and California's **`$92.03B–$114.68B/yr`** special districts & JPA oversight gap (`<0.5%` annual CSA audit rate; Caltrans, LADWP, Westlands Water, Central Basin MWD)
  - **26-Year Trends & Local Watchlist** — **27** fiscal years of California state budgets (`FY 2000–01` → `FY 2026–27`) tracking boom-bust revenue volatility across five governors, **6** cross-decade repeat-failure playbooks, and **12** California State Auditor (CSA) Local High-Risk & special-district watchlist audits
  - **IRS Form 990 & Single Audits** — **16** California IRS Form 990 nonprofits analyzed (`14` major homelessness/housing providers strictly separated from `2` DOJ-verified criminal fraud comparators: *Abundant Blessings Inc.* and *Viet America Society*), including Part VIII Line 1e government-grant shares (`83.18%` direct / `87.96%` incl. public housing fees), Federal Single Audit compliance flags (`5/14` flagged), the SSG→Abundant Blessings `$3.91M` cross-schedule IRS 990 mismatch, and a 6-indicator Fraud-vs-Legitimate forensic fingerprint
  - **State IT Overruns & CSA Backlog** — **12** California state/local IT overrun projects (`$4.19B` baseline → `$7.82B` current/final, `+$3.63B` / `103.7%` median overrun, `55` cumulative slip years; Deloitte + Accenture = `79.5%` of dollar overruns) paired with the August 2026 California State Auditor backlog (`148` recommendations open `>1` year) and oversight ROI metrics
  - **Public Payroll Overtime** — **14** verified public payroll overtime outliers (`2024–2025`, up to `$653,485` OT / `2.80×` base) paired with **7** agency overtime benchmarks and balanced LAO Report `4920` structural vacancy-trap economics (`1.76×` fully-loaded benefit cost)
  - **Political Nexus & Form 803** — **14** verified FPPC Form 803 behested payment donor overlaps (`$107.78M`) cross-referenced against the FPPC Nov 2024 Staff Memo (`0.89%` active-proceeding disclosure rate) with bipartisan benchmarks, **10** legal First Amendment scale-leverage arenas (`636.4:1` sector median), and **16** multi-domain repeat actors tracked via strictly factual public-record boolean flags
- **8** California regions mapped across an interactive regional choropleth and county/municipal breakdown (`californiaMap.js`, `regionalExplorer.js`)
- **4** flow-conserved 3-column interactive Sankey diagrams (`overview`, `fraud`, `waste`, `politics`)
- **40**-node / **68**-edge interactive Relationship Network linking agencies, vendors, political committees, and audited programs (`networkGraph.js`)
- **301**-milestone Chronological Timeline spanning `1999–2026` with track and sort filters (`timelineExplorer.js`)
- **Global Instant Audit Search** (`⌘K`) querying indexed records across Forensic Lab discoveries/CABs/healthcare waves/playbooks/local watchlist/990 orgs/IT projects/payroll outliers/Form 803 donors, cases, entities, regions, timeline milestones, corruption cases, PACs/IEs, vendors, and primary sources (`globalSearch.js`)
- **Upgraded 5-tab Politics Explorer** (`politicsExplorer.js`):
  - **135** court-verified bipartisan & nonpartisan political corruption, bribery, civil fraud, and FPPC enforcement cases across party lines, eras (**`2000–2009`: 13**, **`2010–2017`: 33**, **`2018–2026`: 89**), and jurisdictions
  - **16** California lobbying spender records (including the `$1.025B` 2023–24 session benchmark) and **11** major ballot measures (`2020–2026`)
  - **2026 California Governor's Race & Top 12 PACs/IEs** (certified Nov 3, 2026 results, ad-spend surge, candidate/IE committees, party comparison, and searchable Top 12 PACs/IEs clearly badged as legal political activity)
  - **12 State Vendors vs. Political Footprint Matrix** comparing public contracts, audited overruns/settlements, and disclosed legal political footprints
  - **6** public-budget-to-politics recipient ecosystems & FPPC Form 803 behested payment analysis
- **379** cross-audit entity profiles (agencies, contractors, interest groups, utilities, political committees, defendants)
- **8** active California State Auditor High-Risk designations, **7** oversight bodies, **5** structural root causes, and **11** accountability reforms
- **1,607** unique verified primary source URLs (California State Auditor, LAO, DOJ, HUD-OIG, HHS-OIG, CA OAG, County DAs, SEC, CDIAC DebtWatch, SCO ByTheNumbers, IRS Form 990 / ProPublica / Auto-Revocation DB, USASpending.gov, OpenFEMA, CTCAC, SWRCB SAFER, DGS SCPRS & NCB Open Data, FAC Single Audits, Transparent California, LA Controller & DataSF Payroll, HUD, CMS & NPPES, FPPC, CAL-ACCESS, CPUC, CARB, CalGEM, USDOT OIG, county/city auditors & civil grand juries, CalMatters, LAist, etc.)
- **Phase 6–15 UI/UX Readability, Complete 26-Year Coverage & Six-Track Forensic Expansion** — Top scroll-linked reading progress bar, WCAG AA+ light/dark contrast tokens, progressive disclosure for long case/entity/timeline grids, wider `920px` dossier modal with crisp sticky close controls, floating Back-to-Top button (FAB), Wave 8–13 cross-database, conviction & 26-year coverage breakthroughs, and Wave 14–15 public-statement vs. primary-record verification (`78` checks) & six-track deep forensic audits
- **7-View Dynamic SPA Architecture (`src/router.js`)** — Clean History API routes on `california.co-dex.io` (`/`, `/forensics`, `/money`, `/cases`, `/regions`, `/politics`, `/oversight`) with Cloudflare Workers SPA fallback (`wrangler.jsonc`), lazy Vite `import()` code-splitting across 11 view chunks, same-document View Transitions with `prefers-reduced-motion` fallback, automatic legacy hash redirects (`/#discoveries` → `/forensics`, `/#ledger` → `/cases`, etc.), and `?case=` / `?corruption=` / `?entity=` / `?tab=` deep links

## Project Structure

```text
california-audit/
├── index.html                           # Semantic editorial broadsheet 7-view SPA shell
├── package.json / vite.config.js        # Zero-framework Vite ES-module build (base: '/')
├── wrangler.jsonc                       # Cloudflare Workers Assets SPA routing config
├── research/                            # Raw domain & forensic audit dossiers (.json + .md)
│   ├── 01_verified_fraud.{json,md}
│   ├── 02_waste_and_overruns.{json,md}
│   ├── 03_money_and_politics.{json,md}
│   ├── 04_county_regional_audits.{json,md}
│   ├── 05_campaigns_vendors_network.{json,md}
│   ├── 06_budget_context_and_reforms.md
│   ├── 07_forensic_990_nonprofits.{json,md}
│   ├── 08_forensic_contracts_overtime.{json,md}
│   ├── 09_forensic_political_nexus.{json,md}
│   ├── 10_historical_2000_2017_fraud_corruption.{json,md}
│   ├── 11_historical_2000_2017_waste_overruns.{json,md}
│   ├── 12_forensic_26yr_discoveries.{json,md}
│   ├── 13_school_bonds_charters_hidden.{json,md}
│   ├── 14_hidden_healthcare_workerscomp_fraud.{json,md}
│   ├── 15_caltrans_ladwp_districts_hidden.{json,md}
│   ├── 16_forensic_deep_blindspots.{json,md}
│   ├── 17_climate_wildfire_cannabis_hidden.{json,md}
│   ├── 18_courts_housing_ports_hidden.{json,md}
│   ├── 19_ports_airports_transit_tax_hidden.{json,md}
│   ├── 20_uc_csu_calvet_parks_hidden.{json,md}
│   ├── 21_foster_childcare_cps_ag_hidden.{json,md}
│   ├── 22_cities_counties_courts_hidden.{json,md}
│   ├── k12_charter_discoveries.json
│   ├── energy_climate_discoveries.json
│   ├── transit_ports_discoveries.json
│   ├── local_justice_discoveries.json
│   ├── wave9_grants_healthcare.json
│   ├── wave9_special_districts.json
│   ├── wave9_nonprofit_crossmatch.json
│   ├── wave9_procurement_fppc.json
│   ├── wave10_healthcare_billing.json
│   ├── wave10_payroll_pensions.json
│   ├── wave10_procurement_anomalies.json
│   ├── wave10_nonprofit_shells.json
│   ├── wave11_cms_dme_labs.json
│   ├── wave11_water_housing_tax.json
│   ├── wave11_disaster_federal.json
│   ├── wave12_doj_oig_convictions.json
│   ├── wave12_csa_whistleblower.json
│   ├── wave12_oag_da_convictions.json
│   ├── wave12_fppc_enforcement.json
│   ├── wave13_era_2000_2009.json
│   ├── wave13_era_2010_2017.json
│   ├── wave13_muni_tax_fraud.json
│   ├── wave13_health_benefit_fraud.json
│   ├── wave14_ngo_claims.json
│   ├── wave14_agency_claims.json
│   ├── wave14_official_claims.json
│   └── wave14_contractor_bond_claims.json
├── data/budget_context.json             # FY 2019–20 to FY 2026–27 budget series
├── scripts/
│   ├── build_dataset.py                 # Reproducible data synthesis & validator
│   ├── generate_seo_assets.py           # Deterministic llms.txt, llms-full.txt, sitemap & summary JSON generator
│   ├── forensic_990_audit.py            # Reproducible IRS Form 990 & FAC Single Audit script
│   ├── forensic_contracts_payroll.py    # Reproducible CA IT overruns, payroll OT & CSA backlog script
│   ├── forensic_political_nexus.py      # Reproducible scale-leverage, Form 803 & repeat-actors script
│   ├── forensic_longitudinal_2000_2026.py # Reproducible 27-FY budget, playbooks & local watchlist script
│   ├── forensic_deep_blindspots.py      # Reproducible School CABs, 5-wave healthcare & $92B special-district script
│   ├── forensic_wave8_discoveries.py    # Reproducible Wave 8 cross-sector forensic discoveries script (8 metrics)
│   ├── forensic_wave9_original.py       # Reproducible Wave 9 cross-database forensic discoveries script (12 metrics)
│   ├── forensic_wave10_breakthroughs.py # Reproducible Wave 10 breakthrough unreported discoveries script (13 metrics)
│   ├── forensic_wave11_unreported.py    # Reproducible Wave 11 unreported forensic breakthroughs script (10 metrics)
│   ├── forensic_wave12_proven_fraud.py  # Reproducible Wave 12 proven convictions, CSA funnel & FPPC deterrence script (6 metrics)
│   ├── forensic_wave13_complete_coverage.py # Reproducible Wave 13 complete 26-year coverage & convictions script (4 metrics)
│   ├── forensic_wave14_statement_crosschecks.py # Reproducible Wave 14 public-statement cross-checks script (39 checks, 4 metrics)
│   ├── forensic_wave15_six_track_audit.py       # Reproducible Wave 15 six-track deep forensic audit script (39 new checks -> 78 total, 6 metrics)
│   ├── forensic_wave16_original_breakthrough.py # Reproducible Wave 16 skeptic-verified original breakthroughs script (4 metrics, 12 cases)
│   ├── forensic_wave17_deep_breakthroughs.py    # Reproducible Wave 17 skeptic-verified deep breakthroughs script (4 metrics, 12 cases, 24 hits)
│   ├── forensic_wave18_breakthroughs.py         # Reproducible Wave 18 skeptic-verified breakthroughs script (4 metrics, 12 cases, 24 hits)
│   ├── forensic_wave19_breakthroughs.py         # Reproducible Wave 19 skeptic-verified breakthroughs script (4 metrics, 12 cases, 23 hits)
│   └── forensic_wave20_breakthroughs.py         # Reproducible Wave 20 skeptic-verified breakthroughs script (4 metrics, 12 cases, 24 hits)
└── src/
    ├── router.js                        # History API 7-view SPA router, View Transitions, legacy hash & deep-link support
    ├── main.js                          # App controller, lazy code-split view mounting, cross-view jumps, theme
    ├── data/
    │   ├── audit-dataset.json           # Unified schema-validated 26-year dataset
    │   ├── forensic_wave8_output.json   # Wave 8 deterministic forensic computation output
    │   ├── forensic_wave9_output.json   # Wave 9 deterministic cross-database forensic computation output
    │   ├── forensic_wave10_output.json  # Wave 10 deterministic breakthrough discoveries output
    │   ├── forensic_wave11_output.json  # Wave 11 deterministic unreported breakthroughs output
    │   ├── forensic_wave12_output.json  # Wave 12 deterministic proven-fraud & enforcement deterrence output
    │   ├── forensic_wave13_output.json  # Wave 13 deterministic complete 26-year coverage & convictions output
    │   ├── forensic_wave14_output.json  # Wave 14 deterministic statement cross-check verification output
    │   ├── forensic_wave15_output.json  # Wave 15 deterministic six-track forensic audit & statement expansion output
    │   ├── forensic_wave16_output.json  # Wave 16 deterministic skeptic-verified original breakthrough output
    │   ├── forensic_wave17_output.json  # Wave 17 deterministic skeptic-verified deep breakthroughs output
    │   ├── forensic_wave18_output.json  # Wave 18 deterministic skeptic-verified breakthroughs output
    │   ├── forensic_wave19_output.json  # Wave 19 deterministic skeptic-verified breakthroughs output
    │   ├── forensic_wave20_output.json  # Wave 20 deterministic skeptic-verified breakthroughs output
    │   └── SCHEMA.md                    # Dataset contract reference (incl. Section 11 forensic_lab & statement_checks)
    ├── styles/
    │   ├── tokens.css                   # Archival light-dark() design tokens
    │   └── main.css                     # Broadsheet layout, SPA View Transitions & responsive CSS
    ├── charts/                          # Pure-SVG zero-dependency visualizations
    │   ├── helpers.js
    │   ├── sankeyChart.js               # 3-column interactive Sankey + table fallback
    │   ├── budgetChart.js               # 8-yr budget composition & boom-bust swings
    │   ├── comparisonChart.js           # Log10 / Linear range & overrun comparison
    │   ├── politicsCharts.js            # Lobbying spenders & ballot measures
    │   ├── californiaMap.js             # Interactive 8-region California SVG map
    │   ├── networkGraph.js              # 40-node / 68-edge interactive Relationship Network
    │   └── forensicCharts.js            # 7 pure-SVG Forensic Lab charts (CABs, 27-FY, playbooks, 990s, IT, OT, leverage)
    └── components/
        ├── caseDialog.js                # Native <dialog> case, entity, network & 990 dossiers
        ├── forensicLab.js               # 6-tab Original Forensic Discoveries Lab (#discoveries) + CSV export
        ├── masterLedger.js              # Accessible 342-case sortable table w/ Era filters + CSV export
        ├── regionalExplorer.js          # 8-region interactive explorer & map controller
        ├── politicsExplorer.js          # 5-tab ARIA explorer w/ Era filters (135 corruption/lobbying/2026 & PACs/vendors/nexus)
        ├── timelineExplorer.js          # 301-milestone chronological timeline (1999–2026)
        ├── globalSearch.js              # ⌘K instant audit search across all dataset & forensic records
        ├── entityDirectory.js           # 379 cross-linked entity profiles
        └── oversightTracker.js          # High-Risk list, reforms & 1,607-source archive
```

## Local Development

```bash
npm install
npm run dev       # Start Vite dev server
npm run build     # Build production bundle into dist/
npm run preview   # Preview production build
```

To reproduce all 18 forensic analyses and regenerate `src/data/audit-dataset.json` and `public/` SEO assets from the underlying research dossiers:

```bash
python3 scripts/forensic_990_audit.py
python3 scripts/forensic_contracts_payroll.py
python3 scripts/forensic_political_nexus.py
python3 scripts/forensic_longitudinal_2000_2026.py
python3 scripts/forensic_deep_blindspots.py
python3 scripts/forensic_wave8_discoveries.py
python3 scripts/forensic_wave9_original.py
python3 scripts/forensic_wave10_breakthroughs.py
python3 scripts/forensic_wave11_unreported.py
python3 scripts/forensic_wave12_proven_fraud.py
python3 scripts/forensic_wave13_complete_coverage.py
python3 scripts/forensic_wave14_statement_crosschecks.py
python3 scripts/forensic_wave15_six_track_audit.py
python3 scripts/forensic_wave16_original_breakthrough.py
python3 scripts/forensic_wave17_deep_breakthroughs.py
python3 scripts/forensic_wave18_breakthroughs.py
python3 scripts/forensic_wave19_breakthroughs.py
python3 scripts/forensic_wave20_breakthroughs.py
python3 scripts/build_dataset.py
python3 scripts/generate_seo_assets.py
```

## Governance, Corrections & License

- **Methodology & Standards:** [`METHODOLOGY.md`](./METHODOLOGY.md)
- **Dataset Schema Reference:** [`src/data/SCHEMA.md`](./src/data/SCHEMA.md)
- **Contributing & Primary-Source Rules:** [`CONTRIBUTING.md`](./CONTRIBUTING.md)
- **Security & Urgent Legal Corrections:** [`SECURITY.md`](./SECURITY.md)
- **License:** Source code is released under the [MIT License](./LICENSE); original research dossiers and structured datasets (`research/`, `data/`, `src/data/`) are additionally licensed under **CC BY 4.0** with attribution to underlying public records.


### Refreshing the FY 2026–27 budget correction

For a budget-only update without rerunning unrelated forensic dossiers:

```sh
python3 scripts/forensic_longitudinal_2000_2026.py --budget-only
python3 scripts/build_dataset.py
python3 -m unittest discover -s tests -v
npm run build
```

The regression suite verifies the published July 2026 Chart B and F totals and all fund/character cells, the generated budget diagrams, and the longitudinal and scale benchmarks. See [methodology](METHODOLOGY.md) for source links and scope.
