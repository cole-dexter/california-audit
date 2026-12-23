# The California Public Spending Audit (2018–2026)

An independent, non-partisan, primary-source-verified investigative audit and interactive visualization platform examining **fraud, improper payments, unaccounted spending, cost overruns, and political money flows** across California state and local government (as of December 23, 2026).

## Evidentiary Methodology

This project strictly separates **six non-additive evidentiary categories** and never combines them into a single misleading headline total:

1. **Confirmed Criminal Fraud** — Court-adjudicated convictions, guilty pleas, civil fraud judgments, or confirmed agency reimbursement/recovery records.
2. **Estimated / Suspected Fraud** — Official agency fraud floors, external fraud estimates, and active criminal indictments (pending defendants are presumed innocent).
3. **Improper Payments & Error Exposure** — Federal/state payment-error audits (CMS PERM, USDA SNAP PER, post-pandemic UI improper payments) that combine administrative documentation errors with fraud.
4. **Unverified / Unaccounted Outcomes** — Public allocations where state or local auditors documented missing outcome tracking, weak invoicing, or unmonitored contracts (e.g., $24B homelessness audit, LAHSA).
5. **Cost Overruns & Scrapped Projects** — Capital infrastructure and state IT modernizations with documented baseline escalations or abandoned sunk spend (e.g., High-Speed Rail, FI$Cal, DMV DXP, MyCalPAYS, CCMS).
6. **Legal Political & Lobbying Flows** — Disclosed lobbying expenditures, ballot measure campaigns, public-budget contractor/union/industry ecosystems, and FPPC Form 803 behested payments — explicitly distinguished from criminal bribery or corruption prosecutions.

## Dataset Coverage (`src/data/audit-dataset.json`)

- **37** deduplicated audit cases across 6 domains (31 statewide cases + 6 local/county cases: **SF Dream Keeper Initiative**, **SFUSD EMPowerSF**, **SD 101 Ash Street**, **OC CalOptima CSA 2022-112**, **LA Measure A & Metro Capital Overruns**, and **SANDAG SR-125/TransNet** — with subset, regional pass-through, and private-insurer exclusion guards to prevent double-counting)
- **Original Forensic Discoveries Lab (`#discoveries`)** (`forensicCharts.js`, `forensicLab.js`) — **16** original, reproducible Python forensic discoveries across three independent public-record datasets:
  - **16** California IRS Form 990 nonprofits analyzed (`14` major homelessness/housing providers strictly separated from `2` DOJ-verified criminal fraud comparators: *Abundant Blessings Inc.* and *Viet America Society*), including Part VIII Line 1e government-grant shares (`83.18%` direct / `87.96%` incl. public housing fees), Federal Single Audit compliance flags (`5/14` flagged), the SSG→Abundant Blessings `$3.91M` cross-schedule IRS 990 mismatch, and a 6-indicator Fraud-vs-Legitimate forensic fingerprint
  - **12** California state/local IT overrun projects (`$4.19B` baseline → `$7.82B` current/final, `+$3.63B` / `103.7%` median overrun, `55` cumulative slip years; Deloitte + Accenture = `79.5%` of dollar overruns) paired with the August 2026 California State Auditor backlog (`148` recommendations open `>1` year) and oversight ROI metrics
  - **14** verified public payroll overtime outliers (`2024–2025`, up to `$653,485` OT / `2.80×` base) paired with **7** agency overtime benchmarks and balanced LAO Report `4920` structural vacancy-trap economics (`1.76×` fully-loaded benefit cost)
  - **14** verified FPPC Form 803 behested payment donor overlaps (`$107.78M`) cross-referenced against the FPPC Nov 2024 Staff Memo (`0.89%` active-proceeding disclosure rate) with bipartisan benchmarks, **10** legal First Amendment scale-leverage arenas (`636.4:1` sector median), and **16** multi-domain repeat actors tracked via strictly factual public-record boolean flags
- **8** California regions mapped across an interactive regional choropleth and county/municipal breakdown (`californiaMap.js`, `regionalExplorer.js`)
- **4** flow-conserved 3-column interactive Sankey diagrams (`overview`, `fraud`, `waste`, `politics`)
- **40**-node / **68**-edge interactive Relationship Network linking agencies, vendors, political committees, and audited programs (`networkGraph.js`)
- **32**-milestone Chronological Timeline spanning `2008–2026` with track and sort filters (`timelineExplorer.js`)
- **Global Instant Audit Search** (`⌘K`) querying **640** indexed records across Forensic Lab discoveries/990 orgs/IT projects/payroll outliers/Form 803 donors, cases, entities, regions, timeline milestones, corruption cases, PACs/IEs, vendors, and primary sources (`globalSearch.js`)
- **Upgraded 5-tab Politics Explorer** (`politicsExplorer.js`):
  - **13** court-verified political corruption, bribery, and FPPC enforcement cases across party lines and jurisdictions
  - **16** California lobbying spender records (including the `$1.025B` 2023–24 session benchmark) and **11** major ballot measures (`2020–2026`)
  - **2026 California Governor's Race & Top 12 PACs/IEs** (certified Nov 3, 2026 results, ad-spend surge, candidate/IE committees, party comparison, and searchable Top 12 PACs/IEs clearly badged as legal political activity)
  - **12 State Vendors vs. Political Footprint Matrix** comparing public contracts, audited overruns/settlements, and disclosed legal political footprints
  - **6** public-budget-to-politics recipient ecosystems & FPPC Form 803 behested payment analysis
- **49** cross-audit entity profiles (agencies, contractors, interest groups, utilities, political committees, defendants)
- **8** active California State Auditor High-Risk designations, **7** oversight bodies, **5** structural root causes, and **11** accountability reforms
- **390** unique verified primary source URLs (California State Auditor, LAO, DOJ, IRS Form 990 / ProPublica, FAC Single Audits, Transparent California, HUD, CMS, FPPC, CAL-ACCESS, county/city auditors, CalMatters, LAist, etc.)

## Project Structure

```text
california-audit/
├── index.html                           # Semantic editorial broadsheet entry
├── package.json / vite.config.js        # Zero-framework Vite ES-module build
├── research/                            # Raw domain & forensic audit dossiers (.json + .md)
│   ├── 01_verified_fraud.{json,md}
│   ├── 02_waste_and_overruns.{json,md}
│   ├── 03_money_and_politics.{json,md}
│   ├── 04_county_regional_audits.{json,md}
│   ├── 05_campaigns_vendors_network.{json,md}
│   ├── 06_budget_context_and_reforms.md
│   ├── 07_forensic_990_nonprofits.{json,md}
│   ├── 08_forensic_contracts_overtime.{json,md}
│   └── 09_forensic_political_nexus.{json,md}
├── data/budget_context.json             # FY 2019–20 to FY 2026–27 budget series
├── scripts/
│   ├── build_dataset.py                 # Reproducible data synthesis & validator
│   ├── forensic_990_audit.py            # Reproducible IRS Form 990 & FAC Single Audit script
│   ├── forensic_contracts_payroll.py    # Reproducible CA IT overruns, payroll OT & CSA backlog script
│   └── forensic_political_nexus.py      # Reproducible scale-leverage, Form 803 & repeat-actors script
└── src/
    ├── main.js                          # App controller, filters, scrollspy, theme
    ├── data/
    │   ├── audit-dataset.json           # Unified schema-validated dataset
    │   └── SCHEMA.md                    # Dataset contract reference (incl. Section 11 forensic_lab)
    ├── styles/
    │   ├── tokens.css                   # Archival light-dark() design tokens
    │   └── main.css                     # Broadsheet layout & responsive CSS
    ├── charts/                          # Pure-SVG zero-dependency visualizations
    │   ├── helpers.js
    │   ├── sankeyChart.js               # 3-column interactive Sankey + table fallback
    │   ├── budgetChart.js               # 8-yr budget composition & boom-bust swings
    │   ├── comparisonChart.js           # Log10 / Linear range & overrun comparison
    │   ├── politicsCharts.js            # Lobbying spenders & ballot measures
    │   ├── californiaMap.js             # Interactive 8-region California SVG map
    │   ├── networkGraph.js              # 40-node / 68-edge interactive Relationship Network
    │   └── forensicCharts.js            # 4 pure-SVG Forensic Lab charts (990s, IT, OT, leverage)
    └── components/
        ├── caseDialog.js                # Native <dialog> case, entity, network & 990 dossiers
        ├── forensicLab.js               # Original Forensic Discoveries Lab (#discoveries) + CSV export
        ├── masterLedger.js              # Accessible 37-case sortable table + CSV export
        ├── regionalExplorer.js          # 8-region interactive explorer & map controller
        ├── politicsExplorer.js          # 5-tab ARIA explorer (corruption/lobbying/2026 & PACs/vendors/nexus)
        ├── timelineExplorer.js          # 32-milestone chronological timeline (2008–2026)
        ├── globalSearch.js              # ⌘K instant audit search across 640 indexed records
        ├── entityDirectory.js           # 49 cross-linked entity profiles
        └── oversightTracker.js          # High-Risk list, reforms & 390-source archive
```

## Local Development

```bash
npm install
npm run dev       # Start Vite dev server
npm run build     # Build production bundle into dist/
npm run preview   # Preview production build
```

To reproduce the Phase 3 forensic analyses and regenerate `src/data/audit-dataset.json` from the underlying research dossiers:

```bash
python3 scripts/forensic_990_audit.py
python3 scripts/forensic_contracts_payroll.py
python3 scripts/forensic_political_nexus.py
python3 scripts/build_dataset.py
```
