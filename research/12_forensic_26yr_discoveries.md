# California Public Spending Audit — 26-Year Longitudinal Forensic Discoveries (2000–2026)

**As-of Date:** 2026-12-23  
**Reproducible Script:** `scripts/forensic_longitudinal_2000_2026.py`  
**Primary Data Sources:** California DOF (`CHART-A.pdf` & `CHART-B.pdf`, July 2026), LAO, California State Auditor (`2001-009` through `2025-801`), U.S. DOJ, SEC, FCMAT, and `src/data/audit-dataset.json`.

---

## Executive Headline Discoveries (6 Original Longitudinal Findings)

### 1. 26-Year Budget Scale Expansion: General Fund +222% ($78.1B -> $251.5B) Amid High Capital-Gains Volatility
- **Headline Metric:** `+222.0% GF / +264.8% State Funds (FY 00-01 to FY 26-27)`
- **Finding:** Across 27 fiscal years (FY 2000-01 to FY 2026-27), California's General Fund grew 222.0% (4.6% CAGR) from $78.1B to $251.5B, while Total State Funds rose 264.8% ($96.4B to $351.7B) and All Funds incl. Federal rose 291.4%. Annual General Fund spending volatility averaged a 11.46% standard deviation — swinging from -11.75% (2008-09) to +46.68% (2021-22).
- **Primary Basis:** CA DOF Chart A & Chart B (July 2026) / LAO

### 2. The 'Boom-Time Oversight Lag': Every Revenue Windfall or Crisis Surge Preceded Major Audit Scandals by 1-3 Years
- **Headline Metric:** `3 Boom-Bust Cycles -> 1-3 Yr Audit Exposure Lag`
- **Finding:** Mapping 27 fiscal years against 50 chronologically dated audit and enforcement milestones reveals a recurring structural pattern: rapid emergency or windfall spending (2000-01 dot-com/energy, 2005-07 housing boom, 2020-22 pandemic/capital-gains surge) consistently outstrips internal controls, producing peak State Auditor and DOJ exposures 1 to 3 years later (2001-02 DWR/Oracle, 2008-12 bankruptcies/Bell/CCMS, 2021-24 EDD/COVID no-bid/homelessness).
- **Primary Basis:** DOF Chart B + CSA Reports 2001-009 through 2025-605

### 3. Six Structural Failure Playbooks Explain 58 Major California Audits Across Both Parties (2000-2026)
- **Headline Metric:** `58 Cases Across 6 Archetypes`
- **Finding:** Categorizing 58 non-subset California audit/enforcement cases from 2000-2026 shows that 'Weak Pre-Payment Verification & Self-Certification' (15 cases, 25.9%) and 'Municipal / School Bond Pay-to-Play, Governance Capture & Self-Dealing' (12 cases, 20.7%) lead the 26-year record, followed by Legacy IT Scope Creep and Deferred Infrastructure Maintenance — demonstrating bipartisan, structural institutional vulnerabilities rather than single-administration anomalies.
- **Primary Basis:** Longitudinal Synthesis of CSA, LAO, DOJ & SEC Records

### 4. CSA Local High-Risk Program: 60% Exit Rate (6 of 10 Cities) Proves Structured Oversight Works, While 4 Cities Remain Trapped
- **Headline Metric:** `6 Removed vs. 4 Retained (Compton, Lindsay, Montebello, West Covina)`
- **Finding:** California's 482 cities and ~3,000 special districts operate largely outside statewide headlines, yet CSA's Local High-Risk follow-ups (2024-801 & 2025-801) show clear accountability results: 6 of 10 audited cities (Blythe, El Cerrito, Lynwood, San Gabriel, Calexico, Richmond) exited High-Risk status after implementing reserve policies and recovery plans, while Compton (#1 risk since 2019), Lindsay ($6.3M Prop 218 loan forgiveness), Montebello, and West Covina remain High-Risk.
- **Primary Basis:** CA State Auditor Reports 2024-801 & 2025-801

### 5. Low-Population Enclaves & Independent Special Districts Show Disproportionate Governance Capture
- **Headline Metric:** `Vernon (112 residents), Industry (~400), Central Basin MWD (2M+ served)`
- **Finding:** Under-reported audits of Vernon (CSA 2011-131: 21 of 25 service contracts flawed), City of Industry (SCO 2016: $27M undocumented Zerep/IMC payments), Beaumont ($43M Urban Logic embezzlement), and Central Basin MWD (CSA 2015-102: secret $2.75M legal trust) demonstrate that tiny voter bases and obscure special-district boards face acute contracting capture without state statutory intervention.
- **Primary Basis:** CSA 2011-131, CSA 2015-102, SCO 2016, Riverside DA

### 6. Empirical Reform Scoreboard: Preventive Constitutional & Hardware Controls Outperform Post-Hoc Audits
- **Headline Metric:** `Prop 2 ($23.3B BSA peak) & EBT Chip Cards (-83% theft)`
- **Finding:** Across 26 years, California's highest-impact accountability reforms were automatic upfront mechanisms — Prop 2's mandatory capital-gains BSA deposits (preventing a repeat of 2009 IOUs during the 2023-25 deficit), SB 1452's public recommendation tracker, and CDSS's 2025 chip-and-tap EBT cards (-83% skimming) — whereas post-hoc 'pay-and-chase' enforcement recovers only a fraction of disbursed losses.
- **Primary Basis:** LAO Prop 2 Reports / CDSS 2025 / CSA SB 1452

---

## 1. 27-Fiscal-Year California State Budget & Boom–Bust Series (FY 2000–01 to FY 2026–27)

- **General Fund Expansion:** `$78.1B` (FY 2000–01) → `$251.5B` (FY 2026–27) (**+222.0%**, `4.6%` CAGR)
- **Total State Funds Expansion:** `$96.4B` → `$351.7B` (**+264.8%**, `5.1%` CAGR)
- **YoY General Fund Volatility (Std. Dev.):** `11.46%` (Peak single-year surge: **+46.68%** in FY 2021-22; deepest drop: **-11.75%** in FY 2008-09)

> **Methodological Note:** FY 2000–01 through FY 2018–19 reflect exact DOF Chart B/A (July 2026) historical actuals; FY 2019–20 through FY 2026–27 match the enacted budget series in `src/data/audit-dataset.json` (with DOF Chart B comparison values preserved in the JSON payload for full transparency).

| Fiscal Year | General Fund ($B) | YoY GF % | Total State Funds ($B) | All Funds incl. Fed ($B) | Cycle Phase | Key Fiscal & Audit Milestone |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| 2000-01 | $78.1B | — | $96.4B | $137.7B | `boom` | Dot-com IPO/capital-gains peak (+17.4% GF jump over FY 1999-00); California Electricity Crisis erupts, leading |
| 2001-02 | $76.8B | -1.7% | $99.2B | $145.8B | `bust` | Dot-com revenue collapse drives SFEU to -$3.54B; CSA audits $42.6B DWR power contracts (2001-009) and $95M no- |
| 2002-03 | $77.5B | +0.9% | $106.8B | $161.5B | `bust` | Multi-billion structural deficit triggers $9.24B Economic Recovery Bond accounting offset, bond surge ($11.0B) |
| 2003-04 | $78.3B | +1.0% | $104.2B | $156.6B | `bust` | Voters pass Props 57 & 58 (Mar 2004): $15B Economic Recovery Bonds to refinance accumulated deficit plus const |
| 2004-05 | $79.8B | +1.9% | $107.6B | $159.7B | `recovery` | Housing & equity rebound lifts GF revenues +7.1% and restores SFEU to $9.11B; Bay Bridge East Span costs escal |
| 2005-06 | $91.6B | +14.8% | $119.6B | $173.2B | `boom` | Housing boom drives +14.8% GF expenditure surge ($91.6B) and $10.07B SFEU; FI$Cal accounting modernization pla |
| 2006-07 | $101.4B | +10.7% | $130.0B | $182.9B | `boom` | GF crosses $100B for the first time ($101.4B, +10.7%); first Prop 58 BSA transfers occur while structural spen |
| 2007-08 | $103.0B | +1.6% | $138.1B | $194.3B | `boom` | Pre-crash GF peak ($103.0B); housing downturn forces $1.49B BSA clawback; City of Vallejo files Chapter 9 bank |
| 2008-09 | $90.9B | -11.8% | $122.4B | $195.5B | `bust` | Great Recession slashes GF revenues -19.3% ($102.6B -> $82.8B) and SFEU to -$7.39B; voters approve Prop 1A ($9 |
| 2009-10 | $87.2B | -4.1% | $117.0B | $206.1B | `bust` | State issues registered warrants (IOUs) and furloughs workers; federal stimulus lifts federal funds to $89.1B; |
| 2010-11 | $91.5B | +4.9% | $131.0B | $215.7B | `bust` | Continued Prop 58 BSA suspension and -$3.80B SFEU; CSA Report 2010-102 flags $1.9B lifetime risk on Court Case |
| 2011-12 | $86.4B | -5.6% | $126.4B | $199.4B | `bust` | GF trough ($86.4B, -16.1% below FY 2007-08 peak); Judicial Council scraps $500M CCMS (Mar 2012); Stockton & Sa |
| 2012-13 | $96.6B | +11.8% | $141.0B | $211.4B | `recovery` | Voters pass Prop 30 temporary income/sales taxes (Nov 2012), returning SFEU to positive (+$1.57B); State Parks |
| 2013-14 | $100.0B | +3.5% | $142.8B | $215.4B | `recovery` | GF returns to $100B+ ($100.0B) six years after FY 2007-08 peak; Bay Bridge East Span opens at $6.5B (Sep 2013) |
| 2014-15 | $113.4B | +13.4% | $160.3B | $250.3B | `recovery` | Voters approve Prop 2 (Nov 2014) establishing mandatory capital-gains Rainy Day Fund (BSA) deposits & debt pay |
| 2015-16 | $114.5B | +1.0% | $160.2B | $250.9B | `recovery` | First full year of Prop 2 mandatory BSA deposits; CSA exposes Central Basin MWD (2015-102) & State Controller  |
| 2016-17 | $119.3B | +4.2% | $165.9B | $261.2B | `recovery` | Voters extend Prop 30 upper-income brackets via Prop 55; Oroville Dam spillway fails (Feb 2017, $1.1B rebuild) |
| 2017-18 | $124.8B | +4.6% | $177.3B | $269.7B | `boom` | Strong equity/tech gains lift GF revenues +9.3% and SFEU to $10.03B; SB 1 gas tax boosts transportation specia |
| 2018-19 | $140.4B | +12.5% | $203.2B | $300.4B | `boom` | Total State Funds cross $200B ($203.2B) and All Funds cross $300B ($300.4B); multi-billion homelessness block  |
| 2019-20 | $147.8B | +5.3% | $214.8B | $363.8B | `boom` | Pre-COVID baseline; federal funds reflect revised 2019-20 LAO Spending Plan figure. |
| 2020-21 | $133.9B | -9.4% | $202.1B | $479.3B | `whiplash` | Closed $54.3B COVID-19 shortfall via $8.3B BSA withdrawal, deferrals, and federal aid; federal funds surged to |
| 2021-22 | $196.4B | +46.7% | $262.6B | $455.6B | `boom` | Capital gains surged to a record $349B (11.6% of CA personal income); revised 2021-22 federal spending reached |
| 2022-23 | $234.4B | +19.4% | $307.9B | $451.5B | `boom` | Peak surplus ($97.5B May Revision headline; LAO scored $55B overall GF surplus + $33.8B Prop 98 surplus); BSA  |
| 2023-24 | $225.9B | -3.6% | $310.8B | $454.7B | `bust` | Abrupt swing to deficit as capital gains fell from 11.6% to 5.2% of personal income; solved via $13B spending  |
| 2024-25 | $211.5B | -6.4% | $297.9B | $451.1B | `bust` | Two-year budget deal enacted $71B in combined April/June solutions (only ~8% ongoing per SRFO); withdrew $4.9B |
| 2025-26 | $228.4B | +8.0% | $321.1B | $486.7B | `bust` | GF spending rose +$16.9B over 2024-25 enacted (+22% in HHS alone) driven by Medi-Cal expansion overruns; close |
| 2026-27 | $251.5B | +10.1% | $351.7B | $538.9B | `whiplash` | AI-fueled stock market surge lifted 3-year revenues >$42B, enabling $3.6B BSA deposit + $6.4B Temporary Surplu |

### Quantifying the 'Boom-Time Oversight Lag' Across 3 Historic Cycles

- **Cycle 1: Dot-Com Boom, Energy Crisis & Deficit Refinancing (2000-2004)** (Lag: `1-2 years`): Emergency electricity market intervention (AB 1X, Jan 2001) & flush FY 2000-01 IT budgets ($95M Oracle ELA signed May 2001).
  - CSA 2001-009 (Dec 2001): $42.6B in rushed DWR long-term power contracts with supplier-favorable terms.
  - CSA 2001-128 (Apr 2002): $95M no-bid Oracle ELA projected to cost $6M-$41M more than no contract; rescinded Jul 2002.
  - Props 57 & 58 (Mar 2004): $15B Economic Recovery Bonds required to refinance accumulated deficit.
- **Cycle 2: Housing Boom & Great Recession Austerity Wave (2004-2012)** (Lag: `2-4 years`): 29.0% GF expansion ($79.8B -> $103.0B) + municipal bond/pension expansions & mega-IT starts (CCMS, MyCalPAYS, FI$Cal).
  - Vallejo (2008), Stockton (2012), San Bernardino (2012) & Mammoth Lakes (2012) Chapter 9 municipal bankruptcies.
  - City of Bell municipal salary/pension fraud exposed (Jul-Sep 2010) after years of hidden charter pay hikes.
  - CSA 2010-102 (Feb 2011) & CCMS $500M termination (Mar 2012); State Parks $54M reporting gap (2012-121.1); MyCalPAYS $254M termination (2013).
- **Cycle 3: Pandemic Windfall, Capital-Gains Whiplash & AI Revenue Surge (2019-2026)** (Lag: `1-3 years`): $177B pandemic UI disbursement, $3.7B+ emergency no-bid COVID contracts, and $24B FY 2018-23 homelessness expansion amid record $97.5B FY 2022-23 surplus.
  - CSA 2020-628.2 (Jan 2021) & EDD (Oct 2022): $20.0B-$32.6B pandemic UI fraud exposure.
  - CSA 2023-102.1 (Apr 2024): $24.0B homelessness allocations lacked consistent outcome data across 3 of 5 audited programs.
  - Alvarez & Marsal (Mar 2025) LAHSA collapse, CSA 2025-602/603/605 (Jul-Oct 2026) FI$Cal/dams/Medi-Cal High-Risk flags, and $15B+/yr structural deficit outlook (LAO Report 5214, Nov 2026).

---

## 2. 26-Year 'Repeat-Failure Playbook' Taxonomy (58 Verified Cases, 2000–2026)

> **Non-Additive Notice:** Exposure bands per archetype are strictly non-additive across archetypes and categories (mixing estimated fraud, improper-payment rates, unverified pass-through allocations, and multi-decade capital cost projections). Counts exclude subset records (e.g., EDD inmate claims) to prevent double-counting.

| Structural Failure Archetype | Total Cases | Share | 2000–09 | 2010–17 | 2018–26 | Documented Exposure Band (Non-Additive) |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| **Weak Pre-Payment Verification & Self-Certification** | 15 | 25.9% | 1 | 1 | 13 | $20B–$32.6B (EDD pandemic UI) + ~$16B/yr (Medi-Cal PERM) + $1.32B–$1.64B/yr (CalFresh PER) + $1.9B+ confirmed non-EDD fraud |
| **Municipal / School Bond Pay-to-Play, Governance Capture & Self-Dealing** | 12 | 20.7% | 2 | 5 | 5 | $43M Beaumont embezzlement + $132M SD 101 Ash St buyout + $27M undocumented Industry payments + 4 Chapter 9 bankruptcies + 8 CSA Local High-Risk cities |
| **Legacy IT Modernization & Integrator Scope Creep** | 9 | 15.5% | 2 | 1 | 6 | $3.63B+ documented overruns across 12 tracked state/local IT projects + $754M+ scrapped sunk systems (CCMS $500M + MyCalPAYS $254M) |
| **Deferred Infrastructure Maintenance -> $1B+ Emergency Bailout** | 9 | 15.5% | 1 | 2 | 6 | $28B dam backlog + $1.1B Oroville + $6.5B Bay Bridge + $20.1B Delta Tunnel + $126.1B-$231.3B HSR Phase 1 projection |
| **Pass-Through Nonprofit / Local Intermediary Blind Spot** | 7 | 12.1% | 1 | 1 | 5 | $24.0B statewide homelessness allocations (FY 18-23) + $2.3B-$2.4B LAHSA + $675M CalOptima surplus + $400M A3 charter funding |
| **Sole-Source / Emergency No-Bid Procurement** | 6 | 10.3% | 2 | 1 | 3 | $42.6B DWR energy contracts (2001) + $3.7B+ COVID no-bid contracts (2020-21) + $95M Oracle ELA + $650M-$846M/yr SF HSH contracting |

---

## 3. California State Auditor Local High-Risk & Special-District Watchlist (12 Under-Reported Audits)

Across CSA's 2024-801 (Dec 2024) and 2025-801 (Oct 2025) Local High-Risk follow-up audits of 10 designated cities, 6 cities (Blythe, El Cerrito, Lynwood, San Gabriel, Calexico, Richmond) achieved removal while 4 cities (Compton, Lindsay, Montebello, West Covina) remained High-Risk.

| Local Entity | County | Report ID | Current Status | Key Documented Red Flag | Primary Source |
| --- | --- | --- | --- | --- | --- |
| **City of Compton** | Los Angeles | `CSA 2021-802 & 2025-801` | High-Risk RETAINED (Oct 2025) | #1 Highest-Risk CA City (since Oct 2019); 10+ yrs late/incomplete audits | [Report](https://www.auditor.ca.gov/reports/2025-801/) |
| **City of Lindsay** | Tulare | `CSA 2020-804 & 2024-801` | High-Risk RETAINED (Dec 2024) | $6.3M unlawful restricted-fund loan forgiveness; -$3.2M masked GF deficit | [Report](https://information.auditor.ca.gov/reports/2020-804/index.html) |
| **City of West Covina** | Los Angeles | `CSA 2020-806 & 2024-801` | High-Risk RETAINED (Dec 2024) | $59M unfunded OPEB; violated competitive bidding & indefinite P-card limits | [Report](https://information.auditor.ca.gov/reports/2020-806/summary.html) |
| **City of Montebello** | Los Angeles | `CSA 2018-802, 2021-807 & 2024-801` | High-Risk RETAINED (Dec 2024) | $14.7M all-funds deficit (FY 19-20); $4.4M cumulative GF deficit (FY 20-23) | [Report](https://information.auditor.ca.gov/reports/2021-807/index.html) |
| **City of San Gabriel** | Los Angeles | `CSA 2020-805 & 2024-801` | High-Risk REMOVED (Dec 2024) | GF reserves fell +$10.2M -> -$9.9M; $8.5M borrowed from restricted funds | [Report](https://information.auditor.ca.gov/reports/2020-805/summary.html) |
| **City of Calexico** | Imperial | `CSA 2021-805 & 2025-801` | High-Risk REMOVED (Oct 2025) | Frozen grant funds & past overspending -> rebuilt 21% GF reserve by FY 23-24 | [Report](https://information.auditor.ca.gov/reports/2021-805/index.html) |
| **City of Richmond** | Contra Costa | `CSA 2004-117, 2021-806 & 2025-801` | High-Risk REMOVED (Oct 2025) | $396M debt & $13.8M projected deficit -> $75M+ reserves (30%) & $550M tax pact | [Report](https://information.auditor.ca.gov/reports/2021-806/index.html) |
| **City of El Cerrito** | Contra Costa | `CSA 2020-803 & 2024-801` | High-Risk REMOVED (Dec 2024) | 0.00/30 GF reserve score (FY 19-20) -> 16.58/30 after 2022 Fiscal Recovery Plan | [Report](https://information.auditor.ca.gov/reports/2020-803/cap/index.html) |
| **Central Basin Municipal Water District** | Los Angeles | `CSA 2000-115 & 2015-102` | Legislatively Reorganized (AB 1794, 2016) | $2.75M secret legal trust fund; sole-source abuse; 14-year repeat audit | [Report](https://information.auditor.ca.gov/reports/2015-102/summary.html) |
| **Sweetwater Union High School District** | San Diego | `FCMAT AB 139 Report 1281 & SEC Order 33-10981` | SEC Cease-and-Desist & Independent Consultant Oversight | Concealed 3.75% raises to misstate +$22.2M surplus in bond offering | [Report](https://www.sec.gov/newsroom/press-releases/2021-178) |
| **City of Beaumont** | Riverside | `SCO Internal Controls Review (2015) / Riverside DA Case` | 7 Former Officials Charged ($43M); Guilty Pleas & Restitution | $43M embezzled/misappropriated ($36.6M TUMF + $6.2M unauthorized loans) | [Report](https://www.latimes.com/local/lanow/la-me-ln-beaumont-corruption-20160517-snap-story.html) |
| **City of Vernon** | Los Angeles | `CSA 2011-131` | Governance & Purchasing Reforms Adopted Under Legislative Threat | 21 of 25 service/consultant contracts flawed; 112 residents governing 55,000 jobs | [Report](https://information.auditor.ca.gov/reports/summary/2011-131) |

---

## 4. Extended 2000–2017 Chronological Timeline Milestones (18 Events)

| Date | Track | Milestone | Amount / Scale | Primary Source |
| --- | --- | --- | --- | --- |
| `2001-12-20` | `waste` | State Auditor Report 2001-009 Flags Risks in DWR's $42.6B Energy Crisis Power Contracts | $42.6B contract portfolio (57 long-term deals) | [CA State Auditor Report 2001-009](https://information.auditor.ca.gov/reports/summary/2001-009) |
| `2002-04-16` | `waste` | State Auditor Report 2001-128 Exposes $95M No-Bid Oracle Enterprise Licensing Deal | $95M contract ($6M–$41M est. net overpayment) | [CA State Auditor Report 2001-128](https://information.auditor.ca.gov/pdfs/reports/2001-128.pdf) |
| `2004-03-02` | `reforms` | Voters Approve Propositions 57 & 58 ($15B Deficit Refinancing & Balanced Budget Act) | $15B Economic Recovery Bonds ($11.3B issued) | [LAO Proposition 57 Analysis](https://lao.ca.gov/ballot/2004/57_03_2004.htm) |
| `2006-09-25` | `reforms` | SB 1452 Mandates 60-Day, 6-Month & 1-Year State Auditor Recommendation Tracking | Statewide statutory audit compliance mandate | [CA State Auditor (SB 1452 Mandate)](https://information.auditor.ca.gov/reports/recommendations/2015-102) |
| `2008-05-23` | `waste` | City of Vallejo Files Chapter 9 Bankruptcy, Signaling Great Recession Municipal Stress | 3-year Chapter 9 restructuring (retiree health cut to $300/mo) | [LAO Local Government Bankruptcy Report (2012)](https://lao.ca.gov/reports/2012/localgov/local-government-bankruptcy-080712.aspx) |
| `2010-09-21` | `fraud` | LA County DA Charges 8 City of Bell Officials in Municipal Salary & Pension Fraud Scandal | $8M+ secret pensions & $230K+ unauthorized loans | [LA County District Attorney Press Release](https://da.lacounty.gov/sites/default/files/press/041014_Spaccia_Sentenced_to_Prison.pdf) |
| `2011-02-08` | `waste` | State Auditor Report 2010-102 Warns Court Case Management System Could Cost $1.9B | $1.9B projected lifetime cost ($500M already spent) | [CA State Auditor Report 2010-102](https://www.bsa.ca.gov/pdfs/reports/2010-102.pdf) |
| `2011-10-09` | `reforms` | AB 506 Enacts Mandatory Neutral Evaluation Before California Municipal Chapter 9 Filings | Statewide local insolvency mediation gatekeeper | [LAO Local Government Bankruptcy Report (2012)](https://lao.ca.gov/reports/2012/localgov/local-government-bankruptcy-080712.aspx) |
| `2012-03-27` | `waste` | Judicial Council Terminates $500M California Court Case Management System (CCMS) | ~$500M sunk & scrapped (vs. $1.9B–$2.0B projected) | [ZDNet / Judicial Council (2012)](https://www.zdnet.com/article/california-abandons-2-billion-court-management-system/) |
| `2012-06-28` | `waste` | Stockton, Mammoth Lakes & San Bernardino Enter Chapter 9 Municipal Bankruptcies | 3 California municipalities file Chapter 9 in 6 weeks | [LAO Local Government Bankruptcy Report (Aug 2012)](https://lao.ca.gov/reports/2012/localgov/local-government-bankruptcy-080712.aspx) |
| `2013-02-26` | `waste` | State Auditor Report 2012-121.1 Documents $54M State Parks Special-Fund Discrepancies | $54M unreported balances ($33.5M OHV understatement) | [CA State Auditor Report 2012-121.1](https://information.auditor.ca.gov/reports/summary/2012-121.1) |
| `2013-08-12` | `waste` | Senate Oversight Report Dissects $254M MyCalPAYS Payroll Project Collapse | $254M spent & scrapped ($59M recouped from SAP) | [CA Senate Office of Oversight & Outcomes (2013)](https://sooo.senate.ca.gov/sites/sooo.senate.ca.gov/files/crash%20course%2008%2012%2013%20FINAL.pdf) |
| `2013-09-02` | `waste` | San Francisco–Oakland Bay Bridge East Span Opens at $6.5B After Multi-Billion Overruns | $6.5B final cost (up from $1.29B–$2.6B baselines) | [CA State Auditor Report 2018-104](https://information.auditor.ca.gov/reports/2018-104/auditresults.html) |
| `2014-11-04` | `reforms` | Voters Overwhelmingly Pass Proposition 2 Creating Modern Rainy Day Fund (BSA) | 1.5% GF + excess capital gains -> 10% BSA cap & debt paydown | [LAO Report 4418 (Proposition 2 Overview)](https://lao.ca.gov/Publications/Report/4418) |
| `2015-12-03` | `waste` | State Auditor Report 2015-102 Exposes Secret $2.75M Trust & Governance Failure at Central Basin MWD | $2.75M undisclosed legal trust & sole-source contracting abuse | [CA State Auditor Report 2015-102](https://information.auditor.ca.gov/reports/2015-102/summary.html) |
| `2016-02-24` | `politics` | Former State Senators Leland Yee & Ron Calderon Sentenced in Federal Corruption Cases | 5 years (Yee, Feb 2016) & 42 months (Calderon, Oct 2016) | [U.S. DOJ (USAO-NDCA & USAO-CDCA, 2016)](https://www.justice.gov/usao-ndca/pr/former-state-senator-leland-yee-sentenced-five-years-imprisonment-racketeering) |
| `2016-05-17` | `fraud` | Riverside DA Charges 7 Former City of Beaumont Officials in $43M Public Funds Embezzlement | $43M alleged embezzlement ($36.6M TUMF + $6.2M loans) | [Los Angeles Times / Riverside County DA (2016)](https://www.latimes.com/local/lanow/la-me-ln-beaumont-corruption-20160517-snap-story.html) |
| `2017-02-07` | `waste` | Oroville Dam Spillway Failure Forces 188,000-Person Evacuation & $1.1B Emergency Rebuild | $1.1B emergency reconstruction (188,000 evacuated) | [ASDSO / Independent Forensic Team Report (2018)](https://damfailures.org/case-study/oroville-dam-california-2017) |

---

## Primary Sources (28 Verified Citations)

- `DOF-CHART-B-2026` (2026-07-01): [CHART B: Historical Data — Budget Expenditures (General, Special, Bond, and Federal Funds, 1982-83 to 2026-27)](https://dof.ca.gov/media/docs/budget/historical-budget-information/summary-schedules-and-historical-charts/CHART-B.pdf) — *California Department of Finance (DOF)*
- `DOF-CHART-A-2026` (2026-07-01): [CHART A: Historical Data — General Fund Budget Summary (1978-79 to 2026-27)](https://dof.ca.gov/media/docs/budget/historical-budget-information/summary-schedules-and-historical-charts/CHART-A.pdf) — *California Department of Finance (DOF)*
- `2001-009` (2001-12-20): [Report 2001-009: California Energy Markets — Pressures Have Eased, but Cost Risks Remain ($42.6B DWR Power Contracts)](https://information.auditor.ca.gov/reports/summary/2001-009) — *California State Auditor*
- `2001-128` (2002-04-16): [Report 2001-128: Enterprise Licensing Agreement — The State Failed to Exercise Due Diligence When Contracting With Oracle](https://information.auditor.ca.gov/pdfs/reports/2001-128.pdf) — *California State Auditor*
- `LAO-PROP57-2004` (2004-03-02): [Proposition 57: The Economic Recovery Bond Act (Ballot Analysis)](https://lao.ca.gov/ballot/2004/57_03_2004.htm) — *California Legislative Analyst's Office (LAO)*
- `LAO-CH9-2012` (2012-08-07): [Local Government Bankruptcy in California: Questions and Answers (Vallejo, Stockton, San Bernardino, Mammoth Lakes)](https://lao.ca.gov/reports/2012/localgov/local-government-bankruptcy-080712.aspx) — *California Legislative Analyst's Office (LAO)*
- `2011-131` (2012-06-21): [Report 2011-131: City of Vernon — Although Reform Is Ongoing, Past Poor Decision Making Threatens Its Financial Stability](https://information.auditor.ca.gov/reports/summary/2011-131) — *California State Auditor*
- `2012-121.1` (2013-02-26): [Report 2012-121.1: Department of Parks and Recreation — Flawed Budgeting Practices and Understated Fund Balances](https://information.auditor.ca.gov/reports/summary/2012-121.1) — *California State Auditor*
- `2015-102` (2015-12-03): [Report 2015-102: Central Basin Municipal Water District — Its Board of Directors Has Failed to Provide the Leadership Necessary](https://information.auditor.ca.gov/reports/2015-102/summary.html) — *California State Auditor*
- `2018-104` (2018-08-28): [Report 2018-104: Toll Bridge Seismic Retrofit Program (Bay Bridge East Span $6.5B Audit)](https://information.auditor.ca.gov/reports/2018-104/auditresults.html) — *California State Auditor*
- `2020-803` (2021-03-16): [Report 2020-803: City of El Cerrito — Excessive Spending and Insufficient Efforts Jeopardize Ongoing Fiscal Viability](https://information.auditor.ca.gov/reports/2020-803/cap/index.html) — *California State Auditor*
- `2020-804` (2021-08-26): [Report 2020-804: City of Lindsay — It Must Take Substantial Action to Address Its Financial Problems](https://information.auditor.ca.gov/reports/2020-804/index.html) — *California State Auditor*
- `2020-805` (2021-04-29): [Report 2020-805: City of San Gabriel — Poor Financial Management Has Eroded Its Financial Condition](https://information.auditor.ca.gov/reports/2020-805/summary.html) — *California State Auditor*
- `2020-806` (2020-12-01): [Report 2020-806: City of West Covina — Its Deteriorating Financial Situation Threatens Its Fiscal Stability](https://information.auditor.ca.gov/reports/2020-806/summary.html) — *California State Auditor*
- `2021-802` (2022-10-13): [Report 2021-802: City of Compton — Financial Mismanagement and a Lack of Leadership Threaten Compton's Ability to Serve the Public](https://information.auditor.ca.gov/reports/2021-802/index.html) — *California State Auditor*
- `2021-805` (2022-10-20): [Report 2021-805: City of Calexico — Past Overspending and Ongoing Administrative Deficiencies Limit Its Ability to Serve the Public](https://information.auditor.ca.gov/reports/2021-805/index.html) — *California State Auditor*
- `2021-806` (2022-11-10): [Report 2021-806: City of Richmond — Anticipated Deficits, High Pension Debt, and Mismanagement of Its Housing Authority](https://information.auditor.ca.gov/reports/2021-806/index.html) — *California State Auditor*
- `2021-807` (2021-10-14): [Report 2021-807: City of Montebello — Although It Is Making Positive Changes, It Remains at High Risk](https://information.auditor.ca.gov/reports/2021-807/index.html) — *California State Auditor*
- `2024-801` (2024-12-19): [Report 2024-801: Local High Risk Program — Removing High-Risk Designation From Four Cities and Retaining for Three Others](https://www.auditor.ca.gov/reports/2024-801/) — *California State Auditor*
- `2025-801` (2025-10-07): [Report 2025-801: Local High-Risk Program — Removing High-Risk Designation From Two Cities and Retaining for One Other](https://www.auditor.ca.gov/reports/2025-801/) — *California State Auditor*
- `SEC-33-10981` (2021-09-16): [SEC Charges Sweetwater Union High School District and Former CFO with Misleading Municipal Bond Investors (Release 2021-178 / Order 33-10981)](https://www.sec.gov/newsroom/press-releases/2021-178) — *U.S. Securities and Exchange Commission (SEC)*
- `FCMAT-1281` (2020-06-17): [Sweetwater Union High School District AB 139 Extraordinary Audit Report (Report 1281)](https://www.fcmat.org/PublicationsReports/Sweetwater-UHSD-AB-139-final-report-1281.pdf) — *Fiscal Crisis & Management Assistance Team (FCMAT)*
- `DOJ-NDCA-2016-0224` (2016-02-24): [Former State Senator Leland Yee Sentenced to Five Years' Imprisonment on Racketeering Conspiracy Charges](https://www.justice.gov/usao-ndca/pr/former-state-senator-leland-yee-sentenced-five-years-imprisonment-racketeering) — *U.S. Department of Justice (USAO-NDCA)*
- `DOJ-CDCA-2016-1022` (2016-10-22): [Former State Senator Ronald Calderon Sentenced to 42 Months in Federal Prison for Receiving Over $150,000 in Bribes](https://www.justice.gov/usao-cdca/pr/former-state-senator-ronald-calderon-sentenced-42-months-federal-prison-receiving-over) — *U.S. Department of Justice (USAO-CDCA)*
- `LAO-4418` (2021-04-26): [The 2021-22 Budget: The Governor's Proposition 2 Proposals (Rainy Day Fund Overview)](https://lao.ca.gov/Publications/Report/4418) — *California Legislative Analyst's Office (LAO)*
- `LADA-2014-0410` (2014-04-10): [Angela Spaccia Sentenced to Prison in City of Bell Corruption Case](https://da.lacounty.gov/sites/default/files/press/041014_Spaccia_Sentenced_to_Prison.pdf) — *Los Angeles County District Attorney's Office*
- `LAT-BEAUMONT-2016` (2016-05-17): [7 Former Top Officials of Beaumont Charged with Corruption ($43M Embezzlement Case)](https://www.latimes.com/local/lanow/la-me-ln-beaumont-corruption-20160517-snap-story.html) — *Los Angeles Times*
- `ASDSO-OROVILLE-2017` (2018-01-05): [Oroville Dam (California, 2017) Case Study & Independent Forensic Team Summary ($1.1B Recovery)](https://damfailures.org/case-study/oroville-dam-california-2017) — *Association of State Dam Safety Officials (ASDSO)*
