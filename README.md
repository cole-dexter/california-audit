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

- **31** deduplicated audit cases across 6 domains (with subset and private-insurer exclusion guards to prevent double-counting)
- **4** flow-conserved 3-column interactive Sankey diagrams (`overview`, `fraud`, `waste`, `politics`)
- **13** court-verified political corruption, bribery, and FPPC enforcement cases across party lines and jurisdictions
- **16** California lobbying spender records (including the `$1.025B` 2023–24 session benchmark) and **11** major ballot measures (2020–2026)
- **6** public-budget-to-politics recipient ecosystems & FPPC Form 803 behested payment analysis
- **36** cross-audit entity profiles (agencies, contractors, interest groups, utilities, defendants)
- **8** active California State Auditor High-Risk designations, **7** oversight bodies, **5** structural root causes, and **11** accountability reforms
- **192** unique verified primary source URLs (California State Auditor, LAO, DOJ, HUD, CMS, FPPC, CAL-ACCESS, CalMatters, etc.)

## Project Structure

```text
california-audit/
├── index.html                           # Semantic editorial broadsheet entry
├── package.json / vite.config.js        # Zero-framework Vite ES-module build
├── research/                            # Raw domain audit dossiers (.json + .md)
│   ├── 01_verified_fraud.{json,md}
│   ├── 02_waste_and_overruns.{json,md}
│   ├── 03_money_and_politics.{json,md}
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
    │   └── politicsCharts.js            # Lobbying spenders & ballot measures
    └── components/
        ├── caseDialog.js                # Native <dialog> dossier & entity profiles
        ├── masterLedger.js              # Accessible sortable table + CSV export
        ├── politicsExplorer.js          # 3-tab ARIA explorer (corruption/lobbying/nexus)
        ├── entityDirectory.js           # 36 cross-linked entity directory
        └── oversightTracker.js          # High-Risk list, reforms & 192-source archive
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
