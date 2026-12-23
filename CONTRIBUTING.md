# Contributing to the California Public Spending Audit

Thank you for helping keep this public civic ledger accurate, thorough, and non-partisan. Contributions from journalists, auditors, policy researchers, developers, and California residents are welcome.

## Ways to Contribute

1. **Report a Factual Correction or Broken Citation:** Use the *Correction or Citation Update* issue template and include the exact primary source URL (audit report, court docket, FPPC filing, or agency statement).
2. **Propose a New Audited Case or Local Scandal:** Use the *Propose New Audit Case* issue template. Submissions must be grounded in verifiable primary records (California State Auditor, LAO, DOJ, SEC, FPPC, county grand jury, city controller, or court filings).
3. **Improve Visualizations, Accessibility, or Performance:** Submit a pull request following our zero-framework Vanilla ES Modules + pure SVG architecture.

## Evidentiary & Editorial Rules for Data Contributions

Before opening a pull request that modifies `research/`, `data/`, or `scripts/`:

- **Primary Sources Required:** Every dollar figure, date, entity, and legal disposition must cite a verifiable `https://` primary public record or established non-partisan news source. Do not cite partisan blogs, social media posts, or unverified aggregators.
- **Strict Taxonomy Separation:** Never classify administrative error, unverified outcomes, cost overruns, lawful overtime, or legal lobbying/campaign donations as "fraud" or "bribery."
- **Presumption of Innocence:** Any pending criminal charge or civil complaint must clearly state that the defendant is presumed innocent unless proven guilty in court.
- **Include Agency / Official Context:** Every new case must include the agency's or official's documented response and any enacted remediation/reforms.
- **Reproducible Pipeline:** Update the relevant JSON dossier in `research/` (or forensic script in `scripts/`), run `python3 scripts/build_dataset.py` to regenerate `src/data/audit-dataset.json` and `src/data/SCHEMA.md`, and verify `npm run build` succeeds with zero errors.

## Local Development Workflow

```bash
npm install
npm run dev          # Start local Vite dev server
npm run build        # Validate production bundle in dist/
python3 scripts/build_dataset.py  # Rebuild & validate unified dataset
```

## Code Style

- Zero frontend frameworks or heavy charting libraries — pure HTML, Vanilla CSS (`light-dark()` tokens), Vanilla ES Modules, and accessible inline SVG.
- Maintain WCAG AA accessibility: semantic landmarks, keyboard navigation (`:focus-visible`, Enter/Space), native `<dialog>` modals, ARIA tabs/tables, and collapsible tabular fallbacks for charts.
- Keep commits focused and descriptive.
