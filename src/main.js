/**
 * California Public Spending Audit — Main Application Entry Point (7-View Dynamic SPA)
 * Initial bundle renders Overview synchronously from overview-lite.json (~9 KB)
 * while the full dataset (/data/audit-dataset.json) loads asynchronously.
 */
import overviewLite from './data/overview-lite.json';
import { formatBillions } from './charts/helpers.js';
import { createDossierDialog, escapeHtml, formatRangeShort } from './components/caseDialog.js';
import { initGlobalSearch } from './components/globalSearch.js';
import { initRouter, resolveSectionRoute } from './router.js';

// ==========================================================================
// 1. Two-State Dark Mode Toggle (Modern Web Guidance `dark-mode-toggle`)
// ==========================================================================
function initThemeToggle() {
  const meta = document.querySelector('meta[name="color-scheme"]');
  const toggleBtn = document.getElementById('theme-toggle');
  if (!meta || !toggleBtn) return;

  const getSystemScheme = () =>
    window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';

  const getStoredScheme = () => {
    try {
      const v = localStorage.getItem('color-scheme');
      return v === 'light' || v === 'dark' ? v : null;
    } catch {
      return null;
    }
  };

  toggleBtn.addEventListener('click', () => {
    const systemPref = getSystemScheme();
    const currentRendered = getStoredScheme() ?? systemPref;
    const target = currentRendered === 'dark' ? 'light' : 'dark';

    if (target !== systemPref) {
      try {
        localStorage.setItem('color-scheme', target);
      } catch {}
      meta.content = target;
    } else {
      try {
        localStorage.removeItem('color-scheme');
      } catch {}
      meta.content = 'light dark';
    }
  });

  window.addEventListener('storage', (e) => {
    if (e.key === 'color-scheme') {
      meta.content = e.newValue === 'light' || e.newValue === 'dark' ? e.newValue : 'light dark';
    }
  });
}

// ==========================================================================
// 2. Async Full Dataset Loader, Lookups & Dossier Dialog
// ==========================================================================
let dataset = null;
const taxonomyMap = new Map(overviewLite.taxonomy.map((t) => [t.id, t]));
let casesById = new Map();
let corruptionById = new Map();
let entitiesById = new Map();
let orgs990ById = new Map();
let lookups = { taxonomyMap, casesById, corruptionById, entitiesById, orgs990ById };

const dialogEl = document.getElementById('dossier-dialog');
let dossierDialog = null;
let datasetLoadPromise = null;
let onDatasetReadyCallbacks = [];

function ensureDatasetLoaded() {
  if (dataset) return Promise.resolve(dataset);
  if (datasetLoadPromise) return datasetLoadPromise;

  datasetLoadPromise = fetch('/data/audit-dataset.json')
    .then((res) => {
      if (!res.ok) throw new Error(`HTTP ${res.status} loading audit-dataset.json`);
      return res.json();
    })
    .then((loaded) => {
      dataset = loaded;
      casesById = new Map(dataset.cases.map((c) => [c.id, c]));
      corruptionById = new Map(dataset.politics.corruption_cases.map((c) => [c.id, c]));
      entitiesById = new Map(dataset.entity_directory.map((e) => [e.id, e]));
      orgs990ById = new Map((dataset.forensic_lab?.nonprofit_990?.organizations || []).map((o) => [o.id, o]));
      lookups = { taxonomyMap, casesById, corruptionById, entitiesById, orgs990ById };
      dossierDialog = createDossierDialog(dialogEl, dataset, lookups);
      for (const cb of onDatasetReadyCallbacks) {
        try {
          cb(dataset);
        } catch (err) {
          console.error('[California Audit] Dataset ready callback error:', err);
        }
      }
      onDatasetReadyCallbacks = [];
      return dataset;
    })
    .catch((err) => {
      datasetLoadPromise = null;
      console.error('[California Audit] Failed to load full dataset:', err);
      throw err;
    });

  return datasetLoadPromise;
}

// ==========================================================================
// 4. Hero, Methodology, 6 Non-Overlapping KPIs, Taxonomy Bar & Chapters Grid
// ==========================================================================
function renderHeroSection(actions) {
  const { meta, headline_metrics, taxonomy, counts } = overviewLite;
  const forensicCount = meta.stats.forensic_discoveries ?? 76;
  const fyCount = meta.stats.fiscal_years_tracked ?? 27;
  const latestBudgetVal = counts.latest_budget_billions ?? 538.9;
  const latestBudgetDisplay = formatBillions(latestBudgetVal);

  const asofEl = document.getElementById('masthead-asof');
  if (asofEl) asofEl.textContent = `As of ${meta.as_of_date}`;
  const footerAsof = document.getElementById('footer-asof');
  if (footerAsof) {
    footerAsof.textContent = `Dataset verified as of ${meta.as_of_date} · ${meta.stats.unique_sources} source URLs · ${forensicCount} original forensic discoveries.`;
  }
  const oversightLead = document.getElementById('oversight-lead');
  if (oversightLead) {
    oversightLead.textContent =
      `Active California State Auditor High-Risk designations, institutional blind spots, systemic root causes, ` +
      `legislative reform progress, and all ${meta.stats.unique_sources} source citations.`;
  }

  const heroDeck = document.getElementById('hero-deck');
  if (heroDeck) {
    heroDeck.textContent =
      `A 26-year (2000–2026), source-verified examination of ${meta.stats.total_cases} statewide and regional public spending audits across ` +
      `${meta.stats.regions} California regions, ${forensicCount} original forensic data discoveries, ` +
      `${meta.stats.corruption_cases} criminal corruption and FPPC enforcement cases, ` +
      `${meta.stats.timeline_events} accountability milestones (2001–2026), ${counts.entities} cross-audit entities, ` +
      `${fyCount} fiscal years (FY 2000–01 to FY 2026–27) culminating in a ${latestBudgetDisplay} All-Funds state budget, and ${meta.stats.unique_sources} source URLs as of ${meta.as_of_date}.`;
  }

  const statStrip = document.getElementById('hero-stat-strip');
  if (statStrip) {
    const items = [
      { num: String(meta.stats.total_cases), label: 'Audited Cases' },
      { num: String(meta.stats.corruption_cases), label: 'Legal / FPPC Cases' },
      { num: String(counts.entities), label: 'Entities' },
      { num: String(meta.stats.timeline_events), label: 'Timeline Milestones (2001–2026)' },
      { num: String(forensicCount), label: 'Forensic Discoveries' },
      { num: String(meta.stats.unique_sources), label: 'Verified Primary Sources' },
    ];
    statStrip.innerHTML = items
      .map((s) => `<div class="hero-stat-item"><span class="hero-stat-num">${escapeHtml(s.num)}</span><span class="hero-stat-label">${escapeHtml(s.label)}</span></div>`)
      .join('');
  }

  document.getElementById('methodology-note').textContent = meta.methodology_note;
  document.getElementById('non-additive-warning').textContent = meta.non_additive_warning;

  // Map each KPI card to a crisp SPA action
  const kpiTargets = {
    'kpi-edd-pandemic-fraud': { type: 'case', id: 'edd-pandemic-ui-fraud', cta: 'Open EDD Dossier →' },
    'kpi-homelessness-unverified': { type: 'case', id: 'ca-homelessness-24b-state-audit', cta: 'Open Audit Dossier →' },
    'kpi-hsr-escalation': { type: 'case', id: 'ca-high-speed-rail-cost-overruns', cta: 'Open HSR Dossier →' },
    'kpi-confirmed-non-edd-fraud': { type: 'filter', taxonomyId: 'confirmed_fraud', cta: 'Filter Confirmed Fraud →' },
    'kpi-lobbying-spend': { type: 'politicsTab', tabIndex: 1, cta: 'View Lobbying Data →' },
    'kpi-budget-baseline': { type: 'route', viewId: 'money', sectionId: 'budget', cta: 'Explore Budget Scale →' },
  };

  const kpiGrid = document.getElementById('kpi-grid');
  kpiGrid.innerHTML = headline_metrics.map((m) => {
    const tax = taxonomyMap.get(m.taxonomy_id);
    const toneClass = tax ? `tone-${tax.color_key}` : 'tone-slate';
    const action = kpiTargets[m.id] || { type: 'route', viewId: 'cases', sectionId: 'cases', cta: 'Explore →' };
    return `
      <button type="button" class="kpi-card ${toneClass}" data-kpi-id="${escapeHtml(m.id)}">
        <div>
          <div class="kpi-card-top">
            <span class="kpi-label">${escapeHtml(m.label)}</span>
            <span class="badge ${toneClass}"><span class="badge-dot" aria-hidden="true"></span>${escapeHtml(tax?.short_label || '')}</span>
          </div>
          <p class="kpi-value">${escapeHtml(m.value_display)}</p>
          <p class="kpi-sublabel">${escapeHtml(m.sublabel)}</p>
          <p class="kpi-context">${escapeHtml(m.context_note)}</p>
        </div>
        <div class="kpi-footer">
          <span>${escapeHtml(m.source_short)}</span>
          <span class="kpi-cta">${escapeHtml(action.cta)}</span>
        </div>
      </button>
    `;
  }).join('');

  kpiGrid.addEventListener('click', async (e) => {
    const card = e.target.closest('[data-kpi-id]');
    if (!card) return;
    const action = kpiTargets[card.dataset.kpiId];
    if (!action) return;
    if (action.type === 'case') {
      await ensureDatasetLoaded();
      const target = casesById.get(action.id);
      if (target) dossierDialog.openCase(target);
    } else if (action.type === 'filter') {
      await actions.openCasesWithTaxonomy(action.taxonomyId);
    } else if (action.type === 'politicsTab') {
      await actions.openPoliticsTab(action.tabIndex);
    } else if (action.type === 'route') {
      await actions.navigateTo(action.viewId, { sectionId: action.sectionId });
    }
  });

  // Interactive Taxonomy Bar
  const taxBar = document.getElementById('taxonomy-bar');
  taxBar.innerHTML = taxonomy.map((t) => {
    const count = t.id === 'legal_political'
      ? `${counts.lobbying_spenders} spenders · ${counts.ballot_measures} props`
      : `${counts.by_taxonomy?.[t.id] || 0} audit cases`;
    return `
      <button type="button" class="taxonomy-pill tone-${escapeHtml(t.color_key)}" data-tax-filter="${escapeHtml(t.id)}">
        <span class="taxonomy-pill-head">
          <span class="taxonomy-pill-name">${escapeHtml(t.label)}</span>
          <span class="taxonomy-pill-count">${escapeHtml(count)}</span>
        </span>
        <p class="taxonomy-pill-desc">${escapeHtml(t.description)}</p>
      </button>
    `;
  }).join('');

  taxBar.addEventListener('click', async (e) => {
    const pill = e.target.closest('[data-tax-filter]');
    if (!pill) return;
    const taxId = pill.dataset.taxFilter;
    if (taxId === 'legal_political') {
      await actions.openPoliticsTab(1);
    } else {
      await actions.openCasesWithTaxonomy(taxId);
    }
  });

  // 6-Card "Explore Audit Chapters" Directory
  const chaptersGrid = document.getElementById('chapter-cards-grid');
  if (chaptersGrid) {
    const highRiskCount = counts.high_risk_areas || 8;
    const reformsCount = counts.reforms || 11;
    const chapters = [
      {
        route: 'forensics',
        href: '/forensics',
        kicker: 'Chapter I',
        title: 'Forensic Lab',
        metric: `${forensicCount} Original Discoveries`,
        tone: 'tone-amber',
        desc: 'Reproducible Python analyses across 16 homelessness nonprofit Form 990s, 12 IT overruns (+$3.63B), 148 ignored audit findings, overtime outliers, Form 803 behested payments, and hidden blind spots.',
      },
      {
        route: 'money',
        href: '/money',
        kicker: 'Chapter II',
        title: 'Money & Budget',
        metric: `${latestBudgetDisplay} All-Funds · 4 Flows`,
        tone: 'tone-cobalt',
        desc: 'Interactive flow-conserved Sankey explorer paired with FY 2019–27 budget trajectories, boom-bust revenue swings, Medi-Cal scale benchmarks, and LAO outyear deficit projections.',
      },
      {
        route: 'cases',
        href: '/cases',
        kicker: 'Chapter III',
        title: 'Cases & Ledger',
        metric: `${meta.stats.total_cases} Audited Programs`,
        tone: 'tone-crimson',
        desc: `Compare all ${meta.stats.total_cases} statewide and regional programs (2000–2026) on logarithmic or linear scales, filter by era, domain, or taxonomy, and export the sortable Master Audit Ledger.`,
      },
      {
        route: 'regions',
        href: '/regions',
        kicker: 'Chapter IV',
        title: 'Regions & Timeline',
        metric: `${meta.stats.regions} Regions · ${meta.stats.timeline_events} Milestones`,
        tone: 'tone-ochre',
        desc: 'Inspect county-level audit dossiers across 8 California regions alongside the 2001–2026 chronological spine of prosecutions, capital escalations, and oversight reforms.',
      },
      {
        route: 'politics',
        href: '/politics',
        kicker: 'Chapter V',
        title: 'Politicians & Power',
        metric: `${meta.stats.corruption_cases} Legal/FPPC · ${counts.entities} Entities`,
        tone: 'tone-teal',
        desc: `Strict legal-vs-illegal separation across criminal prosecutions, lobbying, 2026 election money, vendor political footprints, a 40-node Relationship Network, and ${counts.entities} cross-audit entities.`,
      },
      {
        route: 'oversight',
        href: '/oversight',
        kicker: 'Chapter VI',
        title: 'Oversight & Sources',
        metric: `${meta.stats.unique_sources} Primary Sources`,
        tone: 'tone-sage',
        desc: `Track ${highRiskCount} State Auditor High-Risk areas, 7 oversight bodies, 5 systemic root causes, ${reformsCount} legislative reforms, and search all ${meta.stats.unique_sources} verified source URLs.`,
      },
    ];

    chaptersGrid.innerHTML = chapters.map((ch) => `
      <a href="${escapeHtml(ch.href)}" data-route="${escapeHtml(ch.route)}" class="chapter-card ${ch.tone}">
        <div class="chapter-card-top">
          <span class="chapter-card-kicker mono">${escapeHtml(ch.kicker)}</span>
          <span class="badge ${ch.tone}"><span class="badge-dot" aria-hidden="true"></span>${escapeHtml(ch.metric)}</span>
        </div>
        <h3 class="chapter-card-title">${escapeHtml(ch.title)}</h3>
        <p class="chapter-card-desc">${escapeHtml(ch.desc)}</p>
        <span class="chapter-card-cta">Open Chapter →</span>
      </a>
    `).join('');
  }
}

// ==========================================================================
// 5. Interactive "Follow the Money" Sankey Explorer
// ==========================================================================
function initSankeyExplorer(renderSankeyChart) {
  const buttonsWrap = document.getElementById('sankey-view-buttons');
  const titleEl = document.getElementById('sankey-title');
  const subtitleEl = document.getElementById('sankey-subtitle');
  const unitEl = document.getElementById('sankey-unit-note');
  const stageEl = document.getElementById('sankey-chart');
  const detailStrip = document.getElementById('sankey-detail-strip');

  let activeKey = 'overview';

  function updateDetailStrip(kind, item, view) {
    const linkedCases = (item.case_ids || []).map((id) => casesById.get(id)).filter(Boolean);
    const linkedCorr = (item.case_ids || []).map((id) => corruptionById.get(id)).filter(Boolean);
    const desc = item.description || item.note || '';

    detailStrip.innerHTML = `
      <div class="detail-strip-content">
        <p class="detail-strip-title">${escapeHtml(item.label)} — <span class="mono">${escapeHtml(item.display_value || `$${Number(item.value_m || 0).toLocaleString('en-US')}M`)}</span></p>
        <p class="detail-strip-note">${escapeHtml(desc)}</p>
      </div>
      <div class="detail-strip-actions">
        <button type="button" class="btn-primary" style="min-height:34px;font-size:var(--text-xs)" id="sankey-open-detail-btn">Inspect Flow Detail</button>
        ${linkedCases.slice(0, 2).map((c) => `<button type="button" class="btn-link-chip" data-sankey-case="${escapeHtml(c.id)}">${escapeHtml(c.short_title)} →</button>`).join('')}
        ${linkedCorr.slice(0, 1).map((cc) => `<button type="button" class="btn-link-chip" data-sankey-corr="${escapeHtml(cc.id)}">${escapeHtml(cc.name)} →</button>`).join('')}
      </div>
    `;

    detailStrip.querySelector('#sankey-open-detail-btn')?.addEventListener('click', () => {
      dossierDialog.openSankeyDetail(kind, item, view);
    });
    for (const btn of detailStrip.querySelectorAll('[data-sankey-case]')) {
      btn.addEventListener('click', () => {
        const c = casesById.get(btn.dataset.sankeyCase);
        if (c) dossierDialog.openCase(c);
      });
    }
    for (const btn of detailStrip.querySelectorAll('[data-sankey-corr]')) {
      btn.addEventListener('click', () => {
        const cc = corruptionById.get(btn.dataset.sankeyCorr);
        if (cc) dossierDialog.openCorruptionCase(cc);
      });
    }
  }

  function renderView(viewKey) {
    activeKey = viewKey;
    const view = dataset.sankey_views[viewKey];
    if (!view) return;

    titleEl.textContent = view.title;
    subtitleEl.textContent = view.subtitle;
    unitEl.textContent = view.unit_note;
    if (viewKey === 'overview') {
      const official = dataset.budget_context.enacted_2026_27_dof;
      for (const [url, label] of [[official.chart_b_url + '#page=' + official.chart_b_page, 'Chart B (p. 2)'], [official.chart_f_url + '#page=' + official.chart_f_page, 'Chart F (p. 9)']]) {
        const a = document.createElement('a');
        a.href = url;
        a.target = '_blank';
        a.rel = 'noopener noreferrer';
        a.textContent = label;
        unitEl.append(' · ', a);
      }
    }

    detailStrip.innerHTML = `<span class="detail-strip-placeholder">Hover or focus any node or ribbon to trace connected flows; click any element to inspect details and any linked audit dossiers.</span>`;

    renderSankeyChart(stageEl, view, {
      onSelectNode(node) {
        updateDetailStrip('node', node, view);
        dossierDialog.openSankeyDetail('node', node, view);
      },
      onSelectLink(link) {
        updateDetailStrip('link', link, view);
        dossierDialog.openSankeyDetail('link', link, view);
      },
    });
  }

  buttonsWrap.addEventListener('click', (e) => {
    const btn = e.target.closest('[data-view]');
    if (!btn || btn.dataset.view === activeKey) return;
    for (const b of buttonsWrap.querySelectorAll('[data-view]')) {
      const active = b === btn;
      b.classList.toggle('is-active', active);
      b.setAttribute('aria-pressed', String(active));
    }
    renderView(btn.dataset.view);
  });

  renderView('overview');
}

// ==========================================================================
// 6. Macro Scale & Budget Context
// ==========================================================================
function initBudgetSection(renderBudgetTrajectoryChart, renderBudgetBreakdownChart) {
  const bc = dataset.budget_context;
  const mc = bc.macro_context;
  const latestRatio = mc.per_capita_and_gdp_ratios.fy2026_27_enacted;
  const gov = mc.governance_fragmentation;
  const outlook = bc.outyear_fiscal_outlook;
  const latestRev = bc.revenue_structure.years[bc.revenue_structure.years.length - 1];

  const macroStrip = document.getElementById('macro-strip');
  const macroCards = [
    {
      label: '2025 Nominal GDP',
      value: `$${mc.gdp_2025_trillions.toFixed(1)}T`,
      sub: `World's #${mc.global_economy_rank} largest economy (surpassed Japan in 2024)`,
    },
    {
      label: 'Population (July 2026)',
      value: `${(mc.population.july_2026 / 1e6).toFixed(2)}M`,
      sub: `${mc.population.yoy_pct_change_2025_2026}% YoY · $${latestRatio.all_funds_incl_federal_per_capita_dollars.toLocaleString('en-US')} All Funds/resident`,
    },
    {
      label: '1% of FY 26–27 All Funds',
      value: `$${mc.scale_benchmarks.one_pct_of_fy2026_27_all_funds_billions.toFixed(2)}B`,
      sub: `State Funds = ${latestRatio.state_funds_pct_of_2025_gdp}% of GDP; All Funds = ${latestRatio.all_funds_pct_of_2025_gdp}%`,
    },
    {
      label: 'Medi-Cal Annual Scale',
      value: `$${mc.scale_benchmarks.medi_cal_annual_all_funds_fy2026_27_billions.toFixed(0)}B/yr`,
      sub: 'All Funds FY 2026–27 — covers >14M Californians (~1/3 of state)',
    },
    {
      label: 'Governance Fragmentation',
      value: `${gov.counties} / ${gov.cities} / ${gov.continuums_of_care_homelessness}`,
      sub: `${gov.counties} counties · ${gov.cities} cities · ${gov.continuums_of_care_homelessness} CoCs · ~${gov.special_districts_total_approx.toLocaleString('en-US')} special districts`,
    },
  ];

  macroStrip.innerHTML = macroCards.map((c) => `
    <div class="macro-card">
      <div class="macro-card-label">${escapeHtml(c.label)}</div>
      <div class="macro-card-value">${escapeHtml(c.value)}</div>
      <p class="macro-card-sub">${escapeHtml(c.sub)}</p>
    </div>
  `).join('');

  renderBudgetTrajectoryChart(document.getElementById('budget-trajectory-chart'), bc);
  renderBudgetBreakdownChart(document.getElementById('budget-breakdown-chart'), bc);

  const panelsEl = document.getElementById('budget-context-panels');
  const revItems = [
    { label: 'Personal Income Tax', pct: latestRev.personal_income_tax_pct, val: latestRev.personal_income_tax_billions },
    { label: 'Corporation Tax', pct: latestRev.corporation_tax_pct, val: latestRev.corporation_tax_billions },
    { label: 'Sales & Use Tax', pct: latestRev.sales_and_use_tax_pct, val: latestRev.sales_and_use_tax_billions },
    { label: 'Other GF Revenues', pct: latestRev.other_revenues_pct, val: latestRev.other_revenues_billions },
  ];

  panelsEl.innerHTML = `
    <article class="editorial-panel">
      <h3>LAO Outyear Fiscal Outlook (FY 2027–28 &amp; Beyond)</h3>
      <p class="editorial-panel-source">${escapeHtml(outlook.source)}</p>
      <p style="margin:0 0 0.5rem;font-size:var(--text-sm);color:var(--ink)">
        Projected FY 2027–28 deficit: <strong class="mono">$${Math.abs(outlook.fy2027_28_projected_deficit_billions).toFixed(1)}B</strong>
        (requires <strong class="mono">$${outlook.fy2027_28_solutions_needed_for_4b_sfeu_billions.toFixed(1)}B</strong> in solutions to maintain a $4B reserve).
        FY 2028–29+ annual structural deficits: <strong class="mono">$${escapeHtml(outlook.fy2028_29_onward_annual_structural_deficits_billions)}</strong>
      </p>
      <ul class="editorial-list">
        ${(outlook.key_downside_risks || []).map((r) => `<li>${escapeHtml(r)}</li>`).join('')}
      </ul>
    </article>

    <article class="editorial-panel">
      <h3>General Fund Revenue Structure (FY ${escapeHtml(latestRev.fiscal_year)} · $${latestRev.total_gf_revenues_billions.toFixed(1)}B)</h3>
      <p class="editorial-panel-source">${escapeHtml(bc.revenue_structure.source)}</p>
      <div class="revenue-bar-list">
        ${revItems.map((item) => `
          <div class="revenue-row">
            <span>${escapeHtml(item.label)}</span>
            <div class="revenue-track" aria-hidden="true"><div class="revenue-fill" style="width:${Math.min(100, item.pct)}%"></div></div>
            <span class="mono" style="text-align:right">$${item.val.toFixed(1)}B (${item.pct}%)</span>
          </div>
        `).join('')}
      </div>
      ${Array.isArray(bc.revenue_structure.volatility_drivers) ? `
        <ul class="editorial-list" style="margin-top:0.85rem">
          ${bc.revenue_structure.volatility_drivers.map((v) => `<li>${escapeHtml(v)}</li>`).join('')}
        </ul>
      ` : ''}
    </article>
  `;
}

// ==========================================================================
// 7. Interactive Audit Case Comparison & Explorer
// ==========================================================================
function initCasesExplorer(renderComparisonChart) {
  const filterBar = document.getElementById('cases-filter-bar');
  const eraSel = document.getElementById('cases-era-filter');
  const domainSel = document.getElementById('cases-domain-filter');
  const taxSel = document.getElementById('cases-taxonomy-filter');
  const searchInput = document.getElementById('cases-search-input');
  const excludeSubsetsCb = document.getElementById('cases-exclude-subsets');
  const resetBtn = document.getElementById('cases-reset-btn');
  const scaleButtons = [...document.querySelectorAll('#cases-filter-bar [data-scale]')];
  const countEl = document.getElementById('cases-count-summary');
  const chartStage = document.getElementById('comparison-chart');
  const cardsGrid = document.getElementById('case-cards-grid');
  const casesDisclosure = document.getElementById('cases-disclosure');

  let scaleMode = 'log';
  let activeLens = 'all';
  let chartLimit = 25;
  const CASES_PAGE_SIZE = 24;
  let visibleCardLimit = CASES_PAGE_SIZE;

  // Inject 1-click Investigative Lens pills above the filter bar
  let lensBar = document.getElementById('cases-lens-bar');
  if (!lensBar && filterBar?.parentNode) {
    lensBar = document.createElement('div');
    lensBar.id = 'cases-lens-bar';
    lensBar.className = 'investigative-lens-bar';
    lensBar.setAttribute('role', 'group');
    lensBar.setAttribute('aria-label', 'Quick investigative lenses');
    const lenses = [
      { id: 'all', label: `All Cases (${dataset.cases.length})` },
      { id: 'confirmed_fraud', label: `Proven Criminal Fraud (${dataset.cases.filter((c) => c.taxonomy_id === 'confirmed_fraud').length})` },
      { id: 'billion_plus', label: `$1B+ Megaprojects & Losses (${dataset.cases.filter((c) => (c.amount_high_usd || 0) >= 1e9).length})` },
      { id: 'recent_2025_2026', label: 'Recent 2025–2026 Audits' },
      { id: 'with_recovery', label: `With Verified Recoveries (${dataset.cases.filter((c) => (c.recovered_usd || 0) > 0).length})` },
    ];
    lensBar.innerHTML =
      `<span class="lens-bar-label mono">Quick Lenses:</span>` +
      lenses
        .map(
          (l) =>
            `<button type="button" class="pill-btn lens-pill${l.id === 'all' ? ' is-active' : ''}" data-case-lens="${escapeHtml(l.id)}" aria-pressed="${l.id === 'all' ? 'true' : 'false'}">${escapeHtml(l.label)}</button>`
        )
        .join('');
    filterBar.parentNode.insertBefore(lensBar, filterBar);
  }

  // Inject Top 25 | Top 50 | All chart depth toggle above the comparison chart
  let chartCapBar = document.getElementById('comparison-chart-cap-bar');
  if (!chartCapBar && chartStage?.parentNode) {
    chartCapBar = document.createElement('div');
    chartCapBar.id = 'comparison-chart-cap-bar';
    chartCapBar.className = 'chart-cap-bar';
    chartCapBar.innerHTML = `
      <span class="chart-cap-note mono" id="comparison-chart-cap-note"></span>
      <div class="segmented-control" role="group" aria-label="Comparison chart visible rows">
        <button type="button" class="seg-btn is-active" data-chart-limit="25" aria-pressed="true">Top 25</button>
        <button type="button" class="seg-btn" data-chart-limit="50" aria-pressed="false">Top 50</button>
        <button type="button" class="seg-btn" data-chart-limit="all" aria-pressed="false">All</button>
      </div>
    `;
    chartStage.parentNode.insertBefore(chartCapBar, chartStage);
  }

  if (eraSel) {
    const eraOrder = ['2018–2026', '2010–2017', '2000–2009'];
    eraSel.innerHTML = `<option value="all">All Eras (2000–2026)</option>` +
      eraOrder.map((era) => {
        const cnt = dataset.cases.filter((c) => c.era === era).length;
        return `<option value="${escapeHtml(era)}">${escapeHtml(era)} (${cnt})</option>`;
      }).join('');
  }

  const domains = [...new Set(dataset.cases.map((c) => c.domain))].sort();
  domainSel.innerHTML = `<option value="all">All Domains (${dataset.cases.length})</option>` +
    domains.map((d) => `<option value="${escapeHtml(d)}">${escapeHtml(d)}</option>`).join('');

  const caseTaxonomies = dataset.taxonomy.filter((t) =>
    dataset.cases.some((c) => c.taxonomy_id === t.id)
  );
  taxSel.innerHTML = `<option value="all">All Spending Categories</option>` +
    caseTaxonomies.map((t) => `<option value="${escapeHtml(t.id)}">${escapeHtml(t.label)}</option>`).join('');

  function matchesLens(c) {
    if (activeLens === 'all') return true;
    if (activeLens === 'confirmed_fraud') return c.taxonomy_id === 'confirmed_fraud';
    if (activeLens === 'billion_plus') return (c.amount_high_usd || 0) >= 1e9;
    if (activeLens === 'recent_2025_2026') {
      const tf = `${c.timeframe || ''} ${c.summary || ''}`;
      return /2025|2026/.test(tf);
    }
    if (activeLens === 'with_recovery') return (c.recovered_usd || 0) > 0;
    return true;
  }

  function updateCasesView() {
    const era = eraSel?.value || 'all';
    const domain = domainSel.value;
    const taxId = taxSel.value;
    const q = searchInput.value.trim().toLowerCase();
    const excludeSubsets = excludeSubsetsCb.checked;

    const filtered = dataset.cases
      .filter((c) => {
        if (!matchesLens(c)) return false;
        if (era !== 'all' && c.era !== era) return false;
        if (domain !== 'all' && c.domain !== domain) return false;
        if (taxId !== 'all' && c.taxonomy_id !== taxId) return false;
        if (excludeSubsets && c.is_subset) return false;
        if (q) {
          const recip = (c.where_money_went || []).map((w) => `${w.entity} ${w.role}`).join(' ');
          const hay = `${c.title} ${c.short_title} ${c.agency} ${c.domain} ${c.era || ''} ${c.summary} ${recip}`.toLowerCase();
          if (!hay.includes(q)) return false;
        }
        return true;
      })
      .sort((a, b) => (b.amount_high_usd || 0) - (a.amount_high_usd || 0));

    countEl.textContent = `Displaying ${filtered.length} of ${dataset.cases.length} audited cases (${scaleMode === 'log' ? 'Logarithmic' : 'Linear'} scale)${era !== 'all' ? ` · Era ${era}` : ''}${excludeSubsets ? ' · EDD inmate subset excluded' : ''}`;

    const chartSlice =
      chartLimit === 'all' || filtered.length <= chartLimit
        ? filtered
        : filtered.slice(0, chartLimit);

    const capNote = document.getElementById('comparison-chart-cap-note');
    if (capNote) {
      capNote.textContent =
        chartSlice.length < filtered.length
          ? `Chart showing top ${chartSlice.length} of ${filtered.length} matching cases by upper dollar scale`
          : `Chart showing all ${filtered.length} matching cases`;
    }
    const allChartBtn = chartCapBar?.querySelector('[data-chart-limit="all"]');
    if (allChartBtn) allChartBtn.textContent = `All (${filtered.length})`;

    renderComparisonChart(chartStage, chartSlice, taxonomyMap, {
      scaleMode,
      onSelectCase: (item) => dossierDialog.openCase(item, filtered),
    });

    if (filtered.length === 0) {
      cardsGrid.innerHTML = '<p class="mono-meta">No audited cases match the active filters.</p>';
      if (casesDisclosure) {
        casesDisclosure.innerHTML = '';
        casesDisclosure.hidden = true;
      }
      return;
    }

    const visibleCards = filtered.slice(0, visibleCardLimit);

    cardsGrid.innerHTML = visibleCards.map((c) => {
      const tax = taxonomyMap.get(c.taxonomy_id);
      const toneClass = tax ? `tone-${tax.color_key}` : 'tone-slate';
      const topRecip = c.where_money_went?.[0];
      return `
        <article class="case-card ${toneClass}">
          <div>
            <div class="case-card-badges">
              <span class="badge ${toneClass}"><span class="badge-dot" aria-hidden="true"></span>${escapeHtml(tax?.short_label || c.severity_label)}</span>
              ${c.era ? `<span class="badge badge-era mono">${escapeHtml(c.era)}</span>` : ''}
              <span class="badge badge-neutral">${escapeHtml(c.domain)}</span>
              ${c.is_subset ? '<span class="badge tone-amber">Subset</span>' : ''}
            </div>
            <h4 class="case-card-title">${escapeHtml(c.title)}</h4>
            <p class="case-card-amount">${escapeHtml(formatRangeShort(c.amount_low_usd, c.amount_high_usd))}${c.recovered_usd ? ` · ${escapeHtml(formatRangeShort(c.recovered_usd, c.recovered_usd))} recovered` : ''}</p>
            <p class="case-card-meta">${escapeHtml(c.agency)} · ${escapeHtml(c.timeframe)}</p>
            ${topRecip ? `<p class="case-card-recipient"><strong>Primary Recipient / Flow:</strong> ${escapeHtml(topRecip.entity)}</p>` : ''}
          </div>
          <div class="case-card-footer">
            <span class="mono-meta">${c.sources?.length || 0} verified sources</span>
            <button type="button" class="btn-link-chip" data-open-case-card="${escapeHtml(c.id)}">Inspect Dossier →</button>
          </div>
        </article>
      `;
    }).join('');

    if (casesDisclosure) {
      if (filtered.length > CASES_PAGE_SIZE) {
        const remaining = Math.max(0, filtered.length - visibleCards.length);
        casesDisclosure.hidden = false;
        casesDisclosure.innerHTML = `
          <span class="mono-meta">Showing ${visibleCards.length} of ${filtered.length} matching cases</span>
          <div class="disclosure-btn-group">
            ${remaining > 0 ? `<button type="button" id="cases-load-more-btn" class="btn-disclosure">Load ${Math.min(CASES_PAGE_SIZE, remaining)} More</button>` : ''}
            <button
              type="button"
              id="cases-show-all-btn"
              class="btn-disclosure btn-disclosure-subtle"
              aria-expanded="${remaining === 0 ? 'true' : 'false'}"
              aria-controls="case-cards-grid"
            >
              ${remaining === 0 ? `Collapse to Top ${CASES_PAGE_SIZE}` : `Show All ${filtered.length}`}
            </button>
          </div>
        `;
      } else {
        casesDisclosure.innerHTML = '';
        casesDisclosure.hidden = true;
      }
    }

    // Store current filtered list for modal Prev/Next stepping
    cardsGrid._filteredCases = filtered;
  }

  const syncLensButtons = () => {
    if (!lensBar) return;
    for (const b of lensBar.querySelectorAll('[data-case-lens]')) {
      const active = b.dataset.caseLens === activeLens;
      b.classList.toggle('is-active', active);
      b.setAttribute('aria-pressed', String(active));
    }
  };

  const onFilterChange = () => {
    visibleCardLimit = CASES_PAGE_SIZE;
    updateCasesView();
  };

  lensBar?.addEventListener('click', (e) => {
    const btn = e.target.closest('[data-case-lens]');
    if (!btn) return;
    activeLens = btn.dataset.caseLens;
    syncLensButtons();
    visibleCardLimit = CASES_PAGE_SIZE;
    updateCasesView();
  });

  chartCapBar?.addEventListener('click', (e) => {
    const btn = e.target.closest('[data-chart-limit]');
    if (!btn) return;
    chartLimit = btn.dataset.chartLimit === 'all' ? 'all' : Number(btn.dataset.chartLimit);
    for (const b of chartCapBar.querySelectorAll('[data-chart-limit]')) {
      const active = b === btn;
      b.classList.toggle('is-active', active);
      b.setAttribute('aria-pressed', String(active));
    }
    updateCasesView();
  });

  eraSel?.addEventListener('change', onFilterChange);
  domainSel.addEventListener('change', onFilterChange);
  taxSel.addEventListener('change', onFilterChange);
  searchInput.addEventListener('input', onFilterChange);
  excludeSubsetsCb.addEventListener('change', onFilterChange);

  casesDisclosure?.addEventListener('click', (e) => {
    if (e.target.closest('#cases-load-more-btn')) {
      visibleCardLimit += CASES_PAGE_SIZE;
      updateCasesView();
      return;
    }
    if (e.target.closest('#cases-show-all-btn')) {
      const total = cardsGrid._filteredCases?.length || dataset.cases.length;
      visibleCardLimit = visibleCardLimit >= total ? CASES_PAGE_SIZE : total;
      updateCasesView();
    }
  });

  scaleButtons.forEach((btn) => {
    btn.addEventListener('click', () => {
      scaleMode = btn.dataset.scale;
      for (const b of scaleButtons) {
        const active = b === btn;
        b.classList.toggle('is-active', active);
        b.setAttribute('aria-pressed', String(active));
      }
      updateCasesView();
    });
  });

  resetBtn.addEventListener('click', () => {
    activeLens = 'all';
    syncLensButtons();
    if (eraSel) eraSel.value = 'all';
    domainSel.value = 'all';
    taxSel.value = 'all';
    searchInput.value = '';
    excludeSubsetsCb.checked = true;
    visibleCardLimit = CASES_PAGE_SIZE;
    updateCasesView();
  });

  cardsGrid.addEventListener('click', (e) => {
    const btn = e.target.closest('[data-open-case-card]');
    if (!btn) return;
    const target = casesById.get(btn.dataset.openCaseCard);
    if (target) dossierDialog.openCase(target, cardsGrid._filteredCases);
  });

  updateCasesView();

  return function applyTaxonomyFilter(taxId) {
    activeLens = 'all';
    syncLensButtons();
    if (eraSel) eraSel.value = 'all';
    domainSel.value = 'all';
    taxSel.value = taxId;
    searchInput.value = '';
    visibleCardLimit = CASES_PAGE_SIZE;
    updateCasesView();
  };
}

// ==========================================================================
// 8. In-View Subnav Active Section Highlight
// ==========================================================================
function initSubnavScrollSync() {
  let ticking = false;

  function updateSubnav() {
    ticking = false;
    const activeView = document.querySelector('.spa-view:not([hidden])');
    if (!activeView) return;

    const subLinks = [...activeView.querySelectorAll('.view-subnav-link[data-section]')];
    if (subLinks.length < 2) return;

    const sections = subLinks
      .map((link) => document.getElementById(link.dataset.section))
      .filter(Boolean);
    if (sections.length === 0) return;

    const mastheadH = document.querySelector('.site-masthead')?.getBoundingClientRect().height || 100;
    const probeY = mastheadH + 84;
    let activeId = sections[0].id;

    for (const sec of sections) {
      const rect = sec.getBoundingClientRect();
      if (rect.top <= probeY) {
        activeId = sec.id;
      }
    }

    if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 40) {
      activeId = sections[sections.length - 1].id;
    }

    for (const link of subLinks) {
      const match = link.dataset.section === activeId;
      link.classList.toggle('is-active', match);
      if (match) link.setAttribute('aria-current', 'location');
      else link.removeAttribute('aria-current');
    }
  }

  const schedule = () => {
    if (!ticking) {
      ticking = true;
      window.requestAnimationFrame(updateSubnav);
    }
  };

  window.addEventListener('scroll', schedule, { passive: true });
  window.addEventListener('resize', schedule, { passive: true });
  window.addEventListener('spa:viewchange', schedule);
  updateSubnav();
}

// ==========================================================================
// 8b. Reading Progress Indicator Fallback, Nav Fade Fallback & Back-to-Top
// ==========================================================================
function initReadingProgressAndBackToTop() {
  const progressEl = document.getElementById('reading-progress');
  const backToTopBtn = document.getElementById('back-to-top-fab');
  const navScroller = document.querySelector('.site-nav-inner');
  const supportsScrollTimeline =
    typeof CSS !== 'undefined' && typeof CSS.supports === 'function' && CSS.supports('animation-timeline', 'scroll()');
  const prefersReducedMotion = () =>
    window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // IntersectionObserver fallback for horizontal nav fade hints when scroll-driven animations aren't supported
  if (navScroller && !supportsScrollTimeline && 'IntersectionObserver' in window) {
    const first = navScroller.firstElementChild;
    const last = navScroller.lastElementChild;
    if (first && last) {
      const io = new IntersectionObserver(
        (entries) => {
          for (const { target, intersectionRatio } of entries) {
            navScroller.classList.toggle(target === first ? 'more-start' : 'more-end', intersectionRatio < 1);
          }
        },
        { root: navScroller, threshold: 1, rootMargin: '1px' }
      );
      io.observe(first);
      io.observe(last);
    }
  }

  let rafPending = false;
  function syncOnScroll() {
    rafPending = false;
    const scrollY = window.scrollY || window.pageYOffset || 0;

    if (backToTopBtn) {
      backToTopBtn.hidden = scrollY < 900;
    }

    if (progressEl && !supportsScrollTimeline) {
      const scrollable = Math.max(1, document.documentElement.scrollHeight - window.innerHeight);
      const ratio = Math.min(1, Math.max(0, scrollY / scrollable));
      progressEl.style.transform = `scaleX(${ratio})`;
    }
  }

  const scheduleSync = () => {
    if (!rafPending) {
      rafPending = true;
      window.requestAnimationFrame(syncOnScroll);
    }
  };

  window.addEventListener('scroll', scheduleSync, { passive: true });
  window.addEventListener('resize', scheduleSync, { passive: true });
  window.addEventListener('spa:viewchange', scheduleSync);
  syncOnScroll();

  if (backToTopBtn) {
    backToTopBtn.addEventListener('click', () => {
      window.scrollTo({
        top: 0,
        behavior: prefersReducedMotion() ? 'auto' : 'smooth',
      });
    });
  }
}

// ==========================================================================
// 9. Interactive Relationship Network Explorer ("Follow the Money" Web)
// ==========================================================================
function initNetworkExplorer(renderNetworkGraph) {
  const graph = dataset.network_graph;
  const stageEl = document.getElementById('network-graph-stage');
  const groupWrap = document.getElementById('network-group-filters');
  const edgeWrap = document.getElementById('network-edge-filters');
  const statusEl = document.getElementById('network-filter-status');
  const resetBtn = document.getElementById('network-reset-btn');
  const detailStrip = document.getElementById('network-detail-strip');

  if (!graph || !stageEl || !groupWrap || !edgeWrap) return;

  const groupsById = new Map((graph.groups || []).map((g) => [g.id, g]));
  const edgeTypesById = new Map((graph.edge_types || []).map((et) => [et.id, et]));
  const nodesById = new Map((graph.nodes || []).map((n) => [n.id, n]));

  let activeGroup = 'all';
  let activeEdgeType = 'all';
  let selectedNodeId = null;

  const groupCounts = new Map();
  for (const n of graph.nodes || []) {
    groupCounts.set(n.group, (groupCounts.get(n.group) || 0) + 1);
  }
  const edgeCounts = new Map();
  for (const e of graph.edges || []) {
    edgeCounts.set(e.edge_type, (edgeCounts.get(e.edge_type) || 0) + 1);
  }

  groupWrap.innerHTML =
    `<button type="button" class="pill-btn is-active" data-net-group="all" aria-pressed="true">All Groups (${graph.nodes.length})</button>` +
    (graph.groups || []).map((g) => `
      <button type="button" class="pill-btn net-pill tone-${escapeHtml(g.color_key)}" data-net-group="${escapeHtml(g.id)}" aria-pressed="false">
        <span class="badge-dot" aria-hidden="true"></span>${escapeHtml(g.label)} (${groupCounts.get(g.id) || 0})
      </button>
    `).join('');

  edgeWrap.innerHTML =
    `<button type="button" class="pill-btn is-active" data-net-edge="all" aria-pressed="true">All Connections (${graph.edges.length})</button>` +
    (graph.edge_types || []).map((et) => `
      <button type="button" class="pill-btn net-pill tone-${escapeHtml(et.color_key)}" data-net-edge="${escapeHtml(et.id)}" aria-pressed="false">
        <span class="badge-dot" aria-hidden="true"></span>${escapeHtml(et.label)} (${edgeCounts.get(et.id) || 0})
      </button>
    `).join('');

  function updateNetworkDetailStrip(kind, item) {
    if (!detailStrip || !item) return;
    const linkedCases = (item.case_ids || []).map((id) => casesById.get(id)).filter(Boolean);
    const linkedCorr = (item.corruption_ids || []).map((id) => corruptionById.get(id)).filter(Boolean);
    const linkedEnt = kind === 'node' && item.entity_id ? entitiesById.get(item.entity_id) : null;

    let heading = '';
    let desc = '';
    let badgeHtml = '';

    if (kind === 'node') {
      const grp = groupsById.get(item.group);
      heading = `${item.label}${item.amount_display ? ` — ${item.amount_display}` : ''}`;
      desc = item.summary || '';
      badgeHtml = `<span class="badge tone-${escapeHtml(grp?.color_key || 'cobalt')}"><span class="badge-dot" aria-hidden="true"></span>${escapeHtml(grp?.label || item.group)}</span>`;
    } else {
      const srcId = typeof item.source === 'object' ? item.source.id : item.source;
      const tgtId = typeof item.target === 'object' ? item.target.id : item.target;
      const src = nodesById.get(srcId);
      const tgt = nodesById.get(tgtId);
      const et = edgeTypesById.get(item.edge_type);
      heading = `${src?.short_label || srcId} → ${tgt?.short_label || tgtId}: ${item.label}${item.amount_display ? ` (${item.amount_display})` : ''}`;
      desc = item.note || '';
      badgeHtml = `<span class="badge tone-${escapeHtml(et?.color_key || 'slate')}"><span class="badge-dot" aria-hidden="true"></span>${escapeHtml(et?.label || item.edge_type)}</span>`;
    }

    detailStrip.innerHTML = `
      <div class="detail-strip-content">
        <div style="margin-bottom:0.35rem">${badgeHtml}</div>
        <p class="detail-strip-title">${escapeHtml(heading)}</p>
        <p class="detail-strip-note">${escapeHtml(desc)}</p>
      </div>
      <div class="detail-strip-actions">
        <button type="button" class="btn-primary" style="min-height:34px;font-size:var(--text-xs)" id="network-open-detail-btn">Inspect Full Detail</button>
        ${linkedEnt ? `<button type="button" class="btn-link-chip" data-net-entity="${escapeHtml(linkedEnt.id)}">Entity Profile →</button>` : ''}
        ${linkedCases.slice(0, 2).map((c) => `<button type="button" class="btn-link-chip" data-net-case="${escapeHtml(c.id)}">${escapeHtml(c.short_title)} →</button>`).join('')}
        ${linkedCorr.slice(0, 1).map((cc) => `<button type="button" class="btn-link-chip" data-net-corr="${escapeHtml(cc.id)}">${escapeHtml(cc.name)} →</button>`).join('')}
      </div>
    `;

    detailStrip.querySelector('#network-open-detail-btn')?.addEventListener('click', () => {
      dossierDialog.openNetworkDetail(kind, item, { graph });
    });
    for (const btn of detailStrip.querySelectorAll('[data-net-entity]')) {
      btn.addEventListener('click', () => {
        const ent = entitiesById.get(btn.dataset.netEntity);
        if (ent) dossierDialog.openEntity(ent);
      });
    }
    for (const btn of detailStrip.querySelectorAll('[data-net-case]')) {
      btn.addEventListener('click', () => {
        const c = casesById.get(btn.dataset.netCase);
        if (c) dossierDialog.openCase(c);
      });
    }
    for (const btn of detailStrip.querySelectorAll('[data-net-corr]')) {
      btn.addEventListener('click', () => {
        const cc = corruptionById.get(btn.dataset.netCorr);
        if (cc) dossierDialog.openCorruptionCase(cc);
      });
    }
  }

  function updateStatusText() {
    if (!statusEl) return;
    const grpLabel = activeGroup === 'all' ? 'All node groups' : (groupsById.get(activeGroup)?.label || activeGroup);
    const edgeLabel = activeEdgeType === 'all' ? 'All connection types' : (edgeTypesById.get(activeEdgeType)?.label || activeEdgeType);
    const selNode = selectedNodeId ? nodesById.get(selectedNodeId) : null;
    statusEl.textContent = `Filter: ${grpLabel} · ${edgeLabel}${selNode ? ` · Selected: ${selNode.short_label}` : ''}`;
  }

  function syncGraph() {
    updateStatusText();
    renderNetworkGraph(stageEl, graph, {
      activeGroup,
      activeEdgeType,
      selectedNodeId,
      onSelectNode(node) {
        if (!node) return;
        selectedNodeId = node.id;
        updateStatusText();
        updateNetworkDetailStrip('node', node);
        dossierDialog.openNetworkDetail('node', node, { graph });
      },
      onSelectEdge(edge) {
        if (!edge) return;
        updateNetworkDetailStrip('edge', edge);
        dossierDialog.openNetworkDetail('edge', edge, { graph });
      },
    });
  }

  groupWrap.addEventListener('click', (e) => {
    const btn = e.target.closest('[data-net-group]');
    if (!btn) return;
    activeGroup = btn.dataset.netGroup;
    for (const b of groupWrap.querySelectorAll('[data-net-group]')) {
      const active = b === btn;
      b.classList.toggle('is-active', active);
      b.setAttribute('aria-pressed', String(active));
    }
    syncGraph();
  });

  edgeWrap.addEventListener('click', (e) => {
    const btn = e.target.closest('[data-net-edge]');
    if (!btn) return;
    activeEdgeType = btn.dataset.netEdge;
    for (const b of edgeWrap.querySelectorAll('[data-net-edge]')) {
      const active = b === btn;
      b.classList.toggle('is-active', active);
      b.setAttribute('aria-pressed', String(active));
    }
    syncGraph();
  });

  resetBtn?.addEventListener('click', () => {
    activeGroup = 'all';
    activeEdgeType = 'all';
    selectedNodeId = null;
    for (const b of groupWrap.querySelectorAll('[data-net-group]')) {
      const active = b.dataset.netGroup === 'all';
      b.classList.toggle('is-active', active);
      b.setAttribute('aria-pressed', String(active));
    }
    for (const b of edgeWrap.querySelectorAll('[data-net-edge]')) {
      const active = b.dataset.netEdge === 'all';
      b.classList.toggle('is-active', active);
      b.setAttribute('aria-pressed', String(active));
    }
    if (detailStrip) {
      detailStrip.innerHTML = `<span class="detail-strip-placeholder">Click or focus any node or connection to trace linked contracts, audit findings, lawful political spend, or criminal prosecutions.</span>`;
    }
    syncGraph();
  });

  syncGraph();
}

// ==========================================================================
// 10. Bootstrap 7-View Dynamic SPA with Lazy Code-Split Mounting
// ==========================================================================
function runInitializer(label, fn, fallback = null) {
  try {
    return fn();
  } catch (err) {
    console.error(`[California Audit] Failed to initialize ${label}:`, err);
    return fallback;
  }
}

runInitializer('theme toggle', () => initThemeToggle());

const openCaseSafe = async (caseOrId, navList = null) => {
  await ensureDatasetLoaded();
  const target = typeof caseOrId === 'string' ? casesById.get(caseOrId) : caseOrId;
  if (target) dossierDialog.openCase(target, navList);
};

const openCorruptionSafe = async (corrOrId, navList = null) => {
  await ensureDatasetLoaded();
  const target = typeof corrOrId === 'string' ? corruptionById.get(corrOrId) : corrOrId;
  if (target) dossierDialog.openCorruptionCase(target, navList);
};

const openEntitySafe = async (entOrId) => {
  await ensureDatasetLoaded();
  const target = typeof entOrId === 'string' ? entitiesById.get(entOrId) : entOrId;
  if (target) dossierDialog.openEntity(target);
};

const openOrg990Safe = async (orgOrId) => {
  await ensureDatasetLoaded();
  const target = typeof orgOrId === 'string' ? orgs990ById.get(orgOrId) : orgOrId;
  if (target) dossierDialog.openNonprofit990Dossier(target);
};

const SPA_ROUTES = [
  {
    id: 'overview',
    path: '/',
    aliases: ['/overview'],
    title: 'The California Public Spending Audit (2000–2026) — Overview',
    description:
      'Independent 26-year (2000–2026) primary-source audit of California public spending: 207 cases, 85 legal/FPPC cases, 76 forensic discoveries, $538.9B FY 2026–27 budget context, and 1,177 sources.',
    primarySection: 'overview',
  },
  {
    id: 'forensics',
    path: '/forensics',
    title: 'Original Forensic Discoveries Lab | California Public Spending Audit',
    description:
      'Ten reproducible Python forensic audits (76 discoveries) of California IRS Form 990 nonprofits, $3.63B state IT overruns, payroll overtime, FPPC Form 803 overlaps, school CABs, $114.7B special districts, Wave 8–11 cross-database breakthroughs, and Wave 12 proven convictions & enforcement deterrence (27-defendant DOJ/OIG cohort, 9-yr CSA whistleblower funnel, 4.53-yr OAG/DA detection lag & 15.6x FPPC inverse deterrence gap).',
    primarySection: 'discoveries',
  },
  {
    id: 'money',
    path: '/money',
    title: 'Money Flows & FY 2019–27 State Budget Scale | California Audit',
    description:
      'Interactive 4-view Sankey explorer of California’s $538.9B FY 2026–27 enacted budget, boom-bust surplus and deficit swings, Medi-Cal vs. K-12 spending, and audited risk bands.',
    primarySection: 'flows',
  },
  {
    id: 'cases',
    path: '/cases',
    title: '207 Audited Cases & Sortable Master Ledger (2000–2026) | California Audit',
    description:
      'Compare all 207 audited California fraud, improper payment, unverified outcome, and cost overrun cases (2000–2026) with Era/Domain filters, Log/Linear scale, and CSV export.',
    primarySection: 'cases',
  },
  {
    id: 'regions',
    path: '/regions',
    title: 'California Regional Audit Map & 2001–2026 Timeline | California Audit',
    description:
      'Interactive 8-region California county & municipal audit map (LA, SF, Alameda, OC, San Diego, Sacramento, Central Valley, Inland Empire) plus 189 chronological accountability milestones.',
    primarySection: 'regions',
  },
  {
    id: 'politics',
    path: '/politics',
    title: 'Politicians, 85 Legal/Corruption Cases, Lobbying & Power Network | California Audit',
    description:
      'Explore 85 court-verified bipartisan California corruption, civil fraud & FPPC cases, $1.025B lobbying spend, 2026 Governor race & PACs, 12 state vendors, a 40-node relationship network, and 205 entities.',
    primarySection: 'politics',
  },
  {
    id: 'oversight',
    path: '/oversight',
    title: 'Oversight Ecosystem, Reforms & 1,177 Primary Sources | California Audit',
    description:
      'California State Auditor High-Risk list, 7 oversight agencies, structural root causes, legislative reforms tracker, and searchable archive of all 1,177 verified primary source URLs.',
    primarySection: 'oversight',
  },
];

const mountedViews = new Set(['overview']);
const mountingPromises = new Map();
const viewApis = {
  forensics: { activateTab() {} },
  cases: { applyTaxonomyFilter() {} },
  regions: { selectRegion() {}, focusEvent() {}, setTrack() {}, setOrder() {} },
  politics: { activateTab() {} },
};

async function mountView(viewId) {
  await ensureDatasetLoaded();

  if (viewId === 'forensics') {
    const { initForensicLab } = await import('./components/forensicLab.js');
    viewApis.forensics = runInitializer(
      'forensic lab',
      () =>
        initForensicLab(document.getElementById('forensic-lab'), dataset, {
          onOpenEntity: openEntitySafe,
          onOpenCase: openCaseSafe,
          onOpenCorruption: openCorruptionSafe,
          onOpenOrg990: openOrg990Safe,
        }),
      { activateTab() {} }
    );
    return;
  }

  if (viewId === 'money') {
    const [{ renderSankeyChart }, { renderBudgetTrajectoryChart, renderBudgetBreakdownChart }] =
      await Promise.all([
        import('./charts/sankeyChart.js'),
        import('./charts/budgetChart.js'),
      ]);
    runInitializer('sankey explorer', () => initSankeyExplorer(renderSankeyChart));
    runInitializer('budget section', () =>
      initBudgetSection(renderBudgetTrajectoryChart, renderBudgetBreakdownChart)
    );
    return;
  }

  if (viewId === 'cases') {
    const [{ renderComparisonChart }, { renderMasterLedger }] = await Promise.all([
      import('./charts/comparisonChart.js'),
      import('./components/masterLedger.js'),
    ]);
    const applyTaxonomyFilter = runInitializer(
      'cases explorer',
      () => initCasesExplorer(renderComparisonChart),
      () => {}
    );
    viewApis.cases = { applyTaxonomyFilter };
    runInitializer('master ledger', () =>
      renderMasterLedger(document.getElementById('master-ledger'), dataset.cases, taxonomyMap, {
        onSelectCase: openCaseSafe,
      })
    );
    return;
  }

  if (viewId === 'regions') {
    const [{ initRegionalExplorer }, { initTimelineExplorer }] = await Promise.all([
      import('./components/regionalExplorer.js'),
      import('./components/timelineExplorer.js'),
    ]);
    const regionalApi = runInitializer(
      'regional explorer',
      () =>
        initRegionalExplorer(document.getElementById('regional-explorer'), dataset, {
          onOpenCase: openCaseSafe,
          onOpenCorruption: openCorruptionSafe,
          onOpenEntity: openEntitySafe,
          taxonomyMap,
          casesById,
          corruptionById,
          entitiesById,
        }),
      { selectRegion() {}, getSelectedRegionId: () => null }
    );
    const timelineApi = runInitializer(
      'timeline explorer',
      () =>
        initTimelineExplorer(document.getElementById('timeline-explorer'), dataset, {
          onOpenCase: openCaseSafe,
          onOpenCorruption: openCorruptionSafe,
          casesById,
          corruptionById,
        }),
      { setTrack() {}, setOrder() {}, focusEvent() {} }
    );
    viewApis.regions = {
      selectRegion: (...args) => regionalApi.selectRegion(...args),
      focusEvent: (...args) => timelineApi.focusEvent(...args),
      setTrack: (...args) => timelineApi.setTrack(...args),
      setOrder: (...args) => timelineApi.setOrder(...args),
    };
    return;
  }

  if (viewId === 'politics') {
    const [{ renderPoliticsExplorer }, { renderNetworkGraph }, { renderEntityDirectory }] =
      await Promise.all([
        import('./components/politicsExplorer.js'),
        import('./charts/networkGraph.js'),
        import('./components/entityDirectory.js'),
      ]);
    viewApis.politics = runInitializer(
      'politics explorer',
      () =>
        renderPoliticsExplorer(document.getElementById('politics-explorer'), dataset.politics, {
          onSelectCorruption: openCorruptionSafe,
          onSelectSpender: (item) => dossierDialog.openSpender(item),
          onSelectMeasure: (item) => dossierDialog.openMeasure(item),
          onOpenCase: openCaseSafe,
          onOpenEntity: openEntitySafe,
          casesById,
          entitiesById,
        }),
      { activateTab() {} }
    );
    runInitializer('network explorer', () => initNetworkExplorer(renderNetworkGraph));
    runInitializer('entity directory', () =>
      renderEntityDirectory(document.getElementById('entity-directory'), dataset.entity_directory, {
        onSelectEntity: openEntitySafe,
      })
    );
    return;
  }

  if (viewId === 'oversight') {
    const { renderOversightTracker } = await import('./components/oversightTracker.js');
    runInitializer('oversight tracker', () =>
      renderOversightTracker(
        document.getElementById('oversight-tracker'),
        dataset.oversight_and_reforms,
        dataset.all_sources,
        casesById,
        {
          onSelectCase: openCaseSafe,
        }
      )
    );
  }
}

function ensureViewMounted(viewId) {
  if (mountedViews.has(viewId)) return Promise.resolve();
  if (mountingPromises.has(viewId)) return mountingPromises.get(viewId);

  const p = mountView(viewId)
    .then(() => {
      mountedViews.add(viewId);
    })
    .catch((err) => {
      console.error(`[California Audit] Failed to lazy-mount view "${viewId}":`, err);
    })
    .finally(() => {
      mountingPromises.delete(viewId);
    });

  mountingPromises.set(viewId, p);
  return p;
}

async function applyDeepLinkQuery(viewId, query) {
  if (!query || typeof query !== 'object') return;

  if (query.tab !== undefined) {
    const tabIdx = Number(query.tab);
    if (Number.isInteger(tabIdx) && tabIdx >= 0) {
      if (viewId === 'forensics') viewApis.forensics?.activateTab?.(tabIdx);
      if (viewId === 'politics') viewApis.politics?.activateTab?.(tabIdx);
    }
  }

  if (query.case) {
    await openCaseSafe(query.case);
  } else if (query.corruption) {
    await openCorruptionSafe(query.corruption);
  } else if (query.entity) {
    await openEntitySafe(query.entity);
  } else if (query.q) {
    await ensureDatasetLoaded();
    window.setTimeout(() => {
      globalSearchApi?.open?.();
      const input = document.querySelector('#search-dialog input[type="search"], #search-dialog .search-input');
      if (input) {
        input.value = query.q;
        input.dispatchEvent(new Event('input', { bubbles: true }));
      }
    }, 60);
  }
}

let router = null;
let globalSearchApi = null;

// Render Overview immediately from overview-lite.json (~9 KB)
runInitializer('hero section', () =>
  renderHeroSection({
    navigateTo: (viewId, opts) => router?.navigate(viewId, opts),
    openCasesWithTaxonomy: async (taxId) => {
      await router?.navigate('cases', { sectionId: 'cases' });
      viewApis.cases?.applyTaxonomyFilter?.(taxId);
    },
    openPoliticsTab: async (tabIndex) => {
      await router?.navigate('politics', { sectionId: 'politics' });
      viewApis.politics?.activateTab?.(tabIndex);
    },
  })
);

// Wire Global Search as soon as full dataset resolves (and prefetch in background immediately)
onDatasetReadyCallbacks.push((loadedDataset) => {
  globalSearchApi = runInitializer('global search', () =>
    initGlobalSearch(
      document.getElementById('search-dialog'),
      document.getElementById('global-search-trigger'),
      loadedDataset,
      {
        onOpenCase: openCaseSafe,
        onOpenCorruption: openCorruptionSafe,
        onOpenEntity: openEntitySafe,
        onOpenOrg990: openOrg990Safe,
        onSelectRegion: async (regionOrId) => {
          const regionId = typeof regionOrId === 'string' ? regionOrId : regionOrId?.id;
          await router.navigate('regions', { sectionId: 'regions' });
          if (!regionId) return;
          viewApis.regions?.selectRegion?.(regionId);
        },
        onJumpSection: async (sectionOrSelector, options = {}) => {
          if (!sectionOrSelector) return;
          const target = resolveSectionRoute(sectionOrSelector);
          await router.navigate(target.viewId, { sectionId: target.sectionId });

          if (typeof options.forensicTab === 'number') {
            viewApis.forensics?.activateTab?.(options.forensicTab);
          }
          if (typeof options.politicsTab === 'number') {
            viewApis.politics?.activateTab?.(options.politicsTab);
          }
          if (options.eventId) {
            window.setTimeout(() => viewApis.regions?.focusEvent?.(options.eventId), 120);
          }
        },
      }
    )
  );
});

// If user clicks Search before background fetch completes, load & open seamlessly
document.getElementById('global-search-trigger')?.addEventListener('click', async () => {
  if (globalSearchApi) return;
  await ensureDatasetLoaded();
  globalSearchApi?.open?.();
});

// Start non-blocking background fetch of full dataset immediately after Overview paints
ensureDatasetLoaded().catch(() => {});

router = initRouter({
  routes: SPA_ROUTES,
  defaultView: 'overview',
  async onRouteChange({ viewId, query }) {
    await ensureViewMounted(viewId);
    await applyDeepLinkQuery(viewId, query);
  },
});

runInitializer('subnav scroll sync', () => initSubnavScrollSync());
runInitializer('reading progress and back-to-top', () => initReadingProgressAndBackToTop());

