/**
 * California Public Spending Audit — Main Application Entry Point
 */
import dataset from './data/audit-dataset.json';
import { renderSankeyChart } from './charts/sankeyChart.js';
import { renderBudgetTrajectoryChart, renderBudgetBreakdownChart } from './charts/budgetChart.js';
import { renderComparisonChart } from './charts/comparisonChart.js';
import { createDossierDialog, escapeHtml, formatRangeShort } from './components/caseDialog.js';
import { renderPoliticsExplorer } from './components/politicsExplorer.js';
import { renderEntityDirectory } from './components/entityDirectory.js';
import { renderMasterLedger } from './components/masterLedger.js';
import { renderOversightTracker } from './components/oversightTracker.js';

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
// 2. Lookups & Helpers
// ==========================================================================
const taxonomyMap = new Map(dataset.taxonomy.map((t) => [t.id, t]));
const casesById = new Map(dataset.cases.map((c) => [c.id, c]));
const corruptionById = new Map(dataset.politics.corruption_cases.map((c) => [c.id, c]));
const entitiesById = new Map(dataset.entity_directory.map((e) => [e.id, e]));

const lookups = { taxonomyMap, casesById, corruptionById, entitiesById };

// ==========================================================================
// 3. Dossier Modal Dialog
// ==========================================================================
const dialogEl = document.getElementById('dossier-dialog');
const dossierDialog = createDossierDialog(dialogEl, dataset, lookups);

// ==========================================================================
// 4. Hero, Methodology, 6 Non-Overlapping KPIs & Taxonomy Bar
// ==========================================================================
function renderHeroSection(politicsApi, applyCasesTaxonomyFilter) {
  const { meta, headline_metrics, taxonomy, cases } = dataset;

  const asofEl = document.getElementById('masthead-asof');
  if (asofEl) asofEl.textContent = `As of ${meta.as_of_date}`;
  const footerAsof = document.getElementById('footer-asof');
  if (footerAsof) footerAsof.textContent = `Dataset verified as of ${meta.as_of_date}.`;

  const statStrip = document.getElementById('hero-stat-strip');
  if (statStrip) {
    const items = [
      { num: String(meta.stats.total_cases), label: 'Audited Cases' },
      { num: String(meta.stats.corruption_cases), label: 'Verified Legal / FPPC Cases' },
      { num: '$507.5B', label: 'FY 2026–27 All-Funds Baseline' },
      { num: String(meta.stats.high_risk_areas), label: 'Active High-Risk Areas' },
      { num: String(dataset.entity_directory.length), label: 'Cross-Audit Entities' },
      { num: String(meta.stats.unique_sources), label: 'Primary Source URLs' },
    ];
    statStrip.innerHTML = items
      .map((s) => `<div class="hero-stat-item"><span class="hero-stat-num">${escapeHtml(s.num)}</span><span class="hero-stat-label">${escapeHtml(s.label)}</span></div>`)
      .join('');
  }

  document.getElementById('methodology-note').textContent = meta.methodology_note;
  document.getElementById('non-additive-warning').textContent = meta.non_additive_warning;

  // Map each KPI card to a crisp action
  const kpiTargets = {
    'kpi-edd-pandemic-fraud': { type: 'case', id: 'edd-pandemic-ui-fraud', cta: 'Open EDD Dossier →' },
    'kpi-homelessness-unverified': { type: 'case', id: 'ca-homelessness-24b-state-audit', cta: 'Open Audit Dossier →' },
    'kpi-hsr-escalation': { type: 'case', id: 'ca-high-speed-rail-cost-overruns', cta: 'Open HSR Dossier →' },
    'kpi-confirmed-non-edd-fraud': { type: 'filter', taxonomyId: 'confirmed_fraud', cta: 'Filter Confirmed Fraud →' },
    'kpi-lobbying-spend': { type: 'politicsTab', tabIndex: 1, cta: 'View Lobbying Data →' },
    'kpi-budget-baseline': { type: 'section', selector: '#budget', cta: 'Explore Budget Scale →' },
  };

  const kpiGrid = document.getElementById('kpi-grid');
  kpiGrid.innerHTML = headline_metrics.map((m) => {
    const tax = taxonomyMap.get(m.taxonomy_id);
    const toneClass = tax ? `tone-${tax.color_key}` : 'tone-slate';
    const action = kpiTargets[m.id] || { type: 'section', selector: '#cases', cta: 'Explore →' };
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

  kpiGrid.addEventListener('click', (e) => {
    const card = e.target.closest('[data-kpi-id]');
    if (!card) return;
    const action = kpiTargets[card.dataset.kpiId];
    if (!action) return;
    if (action.type === 'case') {
      const target = casesById.get(action.id);
      if (target) dossierDialog.openCase(target);
    } else if (action.type === 'filter') {
      applyCasesTaxonomyFilter(action.taxonomyId);
      document.getElementById('cases')?.scrollIntoView({ behavior: 'smooth' });
    } else if (action.type === 'politicsTab') {
      politicsApi.activateTab(action.tabIndex);
      document.getElementById('politics')?.scrollIntoView({ behavior: 'smooth' });
    } else if (action.type === 'section') {
      document.querySelector(action.selector)?.scrollIntoView({ behavior: 'smooth' });
    }
  });

  // Interactive Taxonomy Bar
  const taxBar = document.getElementById('taxonomy-bar');
  taxBar.innerHTML = taxonomy.map((t) => {
    const count = t.id === 'legal_political'
      ? `${dataset.politics.top_lobbying_spenders.length - 1} spenders · ${dataset.politics.ballot_measure_spending.length} props`
      : `${cases.filter((c) => c.taxonomy_id === t.id).length} audit cases`;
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

  taxBar.addEventListener('click', (e) => {
    const pill = e.target.closest('[data-tax-filter]');
    if (!pill) return;
    const taxId = pill.dataset.taxFilter;
    if (taxId === 'legal_political') {
      politicsApi.activateTab(1);
      document.getElementById('politics')?.scrollIntoView({ behavior: 'smooth' });
    } else {
      applyCasesTaxonomyFilter(taxId);
      document.getElementById('cases')?.scrollIntoView({ behavior: 'smooth' });
    }
  });
}

// ==========================================================================
// 5. Interactive "Follow the Money" Sankey Explorer
// ==========================================================================
function initSankeyExplorer() {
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

    detailStrip.innerHTML = `<span class="detail-strip-placeholder">Hover or focus any node or ribbon to trace connected flows; click any element to inspect linked audit dossiers.</span>`;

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
function initBudgetSection() {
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
function initCasesExplorer() {
  const domainSel = document.getElementById('cases-domain-filter');
  const taxSel = document.getElementById('cases-taxonomy-filter');
  const searchInput = document.getElementById('cases-search-input');
  const excludeSubsetsCb = document.getElementById('cases-exclude-subsets');
  const resetBtn = document.getElementById('cases-reset-btn');
  const scaleButtons = [...document.querySelectorAll('#cases-filter-bar [data-scale]')];
  const countEl = document.getElementById('cases-count-summary');
  const chartStage = document.getElementById('comparison-chart');
  const cardsGrid = document.getElementById('case-cards-grid');

  let scaleMode = 'log';

  const domains = [...new Set(dataset.cases.map((c) => c.domain))].sort();
  domainSel.innerHTML = `<option value="all">All Domains (${dataset.cases.length})</option>` +
    domains.map((d) => `<option value="${escapeHtml(d)}">${escapeHtml(d)}</option>`).join('');

  const caseTaxonomies = dataset.taxonomy.filter((t) =>
    dataset.cases.some((c) => c.taxonomy_id === t.id)
  );
  taxSel.innerHTML = `<option value="all">All Spending Categories</option>` +
    caseTaxonomies.map((t) => `<option value="${escapeHtml(t.id)}">${escapeHtml(t.label)}</option>`).join('');

  function updateCasesView() {
    const domain = domainSel.value;
    const taxId = taxSel.value;
    const q = searchInput.value.trim().toLowerCase();
    const excludeSubsets = excludeSubsetsCb.checked;

    const filtered = dataset.cases
      .filter((c) => {
        if (domain !== 'all' && c.domain !== domain) return false;
        if (taxId !== 'all' && c.taxonomy_id !== taxId) return false;
        if (excludeSubsets && c.is_subset) return false;
        if (q) {
          const recip = (c.where_money_went || []).map((w) => `${w.entity} ${w.role}`).join(' ');
          const hay = `${c.title} ${c.short_title} ${c.agency} ${c.domain} ${c.summary} ${recip}`.toLowerCase();
          if (!hay.includes(q)) return false;
        }
        return true;
      })
      .sort((a, b) => (b.amount_high_usd || 0) - (a.amount_high_usd || 0));

    countEl.textContent = `Displaying ${filtered.length} of ${dataset.cases.length} audited cases (${scaleMode === 'log' ? 'Logarithmic' : 'Linear'} scale)${excludeSubsets ? ' · EDD inmate subset excluded' : ''}`;

    renderComparisonChart(chartStage, filtered, taxonomyMap, {
      scaleMode,
      onSelectCase: (item) => dossierDialog.openCase(item),
    });

    if (filtered.length === 0) {
      cardsGrid.innerHTML = '<p class="mono-meta">No audited cases match the active filters.</p>';
      return;
    }

    cardsGrid.innerHTML = filtered.map((c) => {
      const tax = taxonomyMap.get(c.taxonomy_id);
      const toneClass = tax ? `tone-${tax.color_key}` : 'tone-slate';
      const topRecip = c.where_money_went?.[0];
      return `
        <article class="case-card ${toneClass}">
          <div>
            <div class="case-card-badges">
              <span class="badge ${toneClass}"><span class="badge-dot" aria-hidden="true"></span>${escapeHtml(tax?.short_label || c.severity_label)}</span>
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
  }

  domainSel.addEventListener('change', updateCasesView);
  taxSel.addEventListener('change', updateCasesView);
  searchInput.addEventListener('input', updateCasesView);
  excludeSubsetsCb.addEventListener('change', updateCasesView);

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
    domainSel.value = 'all';
    taxSel.value = 'all';
    searchInput.value = '';
    excludeSubsetsCb.checked = true;
    updateCasesView();
  });

  cardsGrid.addEventListener('click', (e) => {
    const btn = e.target.closest('[data-open-case-card]');
    if (!btn) return;
    const target = casesById.get(btn.dataset.openCaseCard);
    if (target) dossierDialog.openCase(target);
  });

  updateCasesView();

  return function applyTaxonomyFilter(taxId) {
    domainSel.value = 'all';
    taxSel.value = taxId;
    searchInput.value = '';
    updateCasesView();
  };
}

// ==========================================================================
// 8. Sticky Nav Active Section Highlight
// ==========================================================================
function initActiveNavObserver() {
  const navLinks = [...document.querySelectorAll('.site-nav .nav-link')];
  const sections = navLinks
    .map((link) => document.querySelector(link.getAttribute('href')))
    .filter(Boolean);

  if (sections.length === 0) return;

  const linkById = new Map(navLinks.map((l) => [l.getAttribute('href').slice(1), l]));
  let ticking = false;

  function updateActiveNav() {
    ticking = false;
    const mastheadH = document.querySelector('.site-masthead')?.getBoundingClientRect().height || 100;
    const probeY = mastheadH + 48;
    let activeId = sections[0].id;

    for (const sec of sections) {
      const rect = sec.getBoundingClientRect();
      if (rect.top <= probeY) {
        activeId = sec.id;
      }
    }

    // If scrolled near the bottom of the page, activate the final section
    if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 40) {
      activeId = sections[sections.length - 1].id;
    }

    for (const link of navLinks) {
      link.classList.toggle('is-active', link === linkById.get(activeId));
    }
  }

  window.addEventListener(
    'scroll',
    () => {
      if (!ticking) {
        ticking = true;
        window.requestAnimationFrame(updateActiveNav);
      }
    },
    { passive: true }
  );
  window.addEventListener('resize', updateActiveNav, { passive: true });
  updateActiveNav();
}

// ==========================================================================
// 9. Bootstrap Application
// ==========================================================================
initThemeToggle();

const politicsApi = renderPoliticsExplorer(
  document.getElementById('politics-explorer'),
  dataset.politics,
  {
    onSelectCorruption: (item) => dossierDialog.openCorruptionCase(item),
    onSelectSpender: (item) => dossierDialog.openSpender(item),
    onSelectMeasure: (item) => dossierDialog.openMeasure(item),
  }
);

const applyCasesTaxonomyFilter = initCasesExplorer();

renderHeroSection(politicsApi, applyCasesTaxonomyFilter);
initSankeyExplorer();
initBudgetSection();

renderEntityDirectory(document.getElementById('entity-directory'), dataset.entity_directory, {
  onSelectEntity: (ent) => dossierDialog.openEntity(ent),
});

renderMasterLedger(document.getElementById('master-ledger'), dataset.cases, taxonomyMap, {
  onSelectCase: (c) => dossierDialog.openCase(c),
});

renderOversightTracker(
  document.getElementById('oversight-tracker'),
  dataset.oversight_and_reforms,
  dataset.all_sources,
  casesById,
  {
    onSelectCase: (c) => dossierDialog.openCase(c),
  }
);

initActiveNavObserver();
