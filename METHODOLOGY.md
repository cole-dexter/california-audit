# Audit Methodology & Evidentiary Standards

**The California Public Spending Audit (2000–2026)** is an independent, non-partisan, primary-source-verified civic accounting project. Every figure, case, chart, and reproducible script in this repository follows strict evidentiary boundaries so readers can evaluate public spending without partisan spin or misleading headline totals.

---

## 1. Six Non-Additive Evidentiary Categories

We strictly separate six fundamentally different categories of public-spending records and **never sum them into a single headline total**:

| Category | Definition | Example |
| --- | --- | --- |
| **Confirmed Criminal Fraud** | Court-adjudicated convictions, guilty pleas, civil fraud judgments, or confirmed agency reimbursement/recovery records. | City of Bell, City of Beaumont (`$43M`), Medi-Cal Rx *U.S. v. Randall* (`$178.7M`), CDSS EBT skimming reimbursements (`$361M`), CA DOJ DMFEA recoveries. |
| **Estimated / Suspected Fraud** | Official agency fraud floors, external fraud estimates, or active criminal indictments where defendants are presumed innocent until proven guilty. | EDD pandemic UI fraud (`$20.0B–$32.6B` est.), LA Medi-Cal Hospice *Operation Skip Trace* (`$267M` alleged), CCC ghost students (`CSA 2025-119`). |
| **Improper Payments & Error Exposure** | Federal/state payment-error audits (CMS PERM, USDA SNAP PER, post-pandemic UI) combining administrative documentation errors with fraud. | CalFresh `10.98%` PER (`$1.32B–$1.64B/yr`), Medi-Cal CMS PERM (`~77.2%` documentation error nationally). |
| **Unverified / Unaccounted Outcomes** | Public allocations where auditors documented missing outcome tracking, weak invoicing, or unmonitored contracts — distinct from proven theft. | `$24.0B` statewide homelessness audit (`CSA 2023-102.1`), LAHSA Alvarez & Marsal audit, UCOP `$175M` undisclosed reserves. |
| **Cost Overruns & Scrapped Projects** | Capital infrastructure and state IT modernizations with documented baseline escalations or abandoned sunk spend. | High-Speed Rail (`$33B → $126B–$231B`), Bay Bridge (`$6.5B`), FI$Cal (`$1.06B+`), DMV DXP (`$767M`), scrapped MyCalPAYS & CCMS. |
| **Legal Political & Lobbying Flows** | Disclosed lobbying, ballot measure campaigns, PACs/IEs, and FPPC Form 803 behested payments — lawful First Amendment activity, **not** fraud or bribery. | `$1.025B` 2023–24 lobbying, `$315.8M` 2026 gubernatorial primary ad spend, `$1.0B+` Nov. 2026 ballot measures. |

---

## 2. Double-Counting & Exclusion Guards

- **Nested Subsets Flagged (`is_subset: true`):** The EDD prison-inmate claims audit (`$400M–$810M`, `CSA 2020-628.2`) is explicitly flagged as a subset of the broader EDD pandemic UI fraud case and excluded from default case-comparison sums.
- **Private-Insurer Exclusions (`private_insurer_excluded: true`):** Private-insurer healthcare cases (such as the `$1.6B` EKRA private-insurer portion of the Oct. 2026 DOJ LA Healthcare Takedown) are excluded from public-fund totals.
- **Budget provenance (FY 2026–27):** California DOF [July 2026 Chart B, p. 2](https://dof.ca.gov/media/docs/budget/historical-budget-information/summary-schedules-and-historical-charts/CHART-B.pdf#page=2) provides $351,709.8M state funds and $187,190.0M federal funds ($538,899.8M combined). [Chart F, p. 9](https://dof.ca.gov/media/docs/budget/historical-budget-information/summary-schedules-and-historical-charts/CHART-F.pdf#page=9) supplies every fund-to-character allocation in the overview. These are enacted estimates, not actual payments, source-of-tax tracing, or subdivisions into audit-risk pools. Earlier series entries retain their stated data basis; comparisons across years use the displayed rounded series. The other three flow diagrams are separate audit-evidence views, not partitions of the annual budget.
- **Flow Conservation:** All four Sankey diagrams (`overview`, `fraud`, `waste`, `politics`) are mathematically validated for strict acyclic flow conservation (`col 0 → col 1 → col 2`).

---

## 3. Journalistic Ethics & Non-Partisan Balance

- **Presumption of Innocence:** Every pending criminal indictment or civil complaint is explicitly labeled as an allegation and preserves the legal presumption of innocence. Acquittals and dismissals (e.g., 2017 San Bernardino Colonies co-defendant acquittals) are documented alongside convictions.
- **Bipartisan Coverage:** Both court-verified corruption prosecutions and legal political spending span Democrats, Republicans, nonpartisan officials, public-sector unions, corporations, utilities, healthcare plans, and real-estate/tech coalitions.
- **Structural Context & Agency Responses:** Every audited case includes the agency's or officials' documented response alongside structural drivers (federal PUA rules, inflation, CEQA/right-of-way litigation, staffing vacancies, housing costs, and enacted reforms).
- **No Subjective "Corruption Scores":** The Multi-Domain Repeat Actors matrix uses strictly factual, verifiable public-record boolean flags rather than arbitrary scores.
- **Sources:** The `704` unique source URLs include direct primary records (`auditor.ca.gov`, `lao.ca.gov`, `dof.ca.gov`, `justice.gov`, `sec.gov`, `fppc.ca.gov`, `hud.gov`, `census.gov`, CDIAC / CA State Treasurer, CA State Controller `ByTheNumbers`, IRS Form 990 / ProPublica Nonprofit Explorer, Federal Audit Clearinghouse, Transparent California) and non-partisan journalism (`calmatters.org`, `latimes.com`, `laist.com`, `sfchronicle.com`, `kpbs.org`). Partisan attack blogs are excluded.

---

## 4. Reproducing the Forensic Scripts & Unified Dataset

Every original quantitative finding in the **Forensic Discoveries Lab** is generated by deterministic Python scripts:

```bash
# Re-run all 5 reproducible forensic audits
python3 scripts/forensic_990_audit.py
python3 scripts/forensic_contracts_payroll.py
python3 scripts/forensic_political_nexus.py
python3 scripts/forensic_longitudinal_2000_2026.py
python3 scripts/forensic_deep_blindspots.py

# Rebuild and schema-validate src/data/audit-dataset.json & src/data/SCHEMA.md
python3 scripts/build_dataset.py
```

For exact field definitions and validation rules, see [`src/data/SCHEMA.md`](./src/data/SCHEMA.md).
