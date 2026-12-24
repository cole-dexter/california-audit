/**
 * Original Forensic Data Discoveries Lab (#discoveries / #forensic-lab)
 * Integrates reproducible Python forensic analyses into an accessible 6-tab broadsheet lab:
 *  - Tab 0: IRS Form 990 & Single Audits (16 Orgs: 14 Major CA Providers + 2 DOJ Fraud Comparators)
 *  - Tab 1: State IT Overruns & Ignored Audits (12 IT Projects, 7 Vendor Rows, 148 CSA Open Recs)
 *  - Tab 2: Public Payroll Overtime Outliers (14 Verified Outliers, 7 Agency Benchmarks, LAO 4920)
 *  - Tab 3: Political Leverage, Form 803 Blind Spot & Repeat Actors (10 Arenas, 14 Form 803 Donors, 16 Actors)
 *  - Tab 4: 26-Year Trends & Local Watchlist (27-FY Budget, 6 Failure Playbooks, 12 Local High-Risk Entities)
 *  - Tab 5: Hidden Blind Spots (8 School CABs, 5 Healthcare Fraud Waves, $92B Special Districts Oversight Gap)
 *
 * Strictly follows Modern Web Guidance for accessible ARIA tabs (hidden="until-found" +
 * beforematch, arrow/Home/End keyboard navigation, scrollIntoView({ container: 'nearest' })) and
 * container-query responsive semantic tables.
 */
import { escapeHtml, formatUsdCompact } from './caseDialog.js';
import {
  renderNonprofit990Chart,
  renderItOverrunChart,
  renderOvertimeChart,
  renderLeverageRatioChart,
  renderLongitudinal27YrBudgetChart,
  renderFailurePlaybooksChart,
  renderCabMultiplesChart,
  renderBreakthroughVisualChart,
} from '../charts/forensicCharts.js';

const DISCOVERY_TOPICS = [
  { id: 'all', label: 'All findings' },
  { id: 'enforcement', label: 'Oversight & enforcement' },
  { id: 'breakthroughs', label: 'Public data analysis' },
  { id: 'healthcare', label: 'Healthcare & Medicare' },
  { id: 'procurement', label: 'Procurement & Bonds' },
  { id: 'pensions', label: 'Pensions & Payroll' },
  { id: 'nonprofits', label: 'Nonprofits & Grants' },
  { id: 'infrastructure', label: 'Special Districts & Infrastructure' },
];

function classifyDiscoveryTopics(fd) {
  const text = `${fd?.id || ''} ${fd?.module || ''} ${fd?.kicker || ''} ${fd?.title || ''} ${fd?.summary || ''}`.toLowerCase();
  const topics = new Set();
  if (/whistleblower|conviction|enforcement|fppc|disciplinary|detection lag/.test(text)) {
    topics.add('enforcement');
  }

  if (
    /live |\bapis?\b|wave10|wave11|disc-w10|disc-w11|scprs|cdiac|cms |oig|nppes|usaspending|propublica|dgs open-data|9-year sco|fd-sco-/.test(
      text
    )
  ) {
    topics.add('breakthroughs');
  }
  if (
    /hospice|medicare|medi-cal|dhcs|oig|nppes|healthcare|calaim|behavioral health|bhcip|dme|hha|mfcu|borrego/.test(
      text
    )
  ) {
    topics.add('healthcare');
  }
  if (
    /procurement|scprs|ncb|sole-source|bond|cab |cabs|cdiac|dvbe|levine|vendor|it overrun|deloitte|accenture|false claims|fca/.test(
      text
    )
  ) {
    topics.add('procurement');
  }
  if (
    /pension|opeb|overtime|payroll|adc |ucrp|retirement|vacancy|calpers|ladwp|lafd|sfpd/.test(
      text
    )
  ) {
    topics.add('pensions');
  }
  if (
    /nonprofit|990|single audit|\birs\b|head start|marsell|grant|conduit|charit|homeless|behested|form 803|solvency/.test(
      text
    )
  ) {
    topics.add('nonprofits');
  }
  if (
    /special district|water|broadband|rail|infrastructure|grand jury|k-12|k–12|school|housing|homekey|cpuc|ggrf|municipal|local|restitution|liability|26-year|appropriation/.test(
      text
    )
  ) {
    topics.add('infrastructure');
  }

  if (topics.size === 0) topics.add('infrastructure');
  return [...topics];
}

function primaryDiscoveryCategory(fd, topics) {
  const subject = `${fd.kicker} ${fd.title}`.toLowerCase();
  if (topics.includes('enforcement') && /whistleblower|conviction|enforcement|fppc|disciplinary|detection lag/.test(subject)) {
    return 'Oversight & enforcement';
  }
  const ordered = [
    ['healthcare', 'Healthcare & Medicare'],
    ['procurement', 'Procurement & Bonds'],
    ['pensions', 'Pensions & Payroll'],
    ['nonprofits', 'Nonprofits & Grants'],
    ['infrastructure', 'Special Districts & Infra'],
    ['breakthroughs', 'Public data analysis'],
    ['enforcement', 'Oversight & enforcement'],
  ];
  for (const [id, label] of ordered) {
    if (topics.includes(id)) return label;
  }
  return discoveryTabLabel(discoveryTabIndex(fd));
}

function csvCell(val) {
  const str = val === null || val === undefined ? '' : String(val);
  if (/[",\n\r]/.test(str)) {
    return `"${str.replaceAll('"', '""')}"`;
  }
  return str;
}

function downloadCsvFile(filename, headers, rows) {
  const lines = [
    headers.map(csvCell).join(','),
    ...rows.map((r) => r.map(csvCell).join(',')),
  ];
  const blob = new Blob([`${lines.join('\r\n')}\r\n`], { type: 'text/csv;charset=utf-8;' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  a.remove();
  window.setTimeout(() => URL.revokeObjectURL(url), 1000);
}

function safeHttpUrl(url) {
  return typeof url === 'string' && /^https?:\/\//i.test(url) ? url : null;
}

function fmtUsdM(valM) {
  if (valM === null || valM === undefined || Number.isNaN(Number(valM))) return '—';
  const n = Number(valM);
  if (Math.abs(n) >= 1000) {
    return `$${(n / 1000).toFixed(2)}B`;
  }
  return `$${n.toFixed(n >= 100 ? 0 : 1)}M`;
}

function discoveryTabIndex(fd) {
  if (!fd) return 0;
  if (fd.id === 'fd-overtime-vacancy-trap') return 2;
  if (fd.module === 'nonprofit_990') return 0;
  if (fd.module === 'payroll_it') return 1;
  if (fd.module === 'political_nexus') return 3;
  if (fd.module === 'longitudinal_26yr') return 4;
  if (fd.module === 'hidden_blindspots') return 5;
  return 0;
}

function discoveryTone(fd) {
  const tag = String(fd?.ethics_tag || '').toLowerCase();
  if (tag.includes('confirmed fraud') || tag.includes('confirmed federal criminal')) return 'tone-crimson';
  if (tag.includes('fingerprint')) return 'tone-amber';
  if (tag.includes('internal-control') || tag.includes('overrun') || tag.includes('oversight')) return 'tone-ochre';
  if (tag.includes('legal') || tag.includes('form 803') || tag.includes('first amendment')) return 'tone-teal';
  return 'tone-cobalt';
}

function discoveryTabLabel(idx) {
  return [
    'Form 990 & Single Audits',
    'IT Overruns & Audits',
    'Payroll Overtime',
    'Leverage & Form 803',
    '26-Year Trends & Watchlist',
    'Oversight gaps',
  ][idx] || 'Forensic Lab';
}

function watchlistStatusCategory(status) {
  const s = String(status || '').toUpperCase();
  if (s.includes('RETAINED')) return 'retained';
  if (s.includes('REMOVED')) return 'removed';
  return 'enforcement';
}

function watchlistStatusTone(status) {
  const s = String(status || '').toUpperCase();
  if (s.includes('RETAINED')) return 'tone-crimson';
  if (s.includes('REMOVED')) return 'tone-sage';
  if (s.includes('CHARGED') || s.includes('GUILTY') || s.includes('SEC')) return 'tone-amber';
  return 'tone-cobalt';
}

const STATEMENT_CATEGORIES = [
  { id: 'all', label: 'All' },
  { id: 'public_official', label: 'Public Officials' },
  { id: 'government_agency', label: 'Government Agencies' },
  { id: 'ngo', label: 'NGOs & Nonprofits' },
  { id: 'ballot_bond_contractor', label: 'Ballot, Bond & Contractors' },
];

const STATEMENT_VERDICTS = [
  { id: 'all', label: 'All Verdicts' },
  { id: 'court_or_enforcement_verified', label: 'Court / Enforcement Verified', tone: 'tone-crimson' },
  { id: 'audit_contradicted', label: 'Audit Contradicted', tone: 'tone-amber' },
  { id: 'primary_data_discrepancy', label: 'Primary-Data Discrepancy', tone: 'tone-cobalt' },
  { id: 'contextual_comparison', label: 'Contextual Comparison', tone: 'tone-slate' },
];

function statementCategoryLabel(cat) {
  return STATEMENT_CATEGORIES.find((c) => c.id === cat)?.label || String(cat || 'General');
}

function statementVerdictMeta(tier) {
  return (
    STATEMENT_VERDICTS.find((v) => v.id === tier) || {
      id: tier || 'unknown',
      label: String(tier || 'Verified Record'),
      tone: 'tone-cobalt',
    }
  );
}

export function initForensicLab(container, dataset, callbacks = {}) {
  if (!container) return { activateTab() {} };
  const lab = dataset?.forensic_lab;
  if (!lab) {
    container.innerHTML = '<p class="mono-meta">Original forensic lab dataset is currently unavailable.</p>';
    return { activateTab() {} };
  }

  const { onOpenEntity, onOpenCase, onOpenCorruption, onOpenOrg990 } = callbacks;
  const casesById = new Map((dataset.cases || []).map((c) => [c.id, c]));
  const entitiesById = new Map((dataset.entity_directory || []).map((e) => [e.id, e]));
  const corruptionById = new Map((dataset.politics?.corruption_cases || []).map((c) => [c.id, c]));

  const summary = lab.summary || {};
  const featured = lab.featured_discoveries || [];
  const np = lab.nonprofit_990 || {};
  const npMetrics = np.headline_metrics || {};
  const npOrgs = np.organizations || [];
  const npMatrix = np.fraud_vs_legitimate_forensic_matrix || { rows: [] };
  const pi = lab.payroll_and_it || {};
  const itStats = pi.it_portfolio_summary_stats || {};
  const itProjects = pi.it_overrun_portfolio || [];
  const vendorSummary = pi.vendor_concentration_summary || [];
  const unimpl = pi.unimplemented_audits || {};
  const csaBacklog = unimpl.csa_unimplemented_after_one_year_aug_2026 || {};
  const highRisk = unimpl.state_high_risk_program_2025_2026 || {};
  const roi = unimpl.oversight_staffing_and_roi || {};
  const dhcsAi = roi.dhcs_audits_and_investigations || {};
  const csaOrg = roi.california_state_auditor_org_8855 || {};
  const sandagOipa = roi.local_implementation_gap_sandag_oipa || {};
  const otStats = pi.overtime_summary_stats || {};
  const otOutliers = pi.overtime_outliers || [];
  const otBenchmarks = pi.agency_overtime_benchmarks || [];
  const pn = lab.political_nexus || {};
  const leverageArenas = pn.scale_leverage_comparisons || [];
  const behested = pn.behested_overlaps || {};
  const behestedMetrics = behested.summary_metrics || {};
  const fppcAudit = behested.fppc_systemic_disclosure_audit || {};
  const bipartisan = behested.bipartisan_and_additional_verified_context || {};
  const behestedRecords = behested.records || [];
  const mdSummary = pn.multi_domain_summary || {};
  const mdActors = pn.multi_domain_actors || [];
  const long26 = lab.longitudinal_26yr || {};
  const histBudget = long26.historical_budget_2000_2026 || {};
  const histMetrics = histBudget.summary_metrics || {};
  const playbooks = long26.failure_playbooks || {};
  const watchlist = long26.local_high_risk_watchlist || {};
  const watchlistEntities = watchlist.entities || [];
  const longDisclaimer = long26.methodology_and_ethics_disclaimer || {};

  const hb = lab.hidden_blindspots || {};
  const cabBlock = hb.cab_bond_multiples || {};
  const cabDistricts = cabBlock.districts || [];
  const cabSummary = cabBlock.portfolio_summary || {};
  const charterBlindSpot = cabBlock.charter_authorizer_blind_spot || {};
  const charterOutliers = charterBlindSpot.small_district_authorizer_outliers || [];
  const hcBlock = hb.healthcare_fraud_waves || {};
  const hcWaves = hcBlock.waves || [];
  const dhcsDilution = hcBlock.dhcs_oversight_dilution_metrics || {};
  const sdBlock = hb.special_district_oversight_gap || {};
  const sdScale = sdBlock.structural_scale || {};
  const sdBreakdown = sdScale.sco_fy2022_revenue_breakdown_usd || {};
  const sdCases = sdBlock.documented_collusion_and_oversight_cases || [];
  const hbDisclaimer = hb.methodology_and_ethics_disclaimer || {};

  const orgsById = new Map(npOrgs.map((o) => [o.id, o]));

  let activeTabIndex = 0;
  let npChartMode = 'revenue_growth';
  let npFilter = 'all';
  let npQuery = '';
  let actorFilter = 'all';
  let watchlistFilter = 'all';
  let watchlistQuery = '';
  const mountedTabs = new Set();

  // Compute UC combined backlog (UCOP 18 + UCSB 2 = 20) while preserving exact CSA entity rows
  const stateBacklogs = csaBacklog.state_entity_backlogs || [];
  const nonstateBacklogs = csaBacklog.nonstate_entity_backlogs || [];
  const ucTotal = stateBacklogs
    .filter((b) => String(b.entity || '').startsWith('University of California'))
    .reduce((acc, b) => acc + Number(b.unimplemented_count || 0), 0);

  const retainedCount = watchlistEntities.filter((e) => watchlistStatusCategory(e.current_status) === 'retained').length;
  const removedCount = watchlistEntities.filter((e) => watchlistStatusCategory(e.current_status) === 'removed').length;
  const enforcementCount = watchlistEntities.filter((e) => watchlistStatusCategory(e.current_status) === 'enforcement').length;

  const statementChecks = Array.isArray(dataset?.statement_checks) ? dataset.statement_checks : [];
  const stmtVerdictCounts = {
    court_or_enforcement_verified: statementChecks.filter((s) => s.verdict_tier === 'court_or_enforcement_verified').length,
    audit_contradicted: statementChecks.filter((s) => s.verdict_tier === 'audit_contradicted').length,
    primary_data_discrepancy: statementChecks.filter((s) => s.verdict_tier === 'primary_data_discrepancy').length,
    contextual_comparison: statementChecks.filter((s) => s.verdict_tier === 'contextual_comparison').length,
  };
  const stmtCategoryCounts = {
    all: statementChecks.length,
    public_official: statementChecks.filter((s) => s.category === 'public_official').length,
    government_agency: statementChecks.filter((s) => s.category === 'government_agency').length,
    ngo: statementChecks.filter((s) => s.category === 'ngo').length,
    ballot_bond_contractor: statementChecks.filter((s) => s.category === 'ballot_bond_contractor').length,
  };
  let stmtCategoryFilter = 'all';
  let stmtVerdictFilter = 'all';
  let stmtSearchQuery = '';

  const csvTabMeta = [
    { label: `Download 990 Forensic CSV (${npOrgs.length} Orgs)`, filename: 'ca-audit-forensic-990-nonprofits.csv' },
    { label: `Download IT Overruns CSV (${itProjects.length} Projects)`, filename: 'ca-audit-forensic-it-overruns.csv' },
    { label: `Download Payroll Overtime CSV (${otOutliers.length} Outliers)`, filename: 'ca-audit-forensic-overtime-outliers.csv' },
    { label: `Download Form 803 & Nexus CSV (${behestedRecords.length} Donors)`, filename: 'ca-audit-forensic-form803-behested.csv' },
    { label: `Download Local Watchlist CSV (${watchlistEntities.length} Entities)`, filename: 'ca-audit-forensic-local-high-risk-watchlist.csv' },
    { label: `Download School CABs CSV (${cabDistricts.length} Districts)`, filename: 'ca-audit-forensic-school-cabs.csv' },
  ];

  container.innerHTML = `
    <div class="lab-browser">
      <aside class="lab-sidebar">
        <div class="forensic-discovery-pills-wrap">
          <span class="filter-label-text" id="forensic-discovery-topic-label">Topics</span>
          <div class="pill-row" role="group" aria-labelledby="forensic-discovery-topic-label" id="forensic-discovery-pills">
            ${DISCOVERY_TOPICS.map(
              (t, i) => `
                <button
                  type="button"
                  class="pill-btn${i === 0 ? ' is-active' : ''}"
                  data-discovery-topic="${escapeHtml(t.id)}"
                  aria-pressed="${i === 0 ? 'true' : 'false'}"
                >
                  ${escapeHtml(t.label)}
                </button>
              `
            ).join('')}
          </div>
        </div>

        <p>Findings can appear in several topics.</p>
        <details class="lab-methods">
          <summary>Methods &amp; ethics</summary>
          <p>${escapeHtml(summary.ethics_notice || '')}</p>
          <strong>Analysis scripts</strong>
          <div class="forensic-scripts-list">
            ${(summary.scripts || []).map(sc => `<code class="forensic-script-pill">${escapeHtml(sc)}</code>`).join('')}
          </div>
        </details>
      </aside>
      <div class="lab-results">
        <div class="forensic-discovery-search-row">
          <div class="filter-field filter-field-grow">
            <label class="sr-only" for="forensic-discovery-search">Search featured findings</label>
            <input
              type="search"
              id="forensic-discovery-search"
              placeholder="Search findings by keyword, agency or amount…"
              autocomplete="off"
            >
          </div>
          <div class="forensic-discovery-bar-actions">
            <span class="badge badge-neutral mono forensic-discovery-count-badge" id="forensic-discovery-count" role="status">
              Showing 0 of ${featured.length} original discoveries
            </span>
            <button
              type="button"
              id="forensic-discovery-expand-btn"
              class="btn-link-chip forensic-discovery-expand-btn"
              aria-expanded="false"
              aria-controls="forensic-featured-grid"
            >
              Show All (${featured.length})
            </button>
          </div>
        </div>
        <div class="forensic-discoveries-grid" id="forensic-featured-grid"></div>
        <div class="disclosure-footer forensic-featured-disclosure" id="forensic-featured-disclosure"></div>
      </div>
    </div>
    <div id="lab-highlights" class="viz-frame forensic-breakthrough-frame">
      <div class="viz-frame-header">
        <h3 class="viz-title">Findings across public databases</h3>
      </div>
      <div id="forensic-chart-breakthroughs" class="chart-stage"></div>
    </div>
    ${statementChecks.length > 0 ? `
    <!-- Public Statement vs. Primary Record Cross-Checks -->
    <section class="statement-checks-section" id="statement-checks" aria-labelledby="statement-checks-heading">
      <div class="stmt-section-header">
        <div>
          <h3 id="statement-checks-heading" class="sub-heading">Public Statement vs. Primary Record Cross-Checks</h3>
          <p class="stmt-methodology-note">Entries compare dated public statements or filings with relevant government, tax, audit, or court records; contextual comparisons do not establish a direct contradiction.</p>
        </div>
      </div>

      <div class="highlights-strip stmt-summary-strip">
        <div class="highlight-box">
          <div class="highlight-box-val">${statementChecks.length}</div>
          <div class="highlight-box-label">Statement Checks</div>
          <p class="highlight-box-note">Cross-checked across officials, state &amp; local agencies, nonprofits, and bond/contract disclosures.</p>
        </div>
        <div class="highlight-box">
          <div class="highlight-box-val">${stmtVerdictCounts.court_or_enforcement_verified}</div>
          <div class="highlight-box-label">Court / Enforcement Verified</div>
          <p class="highlight-box-note">Established by federal/state court orders, DOJ/SEC enforcement, or criminal judgments.</p>
        </div>
        <div class="highlight-box">
          <div class="highlight-box-val">${stmtVerdictCounts.audit_contradicted}</div>
          <div class="highlight-box-label">Audit Contradicted</div>
          <p class="highlight-box-note">Directly contradicted by California State Auditor, federal OIG, or inspector general findings.</p>
        </div>
        <div class="highlight-box">
          <div class="highlight-box-val">${stmtVerdictCounts.primary_data_discrepancy}</div>
          <div class="highlight-box-label">Primary-Data Discrepancy</div>
          <p class="highlight-box-note">Contradicted by IRS Form 990 filings, LAO budget analyses, or statutory public data ledgers.</p>
        </div>
        <div class="highlight-box">
          <div class="highlight-box-val">${stmtVerdictCounts.contextual_comparison}</div>
          <div class="highlight-box-label">Contextual Comparison</div>
          <p class="highlight-box-note">Different forecasts, time periods or scopes; not a direct contradiction or loss finding.</p>
        </div>
      </div>

      <div class="filter-bar stmt-filter-bar">
        <div class="stmt-filter-group">
          <span class="filter-label-text" id="stmt-category-label">Category</span>
          <div class="pill-row" role="group" aria-labelledby="stmt-category-label" id="stmt-category-pills">
            ${STATEMENT_CATEGORIES.map((cat, i) => `
              <button
                type="button"
                class="pill-btn${i === 0 ? ' is-active' : ''}"
                data-stmt-category="${escapeHtml(cat.id)}"
                aria-pressed="${i === 0 ? 'true' : 'false'}"
              >
                ${escapeHtml(cat.label)} (${stmtCategoryCounts[cat.id] ?? 0})
              </button>
            `).join('')}
          </div>
        </div>

        <div class="stmt-filter-group">
          <span class="filter-label-text" id="stmt-verdict-label">Verdict Tier</span>
          <div class="pill-row" role="group" aria-labelledby="stmt-verdict-label" id="stmt-verdict-pills">
            ${STATEMENT_VERDICTS.map((v, i) => `
              <button
                type="button"
                class="pill-btn${i === 0 ? ' is-active' : ''}"
                data-stmt-verdict="${escapeHtml(v.id)}"
                aria-pressed="${i === 0 ? 'true' : 'false'}"
              >
                ${escapeHtml(v.label)}
              </button>
            `).join('')}
          </div>
        </div>

        <div class="filter-field filter-field-grow stmt-search-field">
          <label for="stmt-search-input">Search speaker, organization, verbatim claim, or primary record evidence</label>
          <input
            type="search"
            id="stmt-search-input"
            placeholder="e.g., CDCR, Newsom, Sweetwater, LAHSA, Form 990, SEC, contempt…"
            autocomplete="off"
          >
        </div>
      </div>

      <div class="stmt-status-bar">
        <p class="mono-meta" id="stmt-count-status" role="status"></p>
        <button type="button" id="stmt-reset-btn" class="btn-link-chip" hidden>Reset Filters</button>
      </div>

      <div class="stmt-cards-list" id="stmt-cards-mount"></div>
    </section>
    ` : ''}
    <!-- 6 Accessible ARIA Forensic Lab Tabs -->
    <div class="tabs-container forensic-tabs-wrap" id="forensic-tabs">
      <div class="analysis-heading">
        <h3 class="sub-heading">Detailed analyses</h3>
        <div class="forensic-repro-actions">
          <button type="button" id="forensic-csv-btn" class="btn-primary forensic-csv-btn">
            ${escapeHtml(csvTabMeta[0].label)}
          </button>
          <span id="forensic-csv-status" class="sr-only" role="status"></span>
        </div>
      </div>
      <div class="tablist tablist-scroll" role="tablist" aria-label="Original Forensic Discoveries Lab modules">
        <button type="button" role="tab" id="ftab-990" aria-selected="true" tabindex="0">
          Nonprofits
        </button>
        <button type="button" role="tab" id="ftab-it" aria-selected="false" tabindex="-1">
          IT projects
        </button>
        <button type="button" role="tab" id="ftab-overtime" aria-selected="false" tabindex="-1">
          Overtime
        </button>
        <button type="button" role="tab" id="ftab-nexus" aria-selected="false" tabindex="-1">
          Political spending
        </button>
        <button type="button" role="tab" id="ftab-longitudinal" aria-selected="false" tabindex="-1">
          Trends &amp; watchlist
        </button>
        <button type="button" role="tab" id="ftab-blindspots" aria-selected="false" tabindex="-1">
          Oversight gaps
        </button>
      </div>

      <!-- =============================================================== -->
      <!-- TAB 1: IRS FORM 990 & SINGLE AUDITS (16 ORGS)                   -->
      <!-- =============================================================== -->
      <div role="tabpanel" id="fpanel-990" aria-labelledby="ftab-990">
        <div class="tab-panel-body">
          <div class="highlights-strip">
            <div class="highlight-box">
              <div class="highlight-box-val">${escapeHtml(formatUsdCompact(npMetrics.major_14_latest_standalone_revenue_usd))}/yr</div>
              <div class="highlight-box-label">14 Major Providers Latest Revenue</div>
              <p class="highlight-box-note">${escapeHtml(formatUsdCompact(npMetrics.major_14_latest_revenue_incl_shine_bcla_usd))} incl. Shine BC-LA affiliate; ${escapeHtml(formatUsdCompact(npMetrics.major_14_cumulative_revenue_fy2018_latest_usd))} cumulative FY18–25.</p>
            </div>
            <div class="highlight-box">
              <div class="highlight-box-val">${Number(npMetrics.major_12_exact_line1e_govt_share_pct || 83.2).toFixed(1)}%</div>
              <div class="highlight-box-label">Direct IRS Line 1e Gov-Grant Share</div>
              <p class="highlight-box-note">${Number(npMetrics.major_12_govt_plus_public_housing_fees_pct || 88.0).toFixed(1)}% including public housing management fees across 12 itemized major providers.</p>
            </div>
            <div class="highlight-box">
              <div class="highlight-box-val">${npMetrics.major_providers_with_fac_single_audit_flags_count ?? 5} of ${npMetrics.major_providers_count ?? 14}</div>
              <div class="highlight-box-label">Major Providers w/ FAC Audit Flags</div>
              <p class="highlight-box-note">Recent Federal Single Audit control weaknesses (Father Joe's 6 yrs, Weingart 4 yrs, ECS 3 yrs, HomeRise, LifeMoves); CA SCO reviews 0 nonprofit Single Audits.</p>
            </div>
            <div class="highlight-box">
              <div class="highlight-box-val">${escapeHtml(formatUsdCompact(npMetrics.fraud_comparators_unreported_gap_usd))}+</div>
              <div class="highlight-box-label">Fraud-Comparator 990 Reporting Gap</div>
              <p class="highlight-box-note">DOJ-verified fraud shells reported ${escapeHtml(formatUsdCompact(npMetrics.fraud_comparators_cumulative_990_revenue_usd))} on 990s vs. &gt;${escapeHtml(formatUsdCompact(npMetrics.fraud_comparators_doj_documented_public_funds_usd))} public awards; 0 Single Audits.</p>
            </div>
          </div>

          <div class="viz-frame" style="margin-bottom:1.25rem">
            <div class="viz-frame-header">
              <div>
                <h3 class="viz-title">IRS Form 990 Cohort: Multi-Year Revenue Expansion vs. 4-Metric Fraud Fingerprint</h3>
                <p class="viz-subtitle">Strictly separates 14 lawful California homelessness nonprofits from 2 DOJ-verified criminal fraud comparators. Click any organization bar to open its full Form 990 dossier.</p>
              </div>
            </div>
            <div id="forensic-chart-990" class="chart-stage"></div>
          </div>

          <!-- Highlighted Cross-Schedule IRS 990 Smoking Gun Callout -->
          <aside class="smoking-gun-callout" aria-labelledby="smoking-gun-heading">
            <div class="smoking-gun-header">
              <div>
                <span class="badge tone-crimson"><span class="badge-dot" aria-hidden="true"></span>Cross-Schedule IRS 990 Smoking Gun · DOJ Fraud Comparator</span>
                <h3 id="smoking-gun-heading" class="smoking-gun-title">SSG FY2022 Schedule I vs. Abundant Blessings FY2022 Form 990: $3.91M Single-Year Mismatch</h3>
              </div>
              <div class="smoking-gun-figures">
                <div class="smoking-gun-fig">
                  <span class="dossier-fact-label">SSG 2022 Schedule I Paid</span>
                  <span class="mono smoking-gun-val">$4,366,619</span>
                </div>
                <span class="smoking-gun-vs" aria-hidden="true">vs.</span>
                <div class="smoking-gun-fig">
                  <span class="dossier-fact-label">Abundant Blessings 2022 990 Rev</span>
                  <span class="mono smoking-gun-val">$452,602</span>
                </div>
                <span class="smoking-gun-vs" aria-hidden="true">→</span>
                <div class="smoking-gun-fig is-gap">
                  <span class="dossier-fact-label">Single-Year Gap</span>
                  <span class="mono smoking-gun-val">$3.91M</span>
                </div>
              </div>
            </div>
            <p class="smoking-gun-body">
              Prime LAHSA pass-through intermediary <strong>Special Service for Groups (SSG)</strong> — itself uncharged, with clean FY2022–FY2025 Federal Single Audits —
              reported paying <strong>$4,366,619</strong> to subcontractor <em>Abundant Blessings from Above Inc</em> on its FY2022 IRS Schedule I.
              In that exact year, Abundant Blessings' own Form 990 declared just <strong>$452,602</strong> in total revenue — an immediate <strong>$3.91M</strong> cross-schedule red flag
              missed by state/local pass-through oversight. Across both DOJ-verified criminal fraud comparators (<strong>Abundant Blessings</strong> &amp; <strong>Viet America Society</strong>),
              <strong>$22.51M+</strong> in public awards never appeared on IRS Form 990s and <strong>zero</strong> Federal Single Audits were ever filed.
            </p>
            <div class="dossier-crosslinks" style="margin-top:0.75rem">
              <button type="button" class="btn-link-chip" data-open-org990="ssg">Inspect SSG 990 Dossier →</button>
              <button type="button" class="btn-link-chip" data-open-org990="abundant-blessings">Inspect Abundant Blessings 990 Dossier →</button>
              <button type="button" class="btn-link-chip" data-open-org990="viet-america-society">Inspect Viet America Society 990 Dossier →</button>
            </div>
          </aside>

          <!-- 6-Indicator Fraud-vs-Legitimate Forensic Matrix -->
          <section class="forensic-subblock" aria-labelledby="forensic-matrix-heading">
            <div class="oversight-block-header">
              <div>
                <h3 id="forensic-matrix-heading" class="oversight-block-title">6-Indicator Fraud-vs-Legitimate IRS Form 990 Forensic Matrix</h3>
                <p class="mono-meta" style="margin-top:0.2rem">${escapeHtml(npMatrix.description || '')}</p>
              </div>
              <span class="badge tone-amber">Objective Ratios vs. Self-Reported Program %</span>
            </div>

            <div class="table-wrapper forensic-table-wrap" tabindex="0" role="region" aria-labelledby="forensic-matrix-caption">
              <table class="forensic-table forensic-matrix-table">
                <caption id="forensic-matrix-caption">
                  Six-Indicator Structural Comparison: Legitimate Direct-Service Providers (11) vs. Intermediaries/Capital Developers (3) vs. DOJ-Verified Fraud Comparators (2)
                </caption>
                <thead>
                  <tr>
                    <th scope="col">Forensic Indicator</th>
                    <th scope="col">Legitimate Direct Service (11)</th>
                    <th scope="col">Intermediary / Capital (3)</th>
                    <th scope="col">DOJ Fraud Comparators (2)</th>
                  </tr>
                </thead>
                <tbody>
                  ${(npMatrix.rows || []).map((r) => `
                    <tr>
                      <th scope="row">${escapeHtml(r.indicator)}</th>
                      <td>${escapeHtml(r.legitimate_direct_service_11)}</td>
                      <td>${escapeHtml(r.intermediary_or_capital_3)}</td>
                      <td class="forensic-cell-fraud">${escapeHtml(r.fraud_comparators_2)}</td>
                    </tr>
                  `).join('')}
                </tbody>
              </table>
            </div>
          </section>

          <!-- Filterable / Clickable Cards for All 16 Nonprofits -->
          <section class="forensic-subblock" aria-labelledby="forensic-orgs-heading">
            <div class="oversight-block-header">
              <div>
                <h3 id="forensic-orgs-heading" class="oversight-block-title">All 16 Audited Nonprofits — IRS Form 990 &amp; Single Audit Profiles</h3>
                <p class="mono-meta" style="margin-top:0.2rem">14 Major California Homelessness Providers strictly separated from 2 DOJ-Verified Criminal Fraud Comparators. Click any card for multi-year 990 tables &amp; executive pay.</p>
              </div>
            </div>

            <div class="filter-bar">
              <div>
                <span class="filter-label-text" id="np-cohort-label">Cohort &amp; Audit Filter</span>
                <div class="pill-row" role="group" aria-labelledby="np-cohort-label" id="np-cohort-pills" style="margin:0.3rem 0 0">
                  <button type="button" class="pill-btn is-active" data-np-filter="all" aria-pressed="true">All 16</button>
                  <button type="button" class="pill-btn" data-np-filter="major" aria-pressed="false">Major CA Providers (14)</button>
                  <button type="button" class="pill-btn" data-np-filter="flagged" aria-pressed="false">FAC / Watchlist Flagged (7)</button>
                  <button type="button" class="pill-btn" data-np-filter="clean" aria-pressed="false">Clean Audits (7)</button>
                  <button type="button" class="pill-btn" data-np-filter="fraud" aria-pressed="false">DOJ Fraud Comparators (2)</button>
                </div>
              </div>
              <div class="filter-field filter-field-grow">
                <label for="np-search-input">Search nonprofit, EIN, city, executive, or audit flag</label>
                <input type="search" id="np-search-input" placeholder="e.g., Urban Alchemy, Weingart, SSG, PATH, 95-1716914, Homekey…">
              </div>
            </div>

            <p class="mono-meta" id="np-count-status" role="status" style="margin-bottom:0.85rem"></p>
            <div id="forensic-orgs-mount"></div>
          </section>
        </div>
      </div>

      <!-- =============================================================== -->
      <!-- TAB 2: STATE IT OVERRUNS & IGNORED AUDITS                       -->
      <!-- =============================================================== -->
      <div role="tabpanel" id="fpanel-it" aria-labelledby="ftab-it" hidden="until-found">
        <div class="tab-panel-body">
          <div class="framing-banner tone-cobalt">
            <strong>Procurement Overruns &amp; Institutional Oversight Gaps (Not Criminal Fraud):</strong>
            All IT baselines and revised budgets come from CDT Project Tracking, LAO reports, and State Auditor filings. Cost overruns and schedule slips
            document vendor concentration, governance complexity, and non-enforcement of CDT suspension authority — not criminal allegations.
          </div>

          <div class="highlights-strip">
            <div class="highlight-box">
              <div class="highlight-box-val">+${escapeHtml(fmtUsdM(itStats.total_cost_overrun_usd_m))}</div>
              <div class="highlight-box-label">Total Overruns (12 IT Projects)</div>
              <p class="highlight-box-note">${escapeHtml(fmtUsdM(itStats.total_original_baseline_usd_m))} baseline → ${escapeHtml(fmtUsdM(itStats.total_current_or_final_cost_usd_m))} revised (+${itStats.weighted_overrun_pct}% weighted · ${itStats.median_overrun_pct}% median).</p>
            </div>
            <div class="highlight-box">
              <div class="highlight-box-val">${itStats.big2_deloitte_accenture_overrun_share_pct ?? 79.5}%</div>
              <div class="highlight-box-label">Deloitte + Accenture Overrun Share</div>
              <p class="highlight-box-note">Big-2 integrators account for ${itStats.big2_deloitte_accenture_spend_share_pct ?? 63.5}% of portfolio spend and ${escapeHtml(fmtUsdM(itStats.big2_deloitte_accenture_overrun_usd_m))} in dollar overruns.</p>
            </div>
            <div class="highlight-box">
              <div class="highlight-box-val">${itStats.scrapped_projects_count ?? 4} Scrapped · ${itStats.cdt_projects_suspended_or_terminated_since_2016 ?? 0} Halted</div>
              <div class="highlight-box-label">Sunk Spend vs. CDT Suspensions</div>
              <p class="highlight-box-note">${escapeHtml(fmtUsdM(itStats.scrapped_direct_sunk_spend_usd_m))} direct sunk spend on 4 scrapped systems; ${itStats.total_schedule_slip_years ?? 55} cumulative slip yrs; 0 CDT suspensions since 2016.</p>
            </div>
            <div class="highlight-box">
              <div class="highlight-box-val">${csaBacklog.total_unimplemented_over_1yr ?? 148} Open Recs</div>
              <div class="highlight-box-label">CSA Unimplemented &gt;1 Year</div>
              <p class="highlight-box-note">Aug 2026 CSA ledger: ${csaBacklog.state_recommendations_unimplemented ?? 97} state (${csaBacklog.state_entities_count ?? 21} agencies) + ${csaBacklog.nonstate_recommendations_unimplemented ?? 51} non-state (${csaBacklog.nonstate_entities_count ?? 17} entities).</p>
            </div>
          </div>

          <div class="viz-frame" style="margin-bottom:1.5rem">
            <div class="viz-frame-header">
              <div>
                <h3 class="viz-title">12 Major California State &amp; Local IT Projects: Original Baseline vs. Revised / Final Cost</h3>
                <p class="viz-subtitle">Hollow circle = initial baseline; solid bar = current or scrapped cost. Hover or focus any project for schedule slip, vendor integrator, and primary audit notes.</p>
              </div>
            </div>
            <div id="forensic-chart-it" class="chart-stage"></div>
          </div>

          <!-- Compact Vendor Concentration Table (7 Rows) -->
          <section class="forensic-subblock" aria-labelledby="vendor-conc-heading">
            <div class="oversight-block-header">
              <div>
                <h3 id="vendor-conc-heading" class="oversight-block-title">IT Systems Integrator Vendor Concentration (${vendorSummary.length} Vendor Groups)</h3>
                <p class="mono-meta" style="margin-top:0.2rem">Deloitte (56.9%) + Accenture (22.6%) = <strong>79.5%</strong> of total dollar overruns across the 12-project portfolio.</p>
              </div>
              <span class="badge tone-crimson">Big-2 Concentration: 79.5% of Overruns</span>
            </div>

            <div class="table-wrapper forensic-table-wrap" tabindex="0" role="region" aria-labelledby="vendor-conc-caption">
              <table class="forensic-table forensic-vendor-table">
                <caption id="vendor-conc-caption">
                  Systems Integrator Spend, Dollar Overruns, Overrun Share, and Cumulative Schedule Slip Across 12 California IT Projects
                </caption>
                <thead>
                  <tr>
                    <th scope="col">Vendor Group &amp; Projects</th>
                    <th scope="col">Projects</th>
                    <th scope="col">Baseline → Current</th>
                    <th scope="col">Total Overrun</th>
                    <th scope="col">Overrun Share</th>
                    <th scope="col">Weighted Overrun</th>
                    <th scope="col">Schedule Slip</th>
                  </tr>
                </thead>
                <tbody>
                  ${vendorSummary.map((v) => {
                    const isBig2 = v.vendor === 'Deloitte' || v.vendor === 'Accenture';
                    return `
                      <tr class="${isBig2 ? 'forensic-row-highlight' : ''}">
                        <th scope="row">
                          <div class="vendor-row-head">
                            <span class="vendor-name">${escapeHtml(v.vendor)}${isBig2 ? ' <span class="badge tone-amber" style="vertical-align:middle;margin-left:0.25rem">Big-2</span>' : ''}</span>
                            <span class="vendor-sector">${escapeHtml((v.projects || []).join(' · '))}</span>
                          </div>
                        </th>
                        <td class="mono">${v.project_count}</td>
                        <td class="mono">${escapeHtml(fmtUsdM(v.total_baseline_usd_m))} → ${escapeHtml(fmtUsdM(v.total_current_or_final_usd_m))}</td>
                        <td class="mono"><strong>+${escapeHtml(fmtUsdM(v.total_overrun_usd_m))}</strong></td>
                        <td class="mono"><strong>${Number(v.portfolio_overrun_share_pct).toFixed(1)}%</strong> <span class="mono-meta">(${Number(v.portfolio_spend_share_pct).toFixed(1)}% spend)</span></td>
                        <td class="mono">+${Number(v.weighted_overrun_pct).toFixed(1)}%</td>
                        <td class="mono">${v.total_schedule_slip_years} yrs</td>
                      </tr>
                    `;
                  }).join('')}
                </tbody>
              </table>
            </div>
          </section>

          <!-- CSA Ignored Recommendations (148 Open >1 Yr) & 19-Year High-Risk Backlog Panel -->
          <section class="forensic-subblock" aria-labelledby="csa-backlog-heading">
            <div class="oversight-block-header">
              <div>
                <h3 id="csa-backlog-heading" class="oversight-block-title">California State Auditor Ignored Recommendations (${csaBacklog.total_unimplemented_over_1yr ?? 148} Open &gt;1 Yr) &amp; ${highRisk.longest_tenure_years ?? 19}-Year High-Risk Backlog</h3>
                <p class="mono-meta" style="margin-top:0.2rem">Statutory CSA report (${escapeHtml(csaBacklog.published_date || '2026-08-12')}; window ${escapeHtml(csaBacklog.audit_window || 'June 2022 – June 2025')}) plus Oct 2026 High-Risk ROI audit.</p>
              </div>
              ${safeHttpUrl(csaBacklog.source_url) ? `<a href="${escapeHtml(csaBacklog.source_url)}" target="_blank" rel="noopener noreferrer" class="btn-link-chip">CSA Statutory Ledger ↗</a>` : ''}
            </div>

            <div class="audit-backlog-grid">
              <!-- Left: Top Agency Implementation Backlogs -->
              <article class="editorial-panel">
                <h3>Top Unimplemented Recommendation Backlogs (&gt;1 Year)</h3>
                <p class="editorial-panel-source">${csaBacklog.recs_held_by_entities_with_3plus_yr_backlog ?? 73} of ${csaBacklog.total_unimplemented_over_1yr ?? 148} open recommendations sit at ${csaBacklog.entities_with_3plus_yr_old_open_recs ?? 13} entities with 3+ year backlogs. UC combined (UCOP 18 + UCSB 2) = ${ucTotal}.</p>
                <div class="backlog-bars">
                  ${stateBacklogs.slice(0, 8).map((b) => {
                    const maxVal = Math.max(...stateBacklogs.map((x) => Number(x.unimplemented_count || 0)), 1);
                    const pct = Math.max(8, Math.round((Number(b.unimplemented_count) / maxVal) * 100));
                    return `
                      <div class="backlog-bar-row">
                        <div class="backlog-bar-head">
                          <span class="backlog-entity">${escapeHtml(b.entity)}</span>
                          <span class="mono backlog-count">${b.unimplemented_count} open <span class="mono-meta">(up to ${b.oldest_age_years}y)</span></span>
                        </div>
                        <div class="revenue-track" aria-hidden="true">
                          <div class="revenue-fill" style="width:${pct}%;background:${b.oldest_age_years >= 3 ? 'var(--tone-crimson)' : 'var(--tone-amber)'}"></div>
                        </div>
                      </div>
                    `;
                  }).join('')}
                </div>
                <p class="mono-meta" style="margin-top:0.85rem">
                  <strong>Top Non-State Backlogs (${csaBacklog.nonstate_recommendations_unimplemented ?? 51} total):</strong>
                  ${nonstateBacklogs.slice(0, 4).map((nb) => `${escapeHtml(nb.entity)} (${nb.unimplemented_count})`).join(' · ')}.
                </p>
              </article>

              <!-- Right: Oversight Staffing & Fraud-Detection ROI Crunch -->
              <article class="editorial-panel">
                <h3>The Oversight Starvation Paradox: High ROI vs. Shrinking Audit Capacity</h3>
                <div class="roi-callout-stack">
                  <div class="roi-metric-card tone-crimson">
                    <div class="roi-metric-top">
                      <span class="badge tone-crimson">DHCS Audits &amp; Investigations · CSA 2025-605</span>
                      <span class="mono roi-big-val">$${Number(dhcsAi.documented_roi_per_dollar || 8.6).toFixed(2)}:$1 ROI · -${Number(dhcsAi.investigators_per_1b_drop_pct || 57).toFixed(0)}% Density</span>
                    </div>
                    <p>
                      DHCS A&amp;I saves <strong>$${Number(dhcsAi.five_year_avg_annual_savings_usd_m || 835).toFixed(0)}M/yr</strong> ($8.60 per $1 spent),
                      yet headcount stayed nearly flat (<strong>${dhcsAi.staff_2016 ?? 137} → ${dhcsAi.staff_2026 ?? 141}</strong>) while Medi-Cal doubled toward
                      <strong>$${dhcsAi.medi_cal_budget_fy2627_proposed_usd_b ?? 222.4}B</strong> — dropping investigator density <strong>57%</strong> to
                      <strong>${dhcsAi.investigators_per_1b_medi_cal_2026 ?? 0.73}/$1B</strong> and leaving
                      <strong>${Number(dhcsAi.uninvestigated_top_decile_providers || 26000).toLocaleString('en-US')}</strong> top-risk providers
                      (<strong>$${dhcsAi.uninvestigated_top_decile_billing_fy2425_usd_b ?? 12}B</strong> FY24–25 billing) uninvestigated.
                    </p>
                    ${safeHttpUrl(dhcsAi.source_url) ? `<a href="${escapeHtml(dhcsAi.source_url)}" target="_blank" rel="noopener noreferrer" class="btn-link-chip">CSA Report 2025-605 ↗</a>` : ''}
                  </div>

                  <div class="roi-metric-card tone-cobalt">
                    <div class="roi-metric-top">
                      <span class="badge tone-cobalt">California State Auditor (Org 8855)</span>
                      <span class="mono roi-big-val">$${Number(csaOrg.fy2526_enacted_usd_m || 28.14).toFixed(2)}M (${csaOrg.share_of_320b_state_budget_pct ?? 0.0088}%)</span>
                    </div>
                    <p>
                      California's premier independent watchdog operates on <strong>$${Number(csaOrg.fy2526_enacted_usd_m || 28.14).toFixed(2)}M</strong>
                      — just <strong>${csaOrg.share_of_320b_state_budget_pct ?? 0.0088}%</strong> of the $320B+ state budget — despite documenting
                      <strong>$${csaOrg.documented_monetary_value_2020_special_report_usd_b ?? 4.9}B</strong> in monetary value and potential savings.
                    </p>
                    ${safeHttpUrl(csaOrg.source_url) ? `<a href="${escapeHtml(csaOrg.source_url)}" target="_blank" rel="noopener noreferrer" class="btn-link-chip">CA Enacted Budget Schedules ↗</a>` : ''}
                  </div>

                  <div class="roi-metric-card tone-ochre">
                    <div class="roi-metric-top">
                      <span class="badge tone-ochre">Local Oversight Example · SANDAG OIPA</span>
                      <span class="mono roi-big-val">${sandagOipa.open_unresolved ?? 112} / ${sandagOipa.total_recs_issued_since_fy2223 ?? 229} Open (${sandagOipa.fy2526_open_rec_closure_rate_pct ?? 26}% Closure)</span>
                    </div>
                    <p>
                      Even dedicated local independent auditors face follow-through stalls: SANDAG OIPA tracks <strong>${sandagOipa.open_unresolved ?? 112}</strong> unresolved corrective actions out of <strong>${sandagOipa.total_recs_issued_since_fy2223 ?? 229}</strong> issued since FY22–23.
                    </p>
                  </div>
                </div>
              </article>
            </div>

            <!-- 8 Active State High-Risk Designations (up to 19 Years) -->
            <div class="editorial-panel" style="margin-top:1rem">
              <div class="oversight-block-header" style="margin-bottom:0.75rem">
                <h4 style="margin:0;font-family:var(--font-serif);font-size:1.1rem">Active State High-Risk Tenure (${highRisk.total_active_designations ?? 8} Programs · ${highRisk.designations_over_5_years ?? 5} Listed ≥5 Years)</h4>
                <span class="mono-meta">Longest tenure: ${highRisk.longest_tenure_years ?? 19} years (since 2007)</span>
              </div>
              <div class="high-risk-tenure-list">
                ${(highRisk.designations || []).map((hr) => {
                  const pct = Math.max(6, Math.round((Number(hr.years_on_high_risk_list) / Number(highRisk.longest_tenure_years || 19)) * 100));
                  const barTone = hr.years_on_high_risk_list >= 13 ? 'var(--tone-crimson)' : hr.years_on_high_risk_list >= 5 ? 'var(--tone-amber)' : 'var(--tone-cobalt)';
                  return `
                    <div class="high-risk-tenure-item">
                      <div class="backlog-bar-head">
                        <span><strong>${escapeHtml(hr.risk_area)}</strong> <span class="mono-meta">· ${escapeHtml(hr.agency)}</span></span>
                        <span class="mono" style="font-weight:600;white-space:nowrap">${hr.years_on_high_risk_list} ${hr.years_on_high_risk_list === 1 ? 'yr' : 'yrs'} (since ${hr.first_designated_year})</span>
                      </div>
                      <div class="revenue-track" aria-hidden="true">
                        <div class="revenue-fill" style="width:${pct}%;background:${barTone}"></div>
                      </div>
                      <p class="mono-meta" style="margin-top:0.25rem">${escapeHtml(hr.documented_exposure)}</p>
                    </div>
                  `;
                }).join('')}
              </div>
            </div>
          </section>
        </div>
      </div>

      <!-- =============================================================== -->
      <!-- TAB 3: PUBLIC PAYROLL OVERTIME OUTLIERS (14)                    -->
      <!-- =============================================================== -->
      <div role="tabpanel" id="fpanel-overtime" aria-labelledby="ftab-overtime" hidden="until-found">
        <div class="tab-panel-body">
          <div class="framing-banner tone-cobalt">
            <strong>Structural Budget &amp; Staffing Finding — Zero Allegation of Individual Employee Misconduct:</strong>
            High lawful overtime earnings in Transparent California 2024–2025 public payroll records reflect chronic vacancy rates,
            mandatory shift holdovers, collective bargaining schedules (e.g., 24-hour fire station platoons including sleep/standby hours),
            and benefit-load budget incentives — <em>not</em> employee fraud.
          </div>

          <div class="highlights-strip">
            <div class="highlight-box">
              <div class="highlight-box-val">${escapeHtml(formatUsdCompact(otStats.max_overtime_usd))}</div>
              <div class="highlight-box-label">Peak Individual Annual OT (2025)</div>
              <p class="highlight-box-note">${escapeHtml(otStats.max_overtime_employee || 'LAFD Fire Battalion Chief')} — $653,485 OT ($968K total comp; 2.34× base).</p>
            </div>
            <div class="highlight-box">
              <div class="highlight-box-val">${Number(otStats.max_overtime_multiple || 2.8).toFixed(2)}×</div>
              <div class="highlight-box-label">Peak OT-to-Base Multiple</div>
              <p class="highlight-box-note">${escapeHtml(otStats.max_overtime_multiple_employee || 'SF Sheriff Senior Deputy')}; median ${Number(otStats.median_overtime_to_base_multiple_all_14 || 2.32).toFixed(2)}× across all 14 verified outliers.</p>
            </div>
            <div class="highlight-box">
              <div class="highlight-box-val">${Number(otStats.statewide_benchmarks?.state_employees_over_100k_ot_2025 || 1700).toLocaleString('en-US')}+</div>
              <div class="highlight-box-label">State Staff &gt;$100K Overtime (2025)</div>
              <p class="highlight-box-note">${otStats.statewide_benchmarks?.state_depts_over_100m_ot_2025 ?? 5} state departments exceeded $100M/yr OT; ${otStats.statewide_benchmarks?.state_civil_servants_over_600k_total_comp_2025 ?? 250}+ civil servants topped $600K total comp.</p>
            </div>
            <div class="highlight-box">
              <div class="highlight-box-val">1.76× vs. 1.50×</div>
              <div class="highlight-box-label">LAO 4920 Vacancy-Overtime Wedge</div>
              <p class="highlight-box-note">${Number(otStats.statewide_benchmarks?.chp_salary_driven_benefits_pct_of_base_lao_4920 || 76).toFixed(0)}% salary-driven benefit add-on makes short-term 1.50× OT cheaper than hiring a new FTE.</p>
            </div>
          </div>

          <div class="viz-frame" style="margin-bottom:1.5rem">
            <div class="viz-frame-header">
              <div>
                <h3 class="viz-title">14 Verified California Public Payroll Overtime Outliers (2024–2025)</h3>
                <p class="viz-subtitle">Stacked base salary (cobalt) plus lawful overtime pay (amber), sorted by overtime dollars. Hover or focus any bar for MOU/schedule context and Transparent California source.</p>
              </div>
            </div>
            <div id="forensic-chart-overtime" class="chart-stage"></div>
          </div>

          <!-- Balanced LAO Report 4920 Structural Vacancy-Trap Panel -->
          <section class="editorial-panel vacancy-trap-panel" aria-labelledby="lao-vacancy-heading">
            <div class="oversight-block-header" style="margin-bottom:0.65rem">
              <div>
                <span class="badge tone-cobalt"><span class="badge-dot" aria-hidden="true"></span>LAO Report 4920 · Structural Economics</span>
                <h3 id="lao-vacancy-heading" class="oversight-block-title" style="margin-top:0.35rem">Why California Agencies Rely on $400K–$653K Overtime: The 76% Benefit-Load "Vacancy-Overtime Trap"</h3>
              </div>
              <a href="https://lao.ca.gov/Publications/Report/4920" target="_blank" rel="noopener noreferrer" class="btn-link-chip">LAO Report 4920 ↗</a>
            </div>
            <p style="margin:0 0 0.75rem;font-size:var(--text-sm);color:var(--ink-secondary);line-height:1.6">
              ${escapeHtml(pi.methodology_and_ethics_disclaimer?.overtime_ethics_and_structural_caveats || '')}
            </p>
            <div class="vacancy-compare-strip">
              <div class="vacancy-box">
                <span class="dossier-fact-label">Hiring 1 New Safety FTE (LAO 4920)</span>
                <span class="mono vacancy-num">1.76× base</span>
                <span class="mono-meta">1.00× base salary + 76% pension, OPEB &amp; health benefit load</span>
              </div>
              <div class="vacancy-box">
                <span class="dossier-fact-label">Paying Non-Pensionable Overtime</span>
                <span class="mono vacancy-num" style="color:var(--tone-amber)">1.50× base</span>
                <span class="mono-meta">Cheaper in current-year budget outlays (PEPRA AB 340 excludes OT from pensions for post-2013 hires)</span>
              </div>
              <div class="vacancy-box">
                <span class="dossier-fact-label">Unintended Operational Cost</span>
                <span class="mono vacancy-num" style="color:var(--tone-crimson)">Fatigue &amp; Attrition</span>
                <span class="mono-meta">Chronic 16–24 hr backfills drive burnout, sick-leave spikes &amp; transit/public-safety fatigue incidents</span>
              </div>
            </div>
          </section>

          <!-- 7 Agency Overtime Benchmarks Strip -->
          <section class="forensic-subblock" aria-labelledby="ot-benchmarks-heading">
            <div class="oversight-block-header">
              <div>
                <h3 id="ot-benchmarks-heading" class="oversight-block-title">Seven Major California Agency Overtime Benchmarks (${otBenchmarks.length} Jurisdictions)</h3>
                <p class="mono-meta" style="margin-top:0.2rem">Aggregate departmental overtime spend across state, county, and municipal public safety and transit budgets.</p>
              </div>
            </div>
            <div class="overtime-benchmarks-grid">
              ${otBenchmarks.map((b) => {
                const srcUrl = safeHttpUrl(b.source_url);
                return `
                  <article class="ot-benchmark-card">
                    <div class="ot-bench-top">
                      <span class="badge badge-neutral">${escapeHtml(b.jurisdiction)}</span>
                      <span class="mono ot-bench-val">${escapeHtml(fmtUsdM(b.annual_overtime_usd_m))}/yr</span>
                    </div>
                    <h4 class="ot-bench-agency">${escapeHtml(b.agency)}</h4>
                    <p class="ot-bench-context"><strong>Budget Context:</strong> ${escapeHtml(b.payroll_or_budget_context)}</p>
                    <p class="ot-bench-metric">${escapeHtml(b.key_metric)}</p>
                    ${srcUrl ? `<div style="margin-top:auto;padding-top:0.5rem"><a href="${escapeHtml(srcUrl)}" target="_blank" rel="noopener noreferrer" class="btn-link-chip">Primary Source ↗</a></div>` : ''}
                  </article>
                `;
              }).join('')}
            </div>
          </section>
        </div>
      </div>

      <!-- =============================================================== -->
      <!-- TAB 4: POLITICAL LEVERAGE, FORM 803 BLIND SPOT & REPEAT ACTORS  -->
      <!-- =============================================================== -->
      <div role="tabpanel" id="fpanel-nexus" aria-labelledby="ftab-nexus" hidden="until-found">
        <div class="tab-panel-body">
          <div class="framing-banner tone-teal">
            <strong>Strict First Amendment &amp; Non-Partisan Standard:</strong>
            Lawful lobbying, ballot measure campaigns, and FPPC Form 803 behested payments are constitutionally protected or statutorily permitted —
            <em>not</em> fraud, bribery, or proven quid pro quo. Repeat-actor flags below strictly inventory verifiable public records across 4 objective dimensions (NO subjective "corruption score").
          </div>

          <div class="viz-frame" style="margin-bottom:1.5rem">
            <div class="viz-frame-header">
              <div>
                <h3 class="viz-title">Public-Budget &amp; Ratepayer Stakes vs. Lawful Political Spend (${leverageArenas.length} Arenas · 636.4:1 Median)</h3>
                <p class="viz-subtitle">Logarithmic comparison showing structural scale asymmetry between First Amendment advocacy budgets and multi-billion-dollar California public stakes. Hover or focus any bar for full context.</p>
              </div>
              <span class="badge tone-teal">Legal First Amendment Activity · Not Fraud</span>
            </div>
            <div id="forensic-chart-leverage" class="chart-stage"></div>
          </div>

          <!-- FPPC Form 803 Disclosure Blind Spot Panel -->
          <section class="forensic-subblock fppc-blindspot-panel" aria-labelledby="fppc-803-heading">
            <div class="oversight-block-header">
              <div>
                <span class="badge tone-teal"><span class="badge-dot" aria-hidden="true"></span>FPPC Nov 8, 2024 Staff Memo · Statutory Disclosure Gap</span>
                <h3 id="fppc-803-heading" class="oversight-block-title" style="margin-top:0.35rem">The FPPC Form 803 Disclosure Blind Spot: 0.89% Active-Proceeding Flag vs. 100% State Nexus</h3>
              </div>
              ${safeHttpUrl(fppcAudit.source_url) ? `<a href="${escapeHtml(fppcAudit.source_url)}" target="_blank" rel="noopener noreferrer" class="btn-link-chip">FPPC Nov 2024 Staff Memo PDF ↗</a>` : ''}
            </div>

            <div class="highlights-strip" style="margin-bottom:1rem">
              <div class="highlight-box">
                <div class="highlight-box-val">${Number(fppcAudit.active_proceeding_disclosure_rate_pct || 0.89).toFixed(2)}%</div>
                <div class="highlight-box-label">FPPC Active-Proceeding Disclosure Rate</div>
                <p class="highlight-box-note">Only <strong>${fppcAudit.filings_disclosing_active_proceeding ?? 18} of ${Number(fppcAudit.total_state_form803_filings || 2029).toLocaleString('en-US')}</strong> state Form 803 filings (${escapeHtml(formatUsdCompact(fppcAudit.total_state_behested_usd))}) flagged an active proceeding.</p>
              </div>
              <div class="highlight-box">
                <div class="highlight-box-val">${escapeHtml(behestedMetrics.combined_verified_form803_display || '$107.78M')}</div>
                <div class="highlight-box-label">${behestedMetrics.verified_donor_records_count ?? 14} Verified Form 803 Donors</div>
                <p class="highlight-box-note">Combined verified Form 803 behested payments cross-matched against state contracts, regulation &amp; CAL-ACCESS lobbying.</p>
              </div>
              <div class="highlight-box">
                <div class="highlight-box-val">${behestedMetrics.donors_with_any_documented_state_nexus ?? 14} of ${behestedMetrics.verified_donor_records_count ?? 14} (100%)</div>
                <div class="highlight-box-label">Held Simultaneous State Nexus</div>
                <p class="highlight-box-note">${behestedMetrics.donors_with_active_state_contracts_or_funding ?? 13} held active state contracts/funding &amp; ${behestedMetrics.donors_with_active_sacramento_lobbying ?? 13} ran active Sacramento lobbying — yet only ${behestedMetrics.donors_with_fppc_proceeding_flag_disclosed ?? 2} triggered FPPC's proceeding flag.</p>
              </div>
            </div>

            <p class="fppc-takeaway-copy">${escapeHtml(fppcAudit.key_takeaway || '')}</p>

            <!-- 14 Verified Form 803 Behested Donors Table -->
            <div class="table-wrapper forensic-table-wrap" tabindex="0" role="region" aria-labelledby="behested-table-caption">
              <table class="forensic-table forensic-behested-table">
                <caption id="behested-table-caption">
                  14 Verified California FPPC Form 803 Behested Donors ($107.78M Combined) Cross-Matched With Simultaneous State Contracts, Regulation, and Lobbying
                </caption>
                <thead>
                  <tr>
                    <th scope="col">Donor &amp; Sector</th>
                    <th scope="col">Verified Form 803</th>
                    <th scope="col">Official(s) &amp; Recipients</th>
                    <th scope="col">Simultaneous State Nexus (Legal Activity)</th>
                  </tr>
                </thead>
                <tbody>
                  ${behestedRecords.map((rec) => {
                    const nx = rec.simultaneous_state_nexus || {};
                    const linkedEnt = rec.linked_entity_id ? entitiesById.get(rec.linked_entity_id) : null;
                    const firstSrc = Array.isArray(rec.sources) ? rec.sources.find((s) => safeHttpUrl(s.url)) : null;
                    const officials = (rec.soliciting_officials || []).map((o) => `${o.name} (${o.party})`).join(', ');
                    return `
                      <tr>
                        <th scope="row">
                          <div class="vendor-row-head">
                            <span class="vendor-name">${escapeHtml(rec.donor)}</span>
                            <span class="vendor-sector">${escapeHtml(rec.sector)} · ${escapeHtml(rec.years)}</span>
                            <div class="dossier-crosslinks" style="margin-top:0.4rem">
                              ${linkedEnt ? `<button type="button" class="btn-link-chip" data-open-entity="${escapeHtml(linkedEnt.id)}">Entity Profile →</button>` : ''}
                              ${firstSrc ? `<a href="${escapeHtml(firstSrc.url)}" target="_blank" rel="noopener noreferrer" class="btn-link-chip">Source ↗</a>` : ''}
                            </div>
                          </div>
                        </th>
                        <td>
                          <p class="mono" style="margin:0;font-weight:600;color:var(--ink)">${escapeHtml(formatUsdCompact(rec.verified_form803_amount_usd))}</p>
                          <p class="mono-meta" style="margin:0.2rem 0 0">${escapeHtml(rec.verified_form803_display)}</p>
                        </td>
                        <td>
                          <p class="vendor-cell-copy"><strong>Official(s):</strong> ${escapeHtml(officials || '—')}</p>
                          <p class="mono-meta" style="margin:0.25rem 0 0">${escapeHtml((rec.recipient_nonprofits || []).join(' · '))}</p>
                        </td>
                        <td>
                          <div class="nexus-flags-row">
                            ${nx.active_state_contracts ? '<span class="flag-pill is-true">State Contracts</span>' : ''}
                            ${nx.medi_cal_mco_capitation ? '<span class="flag-pill is-true">Medi-Cal MCO</span>' : ''}
                            ${nx.cpuc_rate_jurisdiction ? '<span class="flag-pill is-true">CPUC Rates</span>' : ''}
                            ${nx.active_sacramento_lobbying ? '<span class="flag-pill is-true">Lobbying</span>' : ''}
                            <span class="flag-pill ${nx.fppc_active_proceeding_disclosed ? 'is-accent' : 'is-false'}">
                              ${nx.fppc_active_proceeding_disclosed ? 'FPPC Proceeding Flagged' : 'No FPPC Proceeding Flag'}
                            </span>
                          </div>
                          <p class="vendor-cell-copy" style="margin-top:0.35rem">${escapeHtml(nx.nexus_summary || '')}</p>
                        </td>
                      </tr>
                    `;
                  }).join('')}
                </tbody>
              </table>
            </div>

            <!-- Bipartisan Benchmarks Panel -->
            <div class="bipartisan-panel">
              <h4 class="bipartisan-heading">Bipartisan Form 803 Context — Across Governors &amp; Legislators of Both Parties</h4>
              <p class="mono-meta" style="margin:0 0 0.75rem">${escapeHtml(bipartisan.summary || '')}</p>
              <div class="bipartisan-grid">
                <div class="editorial-panel">
                  <h3>Republican &amp; Bipartisan Benchmarks</h3>
                  <ul class="editorial-list">
                    ${(bipartisan.republican_and_bipartisan_benchmarks || []).map((bm) => `
                      <li>
                        <strong>${escapeHtml(bm.official)}</strong>
                        ${bm.verified_amount_usd ? ` (<span class="mono">${escapeHtml(formatUsdCompact(bm.verified_amount_usd))}</span>)` : ''}:
                        ${escapeHtml(bm.details)}
                        ${safeHttpUrl(bm.source_url) ? ` <a href="${escapeHtml(bm.source_url)}" target="_blank" rel="noopener noreferrer" class="inline-source-link">Source ↗</a>` : ''}
                      </li>
                    `).join('')}
                  </ul>
                </div>
                <div class="editorial-panel">
                  <h3>Democratic, Utility &amp; Bright-Line Criminal Contrasts</h3>
                  <ul class="editorial-list">
                    ${(bipartisan.additional_utility_and_democratic_benchmarks || []).map((bm) => `
                      <li>
                        <strong>${escapeHtml(bm.official)}</strong>:
                        ${escapeHtml(bm.details)}
                        ${safeHttpUrl(bm.source_url) ? ` <a href="${escapeHtml(bm.source_url)}" target="_blank" rel="noopener noreferrer" class="inline-source-link">Source ↗</a>` : ''}
                      </li>
                    `).join('')}
                  </ul>
                </div>
              </div>
            </div>
          </section>

          <!-- 16 Multi-Domain Repeat Actors Matrix -->
          <section class="forensic-subblock" aria-labelledby="repeat-actors-heading">
            <div class="oversight-block-header">
              <div>
                <h3 id="repeat-actors-heading" class="oversight-block-title">Multi-Domain Repeat Actors Matrix (${mdSummary.total_cross_joined_actors ?? mdActors.length} Organizations)</h3>
                <p class="mono-meta" style="margin-top:0.2rem">
                  <strong>${mdSummary.actors_across_all_4_dimensions ?? 7}</strong> organizations span all 4 factual dimensions; <strong>${mdSummary.actors_across_3_dimensions ?? 9}</strong> span 3 dimensions.
                  ${escapeHtml(mdSummary.no_corruption_score_note || '')}
                </p>
              </div>
              <span class="badge tone-slate">Objective Public-Record Flags · No Corruption Score</span>
            </div>

            <div class="pill-row" role="group" aria-label="Filter repeat actors by dimension count" id="forensic-actor-pills">
              <button type="button" class="pill-btn is-active" data-actor-filter="all" aria-pressed="true">All ${mdActors.length} Repeat Actors</button>
              <button type="button" class="pill-btn" data-actor-filter="4" aria-pressed="false">4 of 4 Dimensions (${mdSummary.actors_across_all_4_dimensions ?? 7})</button>
              <button type="button" class="pill-btn" data-actor-filter="3" aria-pressed="false">3 of 4 Dimensions (${mdSummary.actors_across_3_dimensions ?? 9})</button>
            </div>

            <div class="table-wrapper forensic-table-wrap" tabindex="0" role="region" aria-labelledby="repeat-actors-caption">
              <table class="forensic-table forensic-actors-table">
                <caption id="repeat-actors-caption">
                  16 Recurring California Organizations Cross-Joined Across 4 Objective Public-Record Dimensions (Public Contracts, Audit Findings, Civil/Regulatory Settlements, Legal Lobbying/PAC/803)
                </caption>
                <thead>
                  <tr>
                    <th scope="col">Organization &amp; Linked Dossiers</th>
                    <th scope="col">Public Contracts</th>
                    <th scope="col">Audit Findings</th>
                    <th scope="col">Civil / Reg Settlements</th>
                    <th scope="col">Legal Lobbying / PAC / 803</th>
                  </tr>
                </thead>
                <tbody id="forensic-actors-tbody"></tbody>
              </table>
            </div>
          </section>
        </div>
      </div>

      <!-- =============================================================== -->
      <!-- TAB 5: 26-YEAR TRENDS & LOCAL HIGH-RISK WATCHLIST               -->
      <!-- =============================================================== -->
      <div role="tabpanel" id="fpanel-longitudinal" aria-labelledby="ftab-longitudinal" hidden="until-found">
        <div class="tab-panel-body">
          <div class="framing-banner tone-cobalt">
            <strong>26-Year Longitudinal Synthesis (FY 2000–01 → FY 2026–27) &amp; Non-Partisan Local Watchlist:</strong>
            ${escapeHtml(longDisclaimer.ethics_and_non_partisan_notice || 'Spans Democratic and Republican administrations plus nonpartisan local districts. A CSA Local High-Risk designation identifies fiscal distress or internal-control gaps—not criminal fraud unless separately established by court or SEC/DOJ enforcement.')}
          </div>

          <div class="highlights-strip">
            <div class="highlight-box">
              <div class="highlight-box-val">+${Number(histMetrics.gf_26yr_growth_pct ?? 222.0).toFixed(1)}% GF</div>
              <div class="highlight-box-label">27-FY General Fund Expansion</div>
              <p class="highlight-box-note">$${Number(histMetrics.gf_fy2000_01_billions ?? 78.1).toFixed(1)}B (FY 00–01) → $${Number(histMetrics.gf_fy2026_27_billions ?? 251.5).toFixed(1)}B (FY 26–27; ${Number(histMetrics.gf_26yr_cagr_pct ?? 4.6).toFixed(1)}% CAGR). All Funds +${Number(histMetrics.all_funds_26yr_growth_pct ?? 291.4).toFixed(1)}% to $${Number(histMetrics.all_funds_fy2026_27_billions ?? 538.9).toFixed(1)}B.</p>
            </div>
            <div class="highlight-box">
              <div class="highlight-box-val">${Number(histMetrics.yoy_gf_volatility_stdev_pct ?? 11.46).toFixed(2)}% YoY SD</div>
              <div class="highlight-box-label">Boom-Bust Volatility &amp; Lag</div>
              <p class="highlight-box-note">Swung from ${Number(histMetrics.largest_single_yr_gf_drop?.yoy_pct ?? -11.75).toFixed(1)}% (FY ${escapeHtml(histMetrics.largest_single_yr_gf_drop?.fiscal_year || '2008-09')}) to +${Number(histMetrics.largest_single_yr_gf_jump?.yoy_pct ?? 46.68).toFixed(1)}% (FY ${escapeHtml(histMetrics.largest_single_yr_gf_jump?.fiscal_year || '2021-22')}); every windfall preceded peak audits by 1–3 yrs.</p>
            </div>
            <div class="highlight-box">
              <div class="highlight-box-val">6 Playbooks · ${playbooks.total_cases_classified ?? 58} Cases</div>
              <div class="highlight-box-label">Recurring Structural Archetypes</div>
              <p class="highlight-box-note">Weak Pre-Payment Controls (15 cases, 25.9%) and Local Governance Capture (12 cases, 20.7%) lead across all three historical eras.</p>
            </div>
            <div class="highlight-box">
              <div class="highlight-box-val">${removedCount} Removed · ${retainedCount} Retained</div>
              <div class="highlight-box-label">CSA Local High-Risk Divergence</div>
              <p class="highlight-box-note">60% of audited CSA High-Risk cities (6 of 10) remediated and exited; 4 cities remain High-Risk alongside 4 profiled enclaves &amp; special districts.</p>
            </div>
          </div>

          <div class="viz-frame" style="margin-bottom:1.5rem">
            <div class="viz-frame-header">
              <div>
                <h3 class="viz-title">27-Year California Budget Trajectory &amp; Boom-Bust Oversight Lag (FY 2000–01 to FY 2026–27)</h3>
                <p class="viz-subtitle">DOF Chart A/B actuals bridged to enacted FY 2026–27 All Funds ($538.9B) and General Fund ($251.5B), highlighting three boom-bust cycles and subsequent audit waves.</p>
              </div>
              <span class="badge tone-cobalt">27 Fiscal Years · DOF / LAO</span>
            </div>
            <div id="forensic-chart-27yr-budget" class="chart-stage"></div>
          </div>

          <div class="viz-frame" style="margin-bottom:1.5rem">
            <div class="viz-frame-header">
              <div>
                <h3 class="viz-title">Six Repeat-Failure Playbooks Across 26 Years of Audited Cases (${playbooks.total_cases_classified ?? 58} Classified Cases)</h3>
                <p class="viz-subtitle">Structural failure archetypes segmented by historical era (2000–2009, 2010–2017, 2018–2026) without summing incompatible dollar buckets.</p>
              </div>
              <span class="badge tone-amber">Bipartisan Structural Patterns</span>
            </div>
            <div id="forensic-chart-playbooks" class="chart-stage"></div>
          </div>

          <!-- California State Auditor Local High-Risk & Under-Reported Special-District Watchlist (12 Entities) -->
          <section class="forensic-subblock" aria-labelledby="local-watchlist-heading">
            <div class="oversight-block-header">
              <div>
                <h3 id="local-watchlist-heading" class="oversight-block-title">California State Auditor Local High-Risk &amp; Under-Reported Special-District Watchlist (${watchlistEntities.length} Entities)</h3>
                <p class="mono-meta" style="margin-top:0.2rem">
                  ${escapeHtml(longDisclaimer.non_additive_and_cross_reference_note || 'Three watchlist entities cross-link directly to full dossiers in cases[] without double-counting.')}
                </p>
              </div>
              <span class="badge tone-cobalt">CSA 2024-801 · CSA 2025-801 · FCMAT · SEC</span>
            </div>

            <div class="filter-bar watchlist-filter-bar">
              <div>
                <span class="filter-label-text" id="watchlist-status-label">Watchlist Status</span>
                <div class="pill-row" role="group" aria-labelledby="watchlist-status-label" id="watchlist-status-pills" style="margin:0.3rem 0 0">
                  <button type="button" class="pill-btn is-active" data-wl-filter="all" aria-pressed="true">All ${watchlistEntities.length}</button>
                  <button type="button" class="pill-btn" data-wl-filter="retained" aria-pressed="false">High-Risk Retained (${retainedCount})</button>
                  <button type="button" class="pill-btn" data-wl-filter="removed" aria-pressed="false">High-Risk Removed (${removedCount})</button>
                  <button type="button" class="pill-btn" data-wl-filter="enforcement" aria-pressed="false">Enforcement / Reorganized (${enforcementCount})</button>
                </div>
              </div>
              <div class="filter-field filter-field-grow">
                <label for="watchlist-search-input">Search city, district, county, report ID, or finding</label>
                <input type="search" id="watchlist-search-input" placeholder="e.g., Compton, Lindsay, Beaumont, Vernon, Central Basin, 2025-801…">
              </div>
            </div>

            <p class="mono-meta" id="watchlist-count-status" role="status" style="margin-bottom:0.85rem"></p>

            <div class="table-wrapper forensic-table-wrap" tabindex="0" role="region" aria-labelledby="local-watchlist-caption">
              <table class="forensic-table forensic-watchlist-table">
                <caption id="local-watchlist-caption">
                  California State Auditor Local High-Risk Cities &amp; Under-Reported Special Districts / Industrial Enclaves (12 Entities)
                </caption>
                <thead>
                  <tr>
                    <th scope="col">Entity &amp; County</th>
                    <th scope="col">Status</th>
                    <th scope="col">Key Report ID</th>
                    <th scope="col">Audit Finding &amp; Remediation</th>
                    <th scope="col">Primary Source &amp; Dossier</th>
                  </tr>
                </thead>
                <tbody id="forensic-watchlist-tbody"></tbody>
              </table>
            </div>
          </section>
        </div>
      </div>

      <!-- =============================================================== -->
      <!-- TAB 6: HIDDEN BLIND SPOTS (CABs, 5-WAVE HEALTHCARE & $92B SDs)  -->
      <!-- =============================================================== -->
      <div role="tabpanel" id="fpanel-blindspots" aria-labelledby="ftab-blindspots" hidden="until-found">
        <div class="tab-panel-body">
          <div class="framing-banner tone-cobalt">
            <strong>Structural Blind Spots — Strict Separation of Lawful Debt, Private-Insurer Fraud &amp; Public-Program Losses:</strong>
            ${escapeHtml(hbDisclaimer.non_additive_and_scope_note || 'School CAB repayment totals ($1.405B) represent lawful voter-authorized multi-decade debt prior to AB 182 (2013), not stolen funds. Workers’ compensation lien-mill fraud primarily affected private/employer insurers and is separated from state General Fund losses.')}
            ${hbDisclaimer.ethics_and_non_partisan_notice ? ` ${escapeHtml(hbDisclaimer.ethics_and_non_partisan_notice)}` : ''}
          </div>

          <div class="highlights-strip">
            <div class="highlight-box">
              <div class="highlight-box-val">${Number(cabSummary.weighted_avg_multiple ?? 9.59).toFixed(2)}× Weighted</div>
              <div class="highlight-box-label">8 Pre-AB 182 School CABs</div>
              <p class="highlight-box-note">${escapeHtml(formatUsdCompact(cabSummary.total_principal_usd))} principal → ${escapeHtml(formatUsdCompact(cabSummary.total_repayment_usd))} repayment (${Number(cabSummary.interest_share_of_repayment_pct ?? 89.6).toFixed(1)}% interest; +${escapeHtml(formatUsdCompact(cabSummary.total_excess_above_ab182_4to1_cap_usd))} above AB 182 4:1 cap).</p>
            </div>
            <div class="highlight-box">
              <div class="highlight-box-val">${hcWaves.length} Waves (2006–26)</div>
              <div class="highlight-box-label">Healthcare Fraud Migration</div>
              <p class="highlight-box-note">Sequential "whack-a-mole" migration from ADHC → Drug Medi-Cal → Workers' Comp Liens → LA Hospice → NEMT/Medi-Cal Rx.</p>
            </div>
            <div class="highlight-box">
              <div class="highlight-box-val">${Number(dhcsDilution.uninvestigated_top_decile_share_pct ?? 92.9).toFixed(1)}% Uninvestigated</div>
              <div class="highlight-box-label">DHCS Staffing Dilution (CSA 2025-605)</div>
              <p class="highlight-box-note">${Number(dhcsDilution.top_decile_risk_providers_uninvestigated ?? 26000).toLocaleString('en-US')} of ${Number(dhcsDilution.top_decile_risk_providers_flagged ?? 28000).toLocaleString('en-US')} top-risk providers (${escapeHtml(formatUsdCompact(dhcsDilution.uninvestigated_providers_fy2024_25_billing_floor_usd))}+ FY24–25 billing) uninvestigated.</p>
            </div>
            <div class="highlight-box">
              <div class="highlight-box-val">${escapeHtml(formatUsdCompact(sdScale.sco_fy2023_total_expenditures_usd))}/yr · &lt;0.5%</div>
              <div class="highlight-box-label">Special Districts Oversight Gap</div>
              <p class="highlight-box-note">${Number(sdScale.sco_reporting_entities_incl_jpas_nonprofits ?? 4800).toLocaleString('en-US')}+ SCO reporting entities (${escapeHtml(formatUsdCompact(sdScale.sco_fy2022_total_revenues_usd))} FY22 rev; +${Number(sdScale.sco_expenditures_fy22_to_fy23_growth_pct ?? 9.73).toFixed(1)}% FY23 exp) vs. &lt;0.5% annual CSA audit rate.</p>
            </div>
          </div>

          <!-- 1. School CABs Chart + Small-District Charter Authorizer Outliers -->
          <div class="viz-frame" style="margin-bottom:1.25rem">
            <div class="viz-frame-header">
              <div>
                <h3 class="viz-title">Pre-AB 182 California School District Capital Appreciation Bonds (${cabDistricts.length} Verified Districts)</h3>
                <p class="viz-subtitle">Compounding repayment multiples compared against California's 4.0× AB 182 statutory cap (enacted 2013). Hover or focus any district for interest cost, term years, and excess above cap.</p>
              </div>
              <span class="badge tone-crimson">Lawful Pre-AB 182 Debt · 8 of 8 Exceed 4:1 Cap</span>
            </div>
            <div id="forensic-chart-cab" class="chart-stage"></div>
          </div>

          <section class="forensic-subblock" aria-labelledby="charter-outliers-heading">
            <div class="oversight-block-header">
              <div>
                <h3 id="charter-outliers-heading" class="oversight-block-title">Small-District Charter Authorizer Outliers (${charterOutliers.length} Documented Districts · CSA 2016-141)</h3>
                <p class="mono-meta" style="margin-top:0.2rem">Tiny rural districts authorizing thousands of out-of-district nonclassroom-based charter pupils (${Number(charterBlindSpot.statewide_charter_context?.out_of_district_charter_schools_csa_2016_141 ?? 165)} out-of-district charters across ${Number(charterBlindSpot.statewide_charter_context?.out_of_district_charter_locations_csa_2016_141 ?? 495)} locations statewide).</p>
              </div>
              ${safeHttpUrl(charterBlindSpot.legislative_source_url) ? `<a href="${escapeHtml(charterBlindSpot.legislative_source_url)}" target="_blank" rel="noopener noreferrer" class="btn-link-chip">SB 414 / AB 84 Analysis ↗</a>` : ''}
            </div>

            <div class="blindspot-outliers-grid">
              ${charterOutliers.map((co) => {
                const srcUrl = safeHttpUrl(co.source_url);
                const linkedCases = (co.linked_case_ids || []).map((id) => casesById.get(id)).filter(Boolean);
                const statText = co.charter_to_district_ratio != null
                  ? `${Number(co.charter_to_district_ratio).toFixed(1)}×`
                  : '$6.13M';
                const subEnroll = co.traditional_district_enrollment != null && co.authorized_charter_enrollment != null
                  ? `${Number(co.traditional_district_enrollment).toLocaleString('en-US')} local vs. ${Number(co.authorized_charter_enrollment).toLocaleString('en-US')} charter pupils`
                  : 'FY 2015–16 charter revenue managed';
                return `
                  <article class="ot-benchmark-card">
                    <div class="ot-bench-top">
                      <span class="badge badge-neutral">${escapeHtml(co.county)} County</span>
                      <span class="mono ot-bench-val">${escapeHtml(statText)}</span>
                    </div>
                    <h4 class="ot-bench-agency">${escapeHtml(co.district)}</h4>
                    <p class="mono-meta" style="margin:0">${escapeHtml(subEnroll)}</p>
                    <p class="ot-bench-metric">${escapeHtml(co.financial_oversight_finding)}</p>
                    <div class="dossier-crosslinks" style="margin-top:auto;padding-top:0.45rem">
                      ${linkedCases.map((c) => `<button type="button" class="btn-link-chip" data-open-case="${escapeHtml(c.id)}">Inspect Case →</button>`).join('')}
                      ${srcUrl ? `<a href="${escapeHtml(srcUrl)}" target="_blank" rel="noopener noreferrer" class="btn-link-chip">Source ↗</a>` : ''}
                    </div>
                  </article>
                `;
              }).join('')}
            </div>
            ${charterBlindSpot.legislative_reform_note ? `<p class="mono-meta" style="margin-top:0.75rem"><strong>Legislative Context:</strong> ${escapeHtml(charterBlindSpot.legislative_reform_note)}</p>` : ''}
          </section>

          <!-- 2. 5-Wave Medi-Cal & Workers' Comp "Whack-a-Mole" Fraud Migration (2006–2026) -->
          <section class="forensic-subblock" aria-labelledby="healthcare-waves-heading">
            <div class="oversight-block-header">
              <div>
                <h3 id="healthcare-waves-heading" class="oversight-block-title">5-Wave Medi-Cal &amp; Workers' Comp "Whack-a-Mole" Fraud Migration (2006–2026)</h3>
                <p class="mono-meta" style="margin-top:0.2rem">How enforcement crackdowns in one billing category repeatedly shifted organized fraud operators into adjacent low-barrier licensing regimes.</p>
              </div>
              <span class="badge tone-crimson">Public Programs Strictly Separated from Private Insurers</span>
            </div>

            <aside class="roi-metric-card tone-crimson" style="margin-bottom:1rem" aria-label="CSA Report 2025-605 DHCS staffing dilution finding">
              <div class="roi-metric-top">
                <span class="badge tone-crimson">CSA Report 2025-605 (Oct 15, 2026) · DHCS Audits &amp; Investigations</span>
                <span class="mono roi-big-val">${Number(dhcsDilution.uninvestigated_top_decile_share_pct ?? 92.9).toFixed(1)}% Uninvestigated · ${Number(dhcsDilution.investigators_per_billion_drop_pct ?? -57).toFixed(0)}% Investigator Density</span>
              </div>
              <p>
                While Medi-Cal more than doubled between 2016 and 2026, DHCS investigative staffing stayed flat
                (<strong>${dhcsDilution.dhcs_investigative_staff_2016 ?? 137} → ${dhcsDilution.dhcs_investigative_staff_2026 ?? 141}</strong>, +${Number(dhcsDilution.staff_headcount_change_pct ?? 2.9).toFixed(1)}%),
                cutting investigator density <strong>57%</strong> to <strong>${Number(dhcsDilution.investigators_per_billion_2026 ?? 0.73).toFixed(2)} per $1B</strong> —
                leaving <strong>${Number(dhcsDilution.top_decile_risk_providers_uninvestigated ?? 26000).toLocaleString('en-US')}</strong> of
                <strong>${Number(dhcsDilution.top_decile_risk_providers_flagged ?? 28000).toLocaleString('en-US')}</strong> top-risk providers
                (<strong>${escapeHtml(formatUsdCompact(dhcsDilution.uninvestigated_providers_fy2024_25_billing_floor_usd))}+</strong> FY24–25 billing) uninvestigated despite
                a documented <strong>$${Number(dhcsDilution.dhcs_reported_roi_per_dollar_spent ?? 8.6).toFixed(2)}:$1 ROI</strong> and
                <strong>${escapeHtml(formatUsdCompact(dhcsDilution.cumulative_identified_overpayments_fy2020_25_usd))}</strong> in identified FY20–25 overpayments
                (<strong>${escapeHtml(formatUsdCompact(dhcsDilution.unrecovered_overpayments_usd))}</strong> unrecovered).
              </p>
              ${safeHttpUrl(dhcsDilution.source_url) ? `<a href="${escapeHtml(dhcsDilution.source_url)}" target="_blank" rel="noopener noreferrer" class="btn-link-chip">CSA Report 2025-605 ↗</a>` : ''}
            </aside>

            <ol class="healthcare-waves-grid" aria-label="Five chronological California healthcare fraud migration waves">
              ${hcWaves.map((w) => {
                const srcUrl = safeHttpUrl(w.source_url);
                const linkedCases = (w.linked_case_ids || []).map((id) => casesById.get(id)).filter(Boolean);
                const waveTone = w.wave_number >= 4 ? 'tone-crimson' : w.wave_number === 3 ? 'tone-amber' : 'tone-ochre';
                return `
                  <li class="healthcare-wave-card ${waveTone}">
                    <div class="wave-card-head">
                      <span class="badge ${waveTone} mono">Wave ${w.wave_number} · ${escapeHtml(w.timeframe)}</span>
                      <span class="mono-meta" style="font-weight:600">${escapeHtml(w.source_label || '')}</span>
                    </div>
                    <h4 class="wave-card-title">${escapeHtml(w.sector)}</h4>
                    <p class="wave-card-scale mono">${escapeHtml(w.estimated_scale_display)}</p>
                    <p class="wave-card-body"><strong>Trigger / Blind Spot:</strong> ${escapeHtml(w.trigger_mechanism)}</p>
                    <p class="wave-card-body"><strong>Enforcement Response:</strong> ${escapeHtml(w.enforcement_response)}</p>
                    <div class="dossier-crosslinks" style="margin-top:auto;padding-top:0.5rem">
                      ${linkedCases.map((c) => `<button type="button" class="btn-link-chip" data-open-case="${escapeHtml(c.id)}">Inspect Case: ${escapeHtml(c.short_title)} →</button>`).join('')}
                      ${srcUrl ? `<a href="${escapeHtml(srcUrl)}" target="_blank" rel="noopener noreferrer" class="btn-link-chip">Source ↗</a>` : ''}
                    </div>
                  </li>
                `;
              }).join('')}
            </ol>
            ${hcBlock.ethics_and_scope_note ? `<p class="mono-meta" style="margin-top:0.75rem">${escapeHtml(hcBlock.ethics_and_scope_note)}</p>` : ''}
          </section>

          <!-- 3. $92.03B/yr California Special Districts Oversight Gap (<0.5% Annual CSA Audit Rate) -->
          <section class="forensic-subblock" aria-labelledby="special-districts-gap-heading">
            <div class="oversight-block-header">
              <div>
                <h3 id="special-districts-gap-heading" class="oversight-block-title">$92.03B/yr California Special Districts &amp; JPA Oversight Gap (&lt;0.5% Annual CSA Audit Rate)</h3>
                <p class="mono-meta" style="margin-top:0.2rem">SCO ByTheNumbers FY 2022–2023 financial filings across ${Number(sdScale.sco_reporting_entities_incl_jpas_nonprofits ?? 4800).toLocaleString('en-US')}+ special districts &amp; JPAs vs. Little Hoover Commission #239 oversight benchmarks.</p>
              </div>
              <div class="dossier-crosslinks">
                ${(sdScale.sources || []).map((s) => safeHttpUrl(s.url) ? `<a href="${escapeHtml(s.url)}" target="_blank" rel="noopener noreferrer" class="btn-link-chip">${escapeHtml(s.label.includes('SCO') || s.label.includes('Controller') ? 'SCO ByTheNumbers ↗' : 'Little Hoover #239 ↗')}</a>` : '').join('')}
              </div>
            </div>

            <div class="audit-backlog-grid" style="margin-bottom:1.15rem">
              <article class="editorial-panel">
                <h3>FY 2022–2023 Special District &amp; JPA Revenue Composition</h3>
                <p class="editorial-panel-source">FY22 Total Revenues: <strong>${escapeHtml(formatUsdCompact(sdScale.sco_fy2022_total_revenues_usd))}</strong> · FY23 Expenditures: <strong>${escapeHtml(formatUsdCompact(sdScale.sco_fy2023_total_expenditures_usd))}</strong> (+${Number(sdScale.sco_expenditures_fy22_to_fy23_growth_pct ?? 9.73).toFixed(2)}% YoY).</p>
                <div class="backlog-bars">
                  ${[
                    { label: 'Joint Powers Authorities (JPAs)', usd: sdBreakdown.joint_powers_authority_usd ?? 36731623858, pct: sdScale.sco_fy2022_jpa_share_pct ?? 40.6, color: 'var(--tone-cobalt)' },
                    { label: 'Independent Special Districts (2,071)', usd: sdBreakdown.independent_special_districts_usd ?? 28922036392, pct: sdScale.sco_fy2022_independent_share_pct ?? 31.97, color: 'var(--tone-amber)' },
                    { label: 'Dependent Special Districts', usd: sdBreakdown.dependent_special_districts_usd ?? 23906534125, pct: 26.43, color: 'var(--tone-teal)' },
                    { label: 'Nonprofit Corporations', usd: sdBreakdown.nonprofit_corporations_usd ?? 904970753, pct: 1.0, color: 'var(--tone-slate)' },
                  ].map((row) => `
                    <div class="backlog-bar-row">
                      <div class="backlog-bar-head">
                        <span class="backlog-entity">${escapeHtml(row.label)}</span>
                        <span class="mono backlog-count">${escapeHtml(formatUsdCompact(row.usd))} <span class="mono-meta">(${Number(row.pct).toFixed(1)}%)</span></span>
                      </div>
                      <div class="revenue-track" aria-hidden="true">
                        <div class="revenue-fill" style="width:${Math.max(4, Math.round(Number(row.pct)))}%;background:${row.color}"></div>
                      </div>
                    </div>
                  `).join('')}
                </div>
                <p class="mono-meta" style="margin-top:0.85rem">
                  <strong>Annual CSA Audit Rate Benchmark:</strong>
                  ${Number(sdScale.estimated_annual_csa_special_district_audit_rate_pct?.vs_2071_independent_districts ?? 0.24).toFixed(2)}% of 2,071 independent districts (${Number(sdScale.estimated_annual_csa_special_district_audit_rate_pct?.vs_3400_traditional_districts ?? 0.15).toFixed(2)}% of ~3,400 traditional districts). Most rely on self-hired CPA audits and county LAFCO reviews.
                </p>
              </article>

              <article class="editorial-panel">
                <h3>Top County Concentration &amp; Structural Risk Profile</h3>
                <p class="editorial-panel-source">Los Angeles County alone accounts for <strong>${Number(sdScale.top_county_concentration_fy2022?.los_angeles_share_pct ?? 23.18).toFixed(1)}%</strong> (${escapeHtml(formatUsdCompact(sdScale.top_county_concentration_fy2022?.los_angeles_revenues_usd))}) of statewide special-district revenues.</p>
                <div class="vacancy-compare-strip" style="margin-top:0.5rem">
                  ${[
                    { county: 'Los Angeles', usd: sdScale.top_county_concentration_fy2022?.los_angeles_revenues_usd ?? 20970000000 },
                    { county: 'San Bernardino', usd: sdScale.top_county_concentration_fy2022?.san_bernardino_revenues_usd ?? 9460000000 },
                    { county: 'Sacramento', usd: sdScale.top_county_concentration_fy2022?.sacramento_revenues_usd ?? 7610000000 },
                    { county: 'Alameda', usd: sdScale.top_county_concentration_fy2022?.alameda_revenues_usd ?? 7460000000 },
                    { county: 'San Diego', usd: sdScale.top_county_concentration_fy2022?.san_diego_revenues_usd ?? 5940000000 },
                  ].map((ct) => `
                    <div class="vacancy-box">
                      <span class="dossier-fact-label">${escapeHtml(ct.county)} County</span>
                      <span class="mono vacancy-num">${escapeHtml(formatUsdCompact(ct.usd))}</span>
                      <span class="mono-meta">FY22 special-district rev</span>
                    </div>
                  `).join('')}
                </div>
              </article>
            </div>

            <div class="blindspot-cases-grid">
              ${sdCases.map((sc) => {
                const srcUrl = safeHttpUrl(sc.source_url);
                const linkedCases = (sc.linked_case_ids || []).map((id) => casesById.get(id)).filter(Boolean);
                const linkedCorr = (sc.linked_corruption_ids || []).map((id) => corruptionById.get(id)).filter(Boolean);
                const hasCrim = linkedCorr.length > 0;
                return `
                  <article class="ot-benchmark-card" style="border-top-color:${hasCrim ? 'var(--tone-crimson)' : 'var(--tone-amber)'}">
                    <div class="ot-bench-top">
                      <span class="badge ${hasCrim ? 'tone-crimson' : 'tone-amber'}">${escapeHtml(sc.entity_type)}</span>
                      <span class="mono-meta">${escapeHtml(sc.timeframe)}</span>
                    </div>
                    <h4 class="ot-bench-agency">${escapeHtml(sc.case_label)}</h4>
                    <p class="mono" style="margin:0;font-size:0.76rem;font-weight:600;color:var(--accent)">${escapeHtml(sc.financial_scale_display)}</p>
                    <p class="ot-bench-metric">${escapeHtml(sc.mechanism)}</p>
                    <div class="dossier-crosslinks" style="margin-top:auto;padding-top:0.5rem">
                      ${linkedCases.map((c) => `<button type="button" class="btn-link-chip" data-open-case="${escapeHtml(c.id)}">Inspect Dossier →</button>`).join('')}
                      ${linkedCorr.map((cc) => `<button type="button" class="btn-link-chip" data-open-corruption="${escapeHtml(cc.id)}">${escapeHtml(cc.id)} →</button>`).join('')}
                      ${srcUrl ? `<a href="${escapeHtml(srcUrl)}" target="_blank" rel="noopener noreferrer" class="btn-link-chip">Primary Source ↗</a>` : ''}
                    </div>
                  </article>
                `;
              }).join('')}
            </div>
          </section>
        </div>
      </div>
    </div>
  `;

  // =========================================================================
  // Tab Management (Modern Web Guidance: single-row ARIA tabs + beforematch)
  // =========================================================================
  const tabsContainer = container.querySelector('#forensic-tabs');
  const tablistEl = tabsContainer.querySelector('[role="tablist"]');
  const tabButtons = [...tabsContainer.querySelectorAll('[role="tab"]')];
  const tabPanels = [...tabsContainer.querySelectorAll('[role="tabpanel"]')];
  const csvBtn = container.querySelector('#forensic-csv-btn');
  const csvStatus = container.querySelector('#forensic-csv-status');

  // Edge fade fallback when animation-timeline: scroll() is unsupported
  if (tablistEl && typeof CSS !== 'undefined' && !CSS.supports('animation-timeline', 'scroll()')) {
    const first = tablistEl.firstElementChild;
    const last = tablistEl.lastElementChild;
    if (first && last && 'IntersectionObserver' in window) {
      const obs = new IntersectionObserver(
        (entries) => {
          for (const { target, intersectionRatio } of entries) {
            tablistEl.classList.toggle(target === first ? 'more-start' : 'more-end', intersectionRatio < 1);
          }
        },
        { root: tablistEl, threshold: 1, rootMargin: '1px' }
      );
      obs.observe(first);
      obs.observe(last);
    }
  }

  function renderTab0Chart() {
    const stage = container.querySelector('#forensic-chart-990');
    if (!stage) return;
    renderNonprofit990Chart(stage, np, {
      mode: npChartMode,
      onSelectOrg: (org) => onOpenOrg990?.(org),
    });
  }

  function ensureTabChartMounted(index) {
    if (mountedTabs.has(index)) return;
    mountedTabs.add(index);

    if (index === 0) {
      renderTab0Chart();
    } else if (index === 1) {
      const stage = container.querySelector('#forensic-chart-it');
      if (stage) renderItOverrunChart(stage, pi);
    } else if (index === 2) {
      const stage = container.querySelector('#forensic-chart-overtime');
      if (stage) renderOvertimeChart(stage, pi);
    } else if (index === 3) {
      const stage = container.querySelector('#forensic-chart-leverage');
      if (stage) renderLeverageRatioChart(stage, pn);
    } else if (index === 4) {
      const budgetStage = container.querySelector('#forensic-chart-27yr-budget');
      if (budgetStage) renderLongitudinal27YrBudgetChart(budgetStage, long26);
      const playbooksStage = container.querySelector('#forensic-chart-playbooks');
      if (playbooksStage) renderFailurePlaybooksChart(playbooksStage, long26);
    } else if (index === 5) {
      const cabStage = container.querySelector('#forensic-chart-cab');
      if (cabStage) renderCabMultiplesChart(cabStage, hb);
    }
  }

  function activateTab(index, { focusTab = false, scrollToTabs = false } = {}) {
    if (index < 0 || index >= tabButtons.length) return;
    activeTabIndex = index;

    tabButtons.forEach((btn, i) => {
      const selected = i === index;
      btn.setAttribute('aria-selected', String(selected));
      btn.tabIndex = selected ? 0 : -1;
      const panel = tabPanels[i];
      if (selected) {
        panel.removeAttribute('hidden');
      } else {
        panel.hidden = 'until-found';
      }
    });

    if (csvBtn && csvTabMeta[index]) {
      csvBtn.textContent = csvTabMeta[index].label;
    }

    try {
      tabButtons[index].scrollIntoView({ block: 'nearest', inline: 'nearest', container: 'nearest' });
    } catch {
      tabButtons[index].scrollIntoView({ block: 'nearest', inline: 'nearest' });
    }

    ensureTabChartMounted(index);

    if (scrollToTabs) {
      tabsContainer.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
    if (focusTab) {
      tabButtons[index].focus();
    }
  }

  tabButtons.forEach((btn, idx) => {
    btn.addEventListener('click', () => activateTab(idx));
    btn.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowRight') {
        e.preventDefault();
        activateTab((idx + 1) % tabButtons.length, { focusTab: true });
      } else if (e.key === 'ArrowLeft') {
        e.preventDefault();
        activateTab((idx - 1 + tabButtons.length) % tabButtons.length, { focusTab: true });
      } else if (e.key === 'Home') {
        e.preventDefault();
        activateTab(0, { focusTab: true });
      } else if (e.key === 'End') {
        e.preventDefault();
        activateTab(tabButtons.length - 1, { focusTab: true });
      }
    });
  });

  // Sync tab state if native browser Find-in-Page matches inside hidden="until-found"
  tabsContainer.addEventListener('beforematch', (e) => {
    const matchedPanel = e.target.closest('[role="tabpanel"]');
    const idx = tabPanels.indexOf(matchedPanel);
    if (idx >= 0) activateTab(idx);
  });

  // Mount At-a-Glance Visual Highlights Pure-SVG Graphic Strip
  const breakthroughStageEl = container.querySelector('#forensic-chart-breakthroughs');
  if (breakthroughStageEl) {
    renderBreakthroughVisualChart(breakthroughStageEl, lab);
  }

  // Featured Original Discoveries — Scannable 3-Tier Cards + Topic Filter & Instant Search
  const featuredGridEl = container.querySelector('#forensic-featured-grid');
  const featuredDisclosureEl = container.querySelector('#forensic-featured-disclosure');
  const discoveryPillsEl = container.querySelector('#forensic-discovery-pills');
  const discoverySearchEl = container.querySelector('#forensic-discovery-search');
  const discoveryCountEl = container.querySelector('#forensic-discovery-count');
  const discoveryExpandBtn = container.querySelector('#forensic-discovery-expand-btn');

  let discoveryTopic = 'all';
  let discoveryQuery = '';
  let showAllFeatured = false;
  const FEATURED_DEFAULT_LIMIT = 6;

  // Precompute topics & search haystack once per discovery
  const indexedFeatured = featured.map((fd) => {
    const topics = classifyDiscoveryTopics(fd);
    const categoryLabel = primaryDiscoveryCategory(fd, topics);
    const searchHay = `${fd.id || ''} ${fd.kicker || ''} ${fd.stat_display || ''} ${fd.title || ''} ${fd.summary || ''} ${fd.ethics_tag || ''} ${fd.source_label || ''} ${categoryLabel}`.toLowerCase();
    return { fd, topics, categoryLabel, searchHay };
  });

  // Annotate topic filter pills with live counts
  if (discoveryPillsEl) {
    for (const btn of discoveryPillsEl.querySelectorAll('[data-discovery-topic]')) {
      const topicId = btn.dataset.discoveryTopic;
      const base = DISCOVERY_TOPICS.find((t) => t.id === topicId)?.label || btn.textContent.trim();
      const cnt =
        topicId === 'all'
          ? indexedFeatured.length
          : indexedFeatured.filter((item) => item.topics.includes(topicId)).length;
      btn.innerHTML = `<span>${escapeHtml(base)}</span><strong>${cnt}</strong>`;
      btn.style.setProperty('--share', `${100 * cnt / Math.max(1, indexedFeatured.length)}%`);
    }
  }

  function renderFeaturedDiscoveries() {
    if (!featuredGridEl) return;
    const q = discoveryQuery.trim().toLowerCase();
    const isFiltered = discoveryTopic !== 'all' || q.length > 0;
    const matching = indexedFeatured.filter((item) => {
      if (discoveryTopic !== 'all' && !item.topics.includes(discoveryTopic)) return false;
      if (q && !item.searchHay.includes(q)) return false;
      return true;
    });

    const needsToggle = matching.length > FEATURED_DEFAULT_LIMIT;
    const visible = showAllFeatured ? matching : matching.slice(0, FEATURED_DEFAULT_LIMIT);
    if (discoveryCountEl) {
      discoveryCountEl.textContent = `${visible.length} of ${matching.length} findings`;
    }

    if (discoveryExpandBtn) {
      if (needsToggle) {
        discoveryExpandBtn.hidden = false;
        discoveryExpandBtn.setAttribute('aria-expanded', showAllFeatured ? 'true' : 'false');
        discoveryExpandBtn.textContent = showAllFeatured
          ? `Show fewer`
          : `Show all`;
      } else {
        discoveryExpandBtn.hidden = true;
      }
    }

    if (visible.length === 0) {
      featuredGridEl.innerHTML = `
        <div class="forensic-discovery-empty">
          <p class="mono-meta" style="margin:0 0 0.65rem">No original discoveries match the active topic filter or search query.</p>
          <button type="button" class="btn-link-chip" id="forensic-discovery-reset-btn">Reset topic &amp; search filters</button>
        </div>
      `;
    } else {
      featuredGridEl.innerHTML = visible.map(({ fd, categoryLabel }) => {
        const tone = discoveryTone(fd);
        const targetTab = discoveryTabIndex(fd);
        const srcUrl = safeHttpUrl(fd.source_url);
        // Keep units and qualifiers attached to the number they describe.
        const [metric, ...context] = String(fd.stat_display || '').split(/\s*•\s*/);
        return `
          <article class="forensic-discovery-card ${tone}">
            <div class="forensic-card-top">
              <span class="badge ${tone} discovery-cat-pill">${escapeHtml(categoryLabel)}</span>
              <h4 class="forensic-card-title">${escapeHtml(fd.kicker || fd.title)}</h4>
              <div class="discovery-hero-band">
                <strong class="discovery-hero-metric">${escapeHtml(metric)}</strong>
                <span class="discovery-hero-context">${escapeHtml(context.join(' · '))}</span>
              </div>
            </div>
            <details class="discovery-details">
              <summary>Read finding &amp; evidence</summary>
              <div class="discovery-details-body">
                <strong>${escapeHtml(fd.title)}</strong>
                ${fd.plain_summary || fd.takeaway ? `<p>${escapeHtml(fd.plain_summary || fd.takeaway)}</p>` : ''}
                <p class="forensic-card-summary">${escapeHtml(fd.summary)}</p>
                ${fd.source_label ? `<p class="discovery-source-note"><strong>Source</strong> ${escapeHtml(fd.source_label)}</p>` : ''}
              </div>
            </details>
            <div class="forensic-card-footer">
              <span class="badge ${tone} discovery-ethics-badge"><span class="badge-dot" aria-hidden="true"></span>${escapeHtml(fd.ethics_tag)}</span>
              <div class="forensic-card-actions">
                ${srcUrl ? `<a href="${escapeHtml(srcUrl)}" target="_blank" rel="noopener noreferrer" class="btn-link-chip" title="${escapeHtml(fd.source_label || 'Primary Source')}">Source ↗</a>` : ''}
                <button type="button" class="btn-link-chip forensic-jump-btn" data-jump-tab="${targetTab}">
                  ${escapeHtml(discoveryTabLabel(targetTab))} →
                </button>
              </div>
            </div>
          </article>
        `;
      }).join('');
    }

    if (featuredDisclosureEl) {
      if (needsToggle) {
        featuredDisclosureEl.hidden = false;
        featuredDisclosureEl.innerHTML = `
          <button
            type="button"
            id="forensic-featured-toggle"
            class="btn-disclosure"
            aria-expanded="${showAllFeatured ? 'true' : 'false'}"
            aria-controls="forensic-featured-grid"
          >
            ${showAllFeatured
              ? `Show fewer discoveries (top ${FEATURED_DEFAULT_LIMIT} of ${matching.length})`
              : `Show all ${matching.length} ${isFiltered ? 'matching' : 'forensic'} discoveries`}
          </button>
        `;
      } else {
        featuredDisclosureEl.innerHTML = '';
        featuredDisclosureEl.hidden = true;
      }
    }
  }

  discoveryPillsEl?.addEventListener('click', (e) => {
    const btn = e.target.closest('[data-discovery-topic]');
    if (!btn) return;
    discoveryTopic = btn.dataset.discoveryTopic || 'all';
    for (const b of discoveryPillsEl.querySelectorAll('[data-discovery-topic]')) {
      const active = b === btn;
      b.classList.toggle('is-active', active);
      b.setAttribute('aria-pressed', String(active));
    }
    showAllFeatured = false;
    renderFeaturedDiscoveries();
  });

  discoverySearchEl?.addEventListener('input', () => {
    discoveryQuery = discoverySearchEl.value;
    showAllFeatured = false;
    renderFeaturedDiscoveries();
  });

  discoveryExpandBtn?.addEventListener('click', () => {
    showAllFeatured = !showAllFeatured;
    renderFeaturedDiscoveries();
  });

  featuredDisclosureEl?.addEventListener('click', (e) => {
    if (!e.target.closest('#forensic-featured-toggle')) return;
    showAllFeatured = !showAllFeatured;
    renderFeaturedDiscoveries();
  });

  renderFeaturedDiscoveries();

  // Featured Discovery Jump-to-Tab & Reset buttons
  featuredGridEl?.addEventListener('click', (e) => {
    if (e.target.closest('#forensic-discovery-reset-btn')) {
      discoveryTopic = 'all';
      discoveryQuery = '';
      showAllFeatured = false;
      if (discoverySearchEl) discoverySearchEl.value = '';
      if (discoveryPillsEl) {
        for (const b of discoveryPillsEl.querySelectorAll('[data-discovery-topic]')) {
          const active = b.dataset.discoveryTopic === 'all';
          b.classList.toggle('is-active', active);
          b.setAttribute('aria-pressed', String(active));
        }
      }
      renderFeaturedDiscoveries();
      return;
    }
    const jumpBtn = e.target.closest('[data-jump-tab]');
    if (!jumpBtn) return;
    const idx = Number(jumpBtn.dataset.jumpTab);
    if (!Number.isNaN(idx)) {
      activateTab(idx, { scrollToTabs: true });
    }
  });

  // =========================================================================
  // Active-Tab RFC-4180 CSV Evidence Download
  // =========================================================================
  csvBtn?.addEventListener('click', () => {
    if (activeTabIndex === 0) {
      const headers = [
        'id', 'name', 'ein', 'city', 'region', 'cohort', 'accountability_tier', 'latest_fy',
        'earliest_revenue_usd', 'latest_revenue_usd', 'rev_multiple', 'rev_growth_pct',
        'gov_grant_share_pct', 'program_pct', 'non_exec_wages_pct_expenses',
        'board_independence_pct', 'liabilities_pct_assets', 'months_cash_on_hand',
        'top_exec_name', 'top_exec_comp_usd', 'fac_single_audit_status', 'propublica_url',
      ];
      const rows = npOrgs.map((o) => headers.map((k) => o[k] ?? ''));
      downloadCsvFile(csvTabMeta[0].filename, headers, rows);
    } else if (activeTabIndex === 1) {
      const headers = [
        'id', 'project_name', 'agency', 'project_code', 'vendor_group', 'status',
        'original_baseline_usd_m', 'current_or_final_cost_usd_m', 'overrun_usd_m',
        'overrun_pct', 'original_target_year', 'current_or_final_year', 'schedule_slip_years',
      ];
      const rows = itProjects.map((p) => headers.map((k) => p[k] ?? ''));
      downloadCsvFile(csvTabMeta[1].filename, headers, rows);
    } else if (activeTabIndex === 2) {
      const headers = [
        'name', 'agency', 'sector', 'jurisdiction_level', 'job_title', 'year',
        'base_pay_usd', 'overtime_pay_usd', 'other_pay_usd', 'benefits_usd',
        'total_cash_pay_usd', 'total_compensation_usd', 'overtime_to_base_multiple',
        'overtime_share_of_cash_pay_pct', 'source_url',
      ];
      const rows = otOutliers.map((r) => headers.map((k) => r[k] ?? ''));
      downloadCsvFile(csvTabMeta[2].filename, headers, rows);
    } else if (activeTabIndex === 3) {
      const headers = [
        'id', 'donor', 'sector', 'verified_form803_amount_usd', 'years',
        'soliciting_officials', 'active_state_contracts', 'medi_cal_mco_capitation',
        'cpuc_rate_jurisdiction', 'active_sacramento_lobbying', 'fppc_active_proceeding_disclosed',
        'nexus_summary', 'legal_classification',
      ];
      const rows = behestedRecords.map((r) => {
        const nx = r.simultaneous_state_nexus || {};
        return [
          r.id,
          r.donor,
          r.sector,
          r.verified_form803_amount_usd,
          r.years,
          (r.soliciting_officials || []).map((o) => `${o.name} (${o.party})`).join('; '),
          nx.active_state_contracts ? 'Yes' : 'No',
          nx.medi_cal_mco_capitation ? 'Yes' : 'No',
          nx.cpuc_rate_jurisdiction ? 'Yes' : 'No',
          nx.active_sacramento_lobbying ? 'Yes' : 'No',
          nx.fppc_active_proceeding_disclosed ? 'Yes' : 'No',
          nx.nexus_summary || '',
          r.legal_classification || '',
        ];
      });
      downloadCsvFile(csvTabMeta[3].filename, headers, rows);
    } else if (activeTabIndex === 4) {
      const headers = [
        'id', 'entity', 'entity_type', 'county', 'csa_or_agency_report_id',
        'audit_date', 'latest_followup_date', 'current_status', 'key_metric_display',
        'core_red_flags', 'official_response_and_remediation',
        'linked_case_id', 'linked_corruption_id', 'primary_source_url',
      ];
      const rows = watchlistEntities.map((w) => headers.map((k) => w[k] ?? ''));
      downloadCsvFile(csvTabMeta[4].filename, headers, rows);
    } else {
      const headers = [
        'district', 'county', 'sale_year', 'principal_usd', 'total_repayment_usd',
        'total_interest_usd', 'computed_multiple', 'ab182_4to1_cap_usd',
        'excess_above_ab182_cap_usd', 'multiple_of_ab182_cap', 'term_years',
        'callable_note', 'source_label', 'source_url',
      ];
      const rows = cabDistricts.map((d) => headers.map((k) => d[k] ?? ''));
      downloadCsvFile(csvTabMeta[5].filename, headers, rows);
    }
    if (csvStatus) {
      csvStatus.textContent = `Downloaded ${csvTabMeta[activeTabIndex].filename}.`;
    }
  });

  // =========================================================================
  // Tab 1: Render 16 Nonprofit Cards (14 Major Providers | 2 Fraud Comparators)
  // =========================================================================
  const npMountEl = container.querySelector('#forensic-orgs-mount');
  const npCountEl = container.querySelector('#np-count-status');
  const npPillsEl = container.querySelector('#np-cohort-pills');
  const npSearchEl = container.querySelector('#np-search-input');

  function renderOrgCard(org) {
    const isFraud = org.cohort === 'fraud_comparator';
    const hasFac = Boolean(org.has_fac_control_flags_2019_2025);
    const hasWatch = Boolean(org.has_municipal_or_doj_flag);
    const cardTone = isFraud ? 'tone-crimson' : hasFac ? 'tone-amber' : hasWatch ? 'tone-ochre' : 'tone-sage';
    const badgeLabel = isFraud
      ? 'DOJ Fraud Comparator'
      : hasFac
        ? 'FAC Single Audit Flags'
        : hasWatch
          ? 'Watchlist / Conduit'
          : 'Clean FAC Audits';

    const govPct = org.gov_grant_share_pct != null ? `${Number(org.gov_grant_share_pct).toFixed(1)}%` : 'N/I';
    const wagePct = org.non_exec_wages_pct_expenses != null ? `${Number(org.non_exec_wages_pct_expenses).toFixed(1)}%` : '—';
    const progPct = org.program_pct != null ? `${Number(org.program_pct).toFixed(1)}%` : '—';
    const mult = org.rev_multiple != null ? `${Number(org.rev_multiple).toFixed(2)}×` : '—';

    return `
      <article class="nonprofit-990-card ${cardTone}">
        <div class="np-card-top">
          <div class="case-card-badges" style="margin-bottom:0.35rem">
            <span class="badge ${cardTone}"><span class="badge-dot" aria-hidden="true"></span>${escapeHtml(badgeLabel)}</span>
            <span class="badge badge-neutral mono">EIN ${escapeHtml(org.ein)}</span>
            <span class="badge badge-neutral">${escapeHtml(org.city)}</span>
          </div>
          <h4 class="np-card-title">${escapeHtml(org.name)}</h4>
          <p class="np-card-tier">${escapeHtml(org.accountability_tier)}</p>
        </div>

        <div class="np-metrics-mini">
          <div>
            <span class="dossier-fact-label">${escapeHtml(org.latest_fy)} Rev</span>
            <span class="mono np-mini-val">${escapeHtml(formatUsdCompact(org.latest_revenue_usd))}</span>
          </div>
          <div>
            <span class="dossier-fact-label">Growth</span>
            <span class="mono np-mini-val">${escapeHtml(mult)}</span>
          </div>
          <div>
            <span class="dossier-fact-label">Gov Grants</span>
            <span class="mono np-mini-val">${escapeHtml(govPct)}</span>
          </div>
          <div>
            <span class="dossier-fact-label">Staff Payroll</span>
            <span class="mono np-mini-val">${escapeHtml(wagePct)}</span>
          </div>
        </div>

        <p class="mono-meta np-card-sub">
          Program %: ${escapeHtml(progPct)} · Top Exec: ${escapeHtml(org.top_exec_name || '—')} (${escapeHtml(formatUsdCompact(org.top_exec_comp_usd))})
        </p>

        <div class="case-card-footer">
          <span class="mono-meta">${org.employees_w2_latest != null ? `${Number(org.employees_w2_latest).toLocaleString('en-US')} W-2 staff` : 'W-2 N/A'}</span>
          <button type="button" class="btn-link-chip" data-open-org990="${escapeHtml(org.id)}">Inspect 990 Dossier →</button>
        </div>
      </article>
    `;
  }

  function renderNonprofitCards() {
    const q = npQuery.trim().toLowerCase();
    const filtered = npOrgs.filter((org) => {
      if (npFilter === 'major' && org.cohort !== 'major_provider') return false;
      if (npFilter === 'fraud' && org.cohort !== 'fraud_comparator') return false;
      if (npFilter === 'flagged' && !(org.cohort === 'major_provider' && (org.has_fac_control_flags_2019_2025 || org.has_municipal_or_doj_flag))) return false;
      if (npFilter === 'clean' && !(org.cohort === 'major_provider' && !org.has_fac_control_flags_2019_2025 && !org.has_municipal_or_doj_flag)) return false;
      if (q) {
        const hay = `${org.name} ${org.ein} ${org.city} ${org.region} ${org.accountability_tier} ${org.top_exec_name || ''} ${org.fac_single_audit_status || ''} ${(org.audit_risk_flags || []).join(' ')} ${org.context_note || ''}`.toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });

    const majors = filtered.filter((o) => o.cohort === 'major_provider');
    const frauds = filtered.filter((o) => o.cohort === 'fraud_comparator');

    npCountEl.textContent = `Showing ${filtered.length} of ${npOrgs.length} audited 501(c)(3) nonprofits (${majors.length} major CA providers, ${frauds.length} DOJ fraud comparators)`;

    if (filtered.length === 0) {
      npMountEl.innerHTML = '<p class="mono-meta">No organizations match the active filter and search terms.</p>';
      return;
    }

    let html = '';
    if (majors.length > 0) {
      html += `
        <div class="np-cohort-band">
          <div class="np-cohort-header">
            <h4>Major California Homelessness &amp; Housing Providers (${majors.length})</h4>
            <span class="mono-meta">Lawful 501(c)(3) operators — FAC audit flags indicate internal-control gaps, not criminal fraud</span>
          </div>
          <div class="nonprofit-990-grid">
            ${majors.map(renderOrgCard).join('')}
          </div>
        </div>
      `;
    }
    if (frauds.length > 0) {
      html += `
        <div class="np-cohort-band np-comparator-band">
          <div class="np-cohort-header">
            <h4>DOJ-Verified Criminal Fraud Comparators (${frauds.length}) — Explicitly Separated</h4>
            <span class="badge tone-crimson">Federal Bribery / Wire Fraud Cases · 0 Single Audits</span>
          </div>
          <div class="nonprofit-990-grid">
            ${frauds.map(renderOrgCard).join('')}
          </div>
        </div>
      `;
    }
    npMountEl.innerHTML = html;
  }

  npPillsEl?.addEventListener('click', (e) => {
    const btn = e.target.closest('[data-np-filter]');
    if (!btn) return;
    npFilter = btn.dataset.npFilter;
    for (const b of npPillsEl.querySelectorAll('[data-np-filter]')) {
      const active = b === btn;
      b.classList.toggle('is-active', active);
      b.setAttribute('aria-pressed', String(active));
    }
    renderNonprofitCards();
  });

  npSearchEl?.addEventListener('input', () => {
    npQuery = npSearchEl.value;
    renderNonprofitCards();
  });

  // =========================================================================
  // Tab 4: Render 16 Multi-Domain Repeat Actors Table
  // =========================================================================
  const actorsTbody = container.querySelector('#forensic-actors-tbody');
  const actorPills = container.querySelector('#forensic-actor-pills');

  function renderFlagCell(flagVal, text, toneIfTrue = 'is-true') {
    if (!flagVal) {
      return `
        <span class="flag-pill is-false" aria-label="Not documented">✕ None documented</span>
        ${text ? `<p class="actor-cell-note">${escapeHtml(text)}</p>` : ''}
      `;
    }
    return `
      <span class="flag-pill ${toneIfTrue}" aria-label="Documented in public records">✓ Documented</span>
      ${text ? `<p class="actor-cell-note">${escapeHtml(text)}</p>` : ''}
    `;
  }

  function renderRepeatActorsTable() {
    if (!actorsTbody) return;
    const filtered = mdActors.filter((a) => {
      if (actorFilter === '4') return Number(a.dimensions_present_count) === 4;
      if (actorFilter === '3') return Number(a.dimensions_present_count) === 3;
      return true;
    });

    actorsTbody.innerHTML = filtered.map((a) => {
      const df = a.dimension_flags || {};
      const ev = a.factual_evidence_by_dimension || {};
      const linkedEnt = a.linked_entity_id ? entitiesById.get(a.linked_entity_id) : null;
      const linkedCases = (a.linked_case_ids || []).map((id) => casesById.get(id)).filter(Boolean);
      const linkedCorr = (a.linked_corruption_ids || []).map((id) => corruptionById.get(id)).filter(Boolean);
      const isCrimDpa = linkedCorr.length > 0;

      return `
        <tr>
          <th scope="row">
            <div class="vendor-row-head">
              <div style="display:flex;flex-wrap:wrap;gap:0.35rem;margin-bottom:0.3rem">
                <span class="badge ${a.dimensions_present_count === 4 ? 'tone-cobalt' : 'badge-neutral'} mono">${a.dimensions_present_count}/4 Flags</span>
                <span class="badge ${isCrimDpa ? 'tone-crimson' : 'badge-neutral'}">${escapeHtml(a.entity_type)}</span>
              </div>
              <span class="vendor-name">${escapeHtml(a.organization)}</span>
              <span class="vendor-sector">${escapeHtml(a.sector)}</span>
              <div class="dossier-crosslinks" style="margin-top:0.45rem">
                ${linkedEnt ? `<button type="button" class="btn-link-chip" data-open-entity="${escapeHtml(linkedEnt.id)}">Entity Profile →</button>` : ''}
                ${linkedCases.slice(0, 2).map((c) => `<button type="button" class="btn-link-chip" data-open-case="${escapeHtml(c.id)}">${escapeHtml(c.short_title)} →</button>`).join('')}
                ${linkedCorr.slice(0, 1).map((cc) => `<button type="button" class="btn-link-chip" data-open-corruption="${escapeHtml(cc.id)}">${escapeHtml(cc.id)} →</button>`).join('')}
              </div>
            </div>
          </th>
          <td>${renderFlagCell(df.public_contracts_or_funding, ev.public_contracts_or_funding, 'is-true')}</td>
          <td>${renderFlagCell(df.documented_audit_findings_or_overruns, ev.documented_audit_findings_or_overruns, 'is-amber')}</td>
          <td>${renderFlagCell(df.civil_settlements_or_regulatory_penalties, ev.civil_settlements_or_regulatory_penalties, isCrimDpa ? 'is-crimson' : 'is-ochre')}</td>
          <td>${renderFlagCell(df.legal_lobbying_pac_or_behested_activity, ev.legal_lobbying_pac_or_behested_activity, 'is-teal')}</td>
        </tr>
      `;
    }).join('');
  }

  actorPills?.addEventListener('click', (e) => {
    const btn = e.target.closest('[data-actor-filter]');
    if (!btn) return;
    actorFilter = btn.dataset.actorFilter;
    for (const b of actorPills.querySelectorAll('[data-actor-filter]')) {
      const active = b === btn;
      b.classList.toggle('is-active', active);
      b.setAttribute('aria-pressed', String(active));
    }
    renderRepeatActorsTable();
  });

  // =========================================================================
  // Tab 5: Render 12-Entity Local High-Risk & Special-District Watchlist
  // =========================================================================
  const watchlistTbody = container.querySelector('#forensic-watchlist-tbody');
  const watchlistPills = container.querySelector('#watchlist-status-pills');
  const watchlistSearchInput = container.querySelector('#watchlist-search-input');
  const watchlistCountEl = container.querySelector('#watchlist-count-status');

  function renderWatchlistTable() {
    if (!watchlistTbody) return;
    const q = watchlistQuery.trim().toLowerCase();
    const filtered = watchlistEntities.filter((w) => {
      if (watchlistFilter !== 'all' && watchlistStatusCategory(w.current_status) !== watchlistFilter) {
        return false;
      }
      if (q) {
        const hay = `${w.entity} ${w.entity_type} ${w.county} ${w.csa_or_agency_report_id} ${w.current_status} ${w.key_metric_display} ${w.core_red_flags} ${w.official_response_and_remediation || ''}`.toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });

    if (watchlistCountEl) {
      watchlistCountEl.textContent = `Showing ${filtered.length} of ${watchlistEntities.length} audited California local governments & special districts`;
    }

    if (filtered.length === 0) {
      watchlistTbody.innerHTML = '<tr><td colspan="5" class="mono-meta" style="padding:1rem">No local watchlist entities match the active filter or search terms.</td></tr>';
      return;
    }

    watchlistTbody.innerHTML = filtered.map((w) => {
      const tone = watchlistStatusTone(w.current_status);
      const primaryUrl = safeHttpUrl(w.primary_source_url);
      const secondaryUrl = safeHttpUrl(w.secondary_source_url);
      const linkedCase = w.linked_case_id ? casesById.get(w.linked_case_id) : null;
      const linkedCorr = w.linked_corruption_id ? corruptionById.get(w.linked_corruption_id) : null;
      const dateMeta = [w.audit_date ? `Audit ${w.audit_date}` : '', w.latest_followup_date ? `Follow-up ${w.latest_followup_date}` : '']
        .filter(Boolean)
        .join(' · ');

      return `
        <tr>
          <th scope="row">
            <div class="vendor-row-head">
              <span class="vendor-name">${escapeHtml(w.entity)}</span>
              <span class="vendor-sector">${escapeHtml(w.entity_type)} · ${escapeHtml(w.county)} County</span>
            </div>
          </th>
          <td>
            <span class="badge ${tone}"><span class="badge-dot" aria-hidden="true"></span>${escapeHtml(w.current_status)}</span>
          </td>
          <td>
            <p class="mono" style="margin:0;font-size:0.74rem;font-weight:600;color:var(--ink)">${escapeHtml(w.csa_or_agency_report_id || '—')}</p>
            ${dateMeta ? `<p class="mono-meta" style="margin:0.2rem 0 0">${escapeHtml(dateMeta)}</p>` : ''}
          </td>
          <td>
            <p class="watchlist-finding-metric">${escapeHtml(w.key_metric_display || '')}</p>
            <p class="vendor-cell-copy">${escapeHtml(w.core_red_flags || '')}</p>
            ${w.official_response_and_remediation ? `<p class="watchlist-remediation"><strong>Remediation / Response:</strong> ${escapeHtml(w.official_response_and_remediation)}</p>` : ''}
          </td>
          <td>
            <div class="dossier-crosslinks">
              ${primaryUrl ? `<a href="${escapeHtml(primaryUrl)}" target="_blank" rel="noopener noreferrer" class="btn-link-chip">Primary Report ↗</a>` : ''}
              ${secondaryUrl ? `<a href="${escapeHtml(secondaryUrl)}" target="_blank" rel="noopener noreferrer" class="btn-link-chip">Prior Audit ↗</a>` : ''}
              ${linkedCase ? `<button type="button" class="btn-link-chip" data-open-case="${escapeHtml(linkedCase.id)}">Inspect Dossier →</button>` : ''}
              ${linkedCorr ? `<button type="button" class="btn-link-chip" data-open-corruption="${escapeHtml(linkedCorr.id)}">Legal Case (${escapeHtml(linkedCorr.id)}) →</button>` : ''}
            </div>
          </td>
        </tr>
      `;
    }).join('');
  }

  watchlistPills?.addEventListener('click', (e) => {
    const btn = e.target.closest('[data-wl-filter]');
    if (!btn) return;
    watchlistFilter = btn.dataset.wlFilter;
    for (const b of watchlistPills.querySelectorAll('[data-wl-filter]')) {
      const active = b === btn;
      b.classList.toggle('is-active', active);
      b.setAttribute('aria-pressed', String(active));
    }
    renderWatchlistTable();
  });

  watchlistSearchInput?.addEventListener('input', () => {
    watchlistQuery = watchlistSearchInput.value;
    renderWatchlistTable();
  });

  // =========================================================================
  // Event Delegation for Dossier Cross-Links inside #forensic-lab
  // =========================================================================
  container.addEventListener('click', (e) => {
    const orgBtn = e.target.closest('[data-open-org990]');
    if (orgBtn) {
      const org = orgsById.get(orgBtn.dataset.openOrg990);
      if (org) onOpenOrg990?.(org);
      return;
    }
    const entBtn = e.target.closest('[data-open-entity]');
    if (entBtn) {
      const ent = entitiesById.get(entBtn.dataset.openEntity);
      if (ent) onOpenEntity?.(ent);
      return;
    }
    const caseBtn = e.target.closest('[data-open-case]');
    if (caseBtn) {
      const c = casesById.get(caseBtn.dataset.openCase);
      if (c) onOpenCase?.(c);
      return;
    }
    const corrBtn = e.target.closest('[data-open-corruption]');
    if (corrBtn) {
      const cc = corruptionById.get(corrBtn.dataset.openCorruption);
      if (cc) onOpenCorruption?.(cc);
    }
  });

  // =========================================================================
  // Public Statement vs. Primary Record Cross-Checks (39 Verified Records)
  // =========================================================================
  const stmtMountEl = container.querySelector('#stmt-cards-mount');
  const stmtCountEl = container.querySelector('#stmt-count-status');
  const stmtResetBtn = container.querySelector('#stmt-reset-btn');
  const stmtCategoryPillsEl = container.querySelector('#stmt-category-pills');
  const stmtVerdictPillsEl = container.querySelector('#stmt-verdict-pills');
  const stmtSearchEl = container.querySelector('#stmt-search-input');

  function renderStatementChecks() {
    if (!stmtMountEl) return;
    const q = stmtSearchQuery.trim().toLowerCase();
    const filtered = statementChecks.filter((item) => {
      if (stmtCategoryFilter !== 'all' && item.category !== stmtCategoryFilter) return false;
      if (stmtVerdictFilter !== 'all' && item.verdict_tier !== stmtVerdictFilter) return false;
      if (q) {
        const hay = `${item.id || ''} ${item.speaker_or_org || ''} ${item.role_or_affiliation || ''} ${item.party_or_sector || ''} ${item.claim_date || ''} ${item.verbatim_claim || ''} ${item.claim_context || ''} ${item.contradiction_summary || ''} ${item.primary_record_evidence || ''} ${item.dollar_impact_or_gap || ''}`.toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });

    const isFiltered = stmtCategoryFilter !== 'all' || stmtVerdictFilter !== 'all' || Boolean(q);
    if (stmtCountEl) {
      stmtCountEl.textContent = `Showing ${filtered.length} of ${statementChecks.length} verified statement cross-checks`;
    }
    if (stmtResetBtn) {
      stmtResetBtn.hidden = !isFiltered;
    }

    if (filtered.length === 0) {
      stmtMountEl.innerHTML = `
        <div class="stmt-empty-state">
          <p class="mono-meta">No statement cross-checks match the active category, verdict tier, or search terms.</p>
          <button type="button" class="btn-link-chip" data-stmt-reset-inline>Reset All Filters</button>
        </div>
      `;
      return;
    }

    stmtMountEl.innerHTML = filtered.map((item) => {
      const verdict = statementVerdictMeta(item.verdict_tier);
      const catLabel = statementCategoryLabel(item.category);
      const claimUrl = safeHttpUrl(item.claim_source_url);
      const contraUrl = safeHttpUrl(item.contradiction_source_url);
      const linkedCase = item.linked_case_id ? casesById.get(item.linked_case_id) : null;
      const linkedCorr = item.linked_corruption_id ? corruptionById.get(item.linked_corruption_id) : null;

      return `
        <article
          class="stmt-card ${verdict.tone}"
          data-stmt-id="${escapeHtml(item.id)}"
          data-stmt-category="${escapeHtml(item.category)}"
          data-stmt-verdict="${escapeHtml(item.verdict_tier)}"
        >
          <header class="stmt-card-header">
            <div class="stmt-card-identity">
              <div class="stmt-card-badges">
                <span class="badge ${verdict.tone}"><span class="badge-dot" aria-hidden="true"></span>${escapeHtml(verdict.label)}</span>
                <span class="badge badge-neutral">${escapeHtml(catLabel)}</span>
                ${item.party_or_sector ? `<span class="badge badge-neutral">${escapeHtml(item.party_or_sector)}</span>` : ''}
                ${item.claim_date ? `<span class="badge badge-neutral mono">${escapeHtml(item.claim_date)}</span>` : ''}
              </div>
              <h4 class="stmt-speaker">${escapeHtml(item.speaker_or_org)}</h4>
              ${item.role_or_affiliation ? `<p class="stmt-role">${escapeHtml(item.role_or_affiliation)}</p>` : ''}
            </div>
            ${item.dollar_impact_or_gap ? `
              <div class="stmt-impact-pill">
                <span class="stmt-impact-label">${item.verdict_tier === "contextual_comparison" ? "Reported Measures" : "Dollar Impact / Gap"}</span>
                <span class="stmt-impact-val">${escapeHtml(item.dollar_impact_or_gap)}</span>
              </div>
            ` : ''}
          </header>

          <div class="stmt-compare-grid">
            <div class="stmt-col stmt-col-claim">
              <div class="stmt-col-kicker">Verbatim Public Claim</div>
              <blockquote class="stmt-quote">“${escapeHtml(item.verbatim_claim)}”</blockquote>
              ${item.claim_context ? `<p class="stmt-context">${escapeHtml(item.claim_context)}</p>` : ''}
              ${claimUrl ? `
                <div class="stmt-source-row">
                  <a href="${escapeHtml(claimUrl)}" target="_blank" rel="noopener noreferrer" class="btn-link-chip stmt-source-link">
                    ${escapeHtml(item.claim_source_title || 'Claim Primary Source')} ↗
                  </a>
                </div>
              ` : ''}
            </div>

            <div class="stmt-col stmt-col-record">
              <div class="stmt-col-kicker">Primary-Source Record</div>
              <p class="stmt-summary">${escapeHtml(item.contradiction_summary)}</p>
              ${item.primary_record_evidence ? `<p class="stmt-evidence">${escapeHtml(item.primary_record_evidence)}</p>` : ''}
              ${contraUrl ? `
                <div class="stmt-source-row">
                  <a href="${escapeHtml(contraUrl)}" target="_blank" rel="noopener noreferrer" class="btn-link-chip stmt-source-link">
                    ${escapeHtml(item.contradiction_source_title || 'Primary Contradicting Record')} ↗
                  </a>
                </div>
              ` : ''}
            </div>
          </div>

          <footer class="stmt-card-footer">
            <span class="mono-meta">${escapeHtml(item.id)}</span>
            <div class="dossier-crosslinks">
              ${linkedCase ? `<button type="button" class="btn-link-chip" data-open-case="${escapeHtml(linkedCase.id)}">View Linked Audit Case →</button>` : ''}
              ${linkedCorr ? `<button type="button" class="btn-link-chip" data-open-corruption="${escapeHtml(linkedCorr.id)}">View Linked Legal Case (${escapeHtml(linkedCorr.id)}) →</button>` : ''}
            </div>
          </footer>
        </article>
      `;
    }).join('');
  }

  function resetStatementFilters() {
    stmtCategoryFilter = 'all';
    stmtVerdictFilter = 'all';
    stmtSearchQuery = '';
    if (stmtSearchEl) stmtSearchEl.value = '';
    if (stmtCategoryPillsEl) {
      for (const b of stmtCategoryPillsEl.querySelectorAll('[data-stmt-category]')) {
        const active = b.dataset.stmtCategory === 'all';
        b.classList.toggle('is-active', active);
        b.setAttribute('aria-pressed', String(active));
      }
    }
    if (stmtVerdictPillsEl) {
      for (const b of stmtVerdictPillsEl.querySelectorAll('[data-stmt-verdict]')) {
        const active = b.dataset.stmtVerdict === 'all';
        b.classList.toggle('is-active', active);
        b.setAttribute('aria-pressed', String(active));
      }
    }
    renderStatementChecks();
  }

  stmtCategoryPillsEl?.addEventListener('click', (e) => {
    const btn = e.target.closest('[data-stmt-category]');
    if (!btn) return;
    stmtCategoryFilter = btn.dataset.stmtCategory || 'all';
    for (const b of stmtCategoryPillsEl.querySelectorAll('[data-stmt-category]')) {
      const active = b === btn;
      b.classList.toggle('is-active', active);
      b.setAttribute('aria-pressed', String(active));
    }
    renderStatementChecks();
  });

  stmtVerdictPillsEl?.addEventListener('click', (e) => {
    const btn = e.target.closest('[data-stmt-verdict]');
    if (!btn) return;
    stmtVerdictFilter = btn.dataset.stmtVerdict || 'all';
    for (const b of stmtVerdictPillsEl.querySelectorAll('[data-stmt-verdict]')) {
      const active = b === btn;
      b.classList.toggle('is-active', active);
      b.setAttribute('aria-pressed', String(active));
    }
    renderStatementChecks();
  });

  stmtSearchEl?.addEventListener('input', () => {
    stmtSearchQuery = stmtSearchEl.value;
    renderStatementChecks();
  });

  stmtResetBtn?.addEventListener('click', resetStatementFilters);
  stmtMountEl?.addEventListener('click', (e) => {
    if (e.target.closest('[data-stmt-reset-inline]')) {
      resetStatementFilters();
    }
  });

  // Initial Renders
  renderStatementChecks();
  renderNonprofitCards();
  renderRepeatActorsTable();
  renderWatchlistTable();
  ensureTabChartMounted(0);

  return {
    activateTab,
  };
}
