# California K–14 School Bond Waste, Charter School Fraud & Education Contracting Scandals (2000–2026)

**Dossier ID:** `13_school_bonds_charters_hidden`  
**As-of Date:** December 23, 2026  
**Scope:** Under-reported California K–14 school bond debt structures, local bond contracting & CBOC breakdowns, charter school federal criminal fraud, SEC municipal-bond enforcement, and 2024–2026 State Auditor & DOJ education cases.  
**Deduplication:** Zero overlap with existing `audit-dataset.json` education records (`a3-education-charter-fraud`, `ccc-ghost-student-financial-aid`, `sfusd-empowersf-payroll-failure`, `la-lausd-1-3b-ipad-rollout-procurement-probe`, `ca-school-bond-pay-to-play-sweetwater-centinela`).

---

## Executive Summary

California's decentralized K–14 education architecture—spanning roughly 1,000 school districts, 73 community college districts, and 1,300+ charter schools—creates distinct public-finance vulnerabilities outside Sacramento's direct line-item budget. This audit documents **6 under-reported systemic cases** and **3 federal criminal convictions** across three recurring failure modes:

1. **Extreme Back-Loaded Bond Debt & Local Contracting Gaps:** Post-2007 Capital Appreciation Bonds (CABs) locked taxpayers into 9×–10×+ repayment ratios (epitomized by Poway USD's `$105M → $981M+` non-callable 40-year bond), while local bond programs in Alum Rock USD (`$53.5M` Measure J / `$4.6M` to dual-hatted contractor Del Terra; `$52.9M` spent FY 2021–25 without a functioning CBOC) and West Contra Costa USD (`$1.6B` program audited by Vicenti, Lloyd & Stutzman) exposed weak procurement controls and Citizens' Bond Oversight Committee (CBOC) gaps.
2. **Charter-Authorizer Oversight Blind Spots:** Pre-2019 statutory exemptions enabled Charter Management Organizations (CMOs) to route public funds through related-party shells and tax-exempt conduit bonds—as documented in DOJ's conviction of Celerity founder Vielka McFarlane (`$3.2M`), the SEC's securities-fraud action against Tri-Valley Learning Corp. executives (`$67M+` conduit bonds in bankruptcy), and FCMAT's audit of Oxford Preparatory Academy (`$4.2M+` related-party fees). Even after 2019 reforms (`SB 126`, `AB 1505`, `AB 1507`), California State Auditor Report `2024-106` (June 2025) uncovered `$180.5M` in ineligible K–12 funding at Highlands Community Charter and Technical Schools, which filed for bankruptcy in October 2026 and won 4–1 approval from the Sutter County Board of Education in December 2026 to reopen under a new name.
3. **2024–2026 District-Level Embezzlement Convictions:** Federal prosecutions exposed severe internal-control breakdowns in district business offices—including Magnolia School District's former fiscal director Jorge Contreras (`$16.69M` embezzled; sentenced July 2024 to 70 months) and Patterson JUSD's former Assistant Superintendent Jeffrey Menge and IT Director Eric Drabert (`$1.78M` combined theft via a shell vendor and an unauthorized on-campus cryptocurrency mining farm; sentenced March 2026).

---

## Summary of Audited Cases (`new_cases[]`)

| Case ID | Era | Taxonomy | Audited Exposure | Primary Oversight Record |
| --- | --- | --- | --- | --- |
| `ca-school-capital-appreciation-bonds-poway-cabs` | `2010–2017` | `cost_overruns` | `$877M` interest (Poway) – `$4.08B` interest (44 SD County CABs) | San Diego County Grand Jury (2013); CA Legislature AB 182 Analysis (2013); Voice of San Diego (2012, 2025) |
| `alum-rock-uesd-del-terra-bond-contracting` | `2010–2017` | `unverified_spending` | `$4.6M` Del Terra fees / `$53.5M` Measure J (`$52.9M` 2021–25 w/o CBOC) | FCMAT AB 139 (2017); CSA Report `2018-131` (2019); Santa Clara Civil Grand Jury (2018 & June 2026) |
| `celerity-educational-group-charter-fraud` | `2018–2026` | `confirmed_fraud` | `$3.2M` misappropriated | DOJ USAO-CDCA PR-19-100 (May 20, 2019); LAUSD OIG; LA Times |
| `ca-charter-authorizer-blindspot-tvlc-oxford-prep` | `2010–2017` | `confirmed_fraud` | `$6.9M+` audited diversions/fees; `$67M+` TVLC conduit bonds | SEC `LR-24806` (April 27, 2020); FCMAT TVLC (2017) & OPA (2016) Audits |
| `wccusd-1-6b-school-bond-forensic-audit` | `2010–2017` | `unverified_spending` | `$1.11M` flagged billings/donations within `$1.6B` program | Vicenti, Lloyd & Stutzman Phase II Forensic Audit (Sept. 2016); Richmond Confidential |
| `highlands-community-charter-180m-state-audit-2025` | `2018–2026` | `improper_payments` | `$180.5M` ineligible K–12 funding (`$5M+` ADA overpayments) | CA State Auditor Report `2024-106` (June 24, 2025); CalMatters (Oct. & Dec. 2026) |

---

## Court-Verified Federal Criminal Convictions (`new_corruption_cases[]`)

| ID | Defendant(s) & Role | Legal Status (DOJ Verified) | Amount | Date |
| --- | --- | --- | --- | --- |
| `CA-CORR-EDU-01` | **Vielka Maritza McFarlane** — Founder & former CEO, Celerity Educational Group | Convicted / Sentenced to **30 months** federal prison (USAO-CDCA) | `$3.2M` | `2019-05-20` |
| `CA-CORR-EDU-02` | **Jorge Armando Contreras** — Former Senior Director of Fiscal Services, Magnolia School District (Orange County) | Convicted / Sentenced to **70 months** federal prison + `$16,694,942` restitution; `~$7.7M` seized (USAO-CDCA) | `$16.69M` | `2024-07-25` |
| `CA-CORR-EDU-03` | **Jeffrey Menge & Eric Drabert** — Former Assistant Superintendent/CBO & Former IT Director, Patterson JUSD (Stanislaus County) | Convicted / Sentenced to **30 months** (Menge) & **18 months** (Drabert) federal prison (USAO-EDCA) | `$1.78M` | `2026-03-03` |

---

## Detailed Case Notes & Enacted Reforms

### 1. California School District Capital Appreciation Bonds (CABs) Debt Trap (2007–2013)
- **Mechanism:** Under Proposition 39 property-tax rate caps and falling 2007–2011 home values, K–14 districts used 30-to-40-year zero-coupon CABs to raise immediate construction cash while deferring all debt service for up to 20 years. CDIAC data in the 2013 AB 182 legislative analysis showed K–12 districts accounted for **85.5%** and community college districts **12.7%** of all 650 California CABs issued since 2007, with repayment ratios ranging from `3.5:1` to `23:1`.
- **Poway USD & San Diego County:** Poway USD borrowed `$105M` in 2011 under a 40-year non-callable CAB costing `$981M+` (`$877M` interest, `9.35:1` ratio) through 2051. The May 2013 San Diego County Grand Jury documented 44 countywide school CABs borrowing `$1.0B` at a `$5.08B` total repayment cost.
- **District Defense & Enacted Reform:** District officials argued CABs fulfilled "no immediate tax increase" promises during the Great Recession. In October 2013, Governor Jerry Brown signed **AB 182 (Chapter 477, Statutes of 2013)**, capping school CAB debt-service ratios at `4:1`, limiting CAB maturities to 25 years (8% max interest), requiring 10-year call options, and mandating two-meeting public cost disclosures. Pre-2014 non-callable CABs remain binding.

### 2. Alum Rock Union Elementary School District & Del Terra Contracting Scandal (2013–2026)
- **Findings:** FCMAT's June 2017 AB 139 extraordinary audit, the June 2018 Santa Clara County Civil Grand Jury, and California State Auditor Report `2018-131` (May 2019) documented that Alum Rock paid Del Terra Real Estate Services `$4.6M` (FY 2013–14 to Nov. 2017) to act simultaneously as program manager and construction manager on its `$53.5M` Measure J bond rollout without competitive re-selection or Form 700 conflict disclosures. SCCOE invoked AB 1200 stay-and-rescind powers to halt Del Terra payments in December 2017; trustees terminated Del Terra in May and December 2018.
- **2026 Follow-Up & Neutrality Note:** The Santa Clara County DA declined criminal charges in July 2020 (citing an expired statute of limitations on one potential Del Terra offense). While a separate March 26, 2026 FCMAT AB 139 audit of FY 2022–25 board coursework reimbursements found insufficient evidence of fraud, the June 17, 2026 Santa Clara County Civil Grand Jury revealed Alum Rock spent `$52.9M` in bond funds from FY 2021–22 through FY 2024–25 without a functioning Citizens' Bond Oversight Committee.

### 3. Celerity Educational Group Federal Fraud (2009–2019)
- **Findings:** DOJ USAO-CDCA convicted founder Vielka McFarlane (sentenced May 20, 2019 to 30 months federal prison) for conspiring to misappropriate `$3.2M` in federal/state charter grants—including `~$3.0M` diverted to buy/renovate an Ohio building, `$157,957` for a Canoga Park recording studio tied to a for-profit media venture, and luxury travel/retail expenses. Celerity reorganized as **ISANA Academies** under a June 2017 federal Non-Prosecution Agreement.

### 4. Charter-Authorizer Oversight Blind Spot: Tri-Valley Learning Corp. & Oxford Preparatory Academy (2012–2020)
- **Tri-Valley Learning Corp. (Alameda/San Joaquin Counties):** Collapsed into Chapter 11 bankruptcy in November 2016 amid `$67M+` in tax-exempt conduit bonds. FCMAT (June 2017) found `$2.7M` in undocumented diversions and missing Form 700s; on April 27, 2020, the **SEC (`LR-24806`)** charged former CEO William Batchelor and former CFO John Zukoski with securities fraud over TVLC's `$30M` 2015 bond offering, securing permanent municipal-bond injunctions and `$35,000` in civil penalties.
- **Oxford Preparatory Academy (San Bernardino/Orange Counties):** FCMAT (Nov. 2016) documented a "daisy chain" of related-party entities founded by Sue Roche (including Edlighten Learning Solutions) collecting `$4.2M+` in management fees and `$407,368` in inter-entity loans; OPA Chino was denied renewal and closed in 2017.
- **Enacted Reforms:** These scandals catalyzed **SB 126 (2019)** (applying the Brown Act, Public Records Act, Government Code § 1090, and Political Reform Act to charter schools/CMOs) and **AB 1505 / AB 1507 (2019)** (expanding local authorizer fiscal-impact authority and curbing out-of-district chartering).

### 5. West Contra Costa USD `$1.6B` Bond Program Forensic Audit (2015–2017)
- **Findings:** Following accountant Dennis Clay's April 2015 whistleblower disclosures and 2014 FBI/SEC inquiries, Vicenti, Lloyd & Stutzman LLP delivered a nearly 1,500-page Phase II forensic audit (Sept. 2016) documenting `$106,150` in unauthorized SGI Construction Management leave billings, over-budget contracts, non-reconciling bond financial reports, and `$1M+` in vendor donations to a trustee-founded scholarship nonprofit (Ivy League Connection). With only `$160M` unearmarked remaining and an estimated `$1B` unfunded construction gap, trustees referred the report to law enforcement (no criminal charges resulted) and created a Recommendations Implementation Task Force.

### 6. Highlands Community Charter `$180.5M` State Audit & 2024–2026 Education Embezzlement Convictions
- **Highlands Community Charter (`CSA 2024-106`, June 24, 2025):** California's largest public school by enrollment (`13,700+` adult students across 50+ sites via WIOA) was found ineligible for `$177M` in FY 2022–24 classroom-based K–12 funding plus `$3.5M` in additional ADA overpayments (`$5M+` total ADA overpayments), alongside `$1.2M` spent at the Grand Hyatt San Diego, board trips to Paris and Hawaii, and lax oversight by Twin Rivers USD (which collected `$12.9M` in fees). After filing for bankruptcy in October 2026 while appealing the `$180M` disallowance, Highlands won 4–1 approval from the Sutter County Board of Education on December 3, 2026 to open as "California Learning Academy." Proposed annual-visit legislation (**AB 84**, 2025) stalled in the Senate inactive file.
- **2024–2026 District Embezzlement Convictions:** DOJ convictions of **Jorge Contreras** (Magnolia SD, `$16.69M`, 70 months prison, July 2024) and **Jeffrey Menge & Eric Drabert** (Patterson JUSD, `$1.78M` shell-company billing & on-campus crypto mining, 30 & 18 months prison, March 2026) underscore that basic bank-reconciliation and vendor-master controls remain critical failure points in K–12 district business offices.
