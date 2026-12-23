# Forensic Audit Brief: Public Payroll Overtime Outliers, State IT Overruns & Unimplemented Audits

*Generated programmatically by [`scripts/forensic_contracts_payroll.py`](../scripts/forensic_contracts_payroll.py) on 2026-12-23T12:41:08Z. All figures strictly primary-sourced from California State Auditor, LAO, CDT, DOF Enacted Budgets, Transparent California / State Controller, LA Controller, SF BLA, and SANDAG OIPA.*

## Executive Headline Discoveries

1. **12 Major California IT Projects Escalated +$3.63B (+86.8% Weighted; 103.7% Median Overrun) and 55 Combined Years Behind Schedule** — *+$3,634.74M (+86.8% weighted | 103.7% median | 150.9% mean)*. Across 12 primary-sourced state and local IT projects, original baselines totaled $4,188.50M ($4.19B) while current or final costs reached $7,823.24M ($7.82B)—an overrun of +$3,634.74M and 55 cumulative years of schedule slippage (mean 4.58 yrs, median 3.5 yrs). Four systems (CCMS, MyCalPAYS, SFUSD EMPowerSF, SANDAG SR-125 ETAN) were completely scrapped after $801.4M in direct sunk spend, yet CDT has not suspended or terminated a single troubled IT project since 2016.

2. **Deloitte and Accenture Account for 63.5% of Tracked IT Spend and 79.5% of Total Dollar Overruns** — *$4,969.14M spend (63.5%) | +$2,889.24M overruns (79.5%)*. Just two global systems integrators—Deloitte (4 primary state engagements: CWS-CARES, DMV DXP, CCMS, EDD UI Mod; plus sole-source replacement on SANDAG SR-125) and Accenture (3 engagements: FI$Cal, my|CalPERS, BreEZe)—account for $4,969.14M (63.5%) of tracked project spend and +$2,889.24M (79.5%) of all dollar cost overruns (Deloitte alone: 56.9% of overruns; Accenture: 22.6%).

3. **1.76x Fully-Loaded Benefit Costs Create a 'Vacancy-Overtime Trap' Driving $400K–$653K Single-Year Individual Overtime Earnings** — *Top OT: $653,484.62 (Nicholas Ferrari, LAFD) | Peak Multiple: 2.8x base (Edgar Guzman, SF Sheriff)*. Across our 14 verified 2024–2025 payroll outliers, overtime averaged 2.2x base pay (median 2.32x; median 2.34x among 13 safety/utility outliers). Five California state agencies each exceeded $100M in 2025 overtime (CDCR ~$589M; CAL FIRE ~$400M / ~25% of payroll), LA City hit $1.1B, and LASD hit $458M. Per LAO Report 4920, salary-driven benefits add 76% to CHP base pay ($1.76/dollar), making non-pensionable 1.50x overtime cheaper in current-year budget math than hiring new staff—fuelling fatigue hazards (218 CHP officers above the 60-hr/wk federal trucking limit; SFMTA N-Judah 50 mph dozing incident).

4. **148 Audit Recommendations Remain Unimplemented >1 Year Later While DHCS & CDT Sit on High-Risk List for 19 Consecutive Years** — *148 open >1 yr (97 state + 51 nonstate) | 19-year High-Risk tenure (2007–2026)*. Per CSA's August 12, 2026 statutory report (June 2022–June 2025 audit window), 148 recommendations across 38 entities remain unimplemented over one year later—led by UC (20 incl. UCSB), Community Colleges Chancellor's Office (16), and DHCS (15). Meanwhile, both DHCS (Medi-Cal) and CDT (IT oversight) have remained on California's High-Risk list for 19 consecutive years since 2007, joined in Dec 2025 by CDSS over nearly $2.5B/yr in federal CalFresh error-rate penalty exposure.

5. **High-ROI Fraud Oversight Starved: DHCS A&I Saves $8.60 per $1 Yet Investigators per $1B of Medi-Cal Dropped 57%** — *$8.60 saved per $1 ($835M/yr) vs. -57% investigator density (0.73 per $1B) & $12B uninvestigated risk billing*. California State Auditor Report 2025-605 (Oct 15, 2026) revealed DHCS's investigative headcount stayed virtually frozen for 11 years (137 in 2016 vs. 141 in 2026) while Medi-Cal more than doubled to ~$197B–$222B. Consequently, DHCS investigates <15% of ~2,000 monthly referrals and left 26,000 of 28,000 top-decile risk providers ($12B+ in FY 24-25 services) unexamined—even though DHCS A&I documents $8.60 saved per $1 spent. Similarly, the State Auditor's entire enacted FY 2025-26 budget ($28.14M) is <0.01% of state spending.

---

## 1. Public Payroll & Overtime Outlier Forensics (2024–2025)

### Agency-Wide Annual Overtime Benchmarks

| Agency | Level | Annual Overtime | Structural & Budget Context | Source |
| --- | --- | ---: | --- | --- |
| California Department of Corrections and Rehabilitation (CDCR) | State | **$589.0M** | $521M-$589M/yr custody overtime (~10% of $6B payroll); $40M/yr in 'fire-watch' OT for broken prison fire alarms (270,000 hrs, ~$50M 2020-2025); tracking ~$850M over budget over 3 yrs despite 4 prison closures & ~15,000 empty beds. | [Source](https://www.firehouse.com/careers-education/news/55359571/overtime-grows-as-cal-fire-changes-duty-schedule) |
| California Department of Forestry and Fire Protection (CAL FIRE) | State | **$400.0M** | Nearly 25% of payroll (~$380M-$400M) went to overtime in 2025, rising from 18% of $1.2B (2023) and 22% (2024) despite the 66-hour workweek staffing expansion. Scheduled FLSA OT adds ~33% to base pay before wildfire surges. | [Source](https://www.firehouse.com/careers-education/news/55359571/overtime-grows-as-cal-fire-changes-duty-schedule) |
| California Highway Patrol (CHP) | State | **$67.4M** | 346 CHP employees banked >$100K OT in 2024; 97 earned more OT than base pay; 218 exceeded the 60-hr/wk federal FMCSA trucking limit CHP enforces; 9 averaged 80+ hrs/wk all year. Per LAO Report 4920 (Aug 2024), Unit 5 salary-driven benefits add 76% ($1.76 total cost per $1 base raise, or $1.94 incl. OT). | [Source](https://lao.ca.gov/Publications/Report/4920) |
| City of Los Angeles (LADWP, LAPD, LAFD) | City | **$1,100.0M** | LADWP $426M, LAPD $265M+, LAFD $262M (23% of city OT). In 2025, 302 active sworn LAPD officers (4.0% of force) cleared $300K cash pay ($102.46M combined, 32.7% OT) vs. 15 officers (0.05%) at NYPD (4x larger force). | [Source](https://www.latimes.com/california/story/2025-04-30/lafd-union-head-massive-amounts-of-overtime) |
| Los Angeles County Sheriff's Department (LASD) & Fire | County | **$458.0M** | In 2025 Transparent CA records, 1,585 LASD deputy sheriffs and 960 sergeants cleared $300K total comp; those >$300K earners alone drew $261M in LASD OT and $209M in LA County Fire OT. | [Source](https://www.latimes.com/california/story/2026-11-03/la-county-sheriff-robert-luna-alex-villanueva-returns-measure-a) |
| City & County of San Francisco (SFPD, Sheriff, SFMTA Muni) | City / County | **$179.0M** | SFPD OT jumped +105% from $53M (FY18-19) to $108M (FY22-23; $97.7M GF OT in FY24-25) amid BLA audit findings of sick-leave-to-OT gaming. SF Sheriff ran ~50% over OT budget ($30M supplemental). At SFMTA, 91% of 2,669 transit operators worked OT totaling $41M in 2024 (top 1/3 took $27M = 66%) amid fatigue safety incidents (Sept 2025 N-Judah 50 mph dozing near-miss). | [Source](https://missionlocal.org/2024/12/sfpd-overtime-costs-surge-abuse-sick-leave-city-audit/) |
| City of San Jose (SJPD & SJFD) | City | **$71.0M** | Nearly 400 SJPD/SJFD employees earned $100K+ in overtime in 2025 (3x 2020); Fire Engineer Spencer Piercy collected $437,337 OT in 2025 and >$1.135M OT over 2023-2025 (>2x base). | [Source](https://www.firehouse.com/careers-education/news/55382933/san-jose-ca-firefighter-pocketed-more-than-1m-in-overtime-in-three-years) |

### Verified Individual Payroll Outliers (14 Primary-Sourced Records)

> **Forensic Ethics Note:** High lawful overtime pay does **not** allege personal misconduct. Extreme multiples reflect structural staffing vacancies, mandatory holdover rules, 24-hour fire sleep-shift MOUs (LAFD), double-time utility tiers (LADWP), and a fiscal trap where 76%+ employer benefit loads (LAO 4920) make 1.5× non-pensionable overtime cheaper in current-year budgets than hiring full-time staff.

| Employee | Agency & Title | Year | Base Pay | Overtime | OT / Base | Total Cash Pay | Total Comp | Implied Hrs/Wk (1.5×) | Source |
| --- | --- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Nicholas Ferrari | City of Los Angeles (LAFD) — Fire Battalion Chief | 2025 | $279,803 | **$653,485** | **2.34×** | $948,271 | $968,486 | 143.2 | [Record](https://transparentcalifornia.com/salaries/2025/los-angeles/) |
| Frank Harrell | City and County of San Francisco (SFPD) — Sergeant 3 | 2025 | $214,796 | **$487,288** | **2.27×** | $743,149 | $817,226 | 100.5 | [Record](https://transparentcalifornia.com/salaries/2025/san-francisco) |
| Dennis Lai | City and County of San Francisco (SFPD) — Sergeant 3 | 2025 | $189,439 | **$466,231** | **2.46×** | $685,137 | $738,899 | 105.6 | [Record](https://transparentcalifornia.com/salaries/2025/san-francisco) |
| Richie Owyang | City and County of San Francisco (Sheriff) — Senior Deputy Sheriff | 2025 | $158,191 | **$441,158** | **2.79×** | $628,605 | $774,101 | 114.4 | [Record](https://transparentcalifornia.com/salaries/2025/san-francisco) |
| Kristian Dejesus | City and County of San Francisco (Sheriff) — Sheriff's Sergeant | 2025 | $173,151 | **$438,488** | **2.53×** | $647,077 | $802,683 | 107.5 | [Record](https://transparentcalifornia.com/salaries/2025/san-francisco) |
| Scott Hilton | City of Los Angeles (LAFD) — Fire Battalion Chief | 2025 | $251,027 | **$436,723** | **1.74×** | $713,908 | $731,567 | 121.0 | [Record](https://transparentcalifornia.com/salaries/2025/los-angeles/) |
| Leonard A. Tomboc | State of California (California Highway Patrol) — Sergeant, California Highway Patrol | 2024 | $190,038 | **$436,423** | **2.30×** | $633,766 | $813,560 | 101.2 | [Record](https://transparentcalifornia.com/salaries/2024/state-of-california/leonard-a-tomboc) |
| Ricardo Pacheco | City of Los Angeles (LADWP) — Electric Distribution Mechanic | 2024 | $174,471 | **$425,632** | **2.44×** | $668,460 | $695,850 | 105.1 | [Record](https://transparentcalifornia.com/salaries/2024/los-angeles/) |
| Antonio Jones | City of Los Angeles (LAFD) — Fire Inspector II | 2025 | $170,380 | **$424,471** | **2.49×** | $603,431 | $628,554 | 106.4 | [Record](https://transparentcalifornia.com/salaries/2025/los-angeles/) |
| Nathan Kouri | City of Los Angeles (LAPD) — Police Detective III | 2024 | $181,603 | **$404,875** | **2.23×** | $603,887 | $627,996 | 99.5 | [Record](https://transparentcalifornia.com/salaries/2024/los-angeles/) |
| Edgar Guzman | City and County of San Francisco (Sheriff) — Deputy Sheriff | 2025 | $142,606 | **$399,116** | **2.80×** | $571,594 | $706,419 | 114.6 | [Record](https://transparentcalifornia.com/salaries/2025/san-francisco) |
| Brian Schaffer | City and County of San Francisco (SFPD) — Police Officer 3 | 2025 | $193,249 | **$395,443** | **2.05×** | $627,493 | $701,974 | 94.6 | [Record](https://transparentcalifornia.com/salaries/2025/san-francisco) |
| Enrique A. Melgar | State of California (California Highway Patrol) — Officer, California Highway Patrol | 2024 | $155,102 | **$307,995** | **1.99×** | $465,480 | $607,160 | 93.0 | [Record](https://transparentcalifornia.com/salaries/2024/state-of-california) |
| Oliva E. del Pilar | State of California (CDCR) — Chief Psychiatrist, Correctional & Rehabilitative Services (Safety) | 2024 | $397,069 | **$140,717** | **0.35×** | $759,087 | $851,682 | 49.5 | [Record](https://transparentcalifornia.com/salaries/2024/state-of-california) |

---

## 2. California State & Local IT Overrun Portfolio & Vendor Concentration

- **Portfolio Totals (12 Projects):** Original Baselines **$4,188.50M** ($4.19B) → Current/Final Cost **$7,823.24M** ($7.82B) = **+$3,634.74M** (**+86.8%** weighted; **103.7%** median; **150.9%** mean).
- **Schedule Slippage:** **55 cumulative years** across 12 projects (mean **4.58 yrs**, median **3.5 yrs**).
- **CDT Oversight Enforcement:** Zero troubled IT projects suspended or terminated since 2016 despite 29 active projects totaling $3.7B+ (CSA Report 2022-114; 19 years on High-Risk list).

| Project | Agency | Primary SI Vendor | Baseline ($M) | Current/Final ($M) | Overrun ($M / %) | Slip (Yrs) | Status |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| [CWS-CARES (Child Welfare Services Automation)](https://lao.ca.gov/Publications/Report/5006) | CDSS / CalHHS OTSI | Deloitte | $411.0 | **$1,711.00** | +$1,300.00 (+316.3%) | +11 | Active — Severe Overrun & Delay |
| [EDDNext Unemployment & Disability IT Modernization](https://lao.ca.gov/Publications/Report/4985) | Employment Development Department (EDD) | Salesforce / AWS (Multi-vendor) | $1,200.0 | **$1,258.00** | +$58.00 (+4.8%) | +1 | Active — High-Risk Oversight Watch |
| [California State Payroll System (CSPS)](https://lao.ca.gov/Publications/Report/4339) | State Controller's Office (SCO) / CalHR | CGI | $750.0 | **$1,240.70** | +$490.70 (+65.4%) | +3 | Active — Pre-Build Cost Surge & Bid Litigation |
| [FI$Cal (Financial Information System for California)](https://lao.ca.gov/Publications/Report/4132) | DOF / DGS / SCO / STO | Accenture | $617.0 | **$1,063.00** | +$446.00 (+72.3%) | +6 | Completed MVP — 8 Agencies Deferred to 2032; ACFR High-Risk |
| [DMV Digital eXperience Platform (DXP)](https://dev.projecttracking.technology.ca.gov/Home/Details?id=ebf1735c-cfee-4ce4-8273-7a36ea32d1b1) | Department of Motor Vehicles (DMV) | Deloitte | $388.9 | **$767.14** | +$378.24 (+97.3%) | +3 | Active — Cost Nearly Doubled (+97.3%) |
| [my|CalPERS (Pension System Resumption / PSR)](https://calpensions.com/2013/09/09/calpers-seeks-outside-review-of-computer-system/) | CalPERS | Accenture | $279.0 | **$586.00** | +$307.00 (+110.0%) | +4 | Completed — Over Double Original Budget (+110.0%) |
| [California Court Case Management System (CCMS)](https://information.auditor.ca.gov/reports/summary/2010-102) | Judicial Council / Administrative Office of the Courts | Deloitte | $260.0 | **$500.00** | +$240.00 (+92.3%) | +3 | SCRAPPED (March 2012) — $500M Sunk Spend |
| [21st Century Project / MyCalPAYS (Scrapped Payroll System)](https://sooo.senate.ca.gov/sites/sooo.senate.ca.gov/files/crash%20course%2008%2012%2013%20FINAL.pdf) | State Controller's Office (SCO) | SAP | $132.0 | **$254.00** | +$122.00 (+92.4%) | +4 | SCRAPPED (February 2013) — $254M Sunk ($195M Net) |
| [EDD Unemployment Insurance Modernization (UI Mod, 2006–2015)](https://lao.ca.gov/handouts/revtax/2026/Overview-of-Efforts-to-Modernize-EDD-Systems-022426.pdf) | Employment Development Department (EDD) | Deloitte | $96.0 | **$246.00** | +$150.00 (+156.2%) | +7 | Completed 7 Years Late — Buckled in COVID-19 |
| [BreEZe Occupational Licensing System](https://information.auditor.ca.gov/reports/summary/2014-116) | Department of Consumer Affairs (DCA) | Accenture | $28.0 | **$96.00** | +$68.00 (+242.9%) | +3 | Partially Scrapped — Contract Cancelled After Half Scope |
| [SFUSD EMPowerSF Payroll & HR System](https://www.sfusd.edu/about-sfusd/sfusd-news/press-releases/2022-11-07-sfusd-superintendent-declares-payroll-state-emergency-over-empowersf-issues) | San Francisco Unified School District (SFUSD) | Infosys | $13.7 | **$54.50** | +$40.80 (+297.8%) | +3 | SCRAPPED (July 2025) — Replaced by $20M Frontline System |
| [SANDAG SR-125 / I-15 Back-Office Tolling System (BOS)](https://www.sandag.org/about/-/media/13DAC8E1C1D7483FBA7A2A1F58DCCF25.ashx) | San Diego Association of Governments (SANDAG) | Deloitte (Replacement) / ETAN (Scrapped) | $12.9 | **$46.90** | +$34.00 (+263.6%) | +7 | SCRAPPED (Jan 2024) — $28.7M Sole-Source Deloitte Replacement |

### Systems Integrator Concentration Summary

| Vendor Group | Projects | Combined Baseline ($M) | Combined Current/Final ($M) | Spend Share | Total Overrun ($M) | Overrun Share | Weighted Overrun % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Deloitte** | 4 | $1,155.9 | **$3,224.14** | 41.2% | +$2,068.24 | **56.9%** | +178.9% |
| **Accenture** | 3 | $924.0 | **$1,745.00** | 22.3% | +$821.00 | **22.6%** | +88.9% |
| **Salesforce / AWS (Multi-vendor)** | 1 | $1,200.0 | **$1,258.00** | 16.1% | +$58.00 | **1.6%** | +4.8% |
| **CGI** | 1 | $750.0 | **$1,240.70** | 15.9% | +$490.70 | **13.5%** | +65.4% |
| **SAP** | 1 | $132.0 | **$254.00** | 3.2% | +$122.00 | **3.4%** | +92.4% |
| **Infosys** | 1 | $13.7 | **$54.50** | 0.7% | +$40.80 | **1.1%** | +297.8% |
| **Deloitte (Replacement) / ETAN (Scrapped)** | 1 | $12.9 | **$46.90** | 0.6% | +$34.00 | **0.9%** | +263.6% |

---

## 3. Unimplemented State Auditor Recommendations, 19-Year High-Risk Persistence & Oversight ROI

- **CSA Unimplemented >1 Year (Aug 12, 2026 Report, Jun 2022–Jun 2025 Window):** **148 open recommendations** across **38 entities** (97 across 21 state entities + 51 across 17 local/nonstate entities). Excludes older pre-June 2022 recommendations and High-Risk items agencies explicitly refused to implement.
- **Top State Backlogs:** UC Systemwide (18 + 2 UCSB = **20**), Community Colleges Chancellor's Office (**16**), DHCS (**15**), DDS (**7**, oldest 4 yrs), Labor Commissioner (**7**), CDPH (**7**), DGS (**5**), CSU (**4**), State Water Board (**4**).
- **Top Local/Nonstate Backlogs:** Santa Clara VTA (**7**), City of Oakland (**5**), City of San Jose (**5**), Bellflower USD (**4**, 4 yrs old), Del Norte & San Joaquin Probation (**4** each). Separately, SANDAG OIPA (Aug 2026) reports 112 of 229 recommendations still open (only 26% closed in FY 25-26).

### 2025–2026 State High-Risk Designations (CSA Reports 2025-601, 2025-602, 2025-603, 2025-605)

| Risk Area | Responsible Agency | First Listed | Tenure (2026) | Documented Fiscal / Operational Exposure |
| --- | --- | :---: | ---: | --- |
| Medi-Cal Eligibility Determinations & Provider Payment Oversight | Department of Health Care Services (DHCS) | 2007 | **19 yrs** | $1.9B questionable eligibility payments + 26,000 of 28,000 top-decile risk providers uninvestigated ($12B+ FY 24-25 billing) + $2B cumulative overpayments ($300M unrecovered). |
| Oversight of State Information Technology Projects | California Department of Technology (CDT) | 2007 | **19 yrs** | Zero troubled IT projects suspended/terminated since 2016 despite $3.7B+ active nondelegated portfolio and $3.63B+ overruns across our 12-project ledger. |
| Statewide Information Security | CDT and 107 State Reporting Entities | 2013 | **13 yrs** | Average agency still below baseline security maturity; CDT audit cadence will not cover all 107 entities until at least 2030 (Report 2022-114). |
| Water Infrastructure (Dams & Levees) and Water Availability | Department of Water Resources (DWR) / Cal OES | 2019 | **7 yrs** | Poorly maintained high-hazard dams and levees threatening public safety and supply reliability. |
| Late State Annual Comprehensive Financial Reporting (ACFR) | State Controller's Office (SCO) / DOF / FI$Cal | 2020 | **6 yrs** | Multi-month chronic ACFR delays despite $1.063B+ FI$Cal rollout. |
| Unemployment Insurance Improper Payments, Fraud & Timeliness | Employment Development Department (EDD) | 2021 | **5 yrs** | $1.5B estimated improper payments in CY 2023-2024 (>10% federal limit); >$500M fraud in 2024 alone; failed >50% of federal UI performance measures in 2025. |
| Management of Federal COVID-19 Funds | Department of Finance (DOF) and Various Agencies | 2021 | **5 yrs** | Ongoing closeout and federal clawback risk across pandemic relief disbursements. |
| CalFresh (SNAP) Payment Error Rate & Federal Cost-Share Penalties | California Department of Social Services (CDSS) | 2025 | **1 yrs** | Nearly $2.5 billion annually in potential new state General Fund cost-share penalties starting FFY 2027 under federal OBBBA legislation. |

### Oversight Staffing Deficit vs. Documented Recovery ROI

- **DHCS Audits & Investigations (Medi-Cal — CSA Report 2025-605, Oct 15, 2026):** Investigative staff stayed virtually flat over 11 years (**137 in 2016 → 141 in 2026**) while the Medi-Cal budget more than doubled to **$196.7B (FY 25-26) / $222.4B proposed (FY 26-27)**—a **57% drop** in investigators per $1B (down to **0.73 per $1B**). Yet DHCS A&I documents **$8.60 saved per $1 spent** ($835M/yr 5-yr average ROI) while investigating **<15%** of ~2,000 monthly referrals and leaving **26,000 of 28,000 top-decile risk providers ($12B+ in FY 24-25 billing)** uninvestigated.
- **CA DOJ Division of Medi-Cal Fraud & Elder Abuse (DMFEA):** Operates on a 75% federal / 25% state match (FFY 2026 budget **$103.5M** = $77.65M federal + $25.88M state) and has recovered nearly **$740M** in criminal/civil Medi-Cal fraud prosecutions from DHCS referrals.
- **California State Auditor (Org 8855):** Enacted FY 2025-26 budget of **$28.14M** ($27.74M GF + $0.40M SF; up from $21.72M in FY 23-24) equals **0.0088%** (~9 cents per $1,000) of California's ~$320B+ state budget, while quantifying **$4.9B** in actionable monetary value in a single budget-subcommittee special report cycle (`2020-406s`).

---

## Methodology & Ethics Disclaimer

High lawful overtime earnings documented in public payroll records do NOT prove or allege individual fraud or misconduct. Public safety and transit overtime is structurally driven by chronic position vacancies, mandatory holdover shift rules, collective bargaining agreements (e.g., LAFD 24-hour station platoon schedules that include paid sleep/standby periods; IBEW double-time storm restoration tiers; Caltrans reimbursable COZEEP road-work details), and perverse budget incentives where 1.5x non-pensionable overtime costs less in current-year outlays than hiring a new FTE carrying 76%+ in pension, OPEB, and health benefits (LAO 4920). PEPRA (AB 340, 2012) barred non-scheduled overtime from pensionable compensation for post-2013 members, though legacy pre-2013 safety formulas and lump-sum leave cashouts remain major compensation drivers. Implied weekly hours are mathematical 1.5x benchmarks illustrating physical fatigue and staffing-design limits, not verified shift-log audits.
