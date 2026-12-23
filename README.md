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
- **8** California regions mapped across an interactive regional choropleth and county/municipal breakdown (`californiaMap.js`, `regionalExplorer.js`)
- **4** flow-conserved 3-column interactive Sankey diagrams (`overview`, `fraud`, `waste`, `politics`)
- **40**-node / **68**-edge interactive Relationship Network linking agencies, vendors, political committees, and audited programs (`networkGraph.js`)
- **32**-milestone Chronological Timeline spanning `2008–2026` with track and sort filters (`timelineExplorer.js`)
- **Global Instant Audit Search** (`⌘K`) querying **474** indexed records across cases, entities, regions, timeline milestones, corruption cases, PACs/IEs, vendors, network nodes, and sources (`globalSearch.js`)
- **Upgraded 5-tab Politics Explorer** (`politicsExplorer.js`):
  - **13** court-verified political corruption, bribery, and FPPC enforcement cases across party lines and jurisdictions
  - **16** California lobbying spender records (including the `$1.025B` 2023–24 session benchmark) and **11** major ballot measures (`2020–2026`)
  - **2026 California Governor's Race & Top 12 PACs/IEs** (certified Nov 3, 2026 results, ad-spend surge, candidate/IE committees, party comparison, and searchable Top 12 PACs/IEs clearly badged as legal political activity)
  - **12 State Vendors vs. Political Footprint Matrix** comparing public contracts, audited overruns/settlements, and disclosed legal political footprints
  - **6** public-budget-to-politics recipient ecosystems & FPPC Form 803 behested payment analysis
- **49** cross-audit entity profiles (agencies, contractors, interest groups, utilities, political committees, defendants)
- **8** active California State Auditor High-Risk designations, **7** oversight bodies, **5** structural root causes, and **11** accountability reforms
- **296** unique verified primary source URLs (California State Auditor, LAO, DOJ, HUD, CMS, FPPC, CAL-ACCESS, county/city auditors, CalMatters, etc.)

## Project Structure

```text
california-audit/
├── index.html                           # Semantic editorial broadsheet entry
├── package.json / vite.config.js        # Zero-framework Vite ES-module build
├── research/                            # Raw domain audit dossiers (.json + .md)
│   ├── 01_verified_fraud.{json,md}
│   ├── 02_waste_and_overruns.{json,md}
│   ├── 03_money_and_politics.{json,md}
│   ├── 04_county_regional_audits.{json,md}
│   ├── 05_campaigns_vendors_network.{json,md}
│   └── 06_budget_context_and_reforms.md
├── data/budget_context.json             # FY 2019–20 to FY 2026–27 budget series
├── scripts/build_dataset.py             # Reproducible data synthesis & validator
└── src/
    ├── main.js                          # App controller, filters, scrollspy, theme
    ├── data/
    │   ├── audit-dataset.json           # Unified schema-validated dataset
    │   └── SCHEMA.md                    # Dataset contract reference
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
    │   └── networkGraph.js              # 40-node / 68-edge interactive Relationship Network
    └── components/
        ├── caseDialog.js                # Native <dialog> case, entity & network dossiers
        ├── masterLedger.js              # Accessible 37-case sortable table + CSV export
        ├── regionalExplorer.js          # 8-region interactive explorer & map controller
        ├── politicsExplorer.js          # 5-tab ARIA explorer (corruption/lobbying/2026 & PACs/vendors/nexus)
        ├── timelineExplorer.js          # 32-milestone chronological timeline (2008–2026)
        ├── globalSearch.js              # ⌘K instant audit search across 474 indexed records
        ├── entityDirectory.js           # 49 cross-linked entity profiles
        └── oversightTracker.js          # High-Risk list, reforms & 296-source archive
```

## Local Development

```bash
npm install
npm run dev       # Start Vite dev server
npm run build     # Build production bundle into dist/
npm run preview   # Preview production build
```

To regenerate `src/data/audit-dataset.json` from the underlying research dossiers:

```bash
python3 scripts/build_dataset.py
```
