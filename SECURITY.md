# Security & Data Integrity Policy

## Reporting a Security Vulnerability

This project is a static client-side web application (`index.html`, Vanilla ES Modules, static JSON dataset) with no user authentication, database, or server-side secrets.

If you discover a security issue (for example, an XSS vector in dynamic DOM rendering or a vulnerable build dependency), please open a private security advisory via GitHub's **Security → Advisories → Report a vulnerability** tab on `cole-dexter/california-audit` rather than disclosing it publicly before a fix is ready.

## Reporting Urgent Factual or Legal Status Corrections

Because this repository documents public audits, active legal proceedings, and court records, we treat factual accuracy and legal status updates (such as an acquittal, dismissal, appeal ruling, restitution update, or official audit correction) as high priority:

- Open a **Correction or Citation Update** issue with the case ID (e.g., `CA-CORR-01` or `edd-pandemic-ui-fraud`) and a direct link to the primary court docket, official agency release, or audit report.
- Verified legal-status updates are prioritized and reflected in both the source dossiers and `src/data/audit-dataset.json`.
