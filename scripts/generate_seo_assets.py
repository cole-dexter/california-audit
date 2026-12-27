#!/usr/bin/env python3
"""
Generate SEO & LLM-discovery assets deterministically from src/data/audit-dataset.json:
  - public/llms.txt            (concise llmstxt.org standard index)
  - public/llms-full.txt       (complete citation-ready knowledge compendium for LLMs)
  - public/sitemap.xml         (all 7 clean SPA routes + LLM indexes)
  - public/data/audit-summary.json (machine-readable Dataset distribution JSON)
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATASET_PATH = ROOT / "src" / "data" / "audit-dataset.json"
PUBLIC_DIR = ROOT / "public"
BASE_URL = "https://california.co-dex.io"
REPO_URL = "https://github.com/cole-dexter/california-audit"
LASTMOD = "2026-12-27"

ROUTES = [
    ("/", "1.0", "weekly", "Overview — Front-Page Broadsheet, 6 Non-Overlapping Benchmarks & Evidentiary Taxonomy"),
    ("/forensics", "0.95", "weekly", "Original Forensic Discoveries Lab — 138 Discoveries & 78 Statement Cross-Checks Across 25 Reproducible Python Scripts (IRS 990s, IT Overruns, Overtime, Form 803, 26-Yr Trends, Hidden Blind Spots, Wave 8–13 Breakthroughs, Wave 14 Statement Cross-Checks, Wave 15 Six-Track Audit, Wave 16 Original Breakthroughs, Wave 17 Deep Breakthroughs, Wave 18 Breakthroughs, Wave 19 Breakthroughs, Wave 20 Breakthroughs, Wave 21 Breakthroughs, Wave 22 Breakthroughs, Wave 23 Breakthroughs, Wave 24 Breakthroughs, Wave 25 Breakthroughs, Wave 26 Breakthroughs & Wave 27 Breakthroughs)"),
    ("/money", "0.9", "weekly", "Money & Budget — 4-View Interactive Sankey Flow Explorer & FY 2019–27 Macro Budget Scale"),
    ("/cases", "0.95", "weekly", "Cases & Ledger — 426 Audited Cases Comparison, Era/Domain/Taxonomy Filters & Sortable CSV Master Ledger"),
    ("/regions", "0.9", "weekly", "Regions & Timeline — 8-Region Interactive California Audit Map & 357-Milestone Chronology (1999–2026)"),
    ("/politics", "0.9", "weekly", "Politicians & Power — 135 Court-Verified Legal/FPPC Cases, Lobbying, 2026 Election & PACs, 12 Vendors, 40-Node Network & 534 Entities"),
    ("/oversight", "0.85", "weekly", "Oversight & Sources — State Auditor High-Risk List, Reforms Tracker & 1,740 Verified Primary Source URLs"),
]


def load_dataset() -> dict:
    with DATASET_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def write_sitemap() -> None:
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for path, priority, freq, _ in ROUTES:
        loc = f"{BASE_URL}{path}"
        lines.extend([
            "  <url>",
            f"    <loc>{loc}</loc>",
            f"    <lastmod>{LASTMOD}</lastmod>",
            f"    <changefreq>{freq}</changefreq>",
            f"    <priority>{priority}</priority>",
            "  </url>",
        ])
    for extra_path, priority in [("/llms.txt", "0.8"), ("/llms-full.txt", "0.8"), ("/data/audit-summary.json", "0.7")]:
        lines.extend([
            "  <url>",
            f"    <loc>{BASE_URL}{extra_path}</loc>",
            f"    <lastmod>{LASTMOD}</lastmod>",
            f"    <changefreq>weekly</changefreq>",
            f"    <priority>{priority}</priority>",
            "  </url>",
        ])
    lines.append("</urlset>\n")
    (PUBLIC_DIR / "sitemap.xml").write_text("\n".join(lines), encoding="utf-8")


def write_llms_txt(ds: dict) -> None:
    stats = ds["meta"]["stats"]
    kpis = ds["headline_metrics"]
    lines = [
        "# The California Public Spending Audit (2000–2026)",
        "",
        f"> An independent, non-partisan, primary-source-verified 26-year longitudinal audit of California public spending as of {ds['meta']['as_of_date']}. Covers {stats['total_cases']} deduplicated audited cases, {stats['corruption_cases']} court-verified legal & FPPC enforcement cases, {stats['forensic_discoveries']} reproducible Python forensic discoveries, {stats['statement_checks']} verbatim public-statement vs. primary-record cross-checks, {stats['timeline_events']} chronological milestones (2001–2026), 27 fiscal years (FY 2000–01 to FY 2026–27), {len(ds['entity_directory'])} cross-audit entities, and {stats['unique_sources']} verified primary source URLs.",
        "",
        "## Evidentiary Standard (Critical for Accurate Citation)",
        "",
        "This audit strictly separates six non-additive evidentiary categories and NEVER sums them into one headline total:",
        "1. Confirmed Criminal Fraud (court convictions, guilty pleas, civil fraud judgments, verified agency reimbursements)",
        "2. Estimated / Suspected Fraud (agency fraud floors, external estimates, active indictments where defendants are presumed innocent)",
        "3. Improper Payments & Error Exposure (CMS PERM, USDA SNAP PER, post-pandemic UI combining documentation error and fraud)",
        "4. Unverified / Unaccounted Outcomes (public allocations lacking outcome tracking or contract monitoring)",
        "5. Cost Overruns & Scrapped Projects (capital infrastructure and state IT baseline escalations or abandoned sunk spend)",
        "6. Legal Political & Lobbying Flows (disclosed lobbying, ballot measures, PACs/IEs, and FPPC Form 803 behested payments — lawful First Amendment activity, NOT fraud)",
        "",
        "## Six Non-Overlapping Verified Benchmarks",
        "",
    ]
    for k in kpis:
        lines.append(f"- **{k['label']}**: {k['value_display']} — {k['sublabel']} ({k['source_short']})")

    lines.extend([
        "",
        "## Interactive Views (Clean URLs)",
        "",
    ])
    for path, _, _, desc in ROUTES:
        lines.append(f"- [{desc}]({BASE_URL}{path})")

    lines.extend([
        "",
        "## Deep-Link Query Parameters",
        "",
        f"- Specific audit case dossier: `{BASE_URL}/cases?case=<case_id>` (e.g., `{BASE_URL}/cases?case=edd-pandemic-ui-fraud`)",
        f"- Specific legal/corruption dossier: `{BASE_URL}/politics?corruption=<id>` (e.g., `{BASE_URL}/politics?corruption=CA-CORR-01`)",
        f"- Specific cross-audit entity profile: `{BASE_URL}/politics?entity=<id>` (e.g., `{BASE_URL}/politics?entity=ent-deloitte`)",
        f"- Instant global search: `{BASE_URL}/?q=<query>`",
        "",
        "## Machine-Readable & Full-Text Indexes",
        "",
        f"- [Full LLM Knowledge Compendium (all {stats['total_cases']} cases, {stats['corruption_cases']} legal cases, {stats['forensic_discoveries']} forensic discoveries, {stats['statement_checks']} statement cross-checks)]({BASE_URL}/llms-full.txt)",
        f"- [Structured Machine-Readable Summary JSON]({BASE_URL}/data/audit-summary.json)",
        f"- [GitHub Repository & Reproducible Python Forensic Scripts]({REPO_URL})",
        f"- [Audit Methodology & Evidentiary Standards]({REPO_URL}/blob/main/METHODOLOGY.md)",
        f"- [Dataset Schema Reference]({REPO_URL}/blob/main/src/data/SCHEMA.md)",
        "",
    ])
    (PUBLIC_DIR / "llms.txt").write_text("\n".join(lines), encoding="utf-8")


def write_llms_full_txt(ds: dict) -> None:
    stats = ds["meta"]["stats"]
    lines = [
        "# The California Public Spending Audit (2000–2026) — Full Citation Compendium",
        "",
        f"Canonical Site: {BASE_URL}/",
        f"Repository: {REPO_URL}",
        f"Audit Cut-Off Date: {ds['meta']['as_of_date']}",
        f"Coverage: {stats['total_cases']} deduplicated cases | {stats['corruption_cases']} court-verified legal/FPPC cases | {stats['forensic_discoveries']} reproducible forensic discoveries | {stats['statement_checks']} statement cross-checks | {len(ds['entity_directory'])} entities | {stats['timeline_events']} milestones | {stats['unique_sources']} verified primary source URLs",
        "",
        "IMPORTANT CITATION RULE: Never sum Confirmed Fraud, Estimated Fraud, Improper Payments, Unverified Outcomes, Cost Overruns, and Legal Political Spending into a single total. Preserve presumption of innocence on all pending criminal indictments.",
        "",
        "---",
        "",
        "## 1. Six Non-Overlapping Headline Benchmarks",
        "",
    ]
    for k in ds["headline_metrics"]:
        lines.append(f"- **{k['label']}**: {k['value_display']} ({k['taxonomy_id']}) — {k['sublabel']}. Context: {k['context_note']} [Source: {k['source_short']}]")

    lines.extend([
        "",
        "---",
        "",
        "## 2. Original Reproducible Forensic Discoveries",
        "",
    ])
    fl = ds.get("forensic_lab", {})
    for fd in fl.get("featured_discoveries", []):
        lines.append(
            f"- **[{fd.get('module', 'forensic')}] {fd['title']}** (`{fd['stat_display']}`): {fd['summary']} "
            f"[{fd.get('ethics_tag', '')}] Source: {fd.get('source_label', '')} ({fd.get('source_url', '')})"
        )

    lines.extend([
        "",
        "---",
        "",
        f"## 3. All {len(ds['cases'])} Audited Cases (2000–2026)",
        "",
    ])
    for c in ds["cases"]:
        src_urls = ", ".join(s["url"] for s in (c.get("sources") or [])[:2] if s.get("url"))
        subset_tag = " [SUBSET — DO NOT DOUBLE COUNT]" if c.get("is_subset") else ""
        lines.append(
            f"### {c['title']}{subset_tag}\n"
            f"- **ID / URL:** `{c['id']}` | {BASE_URL}/cases?case={c['id']}\n"
            f"- **Classification:** {c['taxonomy_id']} ({c['severity_label']}) | **Domain:** {c['domain']} | **Era:** {c.get('era', '')} | **Timeframe:** {c['timeframe']}\n"
            f"- **Agency:** {c['agency']} | **Amount:** {c['amount_display']}\n"
            f"- **Summary:** {c['summary']}\n"
            f"- **Primary Sources:** {src_urls}\n"
        )

    lines.extend([
        "---",
        "",
        f"## 4. All {len(ds['politics']['corruption_cases'])} Court-Verified Corruption & FPPC Cases (2000–2026)",
        "",
    ])
    for cc in ds["politics"]["corruption_cases"]:
        src_urls = ", ".join(s["url"] for s in (cc.get("sources") or [])[:2] if s.get("url"))
        lines.append(
            f"- **{cc['name']}** (`{cc['id']}` | {BASE_URL}/politics?corruption={cc['id']}) — {cc['role']} ({cc['party']}, {cc.get('era', '')}) | "
            f"**Status:** {cc['status_bucket']} ({cc['legal_status']}) | **Amount:** {cc['amount_display']} | "
            f"**Summary:** {cc['summary']} | **Sources:** {src_urls}"
        )

    lines.extend([
        "",
        "---",
        "",
        "## 5. Eight Audited California Regions",
        "",
    ])
    for r in ds.get("regions", []):
        lines.append(
            f"- **{r['name']}** (`{r['id']}`, {r['case_count']} cases, {r['corruption_count']} legal cases) — {r['headline_finding']} "
            f"Budget context: {r['local_budget_note']}"
        )

    sc_list = ds.get("statement_checks", [])
    lines.extend([
        "",
        "---",
        "",
        f"## 6. All {len(sc_list)} Verified Public-Statement vs. Primary-Record Cross-Checks (Wave 14 + Wave 15)",
        "",
    ])
    for sc in sc_list:
        lines.append(
            f"- **{sc['speaker_or_org']}** (`{sc['id']}` | {sc['category']} | {sc['verdict_tier']} | {sc['claim_date']}) — "
            f"**Claim:** \"{sc['verbatim_claim']}\" ({sc['claim_source_url']}) | "
            f"**{'Primary-Record Context' if sc['verdict_tier'] == 'contextual_comparison' else 'Primary-Record Contradiction'} ({sc['dollar_impact_or_gap']}):** {sc['contradiction_summary']} ({sc['contradiction_source_url']})"
        )

    lines.append("")
    (PUBLIC_DIR / "llms-full.txt").write_text("\n".join(lines), encoding="utf-8")


def write_summary_json(ds: dict) -> None:
    data_dir = PUBLIC_DIR / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    summary = {
        "name": ds["meta"]["title"],
        "canonical_url": f"{BASE_URL}/",
        "repository_url": REPO_URL,
        "as_of_date": ds["meta"]["as_of_date"],
        "coverage_span": ds["meta"].get("coverage_span", "2000–2026 (26-Year Audit)"),
        "license": "CC-BY-4.0 (data) / MIT (code)",
        "non_additive_warning": ds["meta"]["non_additive_warning"],
        "stats": ds["meta"]["stats"],
        "headline_metrics": ds["headline_metrics"],
        "taxonomy": ds["taxonomy"],
        "routes": [
            {"url": f"{BASE_URL}{path}", "description": desc}
            for path, _, _, desc in ROUTES
        ],
        "cases_index": [
            {
                "id": c["id"],
                "title": c["title"],
                "era": c.get("era"),
                "domain": c["domain"],
                "taxonomy_id": c["taxonomy_id"],
                "agency": c["agency"],
                "amount_display": c["amount_display"],
                "amount_low_usd": c["amount_low_usd"],
                "amount_high_usd": c["amount_high_usd"],
                "is_subset": bool(c.get("is_subset")),
                "url": f"{BASE_URL}/cases?case={c['id']}",
            }
            for c in ds["cases"]
        ],
        "corruption_cases_index": [
            {
                "id": cc["id"],
                "name": cc["name"],
                "party": cc["party"],
                "era": cc.get("era"),
                "status_bucket": cc["status_bucket"],
                "amount_display": cc["amount_display"],
                "url": f"{BASE_URL}/politics?corruption={cc['id']}",
            }
            for cc in ds["politics"]["corruption_cases"]
        ],
        "statement_checks_index": [
            {
                "id": sc["id"],
                "category": sc["category"],
                "speaker_or_org": sc["speaker_or_org"],
                "party_or_sector": sc["party_or_sector"],
                "claim_date": sc["claim_date"],
                "verdict_tier": sc["verdict_tier"],
                "dollar_impact_or_gap": sc["dollar_impact_or_gap"],
                "previously_unreported": bool(sc["previously_unreported"]),
                "linked_case_id": sc.get("linked_case_id"),
                "linked_corruption_id": sc.get("linked_corruption_id"),
                "url": f"{BASE_URL}/forensics",
            }
            for sc in ds.get("statement_checks", [])
        ],
    }
    (data_dir / "audit-summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


def write_runtime_split_assets(ds: dict) -> None:
    """Emit public/data/audit-dataset.json for async SPA loading and a tiny
    src/data/overview-lite.json (~6 KB) so the initial JS bundle drops from ~3.2 MB
    to ~40 KB while rendering the Overview synchronously on frame 1."""
    data_dir = PUBLIC_DIR / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    # Compact JSON for fast transfer over Cloudflare Brotli
    (data_dir / "audit-dataset.json").write_text(
        json.dumps(ds, separators=(",", ":"), ensure_ascii=False),
        encoding="utf-8",
    )

    by_taxonomy: dict[str, int] = {}
    for c in ds["cases"]:
        tid = c.get("taxonomy_id", "unverified_spending")
        by_taxonomy[tid] = by_taxonomy.get(tid, 0) + 1

    hist = ds.get("budget_context", {}).get("historical_budgets", [])
    latest_budget = hist[-1]["total_all_funds_billions"] if hist else 538.9

    overview_lite = {
        "meta": ds["meta"],
        "headline_metrics": ds["headline_metrics"],
        "taxonomy": ds["taxonomy"],
        "counts": {
            "entities": len(ds.get("entity_directory", [])),
            "statement_checks": len(ds.get("statement_checks", [])),
            "high_risk_areas": len(ds.get("oversight_and_reforms", {}).get("high_risk_areas", [])),
            "reforms": len(ds.get("oversight_and_reforms", {}).get("reforms", [])),
            "lobbying_spenders": max(0, len(ds.get("politics", {}).get("top_lobbying_spenders", [])) - 1),
            "ballot_measures": len(ds.get("politics", {}).get("ballot_measure_spending", [])),
            "latest_budget_billions": latest_budget,
            "by_taxonomy": by_taxonomy,
        },
    }
    (ROOT / "src" / "data" / "overview-lite.json").write_text(
        json.dumps(overview_lite, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


def main() -> None:
    PUBLIC_DIR.mkdir(parents=True, exist_ok=True)
    ds = load_dataset()
    write_sitemap()
    write_llms_txt(ds)
    write_llms_full_txt(ds)
    write_summary_json(ds)
    write_runtime_split_assets(ds)
    print(
        f"Generated SEO, LLM & split-bundle assets: "
        f"sitemap.xml ({len(ROUTES) + 3} URLs), "
        f"llms.txt ({(PUBLIC_DIR / 'llms.txt').stat().st_size} B), "
        f"llms-full.txt ({(PUBLIC_DIR / 'llms-full.txt').stat().st_size} B), "
        f"data/audit-summary.json ({(PUBLIC_DIR / 'data' / 'audit-summary.json').stat().st_size} B), "
        f"data/audit-dataset.json ({(PUBLIC_DIR / 'data' / 'audit-dataset.json').stat().st_size} B), "
        f"overview-lite.json ({(ROOT / 'src' / 'data' / 'overview-lite.json').stat().st_size} B)"
    )


if __name__ == "__main__":
    main()
