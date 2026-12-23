# California State Budget Context, Oversight Ecosystem, and Accountability Reforms

> **Research Module 06** | Prepared as of December 23, 2026  
> **Primary Data Sources**: California Department of Finance (`ebudget.ca.gov` Enacted Budget Overviews & Schedule 9), Legislative Analyst's Office (`lao.ca.gov` Spending Plan Overviews & Nov. 2026 Fiscal Outlook), California State Auditor (`auditor.ca.gov` Reports `2025-601`, `2025-602`, `2025-603`, `2025-605`, `2026-039`, `I2025-1`), Little Hoover Commission (`lhc.ca.gov`), Fair Political Practices Commission (`fppc.ca.gov`), and U.S. Bureau of Economic Analysis (BEA).  
> **Companion Structured Dataset**: [`data/budget_context.json`](../data/budget_context.json)

---

## Executive Summary

Evaluating waste, fraud, and mismanagement in California requires anchoring every audited loss against the scale and mechanics of the state's fiscal architecture. As the **world's fourth-largest economy**—reaching **$4.10 trillion** in nominal GDP in 2024 (surpassing Japan's $4.02 trillion) and exceeding **$4.5 trillion** in 2025—serving **39.23 million residents** (as of July 1, 2026), California operates a public enterprise larger than most G20 nations:

* **Total Budget Scale**: The enacted **FY 2024–25** budget appropriated **$297.9 billion in Total State Funds** ($211.5B General Fund, $84.0B Special Funds, $2.4B Bond Funds) and **$451.1 billion All Funds** including $153.2B in federal pass-through funds. The enacted **FY 2025–26** budget expanded to **$321.1 billion in Total State Funds** ($228.4B GF, $88.8B Special, $3.9B Bond) and **$486.7 billion All Funds** (+$165.6B federal). The enacted **FY 2026–27** budget reached **$351.7 billion in Total State Funds** ($251.5B GF, $95.1B Special, $5.1B Bond) and **$538.9 billion All Funds** (+$187.2B federal)—roughly **7.8% of state GDP in state funds** and **12.0% including federal funds**.
* **Health & Human Services Overtook K–12 Education**: In FY 2025–26, **Health and Human Services ($87.4B GF; $132.9B State Funds, 41.4% share)** surpassed **K–12 Education ($80.5B GF)** as California's largest General Fund category for the first time, driven largely by rapid Medi-Cal growth (now **~$220 billion All Funds** annually covering >14 million Californians).
* **Extreme Boom-Bust Volatility**: Because Personal Income Tax accounts for **~60%–62% of General Fund revenue**—with roughly **40%–50%** paid by the top 1% of filers and capital gains taxed as ordinary income—California swung from a **record $97.5 billion total surplus** (May 2022) to consecutive multi-billion-dollar deficits (**$26.5B–$31.5B** in FY 2023–24; **$46.8B–$71B** in FY 2024–25; **$12B–$15B** new shortfall in FY 2025–26; **$14.6B** LAO budget problem in FY 2026–27 despite a >$42B AI-fueled revenue surge). In November 2026 (Report `5214`), the LAO projected a **$2 billion deficit in FY 2027–28** and **structural annual deficits exceeding $15 billion beginning in FY 2028–29**.
* **Chronic Oversight Failures**: As of late 2026, **eight agencies and statewide issues** sit on the California State Auditor's **State High-Risk List** (Report `2025-601`, Dec. 2025, updated Oct. 2026)—including DHCS (since 2007), Information Security and Water Infrastructure (since 2013), CDT IT Oversight (since 2015), Late Financial Reporting/ACFR and Federal COVID-19 Funds (since 2020), EDD (since 2023), and newly added CDSS/CalFresh (Dec. 2025, facing up to **$2.5 billion/year** in federal error-rate cost shifts under H.R. 1/OBBBA). Crucially, California's premier watchdogs (State Auditor, LAO, Little Hoover Commission) possess **zero direct enforcement power**.
* **Mixed Reform Record (2024–2026)**: California enacted significant structural milestones—including **Proposition 2 (Nov. 2026)** doubling the Rainy Day Fund cap to 20% and allowing federal UI debt paydown, **AB 130 / SB 131 (2025)** CEQA infill housing exemptions, **AB 799 & AB 166 (2024)** homelessness reporting mandates, **chip-and-tap EBT cards** (cutting benefit skimming by ~83%), and the July 2026 **FI$Cal book-of-record migration**. Yet foundational accountability gaps—uninvestigated high-risk Medi-Cal providers ($12B in annual billings), $1.5B in post-pandemic EDD improper payments (CY 2023–24), unimplemented audit recommendations, and lack of dedicated Inspectors General for Medi-Cal and Homelessness—remain unresolved.

---

## 1. Macro-Fiscal Scale & Denominator Context

Putting California's documented waste, fraud, and mismanagement in fair, apples-to-apples context requires accurate denominators:

| Metric | FY 2024–25 (Enacted) | FY 2025–26 (Enacted) | FY 2026–27 (Enacted) | Primary Source |
|---|---:|---:|---:|---|
| **General Fund Spending** | $211.5B | $228.4B | $251.5B | CA DOF (`ebudget.ca.gov`) |
| **Special Funds Spending** | $84.0B | $88.8B | $95.1B | CA DOF (`ebudget.ca.gov`) |
| **Selected Bond Funds** | $2.4B | $3.9B | $5.1B | CA DOF (`ebudget.ca.gov`) |
| **Total State Funds** | **$297.9B** | **$321.1B** | **$351.7B** | CA DOF (`ebudget.ca.gov`) |
| **Federal Funds** | $153.2B | $165.6B | $187.2B | LAO Reports `4922`, `5079`; DOF July 2026 Chart B, p. 2 |
| **Total All Funds** | **$451.1B** | **$486.7B** | **$538.9B** | DOF + LAO (FY 2026–27: DOF Chart B, p. 2) |
| **California Population (July 1)** | 39,367,765 (2024) | 39,349,413 (2025) | 39,234,686 (2026) | CA DOF E-2 Release (Dec 2026) |
| **Per-Capita Spending (State Funds / All Funds)** | $7,567 / $11,459 | $8,160 / $12,368 | $8,964 / $13,735 | Calculated |
| **Nominal California GDP** | $4.10T (2024) | >$4.50T (2025) | >$4.50T (2025 base) | U.S. BEA / IMF |
| **State Funds / All Funds as % of GDP** | 7.3% / 11.0% | 7.1% / 10.8% | 7.8% / 12.0% | Calculated |

### What "A Billion Dollars" Means in California's Budget
* **1% of FY 2025–26 General Fund** = **$2.28 billion**; **1% of FY 2025–26 All Funds** = **$4.87 billion** ($5.39B in FY 2026–27).
* **Pandemic EDD Fraud ($20B–$32.6B cumulative)** equals **8.8%–14.3% of a full year's General Fund**, or more than California spends annually from the General Fund on the entire UC, CSU, and Cal Grant higher education system ($19.1B–$22.7B).
* **Five-Year Homelessness Spending ($24B, FY 2018–19 to 2022–23)** equals **~10.5% of one year's General Fund** (averaging ~$4.8B/yr across 30+ state programs, or ~2.1% of annual GF).
* **Medi-Cal ($220B All Funds in FY 2026–27)** alone is larger than the entire state government budget of every U.S. state except New York. Consequently, even a **1% improper payment rate** on the $12B billed by uninvestigated high-risk Medi-Cal providers equals **$120 million**, while CMS's ~8% improper-payment benchmark implies **~$1 billion**—roughly equal to the entire state-fund budget of the California Department of Justice or Department of Water Resources (CSA Report `2025-605`).

---

## 2. Historical Budget Trajectory: FY 2019–20 Through FY 2026–27

California's fiscal trajectory from pre-pandemic stability through historic windfalls, multi-year deficits, and an AI-era revenue rebound illustrates how structural tax volatility magnifies governance risk.

| Fiscal Year | General Fund ($B) | Special Funds ($B) | Bond Funds ($B) | Total State Funds ($B) | Federal Funds ($B)* | Total All Funds ($B) | GF Revenues Before BSA ($B) | BSA Transfer ($B)** | Ending BSA Reserve ($B) | Headline Fiscal Condition |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **2019–20** | $147.8 | $61.1 | $5.9 | **$214.8** | $149.0 | **$363.8** | $146.0 | -$2.2 | $17.4 | Pre-pandemic surplus (~$21.5B) |
| **2020–21** | $133.9 | $62.1 | $6.1 | **$202.1** | $277.2 | **$479.3** | $129.4 | +$8.3 | $12.3 | COVID-19 shock: closed $54.3B deficit |
| **2021–22** | $196.4 | $61.2 | $4.9 | **$262.6** | $193.0 | **$455.6** | $178.8 | -$3.4 | $15.8 | Boom returns: ~$75.6B operating surplus |
| **2022–23** | $234.4 | $69.1 | $4.4 | **$307.9** | $143.6 | **$451.5** | $222.7 | -$3.0 | $23.3 | Record $97.5B total / $55B GF surplus; BSA hits 10% cap |
| **2023–24** | $225.9 | $82.0 | $2.9 | **$310.8** | $143.9 | **$454.7** | $208.7 | $0.0 | $22.3 | Deficit returns: $26.5B (LAO) / $31.5B (DOF); $0 BSA draw |
| **2024–25** | $211.5 | $84.0 | $2.4 | **$297.9** | $153.2 | **$451.1** | $207.2 | +$4.9 | $17.6 | Severe deficit: $46.8B (DOF) / $55B (LAO) / $68–$71B pre-action |
| **2025–26** | $228.4 | $88.8 | $3.9 | **$321.1** | $165.6 | **$486.7** | $208.6 | +$7.1 | $11.2 | $11.8B–$15B new shortfall + $7.1B BSA draw; heavy borrowing |
| **2026–27** | $251.5 | $95.1 | $5.1 | **$351.7** | $187.2 | **$538.9** | $236.7 | -$3.6*** | $14.3 | +$42B AI/stock surge, yet $14.6B LAO budget problem solved |

*Notes: State fund figures are enacted Budget Act totals from CA DOF `ebudget.ca.gov` Budget Overviews. \*FY 2026–27 uses [DOF July 2026 Chart B, p. 2](https://dof.ca.gov/media/docs/budget/historical-budget-information/summary-schedules-and-historical-charts/CHART-B.pdf#page=2); see [Chart F, p. 9](https://dof.ca.gov/media/docs/budget/historical-budget-information/summary-schedules-and-historical-charts/CHART-F.pdf#page=9) for the corresponding fund-by-character classification. Earlier federal funds are enacted estimates from LAO Spending Plan Overviews (`4448`, `4616`, `4788`, `4922`, `5079`, `5197`), except FY 2019–20 and FY 2020–21 which reflect revised actuals capturing CARES Act flows (FY 2021–22 revised federal spending later peaked at $318.9B with ARPA). \*\*Negative BSA transfer = deposit into Rainy Day Fund; positive = withdrawal into General Fund. \*\*\*FY 2026–27 also transferred -$6.4B into the Projected Surplus Temporary Holding Account (TSHA).*

### Key Structural Takeaways from the 8-Year Swing
1. **70% General Fund Growth in Seven Years**: Between FY 2019–20 ($147.8B) and FY 2026–27 ($251.5B), enacted General Fund spending expanded by **+$103.7 billion (+70.2%)** while state population declined slightly (-0.3% in 2025–26 alone).
2. **Short-Term "Solutions" Masked Ongoing Deficits**: During the FY 2023–24 through FY 2026–27 deficit sequence, budgets relied overwhelmingly on one-time maneuvers rather than permanent structural cuts:
   * In **FY 2024–25**, only ~8% of the $71B combined April/June deficit package was ongoing; the rest leaned on $14B+ in reserve withdrawals (BSA, Safety Net, Prop 98), a $6B temporary business NOL suspension/credit cap, a $1.6B one-day state payroll deferral (June 30 to July 1), and a $6.2B off-formula Prop 98 cash-reserve "borrowing" maneuver criticized by the LAO as setting a poor constitutional precedent.
   * In **FY 2025–26**, over half of the ~$13B–$15B new budget solutions consisted of internal borrowing ($7.4B–$7.8B, led by a $4.4B Medi-Cal loan and $918M Middle Class Scholarship cash-flow shift) on top of the $7.1B BSA drawdown, slashing the Rainy Day Fund to $11.2B.
   * In **FY 2026–27**, despite an AI-driven equity surge boosting three-year General Fund revenues by >$42B, automatic constitutional commitments (Prop 98, Prop 2) and baseline program costs still left a **$14.6B budget problem** (LAO Report `5197`), solved via $8.4B in cost shifts and $5.3B in spending reductions.
3. **Persistent Out-Year Imbalance**: In its November 18, 2026 *Fiscal Outlook* (Report `5214`), the LAO warns that California faces its **fifth consecutive year of budget problems**—projecting a **$2 billion shortfall in FY 2027–28** ($6B in solutions needed to maintain a $4B SFEU cushion) and **structural annual deficits exceeding $15 billion beginning in FY 2028–29**, with acute vulnerability if the AI/equity boom reverses.

---

## 3. Spending Breakdown by Major Budget Category

### A. Five-Area General Fund Trend (FY 2019–20 to FY 2026–27 Enacted, DOF eBudget)

| Category | 2019–20 | 2021–22 | 2022–23 | 2023–24 | 2024–25 | 2025–26 | 2026–27 | 7-Yr Change (19–20 to 26–27) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Health & Human Services** | $41.9B | $57.5B | $68.0B | $74.0B | $71.7B | **$87.4B** | **$93.7B** | **+$51.8B (+123.6%)** |
| **K–12 Education** | $58.3B | $65.5B | $78.4B | $79.3B | $81.5B | $80.5B | $91.1B | +$32.8B (+56.3%) |
| **Higher Education** | $17.5B | $21.2B | $23.6B | $22.7B | $23.5B | $22.7B | $26.7B | +$9.2B (+52.6%) |
| **Corrections & Rehab (CDCR)** | $12.8B | $13.9B | $14.7B | $14.8B | $14.2B | $13.4B | $14.4B | +$1.6B (+12.5%) |
| **All Other Agencies** | $17.2B | $38.3B | $49.5B | $35.2B | $20.7B | $24.3B | $25.6B | +$8.4B (+48.8%) |
| **Total General Fund** | **$147.8B** | **$196.4B** | **$234.4B** | **$225.9B** | **$211.5B** | **$228.4B** | **$251.5B** | **+$103.7B (+70.2%)** |

Health and Human Services General Fund spending **more than doubled (+123.6%)** over seven fiscal years, overtaking K–12 Education in FY 2025–26 after Medi-Cal coverage expansions (including full-scope undocumented adult coverage launched January 2024, which exceeded initial cost estimates by billions), IHSS caseload/wage growth, and developmental services rate reforms.

### B. Full 15-Category Agency Breakdown (FY 2024–25 Enacted vs. FY 2025–26 Enacted)

| Budget Agency / Area | FY 2024–25 Enacted GF ($M) | Share of GF | FY 2025–26 Enacted GF ($M) | Share of GF | YoY GF Change ($M) | FY 2025–26 Total State Funds Note |
|---|---:|---:|---:|---:|---:|---|
| **Health and Human Services** | $71,193 | 33.7% | **$86,869** | **38.0%** | **+$15,676 (+22.0%)** | **$132.9B** (41.4% of State Funds) |
| **TK–14 Education (Prop. 98)** | $82,612 | 39.1% | $80,738 | 35.4% | -$1,875 (-2.3%) | $115B Prop 98 guarantee incl. local property tax |
| **Higher Education (Non-Prop. 98)** | $20,170 | 9.5% | $19,134 | 8.4% | -$1,036 (-5.1%) | UC, CSU, Student Aid Commission |
| **Corrections & Rehabilitation** | $13,749 | 6.5% | $12,994 | 5.7% | -$755 (-5.5%) | **$17.5B** State Funds |
| **General Government** | $821 | 0.4% | $6,715 | 2.9% | +$5,894 | **$14.2B** State Funds (2024-25 netted unallocated cuts) |
| **Debt Service (GO Bonds)** | $5,856 | 2.8% | $5,992 | 2.6% | +$136 (+2.3%) | GO Bond interest & principal |
| **Legislative & Executive** | $4,367 | 2.1% | $4,794 | 2.1% | +$427 (+9.8%) | **$13.3B** Schedule 9 LJE (incl. Judicial) |
| **Judicial Branch / Courts** | $3,222 | 1.5% | $3,318 | 1.5% | +$97 (+3.0%) | **$5.3B** State Funds (Schedule 9) |
| **Natural Resources** | $3,786 | 1.8% | $2,690 | 1.2% | -$1,096 (-28.9%) | **$8.0B** State Funds (>$1B CalFIRE shifted to GGRF) |
| **Government Operations** | $2,467 | 1.2% | $2,465 | 1.1% | -$2 (-0.1%) | CDT, DGS, FTB, CDTFA, FI$Cal |
| **Labor & Workforce Development** | $949 | 0.4% | $958 | 0.4% | +$10 (+1.1%) | **$2.2B** State Funds (incl. $643M UI loan interest) |
| **Business, Consumer Svcs. & Housing** | $1,324 | 0.6% | $720 | 0.3% | -$604 (-45.6%) | **$2.8B** State Funds (split into 2 agencies in FY 26–27) |
| **Capital Outlay** | $567 | 0.3% | $683 | 0.3% | +$116 (+20.5%) | GF capital projects |
| **Transportation** | $209 | 0.1% | $166 | 0.1% | -$43 (-20.6%) | **$19.8B** State Funds ($17.1B Special + $6.8B Federal) |
| **Environmental Protection (CalEPA)** | $214 | 0.1% | $132 | 0.1% | -$82 (-38.3%) | Largely Special Fund / GGRF financed |
| **Total General Fund** | **$211,504** | **100.0%** | **$228,366** | **100.0%** | **+$16,862 (+8.0%)** | **$321.1B Total State Funds** |

*Source: California Department of Finance data (compiled in Senate Fiscal Office Enacted Budget Reports, Oct. 2024 & Oct. 2025) and DOF `ebudget.ca.gov` Agency Summaries & Schedule 9. Note: Transportation and Environmental Protection appear small in General Fund tables because they are funded predominantly through dedicated Special Funds (fuel excise taxes, DMV fees, Cap-and-Invest/GGRF) and federal grants.*

---

## 4. Revenue Structure & Structural Volatility

| General Fund Revenue Source | FY 2024–25 Enacted | FY 2025–26 Enacted | FY 2026–27 Enacted |
|---|---:|---:|---:|
| **Personal Income Tax (PIT)** | $116.6B (56.3%) | $126.0B (60.4%) | **$145.6B (61.5%)** |
| **Corporation Tax** | $42.6B (20.6%) | $35.6B (17.1%) | $45.2B (19.1%) |
| **Sales & Use Tax** | $34.0B (16.4%) | $34.9B (16.7%) | $35.6B (15.0%) |
| **Other Revenues & Transfers** | $14.1B (6.8%) | $12.2B (5.8%) | $10.3B (4.4%) |
| **Total GF Revenues (Before BSA)** | **$207.2B** | **$208.6B** | **$236.7B** |

*Source: CA DOF `ebudget.ca.gov` Enacted Budget Overviews.*

California's revenue structure is uniquely pro-cyclical among U.S. states:
* **Extreme Top-End Concentration**: California levies the nation's highest top marginal income tax rate (**13.3%**, plus uncapped 1.1%+ SDI payroll tax starting 2024) and taxes capital gains as ordinary income. The **top 1% of taxpayers generate roughly 40%–50% of PIT collections**.
* **Capital Gains Whipsaw**: Capital gains realizations hit an all-time peak of **$349 billion (11.6% of California personal income)** in 2021—exceeding both the 2000 dot-com peak (10.4%) and 2007 pre-Recession peak (8.4%)—fueling a **55% two-year surge** in the "Big Three" taxes (FY 2019–20 to FY 2021–22). When realizations fell back to **5.2% in 2022** and **~4.5% in 2023**, revenues collapsed. The 2023 IRS winter-storm tax filing extension delayed receipt of tax returns until fall 2023, masking a **22% revenue shortfall** until after the FY 2023–24 budget was enacted.
* **Demographic & Out-Migration Drag**: Net domestic out-migration remained elevated at **-241,415 in FY 2025–26** (DOF E-2, Dec. 2026). A July 2024 LAO analysis showed outbound filers now have significantly higher average incomes than pre-pandemic emigrants, costing roughly **1.6% of PIT in 2022** (an estimated cumulative drag of **~$7 billion/year** in lost state tax revenue).
* **AI Market Concentration Risk (2025–2026)**: The 2025–26 revenue rebound (+$42B+ above 2025 Budget Act projections) was overwhelmingly driven by AI-related equity gains and tech stock-based compensation, leading the LAO (Report `5214`, Nov. 2026) to stress-test a 2027 stock market crash scenario and warn against committing temporary gains to ongoing spending.

---

## 5. Structural Root Causes of Waste, Fraud, and Mismanagement

Across audits of homelessness, EDD, Medi-Cal, CalFresh, High-Speed Rail, and IT modernization, five recurring systemic failure modes explain why California repeatedly suffers billion-dollar accountability breakdowns:

1. **Fragmented Multi-Tier Governance Without Outcome Strings**: State appropriations flow through **58 counties, 482 cities, ~3,000 special districts (>2,000 independent), ~1,000 K–12 school districts, 72 community college districts, and 44 regional Continuums of Care (CoCs)**. In homelessness, over 30 programs across 9+ state entities disbursed ~$24B (FY 2018–19 to 2022–23) without standardized cost-per-exit metrics or enforced clawbacks. In Medi-Cal and CalFresh, counties determine eligibility on local systems while the state (DHCS/CDSS) bears fiscal liability for discrepancies and federal penalties.
2. **Decades-Old Legacy IT & Protracted Procurement**: Core benefit and accounting systems ran on 1970s–1980s COBOL mainframes when COVID-19 hit. Modernization routinely fails or drags on for decades: **FI$Cal** began in 2006 and took **20 years** just to move the State Controller's daily accounting book of record off legacy systems (July 2026), with **8 major agencies** (Caltrans, CDCR, DMV, DWR, DOJ, Lottery, CalSTRS, CALCTRA) still deferred until **2032** (Report `2026-039`). Meanwhile, the **California Department of Technology (CDT)** has remained on the State Auditor's High-Risk list since **2015** for its protracted Project Approval Lifecycle (PAL), echoed by the Little Hoover Commission's October 2026 report (`#298`) on broken state IT procurement.
3. **Emergency Spending Without Pre-Payment Verification**: During the pandemic, state leaders prioritized disbursement speed over baseline controls—suspending EDD cross-matches against incarceration/death records (unlocking $20B–$32.6B in fraudulent UI claims) and halting Medi-Cal redeterminations (leaving unresolved county-state eligibility discrepancies near the level linked to **$1.9 billion** in questionable payments). Even in December 2025, **$2 billion** in remaining federal COVID-19 awards faced expiration or compliance risk, with **20 of 85** State Auditor recommendations unimplemented (Report `2025-601`).
4. **Pro-Cyclical Windfall Spending & Starved Oversight Units**: Revenue surges trigger rapid expansion of entitlements and one-time grant programs without embedded evaluation infrastructure, while subsequent deficits squeeze administrative oversight. Most starkly, while **Medi-Cal spending more than doubled** from 2016 to 2026, DHCS's fraud investigative headcount remained virtually flat (**137 in 2016 vs. 141 in 2026**), cutting investigators per billion dollars spent by **57% (from 1.69 to 0.73)**—even though DHCS itself reports saving **$8.60 for every $1 spent** on fraud investigations (Report `2025-605`, Oct. 2026).
5. **Advisory Oversight Without Enforcement Teeth & Ballot-Box Rigidity**: California's independent oversight bodies publish rigorous diagnostics, yet agencies face minimal statutory penalty for inaction. High-risk designations have persisted for **10 to 19 years** without removal (DHCS since 2007; Water & InfoSec since 2013; CDT since 2015). Simultaneously, voter-enacted ballot formulas (Prop 98, Prop 35, Prop 1) lock in spending silos, narrowing legislative flexibility during downturns and incentivizing accounting maneuvers over program performance reviews.

---

## 6. California's Oversight Ecosystem & Active High-Risk Roster

### A. Key Watchdog Institutions

| Oversight Body | Authority & Role | Scale / Resources | Core Strengths | Key Structural Limitations |
|---|---|---|---|---|
| **California State Auditor (CSA)** | Independent agency (Gov. Code §8543+); conducts JLAC-requested audits, self-initiated **State & Local High-Risk Audits** (§8546.5), annual FI$Cal reviews, Whistleblower Protection Act investigations, SB 1452 tracking. | ~$21.6M GF ops (~$40M+ total w/ reimbursements); led by Grant Parks. Reviewed **2,636 whistleblower cases** (Jan 2024–Oct 2025, `I2025-1`). | High technical rigor, nonpartisan independence, transparent public recommendation tracker. | **No enforcement authority** ("Our office performs no enforcement functions", `I2025-1`); cannot compel compliance, fine agencies, or withhold appropriations. |
| **Legislative Analyst's Office (LAO)** | Nonpartisan fiscal & policy advisor to the Legislature (est. 1941); revenue/budget forecasts, *Fiscal Outlook*, Spending Plan reviews, ballot fiscal analyses. | ~50–60 analysts within Legislative budget; led by Gabriel Petek. | Gold-standard fiscal modeling and structural deficit warnings; routinely flags budget gimmicks. | Purely advisory; no subpoena, audit, or enforcement powers. |
| **State Controller's Office (SCO)** | Independently elected Chief Fiscal Officer (Malia Cohen); pre-audits/disburses state funds, runs payroll, compiles ACFR, audits local governments/grants. | **$207.0M** State Funds (FY 2025–26 est.; $182.4M FY 2026–27 BA, Schedule 9). | Constitutional independence and pre-payment disbursement authority. | Chronically late ACFRs since FY 2017–18; blurred GAAP roles with DOF (KPMG `2025-602`); post-July 2026 FI$Cal reconciliation bugs & manual capital asset reporting (`2026-039`). |
| **Little Hoover Commission (LHC)** | 13-member bipartisan independent commission (est. 1962); reviews executive reorganizations and systemic governance issues. | Small budget (~$1.6M) & staff. | High-level structural reform focus (e.g., Report `#298` IT Procurement, Oct. 2026; Report `#300` Paths for Reform, Nov. 2026). | Advisory only; limited investigative capacity. |
| **Fair Political Practices Commission (FPPC)** | 5-member independent commission (Prop 9, 1974); enforces Political Reform Act (campaign finance, lobbying, Form 700 conflicts, behested payments). | **$18.3M GF** state operations (FY 2025–26); imposed **$802,238 in fines in 2024**. | Direct civil enforcement & permanent local contracting authority (AB 359, 2025). | Mandate excludes programmatic waste/fraud; decade-long delay replacing legacy CAL-ACCESS (CARS launch targeted Nov. 2026). |
| **Sector Inspectors General (CDCR OIG & HSR OIG)** | Dedicated statutory watchdogs for Corrections (CDCR) and High-Speed Rail Authority (created 2022). | CDCR OIG: **$48.1M GF** (2025–26; $53.9M 2026–27); HSR OIG: **$4.3M SF** ($4.7M 2026–27). | Deep domain expertise and continuous real-time monitoring. | **Glaring coverage gaps**: No dedicated Inspector General for **DHCS/Medi-Cal ($220B/yr)**, **EDD**, or **Homelessness/Housing**. |
| **Federal Oversight (DOJ, DOL-OIG, HHS-OIG, CMS, USDA-FNS)** | Criminal prosecution & federal grant compliance across ~$156B–$175B/yr in federal funds flowing through California. | Federal multi-agency investigative & audit resources. | Criminal prosecution power (active EDD fraud ring sentencings into 2026) and binding federal fiscal penalties (OBBBA SNAP error penalties). | Reactive post-hoc enforcement; federal penalties shift losses onto state taxpayers. |

### B. California State Auditor's 8 Active State High-Risk Designations (as of Dec. 2026)

In Report `2025-601` (Dec. 11, 2025) and three major 2026 follow-up High-Risk reports (`2025-602`, `2025-603`, `2025-605`), the State Auditor maintained seven chronic high-risk designations and added an eighth (**CDSS/CalFresh**):

| # | High-Risk Agency / Statewide Issue | On List Since | 2025–2026 Verified Status & Exposure |
|---|---|---:|---|
| 1 | **Department of Health Care Services (DHCS)** — Medi-Cal Eligibility & Provider Payment Oversight | **2007** *(expanded Oct 2026)* | Eligibility discrepancies remain near level tied to **$1.9B** in questionable payments. Oct 2026 Report `2025-605` added provider payments: **>26,000 of 28,000 top-10% high-risk providers ($12B FY 24–25 billings) uninvestigated**; >$2B overpayments identified FY 20–21 to 24–25 ($300M unrecovered); $31M ground-transport upcoding; investigators/$1B down 57%. |
| 2 | **Information Security** (Statewide / CDT) | **2013** | Reporting agencies' cybersecurity maturity remains below state standards; many non-reporting agencies noncompliant despite Cal-Secure 2.0 (July 2026). |
| 3 | **Water Infrastructure & Availability** (DWR / Cal OES) | **2013** | Oct 2026 Report `2025-603`: **57 of 1,222 dams** rated poor/unsatisfactory (+73% since 2023); 726 high/extremely high hazard dams lack financial reserve mandates; 245 dams lack approved Emergency Action Plans; **two-thirds of inspected Central Valley levees** below acceptable condition. |
| 4 | **California Dept. of Technology (CDT)** — IT Project Oversight | **2015** | Protracted PAL approval delays impair service delivery; replacement Project Delivery Lifecycle (PDL, July 2026) lacks proven outcomes. |
| 5 | **Late Financial Reporting & Accountability** (SCO / DOF / FI$Cal) | **2020** | Chronic ACFR delays since FY 2017–18 (FY 21–22 issued Mar 2024; FY 22–23 Dec 2024; FY 23–24 Sep 2025; EDD 5–11 months late). KPMG audit (`2025-602`, Jul 2026) cited blurred SCO/DOF authority & lack of centralized GAAP training; `2026-039` (Dec 2026) flagged post-July 2026 FI$Cal bugs and 8 deferred agencies until 2032. |
| 6 | **Management of Federal COVID-19 Funds** (DOF / Agencies) | **2020** | **~$2B** in federal COVID-19 awards still unspent as of Dec 2025 at risk of expiration/misuse; **20 of 85** prior audit recommendations unimplemented. |
| 7 | **Employment Development Dept. (EDD)** — UI Fraud, Service & Appeals | **2023** | **~$1.5B** improper UI payments in CY 2023–24 (>10% federal limit), incl. **>$500M fraud in 2024 alone**; failed >50% of federal metrics in 2025; met first-payment timeliness standard in **only 1 month since Jan 2013**; **>43%** of denials overturned on appeal (<4% resolved within 30 days vs. 60% federal standard). |
| 8 | **Dept. of Social Services (CDSS)** — CalFresh (SNAP) Payment Error Rate | **2025** *(NEW)* | FFY 2024 Payment Error Rate of **10.98%**. Under federal H.R. 1 / OBBBA (July 2025), failing to drop below 10% triggers 15% benefit cost-sharing (**>$1.8B/yr**) plus 75% admin share (**>$600M/yr**) — **nearly $2.5B/yr** in new state costs starting FFY 2028. |

*Note on Homelessness*: In Report `2025-601` (Dec. 2025), the State Auditor also evaluated **Accountability Over Homelessness Spending and Program Outcomes (Cal ICH)**, concluding it was "premature" to formally designate Cal ICH while new 2024 legislative mandates take effect, while explicitly warning of serious concerns regarding Cal ICH's implementation.

---

## 7. Reforms Enacted & Proposed (2023–2026): Effectiveness Assessment

### A. Enacted Reforms & Operational Reality

1. **Fiscal Stabilization — Proposition 2 / ACA 20 (Approved by Voters Nov. 3, 2026)**
   * *What it does*: Doubles the constitutional **Budget Stabilization Account (BSA)** Rainy Day Fund cap from **10% to 20%** of General Fund tax revenues; weights boom-year capital gains above 10% of GF taxes at **150%** for reserve deposits; extends the 50/50 reserve-and-debt-paydown split through **FY 2039–40**; expands eligible debts to include **federal Unemployment Insurance Trust Fund loans** (~$20B–$21B owed); and excludes BSA/TSHA deposits from the **Gann Limit (SAL)**.
   * *Assessment*: **High structural impact.** Directly addresses California's #1 fiscal vulnerability (boom-bust volatility and the Gann Limit penalty on saving windfalls) and creates a dedicated constitutional mechanism to retire the federal UI debt. Impact begins FY 2027–28.

2. **Homelessness Accountability & Permitting Reform — AB 799, AB 166, EO N-1-24, AB 130 / SB 131, BCSH Split (2024–2026)**
   * *What passed*: **AB 799 (Luz Rivas, Ch. 263, signed Sept. 19, 2024)** and budget trailer **AB 166 (Ch. 48, 2024)** required monthly HHAP and annual ERG outcome reporting and initiated shifting grant administration from Cal ICH to HCD. Governor Newsom issued **Executive Order N-1-24 (July 25, 2024)** post-*Grants Pass* (leading to >16,000 state right-of-way encampment clearings July 2021–May 2025), released a **May 12, 2025 Model Encampment Ordinance** paired with $3.3B in Prop 1 behavioral health funds, and launched **`accountability.ca.gov`**. In **June 2025**, landmark budget trailer bills **AB 130 & SB 131** (followed by **AB 1732** in Sept. 2026) created broad statutory **CEQA exemptions** for urban infill housing and Housing Element rezoning. The 2025–26 budget also split BCSH into a standalone **California Housing and Homelessness Agency** (operational FY 2026–27) and conditioned $500M in future HHAP Round 7 funds on completing prior rounds.
   * *Gaps & Veto*: Governor Newsom **vetoed AB 2903 (2024)**, which would have mandated standardized agency-wide annual cost and outcome reporting across *all* state homelessness programs to Cal ICH. Critics also note the BCSH split adds $4M–$6M/yr in cabinet bureaucracy without consolidating major homelessness programs still housed inside DHCS, CDSS, and Caltrans.

3. **Fraud Prevention & IT Modernization — EBT Chip Cards, EDDNext, FI$Cal, PDL, CARS (2024–2026)**
   * *Proven Win*: **CDSS Chip-and-Tap EBT Cards (2025)** cut reported CalFresh/CalWORKs electronic skimming theft by **~83%** by late 2025/Jan. 2026 (down from >$20M/month peaks in early 2024).
   * *Mixed / Stalled Progress*: **EDDNext** ($1.08B+ across three core reportable projects—Integrated Claims Management $834.6M, Shared Customer Portal $144.4M, Document Management $106.2M—funded through FY 2026–27+) has not yet resolved EDD's High-Risk status (~$1.5B improper payments CY 2023–24). **FI$Cal** hit its July 1, 2026 daily book-of-record milestone, but immediately triggered departmental reconciliation errors (`2026-039`) with 8 major agencies deferred to 2032. **CDT's Project Delivery Lifecycle (PDL)** replaced PAL in July 2026 without proven track record yet. The **CAL-ACCESS Replacement System (CARS)** targeted public launch in late 2026—a full decade after SB 1349 (2016).

4. **Medi-Cal Cost Containment & Integrity (2025–2026)**
   * *What passed*: Froze new Medi-Cal enrollment for undocumented adults starting January 2026, enacted $30/month premiums for UIS adults starting July 2027, reinstated county eligibility CAPs, granted California DOJ direct access to managed-care fraud referrals and claims data (confirmed by HHS-OIG July 2026), and trimmed projected annual Medi-Cal General Fund growth from >7% to **~4.1%** (LAO).
   * *Remaining Gap*: DHCS still leaves **>26,000 top-10% high-risk providers ($12B/yr billings)** uninvestigated due to stagnant investigative staffing (`2025-605`).

### B. High-Leverage Evidence-Based Reform Roadmap (Proposed / Recommended)

Synthesizing findings from the California State Auditor, LAO, KPMG (`2025-602`), and Little Hoover Commission (`#298`, `#300`), five targeted structural reforms offer the highest fiscal return:

1. **Scale Fraud Investigation Capacity Where ROI Is Proven**: Restore DHCS Audits & Investigations staffing from 0.73 back toward pre-2016 levels (1.69 per $1B)—a self-funding investment yielding **$8.60 in savings per $1 spent**—and establish an independent **Office of the Inspector General for Health & Human Services** covering Medi-Cal ($220B/yr) and CalFresh ($15B–$16B/yr).
2. **Give State Auditor Recommendations Binding Budgetary Teeth**: Require automatic budget-control language (or conditional appropriation holds) whenever a state agency leaves high-priority State Auditor recommendations unimplemented beyond 12 months (SB 1452) or remains on the State High-Risk list for >4 consecutive years without hitting measurable milestones.
3. **Close the Homelessness Cost-Per-Outcome Gap**: Enact standardized, cross-agency cost-per-permanent-housing-exit reporting across *all* 30+ state homelessness programs (closing the AB 2903 veto gap) and tie future HHAP/Prop 1 disbursements to audited regional outcome thresholds with automatic reallocation for persistent non-performers.
4. **Enact Single Statutory GAAP Authority & Modular IT Procurement**: Amend the Government Code to assign mutually exclusive ACFR roles between SCO and DOF and designate a single statewide GAAP training authority (per KPMG Report `2025-602`), while implementing the Little Hoover Commission's modular IT contracting reforms (`#298`) so legacy systems cannot drift for 20 years.
5. **Pair Prop 2 Reserves With Multi-Year Fiscal Rules**: Operationalize November 2026's Proposition 2 by adopting binding multi-year expenditure stress-testing (against equity downturn scenarios per LAO Report `5214`) and mandatory sunset/ROI audits for major tax expenditures and ongoing program expansions before they lock in structural deficits.

---

## 8. Primary Sources & Citations

1. **California Department of Finance (DOF)**, *Enacted State Budget Overviews & Schedule 9* (FY 2019–20 through FY 2026–27): [`ebudget.ca.gov/budget/e/2025-26/BudgetOverview`](https://ebudget.ca.gov/budget/e/2025-26/BudgetOverview), [`ebudget.ca.gov/budget/e/2026-27/BudgetOverview`](https://ebudget.ca.gov/budget/e/2026-27/BudgetOverview), [`BS_SCH9.pdf` (2025 & 2026 Budget Acts)](https://ebudget.ca.gov/2025-26/pdf/Enacted/BudgetSummary/BS_SCH9.pdf).
2. **California Department of Finance**, *July 1, 2026 Population Estimates Press Release (E-2)*, Dec. 17, 2026: [`July_2026_Press_Release.pdf`](https://dof.ca.gov/media/docs/forecasting/Demographics/estimates/July_2026_Press_Release.pdf).
3. **Legislative Analyst's Office (LAO)**, *The California Spending Plan: Overview* — [2021–22 (`4448`)](https://lao.ca.gov/reports/2021/4448/2021-Spending-Plan-102721.pdf), [2022–23 (`4616`)](https://lao.ca.gov/Publications/Report/4616), [2023–24 (`4788`)](https://lao.ca.gov/Publications/Report/4788), [2024–25 (`4922`)](https://lao.ca.gov/Publications/Report/4922), [2025–26 (`5079`)](https://lao.ca.gov/Publications/Report/5079), [2026–27 (`5197`)](https://lao.ca.gov/Publications/Report/5197); and [*The 2027–28 Budget: California's Fiscal Outlook* (`5214`, Nov. 18, 2026)](https://lao.ca.gov/Publications/Report/5214).
4. **California State Auditor**, [*Report 2025-601: State High-Risk Audit Program* (Dec. 11, 2025)](https://www.auditor.ca.gov/reports/2025-601/) & [2026–2027 Audit Plan](https://www.auditor.ca.gov/2025-601-auditplan/); [*Report 2025-602 / KPMG: Late Financial Reporting* (Jul. 31, 2026)](https://www.auditor.ca.gov/reports/2025-602/); [*Report 2025-603: Poorly Maintained Dams and Levees* (Oct. 13, 2026)](https://www.auditor.ca.gov/reports/2025-603/); [*Report 2025-605: DHCS Oversight of Medi-Cal Provider Payments* (Oct. 15, 2026)](https://www.auditor.ca.gov/reports/2025-605/); [*Report 2026-039: FI$Cal* (Dec. 10, 2026)](https://www.auditor.ca.gov/reports/2026-039/); [*Report I2025-1: Whistleblower Investigations* (Dec. 12, 2025)](https://www.auditor.ca.gov/reports/i2025-1/).
5. **Little Hoover Commission**, [*Report #298: Technology and California State Government: Procurement & IT Project Delivery* (Oct. 2026)](https://lhc.ca.gov/wp-content/uploads/LHC-Report-298-Final-Public.pdf) & [*Report #300: California's Future Challenges: Paths for Reform* (Nov. 2026)](https://lhc.ca.gov/wp-content/uploads/FINAL-Californias-Future-Challenges-11-20-26.pdf).
6. **Fair Political Practices Commission (FPPC)**, [*2024 Annual Report*](https://www.fppc.ca.gov/siteassets/documents/reports/annual/2024_Annual_Report.pdf) & [Political Reform Act Updates](https://www.fppc.ca.gov/the-law/recent-changes-to-the-political-reform-act/).
7. **Office of the Governor / U.S. BEA**, [*California's Economy Tops $4.5T and Remains World's 4th Largest* (Oct. 5, 2026)](https://www.gov.ca.gov/2026/10/05/californias-economy-continues-to-dominate-topping-4-5-t-in-economic-output-and-remains-the-worlds-fourth-largest-economy/) & [*Model Encampment Ordinance* (May 12, 2025)](https://www.gov.ca.gov/2025/05/12/governor-newsom-releases-state-model-for-cities-and-counties-to-immediately-address-encampments-with-urgency-and-dignity/).
8. **Ballotpedia / California Budget & Policy Center**, [*California Proposition 2 (Nov. 3, 2026): BSA Cap Increase & Gann Limit Amendment*](https://ballotpedia.org/California_Proposition_2,_Budget_Stabilization_Account_Cap_Increase_and_Gann_Limit_Changes_Amendment_(2026)).
