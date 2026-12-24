/**
 * Phase 3: Original Forensic Discoveries Lab — Pure-SVG Data Visualizations
 *
 * Strictly zero external charting dependencies. Uses CSS custom properties from
 * `src/styles/tokens.css` and shared utilities from `src/charts/helpers.js` so
 * all four visualizations adapt cleanly to Light Archival Paper and Dark Slate
 * themes, keyboard navigation, and screen-reader tabular fallbacks.
 *
 * Exports:
 *  1. renderNonprofit990Chart(container, nonprofit990, { mode = 'revenue_growth', onSelectOrg } = {})
 *  2. renderItOverrunChart(container, payrollAndIt)
 *  3. renderOvertimeChart(container, payrollAndIt)
 *  4. renderLeverageRatioChart(container, politicalNexus)
 */

import {
  bindKeyboardActivate,
  createTooltip,
  ensureChartStyles,
  escapeHtml,
  formatCurrencyShort,
  getColorVar,
  hideTooltip,
  positionTooltip,
  positionTooltipForElement,
  svgEl,
  truncateText,
} from './helpers.js';

let forensicInstanceCounter = 0;

/* -------------------------------------------------------------------------- */
/*  Formatting & Data Normalization Helpers                                   */
/* -------------------------------------------------------------------------- */

function safeNum(value, fallback = null) {
  if (value === null || value === undefined || value === '') return fallback;
  const n = Number(value);
  return Number.isFinite(n) ? n : fallback;
}

function formatPct(value, decimals = 1) {
  const n = safeNum(value);
  if (n === null) return 'N/A';
  return `${n.toFixed(decimals)}%`;
}

function formatMultiple(value, decimals = 2) {
  const n = safeNum(value);
  if (n === null) return 'N/A';
  return `${n.toFixed(decimals)}×`;
}

function formatUsdExact(value) {
  const n = safeNum(value);
  if (n === null) return 'N/A';
  return `$${Math.round(n).toLocaleString('en-US')}`;
}

function formatMillions(millions, { signed = false } = {}) {
  const n = safeNum(millions);
  if (n === null) return 'N/A';
  return formatCurrencyShort(n * 1e6, { signed });
}

function computeMedian(values) {
  const nums = values.map((v) => safeNum(v)).filter((v) => v !== null).sort((a, b) => a - b);
  if (nums.length === 0) return null;
  const mid = Math.floor(nums.length / 2);
  return nums.length % 2 === 1 ? nums[mid] : (nums[mid - 1] + nums[mid]) / 2;
}

function shortenOrgName(name) {
  return String(name || '')
    .replace('Special Service for Groups, Inc. (SSG)', 'Special Service for Groups (SSG)')
    .replace('People Assisting The Homeless (PATH)', 'People Assisting Homeless (PATH)')
    .replace('Episcopal Community Services of San Francisco (ECS)', 'Episcopal Community Svcs (ECS)')
    .replace("St. Vincent de Paul Village, Inc. (d/b/a Father Joe's Villages)", "Father Joe's Villages (SVdP)")
    .replace('Tenderloin Neighborhood Development Corporation (TNDC)', 'Tenderloin Neighborhood (TNDC)')
    .replace('Community Housing Partnership (d/b/a HomeRise)', 'HomeRise (CHP)')
    .replace('Weingart Center Association', 'Weingart Center Assoc.');
}

function shortenItProjectName(name) {
  return String(name || '')
    .replace('CWS-CARES (Child Welfare Services Automation)', 'CWS-CARES (Child Welfare)')
    .replace('EDDNext Unemployment & Disability IT Modernization', 'EDDNext UI/DI Modernization')
    .replace('California State Payroll System (CSPS)', 'CA State Payroll System (CSPS)')
    .replace('FI$Cal (Financial Information System for California)', 'FI$Cal Financial System')
    .replace('DMV Digital eXperience Platform (DXP)', 'DMV Digital eXperience (DXP)')
    .replace('my|CalPERS (Pension System Resumption / PSR)', 'my|CalPERS Pension System')
    .replace('California Court Case Management System (CCMS)', 'Court Case Mgmt System (CCMS)')
    .replace('21st Century Project / MyCalPAYS (Scrapped Payroll System)', '21st Century / MyCalPAYS')
    .replace('EDD Unemployment Insurance Modernization (UI Mod, 2006–2015)', 'EDD UI Modernization (2006–15)')
    .replace('BreEZe Occupational Licensing System', 'BreEZe Licensing System')
    .replace('SFUSD EMPowerSF Payroll & HR System', 'SFUSD EMPowerSF Payroll')
    .replace('SANDAG SR-125 / I-15 Back-Office Tolling System (BOS)', 'SANDAG SR-125 Tolling BOS');
}

function shortenAgency(agency) {
  return String(agency || '')
    .replace('City of Los Angeles (LAFD)', 'LAFD')
    .replace('City and County of San Francisco (SFPD)', 'SFPD')
    .replace('City and County of San Francisco (Sheriff)', 'SF Sheriff')
    .replace('State of California (California Highway Patrol)', 'CHP')
    .replace('City of Los Angeles (LADWP)', 'LADWP')
    .replace('City of Los Angeles (LAPD)', 'LAPD')
    .replace('State of California (CDCR)', 'CDCR')
    .replace('Judicial Council / Administrative Office of the Courts', 'Judicial Council')
    .replace('San Francisco Unified School District (SFUSD)', 'SFUSD')
    .replace('San Diego Association of Governments (SANDAG)', 'SANDAG')
    .replace('Employment Development Department (EDD)', 'EDD')
    .replace('Department of Motor Vehicles (DMV)', 'DMV')
    .replace('Department of Consumer Affairs (DCA)', 'DCA')
    .replace("State Controller's Office (SCO) / CalHR", 'SCO / CalHR')
    .replace("State Controller's Office (SCO)", 'SCO');
}

function shortenArena(arena) {
  return String(arena || '')
    .replace('State Civil-Service Payroll & Homecare / IHSS Budget (SEIU, 2023–2026)', 'SEIU · State Payroll & IHSS')
    .replace('State Corrections & Prison Operations (CCPOA, 2001–2025)', 'CCPOA · CDCR Corrections')
    .replace('Oil & Gas Refining, Fuel Taxes & Climate Rules (2023–2024)', 'Oil & Gas · Fuels & Climate')
    .replace('Statewide Macro Benchmark: All CA Lobbying vs. Two-Year Enacted Budget (2023–2024)', 'Statewide Lobbying Benchmark')
    .replace('Residential Rental Housing & Rent Control (Prop 33, 2024)', 'Prop 33 · Rental Housing')
    .replace('Healthcare / Medi-Cal MCO Tax (Prop 35, 2024)', 'Prop 35 · Medi-Cal MCO Tax')
    .replace('2024 State General Obligation Bonds (Props 1, 2 & 4)', 'Props 1, 2 & 4 · 2024 GO Bonds')
    .replace('Public K-14 Education Permanent Income Surtax (Prop 3, 2026 — CTA)', 'Prop 3 · K-14 Ed Surtax (CTA)')
    .replace('Investor-Owned Electric & Gas Utilities (Big-3 IOUs, 2019–2026)', 'Big-3 IOUs · CPUC & Wildfire')
    .replace('Tech & Venture Billionaire Wealth Tax (Prop 40, 2026)', 'Prop 40 · Billionaire Wealth Tax');
}

function appendBadgePill(parent, { x, y, width = 76, height = 18, label, tone, tint }) {
  parent.appendChild(
    svgEl('rect', {
      x: x.toFixed(1),
      y: y.toFixed(1),
      width,
      height,
      rx: 3,
      fill: tint,
      stroke: tone,
      'stroke-width': 0.9,
    })
  );
  parent.appendChild(
    svgEl(
      'text',
      {
        x: (x + width / 2).toFixed(1),
        y: (y + 12.2).toFixed(1),
        'text-anchor': 'middle',
        fill: tone,
        'font-size': 8.6,
        'font-weight': 700,
        class: 'ca-mono',
      },
      label
    )
  );
}

/* -------------------------------------------------------------------------- */
/*  1. IRS Form 990 Nonprofit Growth & Fraud Fingerprint Chart                */
/* -------------------------------------------------------------------------- */

function getOrgBadgeSpec(org) {
  if (org.cohort === 'fraud_comparator') {
    return {
      label: 'DOJ FRAUD',
      tone: getColorVar('crimson'),
      tint: 'var(--tint-crimson, #fef2f2)',
      shortStatus: 'DOJ Criminal Fraud · 0 FAC Audits',
    };
  }
  if (org.has_fac_control_flags_2019_2025) {
    return {
      label: 'FAC FLAG',
      tone: getColorVar('amber'),
      tint: 'var(--tint-amber, #fff7ed)',
      shortStatus: 'FAC Single Audit Control Flag',
    };
  }
  if (org.has_municipal_or_doj_flag) {
    return {
      label: 'AUDIT NOTE',
      tone: getColorVar('ochre'),
      tint: 'var(--tint-ochre, #fefce8)',
      shortStatus: 'Clean FAC; Municipal/Subcontractor Note',
    };
  }
  return {
    label: 'CLEAN FAC',
    tone: getColorVar('sage'),
    tint: 'var(--tint-sage, #ecfdf5)',
    shortStatus: 'Clean Federal Single Audits',
  };
}

/**
 * Render the interactive IRS Form 990 & FAC Single Audit visualization across
 * 16 organizations (14 major CA homelessness providers + 2 DOJ-verified criminal
 * fraud comparators separated by a crisp horizontal divider).
 *
 * Supports two interactive modes toggled in-place or initialized via `{ mode }`:
 *  - 'revenue_growth' (default): Earliest FY baseline dot -> Latest FY bar/dot on Log10 scale
 *  - 'fraud_fingerprint': Paired Self-Reported Program % vs. Objective Non-Exec Payroll % (Line 7)
 *
 * @param {HTMLElement} container
 * @param {any} nonprofit990
 * @param {{ mode?: 'revenue_growth' | 'fraud_fingerprint', onSelectOrg?: (org: any) => void }} [options]
 */
export function renderNonprofit990Chart(
  container,
  nonprofit990,
  { mode = 'revenue_growth', onSelectOrg } = {}
) {
  if (!container) return;
  ensureChartStyles();
  container.innerHTML = '';

  const rawOrgs = Array.isArray(nonprofit990)
    ? nonprofit990
    : Array.isArray(nonprofit990?.organizations)
      ? nonprofit990.organizations
      : [];

  if (rawOrgs.length === 0) {
    container.innerHTML = '<div class="ca-empty-state">No IRS Form 990 records available.</div>';
    return;
  }

  const headline = nonprofit990?.headline_metrics || {};
  const providers = rawOrgs
    .filter((o) => o && o.cohort !== 'fraud_comparator')
    .sort((a, b) => (safeNum(b.latest_revenue_usd, 0) || 0) - (safeNum(a.latest_revenue_usd, 0) || 0));
  const comparators = rawOrgs
    .filter((o) => o && o.cohort === 'fraud_comparator')
    .sort((a, b) => (safeNum(b.latest_revenue_usd, 0) || 0) - (safeNum(a.latest_revenue_usd, 0) || 0));

  let activeMode = mode === 'fraud_fingerprint' ? 'fraud_fingerprint' : 'revenue_growth';

  const shell = document.createElement('div');
  shell.className = 'ca-chart-shell';
  container.appendChild(shell);

  const tooltip = createTooltip(shell);

  // Header with built-in segmented mode toggle
  const header = document.createElement('div');
  header.className = 'ca-chart-header';

  const titleGroup = document.createElement('div');
  titleGroup.className = 'ca-chart-title-group';
  const kickerEl = document.createElement('p');
  kickerEl.className = 'ca-chart-kicker';
  kickerEl.textContent = `IRS Form 990 & FAC Single Audit Forensics · ${providers.length} Major Providers + ${comparators.length} DOJ Fraud Comparators`;
  const subtitleEl = document.createElement('p');
  subtitleEl.className = 'ca-chart-subtitle';
  titleGroup.appendChild(kickerEl);
  titleGroup.appendChild(subtitleEl);

  const toggleGroup = document.createElement('div');
  toggleGroup.className = 'ca-segmented';
  toggleGroup.setAttribute('role', 'group');
  toggleGroup.setAttribute('aria-label', 'IRS Form 990 visualization view mode');

  const btnGrowth = document.createElement('button');
  btnGrowth.type = 'button';
  btnGrowth.className = 'ca-segmented-btn';
  btnGrowth.textContent = 'Revenue Growth (FY18–25)';

  const btnFingerprint = document.createElement('button');
  btnFingerprint.type = 'button';
  btnFingerprint.className = 'ca-segmented-btn';
  btnFingerprint.textContent = 'Fraud Fingerprint (Program vs. Payroll %)';

  toggleGroup.appendChild(btnGrowth);
  toggleGroup.appendChild(btnFingerprint);
  header.appendChild(titleGroup);
  header.appendChild(toggleGroup);
  shell.appendChild(header);

  const calloutEl = document.createElement('div');
  calloutEl.className = 'ca-callout-strip';
  shell.appendChild(calloutEl);

  const legendEl = document.createElement('div');
  legendEl.className = 'ca-chart-legend';
  shell.appendChild(legendEl);

  const svgWrap = document.createElement('div');
  svgWrap.className = 'ca-chart-svg-wrap';
  shell.appendChild(svgWrap);

  const tableHost = document.createElement('div');
  shell.appendChild(tableHost);

  const buildOrgTooltip = (org, accentColor) => {
    const badge = getOrgBadgeSpec(org);
    const earliestRev = formatCurrencyShort(org.earliest_revenue_usd);
    const latestRev = formatCurrencyShort(org.latest_revenue_usd);
    const multStr = formatMultiple(org.rev_multiple, 2);
    const govShare = org.gov_grant_share_pct != null ? `${Number(org.gov_grant_share_pct).toFixed(1)}%` : 'Not itemized on summary 990';
    const progPct = org.program_pct != null ? `${Number(org.program_pct).toFixed(2)}%` : 'Not itemized on summary 990';
    const wagePct = org.non_exec_wages_pct_expenses != null ? `${Number(org.non_exec_wages_pct_expenses).toFixed(2)}%` : 'N/A';
    const w2Staff = org.employees_w2_latest != null ? Number(org.employees_w2_latest).toLocaleString('en-US') : 'Not reported';

    tooltip.style.setProperty('--tooltip-accent', accentColor);
    tooltip.innerHTML = `
      <div class="ca-tooltip-kicker">${escapeHtml(org.cohort === 'fraud_comparator' ? 'DOJ Criminal Fraud Comparator' : 'Major CA Homelessness Provider')} · EIN ${escapeHtml(org.ein || 'N/A')}</div>
      <div class="ca-tooltip-title">${escapeHtml(org.name)}</div>
      <div class="ca-tooltip-value">${escapeHtml(earliestRev)} (${escapeHtml(org.earliest_fy || 'Earliest')}) → ${escapeHtml(latestRev)} (${escapeHtml(org.latest_fy || 'Latest')}) · ${escapeHtml(multStr)}</div>
      <div class="ca-tooltip-meta">
        <div><strong>Location:</strong> ${escapeHtml(org.city || 'California')}</div>
        <div><strong>Gov. Grant Share:</strong> ${escapeHtml(govShare)} · <strong>W-2 Staff:</strong> ${escapeHtml(w2Staff)}</div>
        <div><strong>Self-Reported Program %:</strong> ${escapeHtml(progPct)} · <strong>Non-Exec Payroll % (L7):</strong> ${escapeHtml(wagePct)}</div>
        <div><strong>Single Audit Status:</strong> ${escapeHtml(org.fac_single_audit_status || badge.shortStatus)}</div>
      </div>
      ${typeof onSelectOrg === 'function' ? '<div class="ca-tooltip-cta">Click to inspect IRS 990 dossier →</div>' : ''}
    `;
  };

  const renderMode = () => {
    hideTooltip(tooltip);
    const isGrowth = activeMode === 'revenue_growth';
    btnGrowth.setAttribute('aria-pressed', String(isGrowth));
    btnFingerprint.setAttribute('aria-pressed', String(!isGrowth));

    const earliestTotal = safeNum(headline.major_providers_earliest_revenue_usd, 397926342);
    const latestTotal = safeNum(headline.major_providers_latest_revenue_usd, 1177586676);
    const aggMult = safeNum(headline.major_providers_aggregate_multiple, 2.96);
    const facFlagCount = safeNum(headline.major_providers_with_fac_control_flags, 5);

    if (isGrowth) {
      subtitleEl.textContent =
        'Earliest FY baseline revenue → latest FY revenue (Log10 scale) with growth multiple, government-grant share, and Federal Audit Clearinghouse (FAC) control flags.';
      calloutEl.style.setProperty('--callout-accent', getColorVar('cobalt'));
      calloutEl.innerHTML = `
        <div>
          <strong>${providers.length} Major CA Homelessness Providers:</strong>
          Combined revenue surged from <strong>${escapeHtml(formatCurrencyShort(earliestTotal))}</strong> to <strong>${escapeHtml(formatCurrencyShort(latestTotal))}</strong>
          (${escapeHtml(aggMult.toFixed(2))}× aggregate; ${facFlagCount} of ${providers.length} flagged on FAC Single Audits).
          <em>${comparators.length} DOJ-verified criminal fraud comparators are separated below — never conflated with uncharged providers.</em>
        </div>
        <span class="ca-callout-metric">${escapeHtml(aggMult.toFixed(2))}×</span>
      `;
      legendEl.innerHTML = `
        <span class="ca-legend-item"><span class="ca-legend-swatch" style="border-radius:50%;background:var(--surface-card);border:2px solid var(--tone-cobalt)"></span>Earliest FY Baseline</span>
        <span class="ca-legend-item"><span class="ca-legend-swatch" style="border-radius:50%;background:var(--tone-cobalt)"></span>Latest FY (Clean / Growing)</span>
        <span class="ca-legend-item"><span class="ca-legend-swatch" style="border-radius:50%;background:var(--tone-amber)"></span>FAC Single Audit Flagged</span>
        <span class="ca-legend-item"><span class="ca-legend-swatch" style="border-radius:50%;background:var(--tone-slate)"></span>Revenue Contraction</span>
        <span class="ca-legend-item"><span class="ca-legend-swatch" style="border-radius:50%;background:var(--tone-crimson)"></span>DOJ Fraud Comparator</span>
        <span class="ca-legend-item ca-mono" style="margin-left:auto;font-size:0.72rem">LOG10 SCALE ($300K – $350M)</span>
      `;
    } else {
      subtitleEl.textContent =
        'Forensic comparison of self-reported Program Expense % (easily inflated on Form 990) vs. objective Non-Executive W-2 Payroll % (Part IX Line 7).';
      calloutEl.style.setProperty('--callout-accent', getColorVar('crimson'));
      calloutEl.innerHTML = `
        <div>
          <strong>Why Program % Alone Fails Fraud Detection:</strong>
          Viet America Society self-reported <strong>96.27%</strong> program spending (highest in cohort) while spending just <strong>4.13%</strong> on non-executive W-2 payroll (Abundant Blessings: <strong>5.46%</strong>),
          versus <strong>29.7%–57.2%</strong> at legitimate direct-service providers.
        </div>
        <span class="ca-callout-metric">4.1% vs. 29.7–57.2%</span>
      `;
      legendEl.innerHTML = `
        <span class="ca-legend-item"><span class="ca-legend-swatch" style="background:var(--tone-slate);opacity:0.55"></span>Self-Reported Program %</span>
        <span class="ca-legend-item"><span class="ca-legend-swatch" style="background:var(--tone-cobalt)"></span>Objective Non-Exec Payroll % (Direct Provider)</span>
        <span class="ca-legend-item"><span class="ca-legend-swatch" style="background:var(--tone-ochre)"></span>Intermediary / Housing Conduit (&lt;25% W-2)</span>
        <span class="ca-legend-item"><span class="ca-legend-swatch" style="background:var(--tone-crimson)"></span>DOJ Fraud Shell (&lt;6% W-2 Payroll)</span>
      `;
    }

    // Shared layout geometry
    const W = 1040;
    const ROW_H = isGrowth ? 42 : 46;
    const DIVIDER_H = 38;
    const M = { top: isGrowth ? 32 : 48, right: 284, bottom: 32, left: 264 };
    const plotW = W - M.left - M.right; // 492px
    const providersBlockH = providers.length * ROW_H;
    const hasComparators = comparators.length > 0;
    const plotH = providersBlockH + (hasComparators ? DIVIDER_H + comparators.length * ROW_H : 0);
    const H = M.top + plotH + M.bottom;

    svgWrap.innerHTML = '';
    const ariaLabel = isGrowth
      ? `Horizontal revenue growth range chart of ${providers.length} major California homelessness nonprofits and ${comparators.length} DOJ-verified criminal fraud comparators on a Log10 scale.`
      : `Paired horizontal bar chart comparing self-reported program percentage against objective non-executive W-2 payroll percentage across ${rawOrgs.length} organizations.`;

    const svg = svgEl('svg', {
      class: 'ca-chart-svg',
      viewBox: `0 0 ${W} ${H}`,
      role: 'img',
      'aria-label': ariaLabel,
    });
    svg.appendChild(
      svgEl(
        'title',
        {},
        isGrowth
          ? 'IRS Form 990 Revenue Growth & Single Audit Status (16 Organizations)'
          : 'IRS Form 990 Fraud Fingerprint: Self-Reported Program % vs. Non-Executive Payroll %'
      )
    );

    // Scales & gridlines
    const LOG_MIN = 3e5; // $300K
    const LOG_MAX = 3.5e8; // $350M
    const logMinVal = Math.log10(LOG_MIN);
    const logMaxVal = Math.log10(LOG_MAX);

    const xGrowth = (usd) => {
      const v = safeNum(usd, LOG_MIN);
      const clamped = Math.max(LOG_MIN, Math.min(LOG_MAX, v));
      return M.left + ((Math.log10(clamped) - logMinVal) / (logMaxVal - logMinVal)) * plotW;
    };

    const xPct = (pct) => {
      const v = Math.max(0, Math.min(100, safeNum(pct, 0)));
      return M.left + (v / 100) * plotW;
    };

    const gridLayer = svgEl('g', { 'aria-hidden': 'true' });

    if (isGrowth) {
      const ticks = [5e5, 1e6, 5e6, 1e7, 5e7, 1e8, 3e8];
      for (const t of ticks) {
        const x = xGrowth(t);
        gridLayer.appendChild(
          svgEl('line', {
            x1: x.toFixed(1),
            y1: M.top - 4,
            x2: x.toFixed(1),
            y2: M.top + plotH + 4,
            stroke: 'var(--rule, #dcd5c9)',
            'stroke-width': 0.85,
            'stroke-dasharray': '3 3',
          })
        );
        const lbl = formatCurrencyShort(t);
        gridLayer.appendChild(
          svgEl(
            'text',
            {
              x: x.toFixed(1),
              y: M.top - 11,
              'text-anchor': 'middle',
              fill: 'var(--ink-muted, #4e5664)',
              'font-size': 10,
              class: 'ca-mono',
            },
            lbl
          )
        );
        gridLayer.appendChild(
          svgEl(
            'text',
            {
              x: x.toFixed(1),
              y: H - 10,
              'text-anchor': 'middle',
              fill: 'var(--ink-muted, #4e5664)',
              'font-size': 10,
              class: 'ca-mono',
            },
            lbl
          )
        );
      }
      // Left plot border
      gridLayer.appendChild(
        svgEl('line', {
          x1: M.left,
          y1: M.top - 4,
          x2: M.left,
          y2: M.top + plotH + 4,
          stroke: 'var(--rule, #dcd5c9)',
          'stroke-width': 1.2,
        })
      );
    } else {
      // <10% fraud-shell payroll zone tint
      gridLayer.appendChild(
        svgEl('rect', {
          x: M.left,
          y: M.top,
          width: (xPct(10) - M.left).toFixed(1),
          height: plotH,
          fill: 'var(--tint-crimson, #fef2f2)',
          opacity: '0.78',
        })
      );

      // Top callout pills (y = 2..20, completely clear of percentage ticks at y = 37)
      appendBadgePill(gridLayer, {
        x: M.left,
        y: 3,
        width: 112,
        height: 18,
        label: '<10% SHELL ZONE',
        tone: getColorVar('crimson'),
        tint: 'var(--tint-crimson, #fef2f2)',
      });

      const ticks = [0, 20, 40, 60, 80, 100];
      for (const t of ticks) {
        const x = xPct(t);
        gridLayer.appendChild(
          svgEl('line', {
            x1: x.toFixed(1),
            y1: M.top - 4,
            x2: x.toFixed(1),
            y2: M.top + plotH + 4,
            stroke: 'var(--rule, #dcd5c9)',
            'stroke-width': t === 0 ? 1.25 : 0.85,
            'stroke-dasharray': t === 0 ? null : '3 3',
          })
        );
        const lbl = `${t}%`;
        gridLayer.appendChild(
          svgEl(
            'text',
            {
              x: x.toFixed(1),
              y: M.top - 11,
              'text-anchor': 'middle',
              fill: 'var(--ink-muted, #4e5664)',
              'font-size': 10,
              class: 'ca-mono',
            },
            lbl
          )
        );
        gridLayer.appendChild(
          svgEl(
            'text',
            {
              x: x.toFixed(1),
              y: H - 10,
              'text-anchor': 'middle',
              fill: 'var(--ink-muted, #4e5664)',
              'font-size': 10,
              class: 'ca-mono',
            },
            lbl
          )
        );
      }

      // Direct-service payroll floor reference line at 29.7%
      const xFloor = xPct(29.7);
      gridLayer.appendChild(
        svgEl('line', {
          x1: xFloor.toFixed(1),
          y1: M.top - 4,
          x2: xFloor.toFixed(1),
          y2: M.top + plotH + 4,
          stroke: getColorVar('cobalt'),
          'stroke-width': 1.35,
          'stroke-dasharray': '4 3',
          opacity: '0.76',
        })
      );
      appendBadgePill(gridLayer, {
        x: xFloor - 4,
        y: 3,
        width: 154,
        height: 18,
        label: 'DIRECT FLOOR · 29.7%',
        tone: getColorVar('cobalt'),
        tint: 'var(--tint-cobalt, #eff6ff)',
      });
    }

    // Column headers on right side
    gridLayer.appendChild(
      svgEl(
        'text',
        {
          x: M.left + plotW + 18,
          y: M.top - 11,
          'text-anchor': 'start',
          fill: 'var(--ink-muted, #4e5664)',
          'font-size': 9.5,
          'font-weight': 600,
          class: 'ca-mono',
        },
        isGrowth ? 'LATEST · GROWTH · GOV %' : 'PROGRAM % / W-2 PAYROLL %'
      )
    );
    gridLayer.appendChild(
      svgEl(
        'text',
        {
          x: W - 44,
          y: M.top - 11,
          'text-anchor': 'middle',
          fill: 'var(--ink-muted, #4e5664)',
          'font-size': 9.5,
          'font-weight': 600,
          class: 'ca-mono',
        },
        'AUDIT'
      )
    );

    svg.appendChild(gridLayer);

    // Helper to render one organization row
    const renderOrgRow = (org, y, showTopRule) => {
      const isFraud = org.cohort === 'fraud_comparator';
      const badge = getOrgBadgeSpec(org);
      const earliestUsd = safeNum(org.earliest_revenue_usd, 0);
      const latestUsd = safeNum(org.latest_revenue_usd, 0);
      const isContraction = latestUsd < earliestUsd;

      const rowColor = isFraud
        ? getColorVar('crimson')
        : isGrowth
          ? org.has_fac_control_flags_2019_2025
            ? getColorVar('amber')
            : isContraction
              ? getColorVar('slate')
              : getColorVar('cobalt')
          : (safeNum(org.non_exec_wages_pct_expenses, 0) || 0) < 25
            ? getColorVar('ochre')
            : getColorVar('cobalt');

      const shortName = truncateText(shortenOrgName(org.name), 31);
      const subMeta = truncateText(`${org.ein || 'N/A'} · ${org.city || ''}`, 33);

      const g = svgEl('g', {
        class: 'ca-interactive',
        role: typeof onSelectOrg === 'function' ? 'button' : 'group',
        tabindex: '0',
        'aria-label': `${org.name} (EIN ${org.ein || 'N/A'}): ${formatCurrencyShort(earliestUsd)} to ${formatCurrencyShort(latestUsd)} (${formatMultiple(org.rev_multiple)}). Non-exec payroll ${formatPct(org.non_exec_wages_pct_expenses)}. ${badge.shortStatus}.`,
      });

      if (showTopRule) {
        g.appendChild(
          svgEl('line', {
            x1: 0,
            y1: y,
            x2: W,
            y2: y,
            stroke: 'var(--rule, #dcd5c9)',
            'stroke-width': 0.5,
            opacity: '0.55',
          })
        );
      }

      if (isFraud) {
        g.appendChild(
          svgEl('rect', {
            x: 0,
            y: y + 1,
            width: W,
            height: ROW_H - 2,
            fill: 'var(--tint-crimson, #fef2f2)',
            opacity: '0.45',
          })
        );
      }

      g.appendChild(
        svgEl('rect', {
          class: 'ca-row-hit',
          x: 0,
          y: y + 1,
          width: W,
          height: ROW_H - 2,
          rx: 2,
        })
      );

      // Left axis label: Name + EIN/City
      g.appendChild(
        svgEl(
          'text',
          {
            x: M.left - 12,
            y: y + (isGrowth ? 17 : 18),
            'text-anchor': 'end',
            fill: isFraud ? getColorVar('crimson') : 'var(--ink, #151921)',
            'font-size': 11.4,
            'font-weight': 600,
          },
          shortName
        )
      );

      g.appendChild(
        svgEl(
          'text',
          {
            x: M.left - 12,
            y: y + (isGrowth ? 31 : 33),
            'text-anchor': 'end',
            fill: 'var(--ink-muted, #4e5664)',
            'font-size': 9.2,
            class: 'ca-mono',
          },
          subMeta
        )
      );

      if (isGrowth) {
        const cy = y + ROW_H / 2;
        const x0 = xGrowth(earliestUsd);
        const x1 = xGrowth(latestUsd);
        const xLeft = Math.min(x0, x1);
        const xRight = Math.max(x0, x1);

        // Subtle baseline track showing absolute latest revenue scale
        g.appendChild(
          svgEl('rect', {
            x: M.left,
            y: (cy - 5).toFixed(1),
            width: Math.max(2, x1 - M.left).toFixed(1),
            height: 10,
            rx: 2,
            fill: rowColor,
            opacity: '0.14',
          })
        );

        // Connecting range bar (earliest -> latest)
        g.appendChild(
          svgEl('rect', {
            x: xLeft.toFixed(1),
            y: (cy - 3.5).toFixed(1),
            width: Math.max(2, xRight - xLeft).toFixed(1),
            height: 7,
            rx: 3.5,
            fill: rowColor,
            opacity: isContraction ? '0.55' : '0.88',
          })
        );

        // Earliest baseline hollow dot
        g.appendChild(
          svgEl('circle', {
            cx: x0.toFixed(1),
            cy: cy.toFixed(1),
            r: 4.5,
            fill: 'var(--surface-card, #ffffff)',
            stroke: rowColor,
            'stroke-width': 2,
          })
        );

        // Latest FY solid endpoint dot
        g.appendChild(
          svgEl('circle', {
            cx: x1.toFixed(1),
            cy: cy.toFixed(1),
            r: 5.5,
            fill: rowColor,
            stroke: 'var(--surface-card, #ffffff)',
            'stroke-width': 1.25,
          })
        );

        // Right-hand value summary (dedicated column: M.left + plotW + 10 = 774 .. 948)
        const latestStr = formatCurrencyShort(latestUsd);
        const multStr = org.rev_multiple != null ? `${Number(org.rev_multiple).toFixed(2)}×` : 'N/A';
        const govStr =
          org.gov_grant_share_pct != null ? `${Math.round(Number(org.gov_grant_share_pct))}% gov` : 'gov N/A';

        g.appendChild(
          svgEl(
            'text',
            {
              x: M.left + plotW + 18,
              y: y + 18,
              'text-anchor': 'start',
              fill: 'var(--ink, #151921)',
              'font-size': 10.8,
              'font-weight': 700,
              class: 'ca-mono',
            },
            `${latestStr} · ${multStr}`
          )
        );

        g.appendChild(
          svgEl(
            'text',
            {
              x: M.left + plotW + 18,
              y: y + 32,
              'text-anchor': 'start',
              fill: 'var(--ink-muted, #4e5664)',
              'font-size': 9.4,
              class: 'ca-mono',
            },
            `${org.earliest_fy || ''}→${org.latest_fy || ''} · ${govStr}`
          )
        );
      } else {
        // Fraud Fingerprint: Paired horizontal bars (Top = Self-Reported Program %, Bottom = Non-Exec Payroll %)
        const progVal = safeNum(org.program_pct);
        const wageVal = safeNum(org.non_exec_wages_pct_expenses, 0);

        const topBarY = y + 9;
        const botBarY = y + 24;
        const barH = 10;

        if (progVal !== null) {
          g.appendChild(
            svgEl('rect', {
              x: M.left,
              y: topBarY,
              width: Math.max(2, xPct(progVal) - M.left).toFixed(1),
              height: barH,
              rx: 2,
              fill: getColorVar('slate'),
              opacity: '0.52',
            })
          );
        } else {
          // Clean placeholder track when Form 990 summary omitted functional breakdown
          g.appendChild(
            svgEl('rect', {
              x: M.left,
              y: topBarY,
              width: 142,
              height: barH,
              rx: 2,
              fill: 'none',
              stroke: 'var(--rule, #dcd5c9)',
              'stroke-width': 1,
              'stroke-dasharray': '3 2',
            })
          );
          g.appendChild(
            svgEl(
              'text',
              {
                x: M.left + 6,
                y: topBarY + 8,
                'text-anchor': 'start',
                fill: 'var(--ink-muted, #4e5664)',
                'font-size': 8.5,
                class: 'ca-mono',
              },
              'Program % not itemized'
            )
          );
        }

        // Objective Non-Exec Payroll % (Part IX Line 7)
        g.appendChild(
          svgEl('rect', {
            x: M.left,
            y: botBarY,
            width: Math.max(3, xPct(wageVal) - M.left).toFixed(1),
            height: barH + 1,
            rx: 2,
            fill: rowColor,
            opacity: '0.92',
          })
        );

        // Right-hand paired numeric callouts
        g.appendChild(
          svgEl(
            'text',
            {
              x: M.left + plotW + 18,
              y: topBarY + 8.5,
              'text-anchor': 'start',
              fill: 'var(--ink-muted, #4e5664)',
              'font-size': 9.8,
              class: 'ca-mono',
            },
            `Prog: ${progVal !== null ? `${progVal.toFixed(1)}%` : 'N/A'}`
          )
        );

        g.appendChild(
          svgEl(
            'text',
            {
              x: M.left + plotW + 18,
              y: botBarY + 9.5,
              'text-anchor': 'start',
              fill: isFraud ? getColorVar('crimson') : 'var(--ink, #151921)',
              'font-size': 10.4,
              'font-weight': 700,
              class: 'ca-mono',
            },
            `W-2 Payroll: ${wageVal.toFixed(1)}%`
          )
        );
      }

      // Crisp FAC / DOJ Status Badge Pill in dedicated right column (x = 958..1034)
      appendBadgePill(g, {
        x: W - 82,
        y: y + (ROW_H - 18) / 2,
        width: 76,
        height: 18,
        label: badge.label,
        tone: badge.tone,
        tint: badge.tint,
      });

      const showTip = (e, useElem) => {
        buildOrgTooltip(org, rowColor);
        if (useElem) positionTooltipForElement(tooltip, shell, g);
        else positionTooltip(tooltip, shell, e.clientX, e.clientY);
      };

      g.addEventListener('pointerenter', (e) => showTip(e, false));
      g.addEventListener('pointermove', (e) => positionTooltip(tooltip, shell, e.clientX, e.clientY));
      g.addEventListener('pointerleave', () => hideTooltip(tooltip));
      g.addEventListener('focus', (e) => showTip(e, true));
      g.addEventListener('blur', () => hideTooltip(tooltip));
      if (typeof onSelectOrg === 'function') {
        g.addEventListener('click', () => onSelectOrg(org));
        bindKeyboardActivate(g, () => onSelectOrg(org));
      }

      svg.appendChild(g);
    };

    // Render 14 major providers
    providers.forEach((org, idx) => {
      renderOrgRow(org, M.top + idx * ROW_H, idx > 0);
    });

    // Horizontal separation banner + 2 DOJ-verified fraud comparators
    if (hasComparators) {
      const divY = M.top + providersBlockH;
      const divGroup = svgEl('g', { 'aria-hidden': 'true' });

      divGroup.appendChild(
        svgEl('rect', {
          x: 0,
          y: divY + 6,
          width: W,
          height: DIVIDER_H - 12,
          rx: 2,
          fill: 'var(--tint-crimson, #fef2f2)',
          stroke: getColorVar('crimson'),
          'stroke-width': 0.9,
          'stroke-dasharray': '4 3',
        })
      );

      divGroup.appendChild(
        svgEl(
          'text',
          {
            x: 12,
            y: divY + 23,
            'text-anchor': 'start',
            fill: getColorVar('crimson'),
            'font-size': 10,
            'font-weight': 700,
            class: 'ca-mono',
          },
          `DOJ-VERIFIED CRIMINAL FRAUD COMPARATORS (${comparators.length}) — SEPARATED FROM MAJOR PROVIDERS · ZERO FEDERAL SINGLE AUDITS FILED`
        )
      );

      svg.appendChild(divGroup);

      comparators.forEach((org, idx) => {
        renderOrgRow(org, divY + DIVIDER_H + idx * ROW_H, idx > 0);
      });
    }

    svgWrap.appendChild(svg);

    // Accessible collapsible WCAG table
    const orderedAll = [...providers, ...comparators];
    tableHost.innerHTML = `
      <details class="sr-table-toggle">
        <summary>View IRS Form 990 forensic table (${orderedAll.length} organizations)</summary>
        <div class="sr-table-wrap">
          <table>
            <caption>IRS Form 990 Revenue Growth, Functional Ratios &amp; FAC Single Audit Status (${providers.length} Major Providers + ${comparators.length} DOJ Fraud Comparators)</caption>
            <thead>
              <tr>
                <th scope="col">Organization</th>
                <th scope="col">Cohort</th>
                <th scope="col">EIN</th>
                <th scope="col" style="text-align:right">Earliest Rev</th>
                <th scope="col" style="text-align:right">Latest Rev</th>
                <th scope="col" style="text-align:right">Growth</th>
                <th scope="col" style="text-align:right">Gov. Grants %</th>
                <th scope="col" style="text-align:right">Program %</th>
                <th scope="col" style="text-align:right">Non-Exec Payroll %</th>
                <th scope="col">FAC Single Audit Status</th>
              </tr>
            </thead>
            <tbody>
              ${orderedAll
                .map(
                  (o) => `
                  <tr>
                    <td><strong>${escapeHtml(o.name)}</strong> (${escapeHtml(o.city || '')})</td>
                    <td>${escapeHtml(o.cohort === 'fraud_comparator' ? 'DOJ Fraud Comparator' : 'Major Provider')}</td>
                    <td class="ca-num">${escapeHtml(o.ein || 'N/A')}</td>
                    <td class="ca-num">${escapeHtml(formatCurrencyShort(o.earliest_revenue_usd))} (${escapeHtml(o.earliest_fy || '')})</td>
                    <td class="ca-num">${escapeHtml(formatCurrencyShort(o.latest_revenue_usd))} (${escapeHtml(o.latest_fy || '')})</td>
                    <td class="ca-num">${escapeHtml(formatMultiple(o.rev_multiple, 2))}</td>
                    <td class="ca-num">${escapeHtml(o.gov_grant_share_pct != null ? formatPct(o.gov_grant_share_pct, 1) : 'N/A')}</td>
                    <td class="ca-num">${escapeHtml(o.program_pct != null ? formatPct(o.program_pct, 2) : 'N/A')}</td>
                    <td class="ca-num">${escapeHtml(formatPct(o.non_exec_wages_pct_expenses, 2))}</td>
                    <td>${escapeHtml(o.fac_single_audit_status || getOrgBadgeSpec(o).shortStatus)}</td>
                  </tr>`
                )
                .join('')}
            </tbody>
          </table>
        </div>
      </details>
    `;
  };

  btnGrowth.addEventListener('click', () => {
    if (activeMode !== 'revenue_growth') {
      activeMode = 'revenue_growth';
      renderMode();
    }
  });

  btnFingerprint.addEventListener('click', () => {
    if (activeMode !== 'fraud_fingerprint') {
      activeMode = 'fraud_fingerprint';
      renderMode();
    }
  });

  renderMode();
}

/* -------------------------------------------------------------------------- */
/*  2. California State & Local IT Overrun Dumbbell / Slope Chart             */
/* -------------------------------------------------------------------------- */

function classifyItVendorTier(project) {
  const vg = String(project.vendor_group || '').toLowerCase();
  const status = String(project.status || '').toLowerCase();
  const isScrapped = status.includes('scrapped');

  if (vg === 'deloitte') {
    return { key: 'crimson', label: 'Deloitte', isScrapped };
  }
  if (vg === 'accenture') {
    return { key: 'amber', label: 'Accenture', isScrapped };
  }
  if (isScrapped) {
    return { key: 'slate', label: 'Scrapped / Other', isScrapped: true };
  }
  return { key: 'cobalt', label: 'Other Active Vendor', isScrapped: false };
}

function getItBaselineM(p) {
  const m = safeNum(p.original_baseline_usd_m);
  if (m !== null) return m;
  const raw = safeNum(p.baseline_usd);
  return raw !== null ? raw / 1e6 : 0;
}

function getItCurrentM(p) {
  const m = safeNum(p.current_or_final_cost_usd_m);
  if (m !== null) return m;
  const raw = safeNum(p.current_or_final_usd);
  return raw !== null ? raw / 1e6 : 0;
}

/**
 * Render the interactive horizontal dumbbell/slope chart of all 12 major
 * California State & Local IT Projects sorted descending by current/final cost.
 *
 * @param {HTMLElement} container
 * @param {any} payrollAndIt
 */
export function renderItOverrunChart(container, payrollAndIt) {
  if (!container) return;
  ensureChartStyles();
  container.innerHTML = '';

  const rawProjects = Array.isArray(payrollAndIt)
    ? payrollAndIt
    : Array.isArray(payrollAndIt?.it_overrun_portfolio)
      ? payrollAndIt.it_overrun_portfolio
      : [];

  if (rawProjects.length === 0) {
    container.innerHTML = '<div class="ca-empty-state">No IT overrun portfolio records available.</div>';
    return;
  }

  const stats = payrollAndIt?.it_portfolio_summary_stats || {};
  const projects = [...rawProjects].sort((a, b) => getItCurrentM(b) - getItCurrentM(a));

  const shell = document.createElement('div');
  shell.className = 'ca-chart-shell';
  container.appendChild(shell);

  const tooltip = createTooltip(shell);

  // Header callout strip
  const totalBaseM = safeNum(
    stats.total_original_baseline_usd_m,
    projects.reduce((s, p) => s + getItBaselineM(p), 0)
  );
  const totalCurrM = safeNum(
    stats.total_current_or_final_cost_usd_m,
    projects.reduce((s, p) => s + getItCurrentM(p), 0)
  );
  const totalOverM = safeNum(stats.total_cost_overrun_usd_m, totalCurrM - totalBaseM);
  const medianOverPct = safeNum(
    stats.median_overrun_pct,
    computeMedian(projects.map((p) => p.overrun_pct)) || 103.7
  );
  const big2OverrunShare = safeNum(stats.big2_deloitte_accenture_overrun_share_pct, 79.5);
  const totalSlipYrs = safeNum(
    stats.total_schedule_slip_years,
    projects.reduce((s, p) => s + (safeNum(p.schedule_slip_years, 0) || 0), 0)
  );

  const callout = document.createElement('div');
  callout.className = 'ca-callout-strip';
  callout.style.setProperty('--callout-accent', getColorVar('crimson'));
  callout.innerHTML = `
    <div>
      <strong>${projects.length} Major CA State &amp; Local IT Projects:</strong>
      <strong>${escapeHtml(formatMillions(totalBaseM))}</strong> baseline → <strong>${escapeHtml(formatMillions(totalCurrM))}</strong> revised
      (<strong>${escapeHtml(formatMillions(totalOverM, { signed: true }))}</strong> / <strong>${escapeHtml(medianOverPct.toFixed(1))}%</strong> median overrun;
      <strong>${escapeHtml(String(Math.round(totalSlipYrs)))} yrs</strong> combined schedule slip;
      Deloitte + Accenture = <strong>${escapeHtml(big2OverrunShare.toFixed(1))}%</strong> of overruns).
    </div>
    <span class="ca-callout-metric">${escapeHtml(formatMillions(totalOverM, { signed: true }))}</span>
  `;
  shell.appendChild(callout);

  // Inline legend
  const legend = document.createElement('div');
  legend.className = 'ca-chart-legend';
  legend.innerHTML = `
    <span class="ca-legend-item"><span class="ca-legend-swatch" style="border-radius:50%;background:var(--surface-card);border:2px solid var(--ink)"></span>Original Baseline</span>
    <span class="ca-legend-item"><span class="ca-legend-swatch" style="border-radius:50%;background:var(--ink)"></span>Current / Final Cost</span>
    <span class="ca-legend-item"><span class="ca-legend-swatch" style="background:var(--tone-crimson)"></span>Deloitte</span>
    <span class="ca-legend-item"><span class="ca-legend-swatch" style="background:var(--tone-amber)"></span>Accenture</span>
    <span class="ca-legend-item"><span class="ca-legend-swatch" style="background:var(--tone-cobalt)"></span>Other Active</span>
    <span class="ca-legend-item"><span class="ca-legend-swatch" style="background:var(--tone-slate)"></span>Other / Scrapped</span>
  `;
  shell.appendChild(legend);

  // Dimensions
  const W = 1040;
  const ROW_H = 44;
  const M = { top: 30, right: 266, bottom: 30, left: 266 };
  const plotW = W - M.left - M.right; // 508px
  const plotH = projects.length * ROW_H;
  const H = M.top + plotH + M.bottom;

  const maxCostM = Math.max(...projects.map((p) => Math.max(getItCurrentM(p), getItBaselineM(p))), 500);
  const domainMaxM = Math.ceil((maxCostM * 1.05) / 300) * 300; // $1,800M for $1,711M CWS-CARES
  const xScale = (m) => M.left + (Math.max(0, Number(m) || 0) / domainMaxM) * plotW;

  const svgWrap = document.createElement('div');
  svgWrap.className = 'ca-chart-svg-wrap';
  shell.appendChild(svgWrap);

  const svg = svgEl('svg', {
    class: 'ca-chart-svg',
    viewBox: `0 0 ${W} ${H}`,
    role: 'img',
    'aria-label': `Horizontal dumbbell overrun chart of ${projects.length} California IT projects comparing original baseline to current or final cost, sorted descending.`,
  });
  svg.appendChild(
    svgEl('title', {}, 'California State & Local IT Portfolio Cost Overruns & Schedule Slips (12 Projects)')
  );

  // Vertical gridlines
  const gridLayer = svgEl('g', { 'aria-hidden': 'true' });
  const stepM = domainMaxM > 1200 ? 300 : 200;
  for (let t = 0; t <= domainMaxM + 1; t += stepM) {
    const x = xScale(t);
    const label = t === 0 ? '$0' : formatMillions(t);
    gridLayer.appendChild(
      svgEl('line', {
        x1: x.toFixed(1),
        y1: M.top - 4,
        x2: x.toFixed(1),
        y2: M.top + plotH + 4,
        stroke: 'var(--rule, #dcd5c9)',
        'stroke-width': t === 0 ? 1.25 : 0.85,
        'stroke-dasharray': t === 0 ? null : '3 3',
      })
    );
    gridLayer.appendChild(
      svgEl(
        'text',
        {
          x: x.toFixed(1),
          y: M.top - 11,
          'text-anchor': 'middle',
          fill: 'var(--ink-muted, #4e5664)',
          'font-size': 10,
          class: 'ca-mono',
        },
        label
      )
    );
    gridLayer.appendChild(
      svgEl(
        'text',
        {
          x: x.toFixed(1),
          y: H - 9,
          'text-anchor': 'middle',
          fill: 'var(--ink-muted, #4e5664)',
          'font-size': 10,
          class: 'ca-mono',
        },
        label
      )
    );
  }

  gridLayer.appendChild(
    svgEl(
      'text',
      {
        x: M.left + plotW + 24,
        y: M.top - 11,
        'text-anchor': 'start',
        fill: 'var(--ink-muted, #4e5664)',
        'font-size': 9.5,
        'font-weight': 600,
        class: 'ca-mono',
      },
      'BASELINE → REVISED · OVERRUN & SLIP'
    )
  );
  svg.appendChild(gridLayer);

  projects.forEach((p, idx) => {
    const tier = classifyItVendorTier(p);
    const color = getColorVar(tier.key);
    const baseM = getItBaselineM(p);
    const currM = getItCurrentM(p);
    const overM = safeNum(p.overrun_usd_m, currM - baseM);
    const overPct = safeNum(p.overrun_pct, baseM > 0 ? ((currM - baseM) / baseM) * 100 : 0);
    const slipYrs = safeNum(p.schedule_slip_years, safeNum(p.slip_years, 0));

    const y = M.top + idx * ROW_H;
    const cy = y + ROW_H / 2;
    const xBase = xScale(baseM);
    const xCurr = xScale(currM);

    const shortTitle = truncateText(shortenItProjectName(p.project_name), 31);
    const subMeta = truncateText(`${shortenAgency(p.agency)} · ${p.vendor_group || 'Other'}`, 35);

    const g = svgEl('g', {
      class: 'ca-interactive',
      role: 'group',
      tabindex: '0',
      'aria-label': `${p.project_name} (${p.agency}, ${p.vendor_group}): baseline ${formatMillions(baseM)} to ${formatMillions(currM)} (+${overPct.toFixed(1)}%, +${slipYrs} years slip). Status: ${p.status}.`,
    });

    if (idx > 0) {
      g.appendChild(
        svgEl('line', {
          x1: 0,
          y1: y,
          x2: W,
          y2: y,
          stroke: 'var(--rule, #dcd5c9)',
          'stroke-width': 0.5,
          opacity: '0.55',
        })
      );
    }

    g.appendChild(
      svgEl('rect', {
        class: 'ca-row-hit',
        x: 0,
        y: y + 1,
        width: W,
        height: ROW_H - 2,
        rx: 2,
      })
    );

    // Left axis labels
    g.appendChild(
      svgEl(
        'text',
        {
          x: M.left - 12,
          y: y + 18,
          'text-anchor': 'end',
          fill: 'var(--ink, #151921)',
          'font-size': 11.4,
          'font-weight': 600,
        },
        shortTitle
      )
    );

    g.appendChild(
      svgEl(
        'text',
        {
          x: M.left - 12,
          y: y + 32,
          'text-anchor': 'end',
          fill: 'var(--ink-muted, #4e5664)',
          'font-size': 9.2,
          class: 'ca-mono',
        },
        subMeta
      )
    );

    // Subtle baseline anchor bar from $0 to baseline
    if (xBase > M.left + 1) {
      g.appendChild(
        svgEl('rect', {
          x: M.left,
          y: (cy - 4).toFixed(1),
          width: Math.max(1, xBase - M.left).toFixed(1),
          height: 8,
          rx: 2,
          fill: color,
          opacity: '0.16',
        })
      );
    }

    // Overrun connector bar (baseline -> revised)
    const spanPx = Math.max(0, xCurr - xBase);
    if (spanPx > 2) {
      g.appendChild(
        svgEl('rect', {
          x: xBase.toFixed(1),
          y: (cy - 3.5).toFixed(1),
          width: Math.max(2, spanPx).toFixed(1),
          height: 7,
          rx: 3.5,
          fill: color,
          opacity: '0.86',
        })
      );
    }

    // Crisp directional arrowhead right before endpoint dot when span >= 16px
    if (spanPx >= 16) {
      const tipX = xCurr - 5.5;
      const arrowPts = `${tipX.toFixed(1)},${cy.toFixed(1)} ${(tipX - 6.5).toFixed(1)},${(cy - 4.8).toFixed(1)} ${(tipX - 6.5).toFixed(1)},${(cy + 4.8).toFixed(1)}`;
      g.appendChild(svgEl('polygon', { points: arrowPts, fill: color }));
    }

    // Hollow baseline circle
    g.appendChild(
      svgEl('circle', {
        cx: xBase.toFixed(1),
        cy: cy.toFixed(1),
        r: 4.8,
        fill: 'var(--surface-card, #ffffff)',
        stroke: color,
        'stroke-width': 2.1,
      })
    );

    // Solid current/final cost circle
    g.appendChild(
      svgEl('circle', {
        cx: xCurr.toFixed(1),
        cy: cy.toFixed(1),
        r: 5.5,
        fill: color,
        stroke: 'var(--surface-card, #ffffff)',
        'stroke-width': 1.25,
      })
    );

    // Right-hand callout block (dedicated 242px column: x = 798..1036)
    const rightX = M.left + plotW + 24;
    g.appendChild(
      svgEl(
        'text',
        {
          x: rightX,
          y: y + 18,
          'text-anchor': 'start',
          fill: 'var(--ink, #151921)',
          'font-size': 10.6,
          'font-weight': 700,
          class: 'ca-mono',
        },
        `${formatMillions(baseM)} → ${formatMillions(currM)}`
      )
    );

    const slipLabel = slipYrs > 0 ? `+${slipYrs} yr${slipYrs === 1 ? '' : 's'} slip` : 'on schedule';
    g.appendChild(
      svgEl(
        'text',
        {
          x: rightX,
          y: y + 33,
          'text-anchor': 'start',
          fill: color,
          'font-size': 9.8,
          'font-weight': 600,
          class: 'ca-mono',
        },
        `+${overPct.toFixed(1)}% · ${slipLabel}`
      )
    );

    if (tier.isScrapped) {
      appendBadgePill(g, {
        x: W - 70,
        y: y + (ROW_H - 18) / 2,
        width: 64,
        height: 18,
        label: 'SCRAPPED',
        tone: getColorVar('crimson'),
        tint: 'var(--tint-crimson, #fef2f2)',
      });
    }

    const showTip = (e, useElem) => {
      tooltip.style.setProperty('--tooltip-accent', color);
      const offBaseM = safeNum(p.excluded_off_baseline_usd_m, 0);
      tooltip.innerHTML = `
        <div class="ca-tooltip-kicker">${escapeHtml(p.project_code || 'IT Project')} · ${escapeHtml(p.vendor_group || tier.label)}</div>
        <div class="ca-tooltip-title">${escapeHtml(p.project_name)}</div>
        <div class="ca-tooltip-value">${escapeHtml(formatMillions(baseM))} → ${escapeHtml(formatMillions(currM))} (${escapeHtml(formatMillions(overM, { signed: true }))} / +${escapeHtml(overPct.toFixed(1))}%)</div>
        <div class="ca-tooltip-meta">
          <div><strong>Agency:</strong> ${escapeHtml(p.agency || 'N/A')}</div>
          <div><strong>Primary Integrator:</strong> ${escapeHtml(p.primary_systems_integrator || p.vendor_group || 'N/A')}</div>
          <div><strong>Schedule:</strong> ${escapeHtml(String(p.original_target_year || 'N/A'))} → ${escapeHtml(String(p.current_or_final_year || 'N/A'))} (${escapeHtml(slipLabel)})</div>
          <div><strong>Status:</strong> ${escapeHtml(p.status || 'N/A')}</div>
          ${offBaseM > 0 ? `<div><strong>Excluded Off-Baseline Costs:</strong> ${escapeHtml(formatMillions(offBaseM))}</div>` : ''}
        </div>
        ${p.notes ? `<p class="ca-tooltip-body" style="margin-top:0.35rem">${escapeHtml(p.notes)}</p>` : ''}
      `;
      if (useElem) positionTooltipForElement(tooltip, shell, g);
      else positionTooltip(tooltip, shell, e.clientX, e.clientY);
    };

    g.addEventListener('pointerenter', (e) => showTip(e, false));
    g.addEventListener('pointermove', (e) => positionTooltip(tooltip, shell, e.clientX, e.clientY));
    g.addEventListener('pointerleave', () => hideTooltip(tooltip));
    g.addEventListener('focus', (e) => showTip(e, true));
    g.addEventListener('blur', () => hideTooltip(tooltip));

    svg.appendChild(g);
  });

  svgWrap.appendChild(svg);

  // Accessible collapsible WCAG table
  const details = document.createElement('details');
  details.className = 'sr-table-toggle';
  details.innerHTML = `
    <summary>View California IT overrun portfolio table (${projects.length} projects)</summary>
    <div class="sr-table-wrap">
      <table>
        <caption>Major California State &amp; Local IT Projects: Original Baseline vs. Current/Final Cost &amp; Schedule Slip</caption>
        <thead>
          <tr>
            <th scope="col">Project</th>
            <th scope="col">Agency</th>
            <th scope="col">Vendor Group</th>
            <th scope="col" style="text-align:right">Baseline</th>
            <th scope="col" style="text-align:right">Revised / Final</th>
            <th scope="col" style="text-align:right">Overrun %</th>
            <th scope="col" style="text-align:right">Schedule Slip</th>
            <th scope="col">Status</th>
          </tr>
        </thead>
        <tbody>
          ${projects
            .map((p) => {
              const baseM = getItBaselineM(p);
              const currM = getItCurrentM(p);
              const overPct = safeNum(p.overrun_pct, baseM > 0 ? ((currM - baseM) / baseM) * 100 : 0);
              const slip = safeNum(p.schedule_slip_years, safeNum(p.slip_years, 0));
              return `
                <tr>
                  <td><strong>${escapeHtml(p.project_name)}</strong></td>
                  <td>${escapeHtml(p.agency || '')}</td>
                  <td>${escapeHtml(p.vendor_group || '')}</td>
                  <td class="ca-num">${escapeHtml(formatMillions(baseM))}</td>
                  <td class="ca-num">${escapeHtml(formatMillions(currM))}</td>
                  <td class="ca-num">+${escapeHtml(overPct.toFixed(1))}%</td>
                  <td class="ca-num">${escapeHtml(String(p.original_target_year || ''))}→${escapeHtml(String(p.current_or_final_year || ''))} (+${escapeHtml(String(slip))} yr)</td>
                  <td>${escapeHtml(p.status || '')}</td>
                </tr>`;
            })
            .join('')}
        </tbody>
      </table>
    </div>
  `;
  shell.appendChild(details);
}

/* -------------------------------------------------------------------------- */
/*  3. Public Payroll Overtime Outliers Stacked Horizontal Bar Chart          */
/* -------------------------------------------------------------------------- */

/**
 * Render the interactive stacked horizontal bar chart of all 14 verified
 * California public payroll overtime outliers, sorted descending by overtime pay.
 *
 * @param {HTMLElement} container
 * @param {any} payrollAndIt
 */
export function renderOvertimeChart(container, payrollAndIt) {
  if (!container) return;
  ensureChartStyles();
  container.innerHTML = '';

  const rawRows = Array.isArray(payrollAndIt)
    ? payrollAndIt
    : Array.isArray(payrollAndIt?.overtime_outliers)
      ? payrollAndIt.overtime_outliers
      : [];

  if (rawRows.length === 0) {
    container.innerHTML = '<div class="ca-empty-state">No public payroll overtime outlier records available.</div>';
    return;
  }

  const stats = payrollAndIt?.overtime_summary_stats || {};
  const rows = [...rawRows].sort(
    (a, b) => (safeNum(b.overtime_pay_usd, 0) || 0) - (safeNum(a.overtime_pay_usd, 0) || 0)
  );

  const shell = document.createElement('div');
  shell.className = 'ca-chart-shell';
  container.appendChild(shell);

  const tooltip = createTooltip(shell);

  // Header callout strip with explicit structural/lawful framing
  const medianMult = safeNum(
    stats.median_overtime_to_base_multiple_all_14,
    computeMedian(rows.map((r) => r.overtime_to_base_multiple)) || 2.32
  );
  const maxOtUsd = safeNum(stats.max_overtime_usd, safeNum(rows[0]?.overtime_pay_usd, 0));
  const maxMult = safeNum(
    stats.max_overtime_multiple,
    Math.max(...rows.map((r) => safeNum(r.overtime_to_base_multiple, 0) || 0))
  );

  const callout = document.createElement('div');
  callout.className = 'ca-callout-strip';
  callout.style.setProperty('--callout-accent', getColorVar('amber'));
  callout.innerHTML = `
    <div>
      <strong>${rows.length} Verified Public Payroll Overtime Outliers (2024–2025):</strong>
      Peak overtime <strong>${escapeHtml(formatCurrencyShort(maxOtUsd))}</strong> · Peak multiple <strong>${escapeHtml(maxMult.toFixed(2))}× base</strong> · Median <strong>${escapeHtml(medianMult.toFixed(2))}× base</strong>.
      <em>Reflects lawful overtime earned under union MOU vacancy, shift-backfill, and mandatory holdover rules — NOT personal misconduct.</em>
    </div>
    <span class="ca-callout-metric">${escapeHtml(medianMult.toFixed(2))}× median</span>
  `;
  shell.appendChild(callout);

  // Legend
  const legend = document.createElement('div');
  legend.className = 'ca-chart-legend';
  legend.innerHTML = `
    <span class="ca-legend-item"><span class="ca-legend-swatch" style="background:var(--tone-cobalt)"></span>Base Salary</span>
    <span class="ca-legend-item"><span class="ca-legend-swatch" style="background:var(--tone-amber)"></span>Overtime Pay (Lawful Vacancy / Holdover Backfill)</span>
    <span class="ca-legend-item ca-mono" style="margin-left:auto;font-size:0.72rem">BARS SHOW BASE + OT · FULL COMP IN TOOLTIP</span>
  `;
  shell.appendChild(legend);

  // Dimensions
  const W = 1040;
  const ROW_H = 40;
  const M = { top: 28, right: 204, bottom: 30, left: 264 };
  const plotW = W - M.left - M.right; // 572px
  const plotH = rows.length * ROW_H;
  const H = M.top + plotH + M.bottom;

  const maxStack = Math.max(
    ...rows.map((r) => (safeNum(r.base_pay_usd, 0) || 0) + (safeNum(r.overtime_pay_usd, 0) || 0)),
    500000
  );
  const domainMax = Math.ceil((maxStack * 1.04) / 200000) * 200000; // $1,000,000
  const xScale = (usd) => M.left + (Math.max(0, Number(usd) || 0) / domainMax) * plotW;

  const svgWrap = document.createElement('div');
  svgWrap.className = 'ca-chart-svg-wrap';
  shell.appendChild(svgWrap);

  const svg = svgEl('svg', {
    class: 'ca-chart-svg',
    viewBox: `0 0 ${W} ${H}`,
    role: 'img',
    'aria-label': `Stacked horizontal bar chart of ${rows.length} verified California public payroll overtime outliers comparing base salary and overtime pay, sorted descending by overtime pay.`,
  });
  svg.appendChild(
    svgEl('title', {}, 'Verified California Public Payroll Overtime Outliers: Base Salary vs. Overtime Pay (2024–2025)')
  );

  // Vertical gridlines
  const gridLayer = svgEl('g', { 'aria-hidden': 'true' });
  const step = domainMax >= 800000 ? 200000 : 100000;
  for (let t = 0; t <= domainMax + 1; t += step) {
    const x = xScale(t);
    const label = t === 0 ? '$0' : formatCurrencyShort(t);
    gridLayer.appendChild(
      svgEl('line', {
        x1: x.toFixed(1),
        y1: M.top - 4,
        x2: x.toFixed(1),
        y2: M.top + plotH + 4,
        stroke: 'var(--rule, #dcd5c9)',
        'stroke-width': t === 0 ? 1.25 : 0.85,
        'stroke-dasharray': t === 0 ? null : '3 3',
      })
    );
    gridLayer.appendChild(
      svgEl(
        'text',
        {
          x: x.toFixed(1),
          y: M.top - 10,
          'text-anchor': 'middle',
          fill: 'var(--ink-muted, #4e5664)',
          'font-size': 10,
          class: 'ca-mono',
        },
        label
      )
    );
    gridLayer.appendChild(
      svgEl(
        'text',
        {
          x: x.toFixed(1),
          y: H - 9,
          'text-anchor': 'middle',
          fill: 'var(--ink-muted, #4e5664)',
          'font-size': 10,
          class: 'ca-mono',
        },
        label
      )
    );
  }
  svg.appendChild(gridLayer);

  const cobalt = getColorVar('cobalt');
  const amber = getColorVar('amber');

  rows.forEach((r, idx) => {
    const baseUsd = safeNum(r.base_pay_usd, 0);
    const otUsd = safeNum(r.overtime_pay_usd, 0);
    const otherUsd = safeNum(r.other_pay_usd, 0);
    const totalCash = safeNum(r.total_cash_pay_usd, baseUsd + otUsd + otherUsd);
    const totalComp = safeNum(r.total_compensation_usd, totalCash);
    const mult = safeNum(r.overtime_to_base_multiple, baseUsd > 0 ? otUsd / baseUsd : 0);

    const y = M.top + idx * ROW_H;
    const barY = y + 10;
    const barH = 20;
    const xBaseEnd = xScale(baseUsd);
    const xOtEnd = xScale(baseUsd + otUsd);

    const agencyShort = shortenAgency(r.agency);
    const roleMeta = truncateText(`${agencyShort} · ${r.job_title || ''} (${r.year || ''})`, 36);
    const otLabel = `${formatCurrencyShort(otUsd)} (${mult.toFixed(2)}× base)`;

    const g = svgEl('g', {
      class: 'ca-interactive',
      role: 'group',
      tabindex: '0',
      'aria-label': `${r.name}, ${r.job_title} at ${r.agency} (${r.year}): base salary ${formatUsdExact(baseUsd)}, overtime ${formatUsdExact(otUsd)} (${mult.toFixed(2)} times base), total compensation ${formatUsdExact(totalComp)}. Lawful overtime under agency MOU rules.`,
    });

    if (idx > 0) {
      g.appendChild(
        svgEl('line', {
          x1: 0,
          y1: y,
          x2: W,
          y2: y,
          stroke: 'var(--rule, #dcd5c9)',
          'stroke-width': 0.5,
          opacity: '0.55',
        })
      );
    }

    g.appendChild(
      svgEl('rect', {
        class: 'ca-row-hit',
        x: 0,
        y: y + 1,
        width: W,
        height: ROW_H - 2,
        rx: 2,
      })
    );

    // Left axis label: Name + Agency/Role/Year
    g.appendChild(
      svgEl(
        'text',
        {
          x: M.left - 12,
          y: y + 17,
          'text-anchor': 'end',
          fill: 'var(--ink, #151921)',
          'font-size': 11.4,
          'font-weight': 600,
        },
        truncateText(r.name, 28)
      )
    );

    g.appendChild(
      svgEl(
        'text',
        {
          x: M.left - 12,
          y: y + 31,
          'text-anchor': 'end',
          fill: 'var(--ink-muted, #4e5664)',
          'font-size': 9.2,
          class: 'ca-mono',
        },
        roleMeta
      )
    );

    // Left stacked segment: Base Salary (cobalt)
    const baseW = Math.max(2, xBaseEnd - M.left);
    g.appendChild(
      svgEl('rect', {
        x: M.left,
        y: barY,
        width: baseW.toFixed(1),
        height: barH,
        rx: 2,
        fill: cobalt,
        opacity: '0.88',
      })
    );

    // Right stacked segment: Overtime Pay (amber)
    const otW = Math.max(2, xOtEnd - xBaseEnd);
    g.appendChild(
      svgEl('rect', {
        x: xBaseEnd.toFixed(1),
        y: barY,
        width: otW.toFixed(1),
        height: barH,
        rx: 2,
        fill: amber,
        opacity: '0.92',
      })
    );

    // Crisp 1.5px seam between Base & Overtime
    g.appendChild(
      svgEl('line', {
        x1: xBaseEnd.toFixed(1),
        y1: barY,
        x2: xBaseEnd.toFixed(1),
        y2: barY + barH,
        stroke: 'var(--surface-card, #ffffff)',
        'stroke-width': 1.5,
      })
    );

    // Right-hand exact mono label: $OT ($multiple× base)
    g.appendChild(
      svgEl(
        'text',
        {
          x: (xOtEnd + 8).toFixed(1),
          y: barY + 13.8,
          'text-anchor': 'start',
          fill: 'var(--ink, #151921)',
          'font-size': 10.6,
          'font-weight': 700,
          class: 'ca-mono',
        },
        otLabel
      )
    );

    const showTip = (e, useElem) => {
      tooltip.style.setProperty('--tooltip-accent', amber);
      const impliedWk = safeNum(r.implied_total_weekly_hours_at_1_5x);
      tooltip.innerHTML = `
        <div class="ca-tooltip-kicker">${escapeHtml(r.agency || 'Public Agency')} · ${escapeHtml(String(r.year || ''))} Payroll Record</div>
        <div class="ca-tooltip-title">${escapeHtml(r.name)} — ${escapeHtml(r.job_title || '')}</div>
        <div class="ca-tooltip-value">${escapeHtml(formatUsdExact(otUsd))} Overtime (${escapeHtml(mult.toFixed(2))}× base)</div>
        <div class="ca-tooltip-meta">
          <div><strong>Base Salary:</strong> ${escapeHtml(formatUsdExact(baseUsd))} · <strong>Other Pay:</strong> ${escapeHtml(formatUsdExact(otherUsd))}</div>
          <div><strong>Total Cash Pay:</strong> ${escapeHtml(formatUsdExact(totalCash))} · <strong>Total Comp (incl. benefits):</strong> ${escapeHtml(formatUsdExact(totalComp))}</div>
          ${impliedWk !== null ? `<div><strong>OT Share of Cash:</strong> ${escapeHtml(formatPct(r.overtime_share_of_cash_pay_pct, 1))} · <strong>Implied Weekly Hrs (1.5×):</strong> ${escapeHtml(impliedWk.toFixed(1))} hrs/wk</div>` : ''}
        </div>
        <p class="ca-tooltip-body" style="margin-top:0.35rem">${escapeHtml(r.structural_context || '')}</p>
        <p class="ca-tooltip-body" style="margin-top:0.3rem"><strong>Context:</strong> Lawful overtime under collective-bargaining vacancy/holdover rules — NOT personal misconduct.</p>
      `;
      if (useElem) positionTooltipForElement(tooltip, shell, g);
      else positionTooltip(tooltip, shell, e.clientX, e.clientY);
    };

    g.addEventListener('pointerenter', (e) => showTip(e, false));
    g.addEventListener('pointermove', (e) => positionTooltip(tooltip, shell, e.clientX, e.clientY));
    g.addEventListener('pointerleave', () => hideTooltip(tooltip));
    g.addEventListener('focus', (e) => showTip(e, true));
    g.addEventListener('blur', () => hideTooltip(tooltip));

    svg.appendChild(g);
  });

  svgWrap.appendChild(svg);

  // Accessible collapsible WCAG table
  const details = document.createElement('details');
  details.className = 'sr-table-toggle';
  details.innerHTML = `
    <summary>View public payroll overtime outliers table (${rows.length} verified records)</summary>
    <div class="sr-table-wrap">
      <table>
        <caption>Verified California Public Payroll Overtime Outliers (2024–2025) — Lawful MOU Vacancy &amp; Holdover Compensation</caption>
        <thead>
          <tr>
            <th scope="col">Employee</th>
            <th scope="col">Role &amp; Agency</th>
            <th scope="col" style="text-align:right">Year</th>
            <th scope="col" style="text-align:right">Base Salary</th>
            <th scope="col" style="text-align:right">Overtime Pay</th>
            <th scope="col" style="text-align:right">OT / Base</th>
            <th scope="col" style="text-align:right">Total Comp</th>
          </tr>
        </thead>
        <tbody>
          ${rows
            .map(
              (r) => `
              <tr>
                <td><strong>${escapeHtml(r.name)}</strong></td>
                <td>${escapeHtml(r.job_title || '')} — ${escapeHtml(r.agency || '')}</td>
                <td class="ca-num">${escapeHtml(String(r.year || ''))}</td>
                <td class="ca-num">${escapeHtml(formatUsdExact(r.base_pay_usd))}</td>
                <td class="ca-num"><strong>${escapeHtml(formatUsdExact(r.overtime_pay_usd))}</strong></td>
                <td class="ca-num">${escapeHtml(formatMultiple(r.overtime_to_base_multiple, 2))}</td>
                <td class="ca-num">${escapeHtml(formatUsdExact(r.total_compensation_usd))}</td>
              </tr>`
            )
            .join('')}
        </tbody>
      </table>
    </div>
  `;
  shell.appendChild(details);
}

/* -------------------------------------------------------------------------- */
/*  4. Political Spend vs. Public/Ratepayer Stakes Leverage Ratio Chart       */
/* -------------------------------------------------------------------------- */

/**
 * Render the interactive horizontal log-scale bar chart of the 10 Legal Political
 * Spend vs. Public-Budget/Ratepayer Stakes Scale Leverage Ratios, sorted
 * descending with a vertical dashed sector median reference line at 636.4:1.
 *
 * Strictly framed as Legal First Amendment Political Activity (not fraud or quid pro quo).
 *
 * @param {HTMLElement} container
 * @param {any} politicalNexus
 */
export function renderLeverageRatioChart(container, politicalNexus) {
  if (!container) return;
  ensureChartStyles();
  container.innerHTML = '';

  const rawItems = Array.isArray(politicalNexus)
    ? politicalNexus
    : Array.isArray(politicalNexus?.scale_leverage_comparisons)
      ? politicalNexus.scale_leverage_comparisons
      : [];

  if (rawItems.length === 0) {
    container.innerHTML = '<div class="ca-empty-state">No political scale leverage comparisons available.</div>';
    return;
  }

  const instanceId = ++forensicInstanceCounter;
  const items = [...rawItems].sort(
    (a, b) =>
      (safeNum(b.stakes_to_political_spend_multiple, 0) || 0) -
      (safeNum(a.stakes_to_political_spend_multiple, 0) || 0)
  );

  // Sector median (9 policy/ballot arenas excluding the statewide macro benchmark) = 636.4:1
  const sectorOnly = items.filter((i) => !String(i.id || '').includes('macro-benchmark'));
  const medianRatio =
    computeMedian((sectorOnly.length > 0 ? sectorOnly : items).map((i) => i.stakes_to_political_spend_multiple)) ||
    636.4;

  const minRatio = Math.min(...items.map((i) => safeNum(i.stakes_to_political_spend_multiple, 244.3)));
  const maxRatio = Math.max(...items.map((i) => safeNum(i.stakes_to_political_spend_multiple, 1840.3)));

  const shell = document.createElement('div');
  shell.className = 'ca-chart-shell';
  container.appendChild(shell);

  const tooltip = createTooltip(shell);

  // Explicit Legal First Amendment header + subtitle
  const header = document.createElement('div');
  header.className = 'ca-chart-header';
  header.innerHTML = `
    <div class="ca-chart-title-group">
      <p class="ca-chart-kicker">Cross-Dataset Scale Leverage · ${items.length} California Policy &amp; Ballot Arenas</p>
      <p class="ca-chart-subtitle"><strong>Legal First Amendment Activity — Scale Comparison (Not Fraud or Quid Pro Quo)</strong></p>
    </div>
  `;
  shell.appendChild(header);

  const teal = getColorVar('teal');

  const callout = document.createElement('div');
  callout.className = 'ca-callout-strip';
  callout.style.setProperty('--callout-accent', teal);
  callout.innerHTML = `
    <div>
      <strong>Structural Scale Asymmetry (${Math.round(minRatio).toLocaleString('en-US')}:1 to ${Math.round(maxRatio).toLocaleString('en-US')}:1):</strong>
      Across ${sectorOnly.length} major policy &amp; ballot arenas, public-budget, bond, or ratepayer stakes exceed lawful political spending by a median of
      <strong>${escapeHtml(medianRatio.toFixed(1))}:1</strong> (political spend equals ~0.05%–0.41% of matched stakes).
    </div>
    <span class="ca-callout-metric">${escapeHtml(medianRatio.toFixed(1))}:1 median</span>
  `;
  shell.appendChild(callout);

  // Legend
  const legend = document.createElement('div');
  legend.className = 'ca-chart-legend';
  legend.innerHTML = `
    <span class="ca-legend-item"><span class="ca-legend-swatch" style="background:var(--tone-teal)"></span>Policy / Ballot Arena (Legal Spend vs. Matched Stakes)</span>
    <span class="ca-legend-item"><span class="ca-legend-swatch ca-legend-swatch--hatched" style="border-color:var(--tone-teal)"></span>Statewide Macro Benchmark (All CA Lobbying)</span>
    <span class="ca-legend-item"><span class="ca-legend-swatch" style="width:14px;height:0;border-top:2px dashed var(--ink);background:none"></span>Sector Median (${escapeHtml(medianRatio.toFixed(1))}:1)</span>
    <span class="ca-legend-item ca-mono" style="margin-left:auto;font-size:0.72rem">LOG10 SCALE (100:1 – 3,000:1)</span>
  `;
  shell.appendChild(legend);

  // Dimensions
  const W = 1040;
  const ROW_H = 44;
  const M = { top: 44, right: 204, bottom: 32, left: 268 };
  const plotW = W - M.left - M.right; // 568px
  const plotH = items.length * ROW_H;
  const H = M.top + plotH + M.bottom;

  const LOG_MIN = 100;
  const LOG_MAX = 3000;
  const logMinVal = Math.log10(LOG_MIN);
  const logMaxVal = Math.log10(LOG_MAX);

  const xScale = (mult) => {
    const v = Math.max(LOG_MIN, Math.min(LOG_MAX, safeNum(mult, LOG_MIN)));
    return M.left + ((Math.log10(v) - logMinVal) / (logMaxVal - logMinVal)) * plotW;
  };

  const svgWrap = document.createElement('div');
  svgWrap.className = 'ca-chart-svg-wrap';
  shell.appendChild(svgWrap);

  const svg = svgEl('svg', {
    class: 'ca-chart-svg',
    viewBox: `0 0 ${W} ${H}`,
    role: 'img',
    'aria-label': `Logarithmic horizontal bar chart of ${items.length} California legal political spend versus public budget and ratepayer stakes ratios, ranging from ${minRatio.toFixed(1)}:1 to ${maxRatio.toFixed(1)}:1 with a vertical median line at ${medianRatio.toFixed(1)}:1.`,
  });
  svg.appendChild(
    svgEl(
      'title',
      {},
      'Legal Political Spend vs. Public-Budget & Ratepayer Stakes Scale Ratios (Log10 Scale)'
    )
  );

  // Diagonal hatched teal pattern for statewide macro benchmark
  const macroHatchId = `lev-macro-hatch-${instanceId}`;
  const defs = svgEl('defs');
  const pat = svgEl('pattern', {
    id: macroHatchId,
    width: 7,
    height: 7,
    patternUnits: 'userSpaceOnUse',
    patternTransform: 'rotate(45)',
  });
  pat.appendChild(
    svgEl('rect', {
      width: 7,
      height: 7,
      fill: teal,
      'fill-opacity': '0.20',
    })
  );
  pat.appendChild(
    svgEl('line', {
      x1: 0,
      y1: 0,
      x2: 0,
      y2: 7,
      stroke: teal,
      'stroke-width': 2.1,
      'stroke-opacity': '0.82',
    })
  );
  defs.appendChild(pat);
  svg.appendChild(defs);

  // Vertical gridlines
  const gridLayer = svgEl('g', { 'aria-hidden': 'true' });
  const ticks = [100, 200, 500, 1000, 2000, 3000];
  for (const t of ticks) {
    const x = xScale(t);
    const label = `${t.toLocaleString('en-US')}:1`;
    gridLayer.appendChild(
      svgEl('line', {
        x1: x.toFixed(1),
        y1: M.top - 4,
        x2: x.toFixed(1),
        y2: M.top + plotH + 4,
        stroke: 'var(--rule, #dcd5c9)',
        'stroke-width': t === LOG_MIN ? 1.25 : 0.85,
        'stroke-dasharray': t === LOG_MIN ? null : '3 3',
      })
    );
    gridLayer.appendChild(
      svgEl(
        'text',
        {
          x: x.toFixed(1),
          y: M.top - 10,
          'text-anchor': 'middle',
          fill: 'var(--ink-muted, #4e5664)',
          'font-size': 9.8,
          class: 'ca-mono',
        },
        label
      )
    );
    gridLayer.appendChild(
      svgEl(
        'text',
        {
          x: x.toFixed(1),
          y: H - 10,
          'text-anchor': 'middle',
          fill: 'var(--ink-muted, #4e5664)',
          'font-size': 9.8,
          class: 'ca-mono',
        },
        label
      )
    );
  }
  svg.appendChild(gridLayer);

  // Render rows
  items.forEach((item, idx) => {
    const mult = safeNum(item.stakes_to_political_spend_multiple, 0);
    const isMacro = String(item.id || '').includes('macro-benchmark');
    const y = M.top + idx * ROW_H;
    const barY = y + 11;
    const barH = 22;
    const xEnd = xScale(mult);

    const spendStr = item.political_spend_display || formatCurrencyShort(item.political_spend_usd);
    const stakesStr = item.public_or_regulated_stakes_display || formatCurrencyShort(item.public_or_regulated_stakes_usd);
    const ratioStr = item.stakes_to_political_spend_display || `${mult.toLocaleString('en-US', { maximumFractionDigits: 1 })}:1`;
    const pctVal = safeNum(item.political_spend_pct_of_stakes);
    const pctStr = pctVal !== null ? `${pctVal.toFixed(2)}%` : '';

    const shortArenaName = truncateText(shortenArena(item.arena), 31);
    const subMeta = truncateText(`${spendStr} spend vs. ${stakesStr} stakes`, 35);

    const g = svgEl('g', {
      class: 'ca-interactive',
      role: 'group',
      tabindex: '0',
      'aria-label': `${item.arena}: ${ratioStr} ratio (${spendStr} lawful political spend versus ${stakesStr} public or regulated stakes). Legal First Amendment activity — not fraud or quid pro quo.`,
    });

    if (idx > 0) {
      g.appendChild(
        svgEl('line', {
          x1: 0,
          y1: y,
          x2: W,
          y2: y,
          stroke: 'var(--rule, #dcd5c9)',
          'stroke-width': 0.5,
          opacity: '0.55',
        })
      );
    }

    g.appendChild(
      svgEl('rect', {
        class: 'ca-row-hit',
        x: 0,
        y: y + 1,
        width: W,
        height: ROW_H - 2,
        rx: 2,
      })
    );

    // Left axis labels
    g.appendChild(
      svgEl(
        'text',
        {
          x: M.left - 12,
          y: y + 18,
          'text-anchor': 'end',
          fill: 'var(--ink, #151921)',
          'font-size': 11.4,
          'font-weight': 600,
        },
        shortArenaName
      )
    );

    g.appendChild(
      svgEl(
        'text',
        {
          x: M.left - 12,
          y: y + 32,
          'text-anchor': 'end',
          fill: 'var(--ink-muted, #4e5664)',
          'font-size': 9.2,
          class: 'ca-mono',
        },
        subMeta
      )
    );

    // Log-scale horizontal bar
    g.appendChild(
      svgEl('rect', {
        x: M.left,
        y: barY,
        width: Math.max(4, xEnd - M.left).toFixed(1),
        height: barH,
        rx: 2.5,
        fill: isMacro ? `url(#${macroHatchId})` : teal,
        stroke: isMacro ? teal : 'none',
        'stroke-width': isMacro ? 1.25 : 0,
        opacity: isMacro ? '1' : '0.86',
      })
    );

    // Right value label
    g.appendChild(
      svgEl(
        'text',
        {
          x: (xEnd + 9).toFixed(1),
          y: barY + 14.5,
          'text-anchor': 'start',
          fill: 'var(--ink, #151921)',
          'font-size': 11,
          'font-weight': 700,
          class: 'ca-mono',
        },
        `${ratioStr}${pctStr ? ` (${pctStr})` : ''}`
      )
    );

    const sourceAttribution = Array.isArray(item.sources) && item.sources.length > 0
      ? item.sources.map((s) => s.publisher || s.title).filter(Boolean).join('; ')
      : 'CA SOS CAL-ACCESS / LAO / CPUC';

    const showTip = (e, useElem) => {
      tooltip.style.setProperty('--tooltip-accent', teal);
      tooltip.innerHTML = `
        <div class="ca-tooltip-kicker">Legal First Amendment Activity · ${escapeHtml(item.sector || '')}</div>
        <div class="ca-tooltip-title">${escapeHtml(item.arena)}</div>
        <div class="ca-tooltip-value">${escapeHtml(ratioStr)} (${escapeHtml(spendStr)} vs. ${escapeHtml(stakesStr)})</div>
        <div class="ca-tooltip-meta">
          <div><strong>Political Spend (${escapeHtml(item.spend_window || '')}):</strong> ${escapeHtml(item.political_spend_breakdown || spendStr)}</div>
          <div><strong>Stakes (${escapeHtml(item.stakes_horizon || '')}):</strong> ${escapeHtml(item.stakes_basis || stakesStr)}</div>
          <div><strong>Sources:</strong> ${escapeHtml(sourceAttribution)}</div>
        </div>
        ${item.balanced_context ? `<p class="ca-tooltip-body" style="margin-top:0.35rem">${escapeHtml(item.balanced_context)}</p>` : ''}
      `;
      if (useElem) positionTooltipForElement(tooltip, shell, g);
      else positionTooltip(tooltip, shell, e.clientX, e.clientY);
    };

    g.addEventListener('pointerenter', (e) => showTip(e, false));
    g.addEventListener('pointermove', (e) => positionTooltip(tooltip, shell, e.clientX, e.clientY));
    g.addEventListener('pointerleave', () => hideTooltip(tooltip));
    g.addEventListener('focus', (e) => showTip(e, true));
    g.addEventListener('blur', () => hideTooltip(tooltip));

    svg.appendChild(g);
  });

  // Vertical dashed sector median reference line rendered above bars for clarity
  const xMedian = xScale(medianRatio);
  const medianLayer = svgEl('g', { 'aria-hidden': 'true', 'pointer-events': 'none' });
  medianLayer.appendChild(
    svgEl('line', {
      x1: xMedian.toFixed(1),
      y1: M.top - 4,
      x2: xMedian.toFixed(1),
      y2: M.top + plotH + 4,
      stroke: 'var(--ink, #151921)',
      'stroke-width': 1.6,
      'stroke-dasharray': '5 4',
    })
  );

  // Clean pill callout at top of median line (above tick labels so zero overlap)
  const pillW = 148;
  const pillX = Math.max(M.left, Math.min(M.left + plotW - pillW, xMedian - pillW / 2));
  medianLayer.appendChild(
    svgEl('rect', {
      x: pillX.toFixed(1),
      y: 2,
      width: pillW,
      height: 19,
      rx: 3,
      fill: 'var(--surface-well, #f2ede4)',
      stroke: 'var(--ink, #151921)',
      'stroke-width': 1,
    })
  );
  medianLayer.appendChild(
    svgEl(
      'text',
      {
        x: (pillX + pillW / 2).toFixed(1),
        y: 14.5,
        'text-anchor': 'middle',
        fill: 'var(--ink, #151921)',
        'font-size': 9.4,
        'font-weight': 700,
        class: 'ca-mono',
      },
      `Sector Median · ${medianRatio.toFixed(1)}:1`
    )
  );
  svg.appendChild(medianLayer);

  svgWrap.appendChild(svg);

  // Accessible collapsible WCAG table
  const details = document.createElement('details');
  details.className = 'sr-table-toggle';
  details.innerHTML = `
    <summary>View political spend vs. public stakes leverage table (${items.length} arenas)</summary>
    <div class="sr-table-wrap">
      <table>
        <caption>Legal Political Spend vs. Matched Public-Budget &amp; Ratepayer Stakes (Legal First Amendment Activity — Not Fraud or Quid Pro Quo)</caption>
        <thead>
          <tr>
            <th scope="col">Policy / Ballot Arena</th>
            <th scope="col">Spend Window</th>
            <th scope="col" style="text-align:right">Political Spend</th>
            <th scope="col" style="text-align:right">Public / Ratepayer Stakes</th>
            <th scope="col" style="text-align:right">Stakes : Spend Ratio</th>
            <th scope="col" style="text-align:right">Spend % of Stakes</th>
          </tr>
        </thead>
        <tbody>
          ${items
            .map((i) => {
              const spendStr = i.political_spend_display || formatCurrencyShort(i.political_spend_usd);
              const stakesStr = i.public_or_regulated_stakes_display || formatCurrencyShort(i.public_or_regulated_stakes_usd);
              const ratioStr = i.stakes_to_political_spend_display || `${safeNum(i.stakes_to_political_spend_multiple, 0).toFixed(1)}:1`;
              const pctStr = i.political_spend_pct_of_stakes != null ? `${Number(i.political_spend_pct_of_stakes).toFixed(4)}%` : 'N/A';
              return `
                <tr>
                  <td><strong>${escapeHtml(i.arena)}</strong></td>
                  <td>${escapeHtml(i.spend_window || '')}</td>
                  <td class="ca-num">${escapeHtml(spendStr)}</td>
                  <td class="ca-num">${escapeHtml(stakesStr)}</td>
                  <td class="ca-num"><strong>${escapeHtml(ratioStr)}</strong></td>
                  <td class="ca-num">${escapeHtml(pctStr)}</td>
                </tr>`;
            })
            .join('')}
        </tbody>
      </table>
    </div>
  `;
  shell.appendChild(details);
}

/* -------------------------------------------------------------------------- */
/*  5. 27-Fiscal-Year California Budget & Boom-Bust Lag Chart (FY00–FY27)     */
/* -------------------------------------------------------------------------- */

function formatBillionsB(value, { signed = false, decimals = 1 } = {}) {
  const n = safeNum(value);
  if (n === null) return 'N/A';
  const sign = n < 0 ? '−' : signed && n > 0 ? '+' : '';
  return `${sign}$${Math.abs(n).toFixed(decimals)}B`;
}

function formatSignedPct(value, decimals = 1) {
  const n = safeNum(value);
  if (n === null) return 'Baseline';
  const sign = n > 0 ? '+' : n < 0 ? '−' : '';
  return `${sign}${Math.abs(n).toFixed(decimals)}%`;
}

/**
 * Build a monotone cubic Hermite spline (Fritsch-Carlson) SVG path so smooth
 * longitudinal lines never overshoot fiscal peaks or troughs.
 *
 * @param {Array<{ x: number, y: number }>} pts
 * @returns {string}
 */
function buildMonotonePath(pts) {
  if (!Array.isArray(pts) || pts.length === 0) return '';
  if (pts.length === 1) return `M ${pts[0].x.toFixed(1)} ${pts[0].y.toFixed(1)}`;
  if (pts.length === 2) {
    return `M ${pts[0].x.toFixed(1)} ${pts[0].y.toFixed(1)} L ${pts[1].x.toFixed(1)} ${pts[1].y.toFixed(1)}`;
  }

  const n = pts.length;
  const dx = new Array(n - 1);
  const dy = new Array(n - 1);
  const slopes = new Array(n - 1);
  for (let i = 0; i < n - 1; i++) {
    dx[i] = pts[i + 1].x - pts[i].x;
    dy[i] = pts[i + 1].y - pts[i].y;
    slopes[i] = dx[i] !== 0 ? dy[i] / dx[i] : 0;
  }

  const tangents = new Array(n);
  tangents[0] = slopes[0];
  tangents[n - 1] = slopes[n - 2];
  for (let i = 1; i < n - 1; i++) {
    if (slopes[i - 1] * slopes[i] <= 0) {
      tangents[i] = 0;
    } else {
      const w1 = 2 * dx[i] + dx[i - 1];
      const w2 = dx[i] + 2 * dx[i - 1];
      tangents[i] = (w1 + w2) / (w1 / slopes[i - 1] + w2 / slopes[i]);
    }
  }

  let d = `M ${pts[0].x.toFixed(1)} ${pts[0].y.toFixed(1)}`;
  for (let i = 0; i < n - 1; i++) {
    const h = dx[i] / 3;
    const c1x = pts[i].x + h;
    const c1y = pts[i].y + tangents[i] * h;
    const c2x = pts[i + 1].x - h;
    const c2y = pts[i + 1].y - tangents[i + 1] * h;
    d += ` C ${c1x.toFixed(1)} ${c1y.toFixed(1)}, ${c2x.toFixed(1)} ${c2y.toFixed(1)}, ${pts[i + 1].x.toFixed(1)} ${pts[i + 1].y.toFixed(1)}`;
  }
  return d;
}

/**
 * Render the 27-Fiscal-Year California Budget & Boom-Bust Lag Chart
 * (FY 2000-01 -> FY 2026-27) with dual smooth area/line series for Total State
 * Funds and General Fund, shaded vertical bands for California's 3 historic
 * boom-bust cycles, interactive hover/focus points for all 27 fiscal years,
 * and a collapsible WCAG semantic table.
 *
 * @param {HTMLElement} container
 * @param {any} longitudinal26yr
 */
export function renderLongitudinal27YrBudgetChart(container, longitudinal26yr) {
  if (!container) return;
  ensureChartStyles();
  container.innerHTML = '';

  const budgetBlock = Array.isArray(longitudinal26yr)
    ? { series: longitudinal26yr }
    : longitudinal26yr?.historical_budget_2000_2026 || longitudinal26yr || {};

  const series = Array.isArray(budgetBlock?.series)
    ? budgetBlock.series.filter((row) => row && row.fiscal_year)
    : [];

  if (series.length === 0) {
    container.innerHTML =
      '<div class="ca-empty-state">No 27-fiscal-year longitudinal budget series available.</div>';
    return;
  }

  const summary = budgetBlock.summary_metrics || {};
  const cycles = Array.isArray(budgetBlock.boom_bust_cycles) ? budgetBlock.boom_bust_cycles : [];
  const instanceId = ++forensicInstanceCounter;

  const firstRow = series[0];
  const lastRow = series[series.length - 1];

  const sfStart = safeNum(summary.state_funds_fy2000_01_billions, safeNum(firstRow.total_state_funds_billions, 96.4));
  const sfEnd = safeNum(summary.state_funds_fy2026_27_billions, safeNum(lastRow.total_state_funds_billions, 351.7));
  const sfGrowth = safeNum(
    summary.state_funds_26yr_growth_pct,
    sfStart > 0 ? ((sfEnd - sfStart) / sfStart) * 100 : 264.8
  );
  const gfStart = safeNum(summary.gf_fy2000_01_billions, safeNum(firstRow.general_fund_billions, 78.1));
  const gfEnd = safeNum(summary.gf_fy2026_27_billions, safeNum(lastRow.general_fund_billions, 251.5));
  const gfGrowth = safeNum(
    summary.gf_26yr_growth_pct,
    gfStart > 0 ? ((gfEnd - gfStart) / gfStart) * 100 : 222.0
  );
  const yoyStdev = safeNum(summary.yoy_gf_volatility_stdev_pct, 11.46);

  const cobalt = getColorVar('cobalt');
  const teal = getColorVar('teal');
  const amber = getColorVar('amber');

  const shell = document.createElement('div');
  shell.className = 'ca-chart-shell';
  container.appendChild(shell);

  const tooltip = createTooltip(shell);

  // Header
  const header = document.createElement('div');
  header.className = 'ca-chart-header';
  header.innerHTML = `
    <div class="ca-chart-title-group">
      <p class="ca-chart-kicker">27-Fiscal-Year Longitudinal Budget &amp; Boom–Bust Lag · FY ${escapeHtml(firstRow.fiscal_year)} → FY ${escapeHtml(lastRow.fiscal_year)}</p>
      <p class="ca-chart-subtitle">Total State Funds (${escapeHtml(formatBillionsB(sfStart))} → ${escapeHtml(formatBillionsB(sfEnd))}) and General Fund (${escapeHtml(formatBillionsB(gfStart))} → ${escapeHtml(formatBillionsB(gfEnd))}) across California's three historic revenue whiplash cycles.</p>
    </div>
  `;
  shell.appendChild(header);

  // Editorial callout strip
  const callout = document.createElement('div');
  callout.className = 'ca-callout-strip';
  callout.style.setProperty('--callout-accent', cobalt);
  callout.innerHTML = `
    <div>
      <strong>Boom–Bust Oversight Lag (${series.length} Fiscal Years):</strong>
      Total State Funds expanded <strong>+${escapeHtml(sfGrowth.toFixed(1))}%</strong> and General Fund grew <strong>+${escapeHtml(gfGrowth.toFixed(1))}%</strong>
      with <strong>${escapeHtml(yoyStdev.toFixed(2))}%</strong> annual GF volatility (SD) — each windfall triggered rapid disbursements whose audit &amp; fraud exposures surfaced <strong>1–4 years later</strong>.
    </div>
    <span class="ca-callout-metric">+${escapeHtml(sfGrowth.toFixed(1))}% / +${escapeHtml(gfGrowth.toFixed(1))}%</span>
  `;
  shell.appendChild(callout);

  // Inline legend
  const legend = document.createElement('div');
  legend.className = 'ca-chart-legend';
  legend.innerHTML = `
    <span class="ca-legend-item"><span class="ca-legend-swatch" style="background:var(--tone-cobalt)"></span>Total State Funds (${escapeHtml(formatBillionsB(sfStart))} → ${escapeHtml(formatBillionsB(sfEnd))})</span>
    <span class="ca-legend-item"><span class="ca-legend-swatch" style="background:var(--tone-teal)"></span>General Fund (${escapeHtml(formatBillionsB(gfStart))} → ${escapeHtml(formatBillionsB(gfEnd))})</span>
    <span class="ca-legend-item"><span class="ca-legend-swatch" style="background:var(--tint-amber, #fff7ed);border:1px solid var(--tone-amber)"></span>Historic Boom–Bust Cycle Band</span>
    <span class="ca-legend-item ca-mono" style="margin-left:auto;font-size:0.72rem">${series.length} FISCAL YEARS ($ BILLIONS)</span>
  `;
  shell.appendChild(legend);

  // SVG Geometry — responsive viewBox="0 0 1080 390"
  const W = 1080;
  const H = 390;
  const M = { top: 56, right: 124, bottom: 46, left: 64 };
  const plotW = W - M.left - M.right; // 892px
  const plotH = H - M.top - M.bottom; // 288px
  const plotBottom = M.top + plotH; // 344px
  const n = series.length;

  const maxVal = Math.max(
    400,
    ...series.map((s) => safeNum(s.total_state_funds_billions, 0) || 0)
  );
  const Y_MAX = Math.ceil(maxVal / 100) * 100; // 400

  const xScale = (idx) => (n <= 1 ? M.left : M.left + (idx / (n - 1)) * plotW);
  const yScale = (billions) => {
    const v = Math.max(0, Math.min(Y_MAX, safeNum(billions, 0) || 0));
    return plotBottom - (v / Y_MAX) * plotH;
  };
  const stepX = n > 1 ? plotW / (n - 1) : plotW;

  const svgWrap = document.createElement('div');
  svgWrap.className = 'ca-chart-svg-wrap';
  shell.appendChild(svgWrap);

  const svg = svgEl('svg', {
    class: 'ca-chart-svg',
    viewBox: `0 0 ${W} ${H}`,
    role: 'img',
    'aria-label': `27-fiscal-year California budget dual area and line chart from FY ${firstRow.fiscal_year} to FY ${lastRow.fiscal_year}. Total State Funds rose from ${formatBillionsB(sfStart)} to ${formatBillionsB(sfEnd)} (+${sfGrowth.toFixed(1)}%), and General Fund rose from ${formatBillionsB(gfStart)} to ${formatBillionsB(gfEnd)} (+${gfGrowth.toFixed(1)}%), with shaded bands marking the 2000–02 Dot-Com/Energy Crisis, 2008–10 Great Recession, and 2020–24 Pandemic/AI Surge cycles.`,
  });
  svg.appendChild(
    svgEl(
      'title',
      {},
      `27-Fiscal-Year California Budget & Boom-Bust Cycles (FY ${firstRow.fiscal_year} to FY ${lastRow.fiscal_year})`
    )
  );

  // Gradients for smooth dual areas
  const sfGradId = `ca-27yr-sf-grad-${instanceId}`;
  const gfGradId = `ca-27yr-gf-grad-${instanceId}`;
  const defs = svgEl('defs');

  const sfGrad = svgEl('linearGradient', { id: sfGradId, x1: '0', y1: '0', x2: '0', y2: '1' });
  sfGrad.appendChild(svgEl('stop', { offset: '0%', 'stop-color': cobalt, 'stop-opacity': '0.20' }));
  sfGrad.appendChild(svgEl('stop', { offset: '100%', 'stop-color': cobalt, 'stop-opacity': '0.02' }));
  defs.appendChild(sfGrad);

  const gfGrad = svgEl('linearGradient', { id: gfGradId, x1: '0', y1: '0', x2: '0', y2: '1' });
  gfGrad.appendChild(svgEl('stop', { offset: '0%', 'stop-color': teal, 'stop-opacity': '0.24' }));
  gfGrad.appendChild(svgEl('stop', { offset: '100%', 'stop-color': teal, 'stop-opacity': '0.03' }));
  defs.appendChild(gfGrad);

  svg.appendChild(defs);

  // Helper to map fiscal year string to index
  const findIdx = (fy, fallback) => {
    const i = series.findIndex((s) => s.fiscal_year === fy);
    return i >= 0 ? i : Math.max(0, Math.min(n - 1, fallback));
  };

  // 3 Historic Boom-Bust Vertical Shaded Era Bands (strictly non-overlapping top callouts)
  const eraBands = [
    {
      startIdx: findIdx('2000-01', 0),
      endIdx: findIdx('2002-03', 2),
      pillLabel: '2000–02 · DOT-COM / ENERGY',
      subLabel: cycles[0]?.oversight_lag_years ? `${cycles[0].oversight_lag_years} lag` : '1–2 yr lag',
      pillWidth: 196,
      align: 'left',
    },
    {
      startIdx: findIdx('2008-09', 8),
      endIdx: findIdx('2010-11', 10),
      pillLabel: '2008–10 · GREAT RECESSION',
      subLabel: cycles[1]?.oversight_lag_years ? `${cycles[1].oversight_lag_years} lag` : '2–4 yr lag',
      pillWidth: 184,
      align: 'center',
    },
    {
      startIdx: findIdx('2020-21', 20),
      endIdx: findIdx('2024-25', 24),
      pillLabel: '2020–24 · PANDEMIC / AI SURGE',
      subLabel: cycles[2]?.oversight_lag_years ? `${cycles[2].oversight_lag_years} lag` : '1–3 yr lag',
      pillWidth: 204,
      align: 'center',
    },
  ];

  const bandLayer = svgEl('g', { 'aria-hidden': 'true' });
  eraBands.forEach((band) => {
    const x1 = Math.max(M.left, xScale(band.startIdx) - stepX * 0.25);
    const x2 = Math.min(M.left + plotW, xScale(band.endIdx) + stepX * 0.25);
    const bandW = Math.max(18, x2 - x1);
    const centerX = x1 + bandW / 2;

    // Subtle shaded vertical band
    bandLayer.appendChild(
      svgEl('rect', {
        x: x1.toFixed(1),
        y: M.top,
        width: bandW.toFixed(1),
        height: plotH,
        fill: 'var(--tint-amber, #fff7ed)',
        opacity: '0.68',
      })
    );
    // Crisp left & right boundary hairlines
    bandLayer.appendChild(
      svgEl('line', {
        x1: x1.toFixed(1),
        y1: M.top,
        x2: x1.toFixed(1),
        y2: plotBottom,
        stroke: amber,
        'stroke-width': 0.85,
        'stroke-dasharray': '3 3',
        opacity: '0.45',
      })
    );
    bandLayer.appendChild(
      svgEl('line', {
        x1: x2.toFixed(1),
        y1: M.top,
        x2: x2.toFixed(1),
        y2: plotBottom,
        stroke: amber,
        'stroke-width': 0.85,
        'stroke-dasharray': '3 3',
        opacity: '0.45',
      })
    );

    // Top editorial callout pill (y = 6..25, well above M.top = 56)
    let pillX =
      band.align === 'left'
        ? M.left
        : Math.max(M.left, Math.min(M.left + plotW - band.pillWidth, centerX - band.pillWidth / 2));

    appendBadgePill(bandLayer, {
      x: pillX,
      y: 6,
      width: band.pillWidth,
      height: 19,
      label: band.pillLabel,
      tone: amber,
      tint: 'var(--tint-amber, #fff7ed)',
    });

    // Subtle lag sub-caption & connector tick to band top
    bandLayer.appendChild(
      svgEl(
        'text',
        {
          x: (pillX + band.pillWidth / 2).toFixed(1),
          y: 38,
          'text-anchor': 'middle',
          fill: 'var(--ink-muted, #4e5664)',
          'font-size': 9.2,
          class: 'ca-mono',
        },
        band.subLabel
      )
    );
    bandLayer.appendChild(
      svgEl('line', {
        x1: centerX.toFixed(1),
        y1: 42,
        x2: centerX.toFixed(1),
        y2: M.top,
        stroke: amber,
        'stroke-width': 0.9,
        opacity: '0.55',
      })
    );
  });
  svg.appendChild(bandLayer);

  // Gridlines & Y/X axes
  const gridLayer = svgEl('g', { 'aria-hidden': 'true' });
  const yTicks = [0, 100, 200, 300, Y_MAX];
  for (const t of yTicks) {
    const y = yScale(t);
    gridLayer.appendChild(
      svgEl('line', {
        x1: M.left,
        y1: y.toFixed(1),
        x2: M.left + plotW,
        y2: y.toFixed(1),
        stroke: 'var(--rule, #dcd5c9)',
        'stroke-width': t === 0 ? 1.25 : 0.85,
        'stroke-dasharray': t === 0 ? null : '3 3',
      })
    );
    gridLayer.appendChild(
      svgEl(
        'text',
        {
          x: M.left - 10,
          y: (y + 3.5).toFixed(1),
          'text-anchor': 'end',
          fill: 'var(--ink-muted, #4e5664)',
          'font-size': 10,
          class: 'ca-mono',
        },
        t === 0 ? '$0' : `$${t}B`
      )
    );
  }

  // Left axis baseline
  gridLayer.appendChild(
    svgEl('line', {
      x1: M.left,
      y1: M.top,
      x2: M.left,
      y2: plotBottom,
      stroke: 'var(--rule, #dcd5c9)',
      'stroke-width': 1.15,
    })
  );

  // X-axis ticks every 2 fiscal years (14 cleanly spaced labels, ~69px apart)
  series.forEach((s, i) => {
    if (i % 2 !== 0 && i !== n - 1) return;
    const x = xScale(i);
    gridLayer.appendChild(
      svgEl('line', {
        x1: x.toFixed(1),
        y1: plotBottom,
        x2: x.toFixed(1),
        y2: plotBottom + 5,
        stroke: 'var(--rule, #dcd5c9)',
        'stroke-width': 1,
      })
    );
    const shortFy = `${String(s.fiscal_year).slice(2)}`; // e.g. "00-01" -> "00-01"
    gridLayer.appendChild(
      svgEl(
        'text',
        {
          x: x.toFixed(1),
          y: plotBottom + 19,
          'text-anchor': 'middle',
          fill: 'var(--ink-muted, #4e5664)',
          'font-size': 9.6,
          class: 'ca-mono',
        },
        shortFy
      )
    );
  });

  // X-axis caption
  gridLayer.appendChild(
    svgEl(
      'text',
      {
        x: (M.left + plotW / 2).toFixed(1),
        y: H - 6,
        'text-anchor': 'middle',
        fill: 'var(--ink-muted, #4e5664)',
        'font-size': 9.4,
        class: 'ca-mono',
      },
      'FISCAL YEAR (FY 2000-01 THROUGH FY 2026-27 · DOF HISTORICAL ACTUALS & ENACTED BUDGETS)'
    )
  );
  svg.appendChild(gridLayer);

  // Compute coordinates for both series
  const sfPoints = series.map((s, i) => ({
    x: xScale(i),
    y: yScale(safeNum(s.total_state_funds_billions, 0)),
  }));
  const gfPoints = series.map((s, i) => ({
    x: xScale(i),
    y: yScale(safeNum(s.general_fund_billions, 0)),
  }));

  const sfLineD = buildMonotonePath(sfPoints);
  const gfLineD = buildMonotonePath(gfPoints);

  const sfAreaD = `${sfLineD} L ${sfPoints[n - 1].x.toFixed(1)} ${plotBottom.toFixed(1)} L ${sfPoints[0].x.toFixed(1)} ${plotBottom.toFixed(1)} Z`;
  const gfAreaD = `${gfLineD} L ${gfPoints[n - 1].x.toFixed(1)} ${plotBottom.toFixed(1)} L ${gfPoints[0].x.toFixed(1)} ${plotBottom.toFixed(1)} Z`;

  const seriesLayer = svgEl('g', { 'aria-hidden': 'true' });

  // Area fills
  seriesLayer.appendChild(svgEl('path', { d: sfAreaD, fill: `url(#${sfGradId})` }));
  seriesLayer.appendChild(svgEl('path', { d: gfAreaD, fill: `url(#${gfGradId})` }));

  // Smooth strokes
  seriesLayer.appendChild(
    svgEl('path', {
      d: sfLineD,
      fill: 'none',
      stroke: cobalt,
      'stroke-width': 2.5,
      'stroke-linecap': 'round',
      'stroke-linejoin': 'round',
    })
  );
  seriesLayer.appendChild(
    svgEl('path', {
      d: gfLineD,
      fill: 'none',
      stroke: teal,
      'stroke-width': 2.5,
      'stroke-linecap': 'round',
      'stroke-linejoin': 'round',
    })
  );

  // Start-point value annotations (FY 2000-01)
  seriesLayer.appendChild(
    svgEl(
      'text',
      {
        x: (sfPoints[0].x + 5).toFixed(1),
        y: (sfPoints[0].y - 10).toFixed(1),
        'text-anchor': 'start',
        fill: cobalt,
        'font-size': 9.8,
        'font-weight': 700,
        class: 'ca-mono',
      },
      formatBillionsB(sfStart)
    )
  );
  seriesLayer.appendChild(
    svgEl(
      'text',
      {
        x: (gfPoints[0].x + 5).toFixed(1),
        y: (gfPoints[0].y + 15).toFixed(1),
        'text-anchor': 'start',
        fill: teal,
        'font-size': 9.8,
        'font-weight': 700,
        class: 'ca-mono',
      },
      formatBillionsB(gfStart)
    )
  );

  // Direct right-hand endpoint labels (FY 2026-27)
  const sfLastPt = sfPoints[n - 1];
  const gfLastPt = gfPoints[n - 1];

  seriesLayer.appendChild(
    svgEl(
      'text',
      {
        x: (sfLastPt.x + 10).toFixed(1),
        y: (sfLastPt.y - 3).toFixed(1),
        'text-anchor': 'start',
        fill: cobalt,
        'font-size': 10.6,
        'font-weight': 700,
        class: 'ca-mono',
      },
      `State ${formatBillionsB(sfEnd)}`
    )
  );
  seriesLayer.appendChild(
    svgEl(
      'text',
      {
        x: (sfLastPt.x + 10).toFixed(1),
        y: (sfLastPt.y + 10).toFixed(1),
        'text-anchor': 'start',
        fill: 'var(--ink-muted, #4e5664)',
        'font-size': 9.4,
        class: 'ca-mono',
      },
      `+${sfGrowth.toFixed(1)}% (26 yr)`
    )
  );

  seriesLayer.appendChild(
    svgEl(
      'text',
      {
        x: (gfLastPt.x + 10).toFixed(1),
        y: (gfLastPt.y - 3).toFixed(1),
        'text-anchor': 'start',
        fill: teal,
        'font-size': 10.6,
        'font-weight': 700,
        class: 'ca-mono',
      },
      `GF ${formatBillionsB(gfEnd)}`
    )
  );
  seriesLayer.appendChild(
    svgEl(
      'text',
      {
        x: (gfLastPt.x + 10).toFixed(1),
        y: (gfLastPt.y + 10).toFixed(1),
        'text-anchor': 'start',
        fill: 'var(--ink-muted, #4e5664)',
        'font-size': 9.4,
        class: 'ca-mono',
      },
      `+${gfGrowth.toFixed(1)}% (26 yr)`
    )
  );

  svg.appendChild(seriesLayer);

  // Interactive hover/focus columns & points for all 27 fiscal years
  const interactiveLayer = svgEl('g');

  series.forEach((s, i) => {
    const cx = xScale(i);
    const sfY = sfPoints[i].y;
    const gfY = gfPoints[i].y;
    const gfB = safeNum(s.general_fund_billions, 0);
    const sfB = safeNum(s.total_state_funds_billions, 0);
    const allB = safeNum(s.total_all_funds_billions, 0);
    const fedB = safeNum(s.federal_funds_billions, 0);
    const gfYoY = safeNum(s.yoy_gf_pct_change);
    const sfYoY = safeNum(s.yoy_state_funds_pct_change);

    const hitX = i === 0 ? M.left : cx - stepX / 2;
    const hitW = i === 0 || i === n - 1 ? stepX / 2 : stepX;

    const g = svgEl('g', {
      class: 'ca-interactive',
      role: 'group',
      tabindex: '0',
      'aria-label': `FY ${s.fiscal_year}: General Fund ${formatBillionsB(gfB)} (${formatSignedPct(gfYoY)} YoY), Total State Funds ${formatBillionsB(sfB)} (${formatSignedPct(sfYoY)} YoY), ${s.fiscal_era || ''}. ${s.major_event_note || ''}`,
    });

    // Vertical guide line (shown on hover/focus)
    const guide = svgEl('line', {
      x1: cx.toFixed(1),
      y1: M.top,
      x2: cx.toFixed(1),
      y2: plotBottom,
      stroke: 'var(--ink-muted, #4e5664)',
      'stroke-width': 1,
      'stroke-dasharray': '2 2',
      opacity: '0',
    });
    g.appendChild(guide);

    // Full-height transparent hit target
    g.appendChild(
      svgEl('rect', {
        x: hitX.toFixed(1),
        y: M.top,
        width: Math.max(12, hitW).toFixed(1),
        height: plotH,
        fill: 'transparent',
      })
    );

    const sfDot = svgEl('circle', {
      cx: cx.toFixed(1),
      cy: sfY.toFixed(1),
      r: 3.2,
      fill: cobalt,
      stroke: 'var(--surface-card, #ffffff)',
      'stroke-width': 1.2,
    });
    const gfDot = svgEl('circle', {
      cx: cx.toFixed(1),
      cy: gfY.toFixed(1),
      r: 3.2,
      fill: teal,
      stroke: 'var(--surface-card, #ffffff)',
      'stroke-width': 1.2,
    });
    g.appendChild(sfDot);
    g.appendChild(gfDot);

    const setActive = (active) => {
      guide.setAttribute('opacity', active ? '0.65' : '0');
      sfDot.setAttribute('r', active ? '5.4' : '3.2');
      gfDot.setAttribute('r', active ? '5.4' : '3.2');
    };

    const showTip = (e, useElem) => {
      setActive(true);
      const phaseLabel = s.cycle_phase ? String(s.cycle_phase).toUpperCase() : '';
      tooltip.style.setProperty('--tooltip-accent', s.cycle_phase === 'bust' ? amber : cobalt);
      tooltip.innerHTML = `
        <div class="ca-tooltip-kicker">FY ${escapeHtml(s.fiscal_year)} · ${escapeHtml(s.fiscal_era || 'California State Budget')}</div>
        <div class="ca-tooltip-title">State Funds ${escapeHtml(formatBillionsB(sfB))} · General Fund ${escapeHtml(formatBillionsB(gfB))}</div>
        <div class="ca-tooltip-value">GF YoY: ${escapeHtml(formatSignedPct(gfYoY))} · State Funds YoY: ${escapeHtml(formatSignedPct(sfYoY))}</div>
        <div class="ca-tooltip-meta">
          <div><strong>All Funds (incl. Federal):</strong> ${escapeHtml(formatBillionsB(allB))} (Federal: ${escapeHtml(formatBillionsB(fedB))})</div>
          ${phaseLabel ? `<div><strong>Cycle Phase:</strong> ${escapeHtml(phaseLabel)} · <strong>Basis:</strong> ${escapeHtml(s.data_basis || 'DOF / Enacted')}</div>` : ''}
        </div>
        ${s.major_event_note ? `<p class="ca-tooltip-body" style="margin-top:0.35rem">${escapeHtml(s.major_event_note)}</p>` : ''}
      `;
      if (useElem) positionTooltipForElement(tooltip, shell, sfDot);
      else positionTooltip(tooltip, shell, e.clientX, e.clientY);
    };

    const clearTip = () => {
      setActive(false);
      hideTooltip(tooltip);
    };

    g.addEventListener('pointerenter', (e) => showTip(e, false));
    g.addEventListener('pointermove', (e) => positionTooltip(tooltip, shell, e.clientX, e.clientY));
    g.addEventListener('pointerleave', clearTip);
    g.addEventListener('focus', (e) => showTip(e, true));
    g.addEventListener('blur', clearTip);

    interactiveLayer.appendChild(g);
  });

  svg.appendChild(interactiveLayer);
  svgWrap.appendChild(svg);

  // Accessible collapsible WCAG 27-year table
  const details = document.createElement('details');
  details.className = 'sr-table-toggle';
  details.innerHTML = `
    <summary>View 27-fiscal-year California budget table (FY ${escapeHtml(firstRow.fiscal_year)} – FY ${escapeHtml(lastRow.fiscal_year)})</summary>
    <div class="sr-table-wrap">
      <table>
        <caption>California 27-Fiscal-Year Longitudinal Budget Series (FY ${escapeHtml(firstRow.fiscal_year)} – FY ${escapeHtml(lastRow.fiscal_year)}, in $ Billions)</caption>
        <thead>
          <tr>
            <th scope="col">Fiscal Year</th>
            <th scope="col" style="text-align:right">General Fund</th>
            <th scope="col" style="text-align:right">GF YoY %</th>
            <th scope="col" style="text-align:right">Total State Funds</th>
            <th scope="col" style="text-align:right">All Funds</th>
            <th scope="col">Fiscal Era</th>
            <th scope="col">Key Event &amp; Audit Context</th>
          </tr>
        </thead>
        <tbody>
          ${series
            .map(
              (s) => `
              <tr>
                <td><strong>FY ${escapeHtml(s.fiscal_year)}</strong></td>
                <td class="ca-num">${escapeHtml(formatBillionsB(s.general_fund_billions))}</td>
                <td class="ca-num">${escapeHtml(formatSignedPct(s.yoy_gf_pct_change))}</td>
                <td class="ca-num"><strong>${escapeHtml(formatBillionsB(s.total_state_funds_billions))}</strong></td>
                <td class="ca-num">${escapeHtml(formatBillionsB(s.total_all_funds_billions))}</td>
                <td>${escapeHtml(s.fiscal_era || '')}</td>
                <td>${escapeHtml(s.major_event_note || '')}</td>
              </tr>`
            )
            .join('')}
        </tbody>
      </table>
    </div>
  `;
  shell.appendChild(details);
}

/* -------------------------------------------------------------------------- */
/*  6. 26-Year "Repeat-Failure Playbooks" Stacked Era Bar Chart               */
/* -------------------------------------------------------------------------- */

/**
 * Render the 26-Year "Repeat-Failure Playbooks" Horizontal Stacked Era Bar
 * Chart across all 6 structural failure archetypes (58 classified cases),
 * segmented by the 3 historical eras (2000-2009 slate, 2010-2017 cobalt,
 * 2018-2026 amber) with right-hand mono totals, rich hover/focus tooltips,
 * and a collapsible WCAG semantic table.
 *
 * @param {HTMLElement} container
 * @param {any} longitudinal26yr
 */
export function renderFailurePlaybooksChart(container, longitudinal26yr) {
  if (!container) return;
  ensureChartStyles();
  container.innerHTML = '';

  const playbooksBlock = Array.isArray(longitudinal26yr)
    ? { archetypes: longitudinal26yr }
    : longitudinal26yr?.failure_playbooks || longitudinal26yr || {};

  const rawArchetypes = Array.isArray(playbooksBlock?.archetypes)
    ? playbooksBlock.archetypes.filter((a) => a && (a.short_name || a.name))
    : [];

  if (rawArchetypes.length === 0) {
    container.innerHTML =
      '<div class="ca-empty-state">No 26-year failure playbook records available.</div>';
    return;
  }

  const archetypes = [...rawArchetypes].sort(
    (a, b) => (safeNum(b.case_count_total, 0) || 0) - (safeNum(a.case_count_total, 0) || 0)
  );

  const totalClassified =
    safeNum(playbooksBlock.total_cases_classified) ||
    archetypes.reduce((acc, a) => acc + (safeNum(a.case_count_total, 0) || 0), 0);

  const eraTotals = playbooksBlock.era_totals || {
    '2000-2009': archetypes.reduce((acc, a) => acc + (safeNum(a.era_counts?.['2000-2009'], 0) || 0), 0),
    '2010-2017': archetypes.reduce((acc, a) => acc + (safeNum(a.era_counts?.['2010-2017'], 0) || 0), 0),
    '2018-2026': archetypes.reduce((acc, a) => acc + (safeNum(a.era_counts?.['2018-2026'], 0) || 0), 0),
  };

  const slate = getColorVar('slate');
  const cobalt = getColorVar('cobalt');
  const amber = getColorVar('amber');

  const eras = [
    { key: '2000-2009', label: '2000–2009', color: slate, count: safeNum(eraTotals['2000-2009'], 0) || 0 },
    { key: '2010-2017', label: '2010–2017', color: cobalt, count: safeNum(eraTotals['2010-2017'], 0) || 0 },
    { key: '2018-2026', label: '2018–2026', color: amber, count: safeNum(eraTotals['2018-2026'], 0) || 0 },
  ];

  const shell = document.createElement('div');
  shell.className = 'ca-chart-shell';
  container.appendChild(shell);

  const tooltip = createTooltip(shell);

  // Header
  const header = document.createElement('div');
  header.className = 'ca-chart-header';
  header.innerHTML = `
    <div class="ca-chart-title-group">
      <p class="ca-chart-kicker">26-Year Structural Failure Taxonomy · ${archetypes.length} Playbooks · ${totalClassified} Classified Audits</p>
      <p class="ca-chart-subtitle">Every structural failure archetype recurs across all three eras (2000–2009, 2010–2017, and 2018–2026) — counts exclude subset overlaps and exposure bands are strictly non-additive.</p>
    </div>
  `;
  shell.appendChild(header);

  // Inline legend for the 3 eras
  const legend = document.createElement('div');
  legend.className = 'ca-chart-legend';
  legend.innerHTML = `
    ${eras
      .map(
        (era) =>
          `<span class="ca-legend-item"><span class="ca-legend-swatch" style="background:${era.color}"></span>${escapeHtml(era.label)} (${era.count} cases)</span>`
      )
      .join('')}
    <span class="ca-legend-item ca-mono" style="margin-left:auto;font-size:0.72rem">TOTAL: ${totalClassified} AUDITED CASES</span>
  `;
  shell.appendChild(legend);

  // SVG Geometry — responsive viewBox="0 0 1080 310"
  const W = 1080;
  const H = 310;
  const M = { top: 28, right: 148, bottom: 34, left: 244 };
  const plotW = W - M.left - M.right; // 688px
  const plotH = H - M.top - M.bottom; // 248px
  const ROW_H = plotH / archetypes.length; // ~41.33px for 6 rows

  const maxTotal = Math.max(15, ...archetypes.map((a) => safeNum(a.case_count_total, 0) || 0));
  const X_MAX = Math.ceil(maxTotal / 4) * 4; // 16
  const xScale = (val) => M.left + (Math.max(0, safeNum(val, 0) || 0) / X_MAX) * plotW;

  const svgWrap = document.createElement('div');
  svgWrap.className = 'ca-chart-svg-wrap';
  shell.appendChild(svgWrap);

  const svg = svgEl('svg', {
    class: 'ca-chart-svg',
    viewBox: `0 0 ${W} ${H}`,
    role: 'img',
    'aria-label': `Horizontal stacked era bar chart of ${archetypes.length} repeat-failure playbooks across ${totalClassified} classified California audits from 2000 to 2026, segmented by 2000–2009, 2010–2017, and 2018–2026.`,
  });
  svg.appendChild(
    svgEl(
      'title',
      {},
      `26-Year Repeat-Failure Playbooks Stacked Era Distribution (${totalClassified} Classified Cases)`
    )
  );

  // Vertical gridlines & ticks
  const gridLayer = svgEl('g', { 'aria-hidden': 'true' });
  const tickStep = X_MAX <= 16 ? 4 : Math.ceil(X_MAX / 4);
  for (let t = 0; t <= X_MAX; t += tickStep) {
    const x = xScale(t);
    gridLayer.appendChild(
      svgEl('line', {
        x1: x.toFixed(1),
        y1: M.top - 4,
        x2: x.toFixed(1),
        y2: M.top + plotH + 4,
        stroke: 'var(--rule, #dcd5c9)',
        'stroke-width': t === 0 ? 1.25 : 0.85,
        'stroke-dasharray': t === 0 ? null : '3 3',
      })
    );
    gridLayer.appendChild(
      svgEl(
        'text',
        {
          x: x.toFixed(1),
          y: M.top - 10,
          'text-anchor': 'middle',
          fill: 'var(--ink-muted, #4e5664)',
          'font-size': 9.6,
          class: 'ca-mono',
        },
        t === 0 ? '0' : `${t}`
      )
    );
    gridLayer.appendChild(
      svgEl(
        'text',
        {
          x: x.toFixed(1),
          y: H - 10,
          'text-anchor': 'middle',
          fill: 'var(--ink-muted, #4e5664)',
          'font-size': 9.6,
          class: 'ca-mono',
        },
        t === 0 ? '0' : `${t} cases`
      )
    );
  }

  // Right column header
  gridLayer.appendChild(
    svgEl(
      'text',
      {
        x: M.left + plotW + 14,
        y: M.top - 10,
        'text-anchor': 'start',
        fill: 'var(--ink-muted, #4e5664)',
        'font-size': 9.2,
        'font-weight': 600,
        class: 'ca-mono',
      },
      'TOTAL · SHARE'
    )
  );
  svg.appendChild(gridLayer);

  // Render stacked archetype rows
  archetypes.forEach((a, idx) => {
    const y = M.top + idx * ROW_H;
    const barH = Math.min(22, ROW_H - 16);
    const barY = y + (ROW_H - barH) / 2;

    const c1 = safeNum(a.era_counts?.['2000-2009'], 0) || 0;
    const c2 = safeNum(a.era_counts?.['2010-2017'], 0) || 0;
    const c3 = safeNum(a.era_counts?.['2018-2026'], 0) || 0;
    const total = safeNum(a.case_count_total, c1 + c2 + c3) || c1 + c2 + c3;
    const sharePct =
      safeNum(a.share_of_26yr_cases_pct) ??
      (totalClassified > 0 ? (total / totalClassified) * 100 : 0);

    const shortLabel = truncateText(a.short_name || a.name, 29);
    const eraMeta = `${c1} (00–09) · ${c2} (10–17) · ${c3} (18–26)`;

    const g = svgEl('g', {
      class: 'ca-interactive',
      role: 'group',
      tabindex: '0',
      'aria-label': `${a.name}: ${total} cases (${sharePct.toFixed(1)}% of 26-year total) — ${c1} in 2000–2009, ${c2} in 2010–2017, ${c3} in 2018–2026.`,
    });

    if (idx > 0) {
      g.appendChild(
        svgEl('line', {
          x1: 0,
          y1: y.toFixed(1),
          x2: W,
          y2: y.toFixed(1),
          stroke: 'var(--rule, #dcd5c9)',
          'stroke-width': 0.5,
          opacity: '0.55',
        })
      );
    }

    g.appendChild(
      svgEl('rect', {
        class: 'ca-row-hit',
        x: 0,
        y: (y + 1).toFixed(1),
        width: W,
        height: (ROW_H - 2).toFixed(1),
        rx: 2,
      })
    );

    // Left axis labels
    g.appendChild(
      svgEl(
        'text',
        {
          x: M.left - 12,
          y: (y + ROW_H * 0.43).toFixed(1),
          'text-anchor': 'end',
          fill: 'var(--ink, #151921)',
          'font-size': 11.2,
          'font-weight': 600,
        },
        shortLabel
      )
    );
    g.appendChild(
      svgEl(
        'text',
        {
          x: M.left - 12,
          y: (y + ROW_H * 0.77).toFixed(1),
          'text-anchor': 'end',
          fill: 'var(--ink-muted, #4e5664)',
          'font-size': 9.1,
          class: 'ca-mono',
        },
        eraMeta
      )
    );

    // Stacked horizontal era bars
    const segs = [
      { count: c1, color: slate },
      { count: c2, color: cobalt },
      { count: c3, color: amber },
    ];
    let running = 0;
    segs.forEach((seg) => {
      if (seg.count <= 0) return;
      const sx = xScale(running);
      const ex = xScale(running + seg.count);
      const sw = Math.max(2, ex - sx);

      g.appendChild(
        svgEl('rect', {
          x: sx.toFixed(1),
          y: barY.toFixed(1),
          width: sw.toFixed(1),
          height: barH.toFixed(1),
          rx: 2,
          fill: seg.color,
          opacity: '0.90',
        })
      );

      // Crisp seam between stacked segments
      if (running > 0) {
        g.appendChild(
          svgEl('line', {
            x1: sx.toFixed(1),
            y1: barY.toFixed(1),
            x2: sx.toFixed(1),
            y2: (barY + barH).toFixed(1),
            stroke: 'var(--surface-card, #ffffff)',
            'stroke-width': 1.5,
          })
        );
      }

      // Inside-segment count label when wide enough
      if (sw >= 24) {
        g.appendChild(
          svgEl(
            'text',
            {
              x: (sx + sw / 2).toFixed(1),
              y: (barY + barH / 2 + 3.5).toFixed(1),
              'text-anchor': 'middle',
              fill: '#ffffff',
              'font-size': 9.6,
              'font-weight': 700,
              class: 'ca-mono',
            },
            String(seg.count)
          )
        );
      }

      running += seg.count;
    });

    // Right-hand total case count + share % mono label
    const xEnd = xScale(total);
    g.appendChild(
      svgEl(
        'text',
        {
          x: (xEnd + 10).toFixed(1),
          y: (barY + barH / 2 + 3.8).toFixed(1),
          'text-anchor': 'start',
          fill: 'var(--ink, #151921)',
          'font-size': 10.8,
          'font-weight': 700,
          class: 'ca-mono',
        },
        `${total} cases (${sharePct.toFixed(1)}%)`
      )
    );

    const recurringList = Array.isArray(a.recurring_agencies_and_actors)
      ? a.recurring_agencies_and_actors.join(', ')
      : '';

    const showTip = (e, useElem) => {
      tooltip.style.setProperty('--tooltip-accent', amber);
      tooltip.innerHTML = `
        <div class="ca-tooltip-kicker">Repeat-Failure Playbook · ${total} Classified Cases (${sharePct.toFixed(1)}%)</div>
        <div class="ca-tooltip-title">${escapeHtml(a.name)}</div>
        <div class="ca-tooltip-value">2000–09: ${c1} · 2010–17: ${c2} · 2018–26: ${c3}</div>
        <div class="ca-tooltip-meta">
          ${recurringList ? `<div><strong>Recurring Agencies / Vendors:</strong> ${escapeHtml(recurringList)}</div>` : ''}
          ${a.documented_exposure_band_display ? `<div><strong>Exposure Band (non-additive):</strong> ${escapeHtml(a.documented_exposure_band_display)}</div>` : ''}
        </div>
        ${a.proven_remediation_lesson ? `<p class="ca-tooltip-body" style="margin-top:0.35rem"><strong>Structural Lesson:</strong> ${escapeHtml(a.proven_remediation_lesson)}</p>` : ''}
      `;
      if (useElem) positionTooltipForElement(tooltip, shell, g);
      else positionTooltip(tooltip, shell, e.clientX, e.clientY);
    };

    g.addEventListener('pointerenter', (e) => showTip(e, false));
    g.addEventListener('pointermove', (e) => positionTooltip(tooltip, shell, e.clientX, e.clientY));
    g.addEventListener('pointerleave', () => hideTooltip(tooltip));
    g.addEventListener('focus', (e) => showTip(e, true));
    g.addEventListener('blur', () => hideTooltip(tooltip));

    svg.appendChild(g);
  });

  svgWrap.appendChild(svg);

  // Accessible collapsible WCAG semantic table
  const details = document.createElement('details');
  details.className = 'sr-table-toggle';
  details.innerHTML = `
    <summary>View 26-year repeat-failure playbooks table (${archetypes.length} archetypes, ${totalClassified} classified cases)</summary>
    <div class="sr-table-wrap">
      <table>
        <caption>26-Year Structural Failure Playbooks Across Three Historical Eras (Non-Additive Exposure Bands)</caption>
        <thead>
          <tr>
            <th scope="col">Failure Playbook Archetype</th>
            <th scope="col" style="text-align:right">2000–09</th>
            <th scope="col" style="text-align:right">2010–17</th>
            <th scope="col" style="text-align:right">2018–26</th>
            <th scope="col" style="text-align:right">Total</th>
            <th scope="col" style="text-align:right">Share</th>
            <th scope="col">Documented Exposure Band (Non-Additive)</th>
            <th scope="col">Structural Remediation Lesson</th>
          </tr>
        </thead>
        <tbody>
          ${archetypes
            .map((a) => {
              const c1 = safeNum(a.era_counts?.['2000-2009'], 0) || 0;
              const c2 = safeNum(a.era_counts?.['2010-2017'], 0) || 0;
              const c3 = safeNum(a.era_counts?.['2018-2026'], 0) || 0;
              const total = safeNum(a.case_count_total, c1 + c2 + c3) || c1 + c2 + c3;
              const sharePct =
                safeNum(a.share_of_26yr_cases_pct) ??
                (totalClassified > 0 ? (total / totalClassified) * 100 : 0);
              return `
                <tr>
                  <td><strong>${escapeHtml(a.name)}</strong></td>
                  <td class="ca-num">${c1}</td>
                  <td class="ca-num">${c2}</td>
                  <td class="ca-num">${c3}</td>
                  <td class="ca-num"><strong>${total}</strong></td>
                  <td class="ca-num">${sharePct.toFixed(1)}%</td>
                  <td>${escapeHtml(a.documented_exposure_band_display || '')}</td>
                  <td>${escapeHtml(a.proven_remediation_lesson || '')}</td>
                </tr>`;
            })
            .join('')}
        </tbody>
      </table>
    </div>
  `;
  shell.appendChild(details);
}

/* -------------------------------------------------------------------------- */
/*  7. School District Capital Appreciation Bonds (CAB) Repayment Multiples   */
/* -------------------------------------------------------------------------- */

function shortenCabDistrict(name) {
  return String(name || '')
    .replace('Elementary School District', 'Elementary SD')
    .replace('Unified School District', 'USD')
    .replace('Union High School District', 'Union High SD')
    .replace('Union School District', 'Union SD');
}

/**
 * Render pure-SVG horizontal bar chart of the 8 verified California School
 * District pre-AB 182 Capital Appreciation Bonds (CABs) with a vertical dashed
 * statutory cap reference line at 4.0x (AB 182, 2013), right-hand mono labels,
 * bounded hover/focus tooltip, and collapsible WCAG semantic table.
 *
 * @param {HTMLElement} container
 * @param {any} hiddenBlindspots
 */
export function renderCabMultiplesChart(container, hiddenBlindspots) {
  if (!container) return;
  ensureChartStyles();
  container.innerHTML = '';

  const cabBlock = hiddenBlindspots?.cab_bond_multiples || hiddenBlindspots || {};
  const rawDistricts = Array.isArray(cabBlock.districts) ? cabBlock.districts : [];
  if (rawDistricts.length === 0) {
    container.innerHTML = '<div class="ca-empty-state">No school district CAB bond records available.</div>';
    return;
  }

  const summary = cabBlock.portfolio_summary || {};
  const districts = [...rawDistricts].sort(
    (a, b) => (safeNum(b.computed_multiple, 0) || 0) - (safeNum(a.computed_multiple, 0) || 0)
  );

  const totalPrincipal =
    safeNum(summary.total_principal_usd) ??
    districts.reduce((s, d) => s + (safeNum(d.principal_usd, 0) || 0), 0);
  const totalRepayment =
    safeNum(summary.total_repayment_usd) ??
    districts.reduce((s, d) => s + (safeNum(d.total_repayment_usd, 0) || 0), 0);
  const totalInterest =
    safeNum(summary.total_interest_usd) ?? Math.max(0, totalRepayment - totalPrincipal);
  const interestSharePct =
    safeNum(summary.interest_share_of_repayment_pct) ??
    (totalRepayment > 0 ? (totalInterest / totalRepayment) * 100 : 0);
  const weightedMult =
    safeNum(summary.weighted_avg_multiple) ??
    (totalPrincipal > 0 ? totalRepayment / totalPrincipal : 0);
  const medianMult =
    safeNum(summary.median_multiple) ??
    (computeMedian(districts.map((d) => d.computed_multiple)) || 0);
  const excessAboveCap =
    safeNum(summary.total_excess_above_ab182_4to1_cap_usd) ??
    districts.reduce((s, d) => s + (safeNum(d.excess_above_ab182_cap_usd, 0) || 0), 0);

  const shell = document.createElement('div');
  shell.className = 'ca-chart-shell';
  container.appendChild(shell);

  const tooltip = createTooltip(shell);

  const crimson = getColorVar('crimson');
  const amber = getColorVar('amber');
  const cobalt = getColorVar('cobalt');
  const teal = getColorVar('teal');

  // Header callout strip
  const callout = document.createElement('div');
  callout.className = 'ca-callout-strip';
  callout.style.setProperty('--callout-accent', crimson);
  callout.innerHTML = `
    <div>
      <strong>${districts.length} Verified Pre-AB 182 School CABs:</strong>
      <strong>${escapeHtml(formatCurrencyShort(totalPrincipal))}</strong> principal →
      <strong>${escapeHtml(formatCurrencyShort(totalRepayment))}</strong> total repayment
      (<strong>${interestSharePct.toFixed(1)}%</strong> interest; <strong>${weightedMult.toFixed(2)}×</strong> weighted ·
      <strong>${medianMult.toFixed(2)}×</strong> median; <strong>+${escapeHtml(formatCurrencyShort(excessAboveCap))}</strong> above AB 182's 4:1 statutory cap).
    </div>
    <span class="ca-callout-metric">${weightedMult.toFixed(2)}× Weighted</span>
  `;
  shell.appendChild(callout);

  // Inline legend
  const legend = document.createElement('div');
  legend.className = 'ca-chart-legend';
  legend.innerHTML = `
    <span class="ca-legend-item"><span class="ca-legend-swatch" style="background:var(--tone-crimson)"></span>Extreme Compounding (&ge;13×)</span>
    <span class="ca-legend-item"><span class="ca-legend-swatch" style="background:var(--tone-amber)"></span>High Compounding (9×–13×)</span>
    <span class="ca-legend-item"><span class="ca-legend-swatch" style="background:var(--tone-cobalt)"></span>Above 4:1 Cap (4×–9×)</span>
    <span class="ca-legend-item"><span class="ca-legend-swatch" style="background:transparent;border-left:2px dashed var(--tone-teal);width:4px;border-radius:0"></span>4.0× AB 182 Statutory Cap (2013)</span>
  `;
  shell.appendChild(legend);

  // SVG Dimensions
  const W = 1040;
  const ROW_H = 44;
  const M = { top: 44, right: 264, bottom: 32, left: 244 };
  const plotW = W - M.left - M.right; // 532px
  const plotH = districts.length * ROW_H;
  const H = M.top + plotH + M.bottom;

  const maxMult = Math.max(...districts.map((d) => safeNum(d.computed_multiple, 0) || 0), 15.25);
  const X_MAX = Math.ceil(maxMult / 2) * 2; // 16x
  const AB182_CAP = 4.0;
  const xScale = (mult) => M.left + (Math.max(0, Number(mult) || 0) / X_MAX) * plotW;

  const svgWrap = document.createElement('div');
  svgWrap.className = 'ca-chart-svg-wrap';
  shell.appendChild(svgWrap);

  const svg = svgEl('svg', {
    class: 'ca-chart-svg',
    viewBox: `0 0 ${W} ${H}`,
    role: 'img',
    'aria-label': `Horizontal bar chart of ${districts.length} California school district Capital Appreciation Bond repayment multiples, ranging from ${districts[districts.length - 1]?.computed_multiple}x to ${districts[0]?.computed_multiple}x, compared against California's 4.0x AB 182 statutory cap enacted in 2013.`,
  });
  svg.appendChild(
    svgEl(
      'title',
      {},
      `California School District Capital Appreciation Bond Repayment Multiples vs. AB 182 4.0× Statutory Cap (${districts.length} Verified Districts)`
    )
  );

  // Vertical gridlines & axis labels
  const gridLayer = svgEl('g', { 'aria-hidden': 'true' });
  for (let t = 0; t <= X_MAX; t += 4) {
    const x = xScale(t);
    gridLayer.appendChild(
      svgEl('line', {
        x1: x.toFixed(1),
        y1: M.top - 4,
        x2: x.toFixed(1),
        y2: M.top + plotH + 4,
        stroke: 'var(--rule, #dcd5c9)',
        'stroke-width': t === 0 ? 1.25 : 0.85,
        'stroke-dasharray': t === 0 ? null : '3 3',
      })
    );
    gridLayer.appendChild(
      svgEl(
        'text',
        {
          x: x.toFixed(1),
          y: H - 10,
          'text-anchor': 'middle',
          fill: 'var(--ink-muted, #4e5664)',
          'font-size': 9.6,
          class: 'ca-mono',
        },
        `${t}×`
      )
    );
  }

  // Right column header
  gridLayer.appendChild(
    svgEl(
      'text',
      {
        x: M.left + plotW + 14,
        y: M.top - 12,
        'text-anchor': 'start',
        fill: 'var(--ink-muted, #4e5664)',
        'font-size': 9.2,
        'font-weight': 600,
        class: 'ca-mono',
      },
      'PRINCIPAL → REPAYMENT (MULTIPLE)'
    )
  );
  svg.appendChild(gridLayer);

  // Render 8 district rows
  districts.forEach((d, idx) => {
    const y = M.top + idx * ROW_H;
    const barH = 20;
    const barY = y + (ROW_H - barH) / 2;

    const mult = safeNum(d.computed_multiple, 0) || 0;
    const principal = safeNum(d.principal_usd, 0) || 0;
    const repayment = safeNum(d.total_repayment_usd, 0) || 0;
    const interest = safeNum(d.total_interest_usd, Math.max(0, repayment - principal)) || 0;
    const excess = safeNum(d.excess_above_ab182_cap_usd, 0) || 0;
    const termYrs = safeNum(d.term_years, 0) || 0;
    const intPct = repayment > 0 ? (interest / repayment) * 100 : 0;

    const barColor = mult >= 13 ? crimson : mult >= 9 ? amber : cobalt;
    const shortName = truncateText(shortenCabDistrict(d.district), 30);
    const metaSub = `${d.county || 'CA'} · ${d.sale_year || ''} · ${termYrs.toFixed(1)}y term`;
    const rightLabel = `${formatCurrencyShort(principal)} → ${formatCurrencyShort(repayment)} (${mult.toFixed(2)}×)`;

    const g = svgEl('g', {
      class: 'ca-interactive',
      role: 'group',
      tabindex: '0',
      'aria-label': `${d.district} (${d.county} County, ${d.sale_year}): ${formatCurrencyShort(principal)} principal to ${formatCurrencyShort(repayment)} total repayment (${mult.toFixed(2)}x multiple, ${formatCurrencyShort(interest)} interest over ${termYrs} years).`,
    });

    if (idx > 0) {
      g.appendChild(
        svgEl('line', {
          x1: 0,
          y1: y.toFixed(1),
          x2: W,
          y2: y.toFixed(1),
          stroke: 'var(--rule, #dcd5c9)',
          'stroke-width': 0.5,
          opacity: '0.55',
        })
      );
    }

    g.appendChild(
      svgEl('rect', {
        class: 'ca-row-hit',
        x: 0,
        y: (y + 1).toFixed(1),
        width: W,
        height: (ROW_H - 2).toFixed(1),
        rx: 2,
      })
    );

    // Left district labels
    g.appendChild(
      svgEl(
        'text',
        {
          x: M.left - 12,
          y: (y + ROW_H * 0.43).toFixed(1),
          'text-anchor': 'end',
          fill: 'var(--ink, #151921)',
          'font-size': 11.2,
          'font-weight': 600,
        },
        shortName
      )
    );
    g.appendChild(
      svgEl(
        'text',
        {
          x: M.left - 12,
          y: (y + ROW_H * 0.77).toFixed(1),
          'text-anchor': 'end',
          fill: 'var(--ink-muted, #4e5664)',
          'font-size': 9.1,
          class: 'ca-mono',
        },
        metaSub
      )
    );

    // Horizontal bar (full multiple)
    const barW = Math.max(4, xScale(mult) - M.left);
    g.appendChild(
      svgEl('rect', {
        x: M.left.toFixed(1),
        y: barY.toFixed(1),
        width: barW.toFixed(1),
        height: barH.toFixed(1),
        rx: 2,
        fill: barColor,
        opacity: '0.88',
      })
    );

    // Subtle overlay marking portion within the 4:1 statutory cap
    const capW = Math.min(barW, xScale(AB182_CAP) - M.left);
    if (capW > 2) {
      g.appendChild(
        svgEl('rect', {
          x: M.left.toFixed(1),
          y: barY.toFixed(1),
          width: capW.toFixed(1),
          height: barH.toFixed(1),
          rx: 2,
          fill: 'var(--surface-card, #ffffff)',
          opacity: '0.22',
        })
      );
    }

    // Right-hand mono label in dedicated right margin
    g.appendChild(
      svgEl(
        'text',
        {
          x: (M.left + plotW + 14).toFixed(1),
          y: (barY + barH / 2 + 3.8).toFixed(1),
          'text-anchor': 'start',
          fill: mult >= 13 ? crimson : 'var(--ink, #151921)',
          'font-size': 10.4,
          'font-weight': 700,
          class: 'ca-mono',
        },
        rightLabel
      )
    );

    const showTip = (e, useElem) => {
      tooltip.style.setProperty('--tooltip-accent', barColor);
      tooltip.innerHTML = `
        <div class="ca-tooltip-kicker">Pre-AB 182 School CAB · ${escapeHtml(d.county || '')} County (${escapeHtml(String(d.sale_year || ''))})</div>
        <div class="ca-tooltip-title">${escapeHtml(d.district)}</div>
        <div class="ca-tooltip-value">${escapeHtml(formatCurrencyShort(principal))} → ${escapeHtml(formatCurrencyShort(repayment))} (${mult.toFixed(2)}×)</div>
        <div class="ca-tooltip-meta">
          <div><strong>Total Interest Cost:</strong> ${escapeHtml(formatCurrencyShort(interest))} (${intPct.toFixed(1)}% of repayment)</div>
          <div><strong>Term Length:</strong> ${termYrs.toFixed(1)} years (AB 182 cap: 25 yrs)</div>
          <div><strong>Excess Above AB 182 (4:1 Cap):</strong> +${escapeHtml(formatCurrencyShort(excess))} (${Number(d.multiple_of_ab182_cap || mult / 4).toFixed(2)}× cap)</div>
        </div>
        ${d.callable_note ? `<p class="ca-tooltip-body" style="margin-top:0.35rem">${escapeHtml(d.callable_note)}</p>` : ''}
        ${d.source_label ? `<div class="ca-tooltip-meta" style="margin-top:0.3rem;opacity:0.85">Source: ${escapeHtml(d.source_label)}</div>` : ''}
      `;
      if (useElem) positionTooltipForElement(tooltip, shell, g);
      else positionTooltip(tooltip, shell, e.clientX, e.clientY);
    };

    g.addEventListener('pointerenter', (e) => showTip(e, false));
    g.addEventListener('pointermove', (e) => positionTooltip(tooltip, shell, e.clientX, e.clientY));
    g.addEventListener('pointerleave', () => hideTooltip(tooltip));
    g.addEventListener('focus', (e) => showTip(e, true));
    g.addEventListener('blur', () => hideTooltip(tooltip));

    svg.appendChild(g);
  });

  // Crisp vertical dashed reference line at 4.0x (AB 182 Statutory Cap, 2013)
  const capX = xScale(AB182_CAP);
  const capLayer = svgEl('g', { 'aria-hidden': 'true' });
  capLayer.appendChild(
    svgEl('line', {
      x1: capX.toFixed(1),
      y1: M.top - 10,
      x2: capX.toFixed(1),
      y2: M.top + plotH + 6,
      stroke: teal,
      'stroke-width': 2,
      'stroke-dasharray': '5 4',
    })
  );
  capLayer.appendChild(
    svgEl('rect', {
      x: (capX - 6).toFixed(1),
      y: (M.top - 34).toFixed(1),
      width: 214,
      height: 19,
      rx: 3,
      fill: 'var(--tint-teal, #eef6f7)',
      stroke: teal,
      'stroke-width': 1,
    })
  );
  capLayer.appendChild(
    svgEl(
      'text',
      {
        x: (capX + 2).toFixed(1),
        y: (M.top - 21).toFixed(1),
        'text-anchor': 'start',
        fill: teal,
        'font-size': 9.6,
        'font-weight': 700,
        class: 'ca-mono',
      },
      '4.0× AB 182 Statutory Cap (2013)'
    )
  );
  svg.appendChild(capLayer);

  svgWrap.appendChild(svg);

  // Accessible collapsible WCAG semantic table
  const details = document.createElement('details');
  details.className = 'sr-table-toggle';
  details.innerHTML = `
    <summary>View school district CAB repayment table (${districts.length} verified districts)</summary>
    <div class="sr-table-wrap">
      <table>
        <caption>Eight Verified Pre-AB 182 California School District Capital Appreciation Bonds vs. AB 182 4:1 Statutory Cap (2013)</caption>
        <thead>
          <tr>
            <th scope="col">School District</th>
            <th scope="col">County</th>
            <th scope="col" style="text-align:right">Sale Year</th>
            <th scope="col" style="text-align:right">Principal</th>
            <th scope="col" style="text-align:right">Total Repayment</th>
            <th scope="col" style="text-align:right">Total Interest</th>
            <th scope="col" style="text-align:right">Multiple</th>
            <th scope="col" style="text-align:right">Excess &gt; 4:1 Cap</th>
            <th scope="col" style="text-align:right">Term (Yrs)</th>
          </tr>
        </thead>
        <tbody>
          ${districts
            .map((d) => {
              const mult = safeNum(d.computed_multiple, 0) || 0;
              return `
                <tr>
                  <td><strong>${escapeHtml(d.district)}</strong></td>
                  <td>${escapeHtml(d.county || '')}</td>
                  <td class="ca-num">${escapeHtml(String(d.sale_year || ''))}</td>
                  <td class="ca-num">${escapeHtml(formatUsdExact(d.principal_usd))}</td>
                  <td class="ca-num"><strong>${escapeHtml(formatUsdExact(d.total_repayment_usd))}</strong></td>
                  <td class="ca-num">${escapeHtml(formatUsdExact(d.total_interest_usd))}</td>
                  <td class="ca-num"><strong>${mult.toFixed(2)}×</strong></td>
                  <td class="ca-num">+${escapeHtml(formatUsdExact(d.excess_above_ab182_cap_usd))}</td>
                  <td class="ca-num">${Number(d.term_years || 0).toFixed(1)}</td>
                </tr>`;
            })
            .join('')}
        </tbody>
      </table>
    </div>
  `;
  shell.appendChild(details);
}

/* -------------------------------------------------------------------------- */
/*  8. At-a-Glance Visual Highlights: 3-Panel Breakthrough Infographic        */
/* -------------------------------------------------------------------------- */

/**
 * Render the "At-a-Glance Visual Highlights" pure-SVG 3-panel graphic strip
 * near the top of the Forensic Lab:
 *   - Panel A: Appropriation-to-Delivery Lag (Prop 1 Water, BEAD, BHCIP, Homekey+, HVIP queue)
 *   - Panel B: 39.00x Procurement Cap Cliff ($249K-$249,999 vs $250K-$250,999 SCPRS POs)
 *   - Panel C: Medicare Hospice Vanishing Wave & Municipal Risk Blind Spot
 *
 * Reads dynamically from `forensicLab` with safe graceful fallbacks, adapts
 * automatically to Light & Dark themes via CSS tokens, and includes an
 * accessible collapsible semantic data table.
 *
 * @param {HTMLElement} container
 * @param {any} forensicLab
 */
export function renderBreakthroughVisualChart(container, forensicLab) {
  if (!container) return;
  ensureChartStyles();
  container.innerHTML = '';

  const lag = forensicLab?.wave9_original_crossmatch?.appropriation_to_delivery_lag_index || {};
  const scprs = forensicLab?.wave10_breakthrough_discoveries?.scprs_threshold_bunching_and_splits || {};
  const hospice = forensicLab?.wave10_breakthrough_discoveries?.hospice_oig_surge_and_vanishing_wave || {};
  const cities = forensicLab?.wave10_breakthrough_discoveries?.city_483_retirement_inversion_blindspot || {};

  const crimson = getColorVar('crimson');
  const amber = getColorVar('amber');
  const cobalt = getColorVar('cobalt');
  const teal = getColorVar('teal');

  // --- Panel A Data: Appropriation-to-Delivery Lag ---
  const rawPortfolios = Array.isArray(lag.portfolios) ? lag.portfolios : [];
  const findPortfolio = (needle) =>
    rawPortfolios.find((p) => String(p?.program || '').toLowerCase().includes(needle));

  const pWater = findPortfolio('water storage');
  const pBead = findPortfolio('bead');
  const pBhcip = findPortfolio('bhcip');
  const pHomekey = findPortfolio('homekey+');
  const pHvip = findPortfolio('hvip');

  const hvipUnredeemedPct = safeNum(lag.hvip_aug2026_active_queue_unredeemed_pct, 90.4);
  const hvipRedeemedQueuePct = Number((100 - hvipUnredeemedPct).toFixed(1));

  const lagRows = [
    {
      label: 'Prop 1 Water (WSIP)',
      authUsd: safeNum(pWater?.authorized_usd, 2.7e9),
      pct: safeNum(pWater?.operational_delivery_pct, 0.0),
      years: safeNum(pWater?.elapsed_years, 12.1),
      tone: crimson,
      detail:
        pWater?.operational_or_redeemed_metric ||
        '0 acre-feet operational after 12.1 yrs; 3 of 8 major projects collapsed or suspended.',
    },
    {
      label: 'BEAD Broadband',
      authUsd: safeNum(pBead?.authorized_usd, 1.86e9),
      pct: safeNum(pBead?.operational_delivery_pct, 0.0),
      years: safeNum(pBead?.elapsed_years, 5.1),
      tone: crimson,
      detail:
        pBead?.operational_or_redeemed_metric ||
        '0 locations constructed 5.1 yrs post-enactment; Notice of Award signed Nov 2026.',
    },
    {
      label: 'Prop 1 BHCIP Beds',
      authUsd: safeNum(pBhcip?.authorized_usd, 4.4e9),
      pct: safeNum(pBhcip?.operational_delivery_pct, 0.3),
      years: safeNum(pBhcip?.elapsed_years, 2.8),
      tone: amber,
      detail:
        pBhcip?.operational_or_redeemed_metric ||
        '1 of 334 funded behavioral health facilities open (0.3%) as of Oct 2026.',
    },
    {
      label: 'Homekey+ Housing',
      authUsd: safeNum(pHomekey?.authorized_usd, 2.145e9),
      pct: safeNum(pHomekey?.operational_delivery_pct, 0.0),
      years: safeNum(pHomekey?.elapsed_years, 2.8),
      tone: crimson,
      detail:
        pHomekey?.operational_or_redeemed_metric ||
        '~$1.0B awarded; 0.0% leased up as of Oct 2026.',
    },
    {
      label: 'HVIP Active Queue',
      authUsd: safeNum(pHvip?.authorized_usd, 1.6e9),
      pct: hvipRedeemedQueuePct,
      years: safeNum(pHvip?.elapsed_years, 17.9),
      tone: cobalt,
      detail:
        pHvip?.operational_or_redeemed_metric ||
        'Aug 2026 CARB active queue: 350 redeemed vs. 3,293 unredeemed (9.6% redeemed).',
    },
  ];

  // --- Panel B Data: 39.00x Procurement Cap Cliff ---
  const cliffRatio = safeNum(scprs.sbdvbe_250k_1k_cliff_ratio, 39.0);
  const belowCount = 117;
  const aboveCount = Math.max(1, Math.round(belowCount / (cliffRatio || 39)));
  const totalPos = safeNum(scprs.unique_dept_po_awards, 200456);
  const cchcsSplits = safeNum(scprs.cchcs_same_day_split_po_count, 16);
  const cchcsUsd = safeNum(scprs.cchcs_same_day_split_usd, 3999984);
  const splitClusters = safeNum(scprs.split_po_7day_clusters, 170);
  const splitClustersUsd = safeNum(scprs.split_po_7day_combined_usd, 20283972.39);

  // --- Panel C Data: Hospice Vanishing & Municipal Blind Spot ---
  const vanishedPct = safeNum(hospice.vanished_hospices_pct, 50.1);
  const vanishedCount = safeNum(hospice.vanished_hospices_count, 911);
  const vanishedCombinedUsd = safeNum(hospice.combined_vanished_2024_usd, 1480769221);
  const nppesActivePct = safeNum(hospice.nppes_still_active_pct, 98.6);
  const nppesActiveCount = safeNum(hospice.nppes_still_active_orgs, 136);
  const nppesTestedCount = safeNum(hospice.nppes_tested_orgs, 138);
  const cityBlindspotPct = safeNum(cities.csa_high_risk_blindspot_pct, 97.1);
  const citiesOffList = safeNum(cities.cities_over_100pct_not_on_csa_active, 34);
  const citiesInvertedTotal = safeNum(cities.cities_over_100pct_rev_count, 35);
  const citiesInvertedUsd = safeNum(cities.cities_over_100pct_combined_unfunded_usd, 12876774154);

  const blindspotRows = [
    {
      label: 'FY24 CA Hospices Vanished',
      sub: `${vanishedCount.toLocaleString('en-US')} hospices · ${formatCurrencyShort(vanishedCombinedUsd)} w/ HHAs`,
      pct: vanishedPct,
      tone: crimson,
      detail: `${vanishedPct.toFixed(1)}% of FY2024 Medicare-billing California hospices (${vanishedCount}) vanished from Oct 2026 active enrollments; combined with 240 vanished HHAs, they billed ${formatCurrencyShort(vanishedCombinedUsd)} in 2024.`,
    },
    {
      label: 'OIG-Excluded Still Active (NPPES)',
      sub: `${nppesActiveCount} of ${nppesTestedCount} excluded orgs active`,
      pct: nppesActivePct,
      tone: amber,
      detail: `${nppesActivePct.toFixed(1)}% (${nppesActiveCount} of ${nppesTestedCount}) of HHS-OIG excluded California healthcare entities still appear as Active in federal NPPES registries.`,
    },
    {
      label: 'Inverted Cities Off CSA High-Risk',
      sub: `${citiesOffList} of ${citiesInvertedTotal} cities >100% rev · ${formatCurrencyShort(citiesInvertedUsd)}`,
      pct: cityBlindspotPct,
      tone: cobalt,
      detail: `${cityBlindspotPct.toFixed(1)}% (${citiesOffList} of ${citiesInvertedTotal}) of California cities whose FY25 unfunded pension + OPEB exceeds 100% of annual revenue are NOT on the State Auditor's active High-Risk list.`,
    },
  ];

  // Build Shell
  const shell = document.createElement('div');
  shell.className = 'ca-chart-shell breakthrough-visual-shell';
  container.appendChild(shell);

  const tooltip = createTooltip(shell);

  const grid = document.createElement('div');
  grid.className = 'breakthrough-infographic-grid';
  shell.appendChild(grid);

  const makePanelCard = (badgeText, badgeToneClass, titleText, heroNum, subtitleText) => {
    const card = document.createElement('article');
    card.className = 'breakthrough-panel-card';
    card.innerHTML = `
      <div class="breakthrough-panel-head">
        <div class="breakthrough-panel-meta">
          <span class="badge ${badgeToneClass}">${escapeHtml(badgeText)}</span>
          <span class="breakthrough-panel-hero mono">${escapeHtml(heroNum)}</span>
        </div>
        <h4 class="breakthrough-panel-title">${escapeHtml(titleText)}</h4>
        <p class="breakthrough-panel-sub">${escapeHtml(subtitleText)}</p>
      </div>
      <div class="breakthrough-panel-svg-wrap"></div>
    `;
    grid.appendChild(card);
    return card.querySelector('.breakthrough-panel-svg-wrap');
  };

  /* ---------------- Panel A: Appropriation-to-Delivery Lag ---------------- */
  const panelAWrap = makePanelCard(
    'Panel A · Capital Delivery',
    'tone-crimson',
    'Appropriation-to-Delivery Lag',
    '0% – 9.6%',
    'Authorized funds vs. operational / redeemed completion across 5 flagship portfolios.'
  );

  {
    const W = 380;
    const H = 228;
    const svg = svgEl('svg', {
      class: 'ca-chart-svg breakthrough-panel-svg',
      viewBox: `0 0 ${W} ${H}`,
      role: 'img',
      'aria-label':
        'Horizontal progress bars showing low operational delivery percentages across Prop 1 Water (0.0%), BEAD Broadband (0.0%), Prop 1 BHCIP (0.3%), Homekey+ (0.0%), and HVIP Active Queue (9.6%).',
    });

    const rowH = 42;
    const startY = 8;
    const barX = 12;
    const barW = 286;

    lagRows.forEach((row, i) => {
      const y = startY + i * rowH;
      const g = svgEl('g', {
        class: 'ca-interactive',
        tabindex: '0',
        role: 'group',
        'aria-label': `${row.label}: ${formatCurrencyShort(row.authUsd)} authorized, ${row.pct.toFixed(1)}% operational/redeemed after ${row.years.toFixed(1)} years.`,
      });

      g.appendChild(
        svgEl('rect', {
          class: 'ca-row-hit',
          x: 4,
          y: y - 2,
          width: W - 8,
          height: rowH - 2,
          rx: 4,
        })
      );

      // Program name + authorized amount
      g.appendChild(
        svgEl(
          'text',
          {
            x: barX,
            y: y + 13,
            fill: 'var(--ink, #141820)',
            'font-size': 11,
            'font-weight': 600,
          },
          row.label
        )
      );

      g.appendChild(
        svgEl(
          'text',
          {
            x: barX + barW,
            y: y + 13,
            'text-anchor': 'end',
            fill: 'var(--ink-muted, #444d5c)',
            'font-size': 9.8,
            class: 'ca-mono',
          },
          `${formatCurrencyShort(row.authUsd)} · ${row.years.toFixed(1)}y`
        )
      );

      // Track (100% authorized)
      g.appendChild(
        svgEl('rect', {
          x: barX,
          y: y + 20,
          width: barW,
          height: 11,
          rx: 3,
          fill: 'var(--surface-well, #f0eae0)',
          stroke: 'var(--rule, #dcd4c6)',
          'stroke-width': 0.9,
        })
      );

      // Filled bar (operational %)
      const fillW = row.pct > 0 ? Math.max(4, (Math.min(100, row.pct) / 100) * barW) : 2.5;
      g.appendChild(
        svgEl('rect', {
          x: barX,
          y: y + 20,
          width: fillW.toFixed(1),
          height: 11,
          rx: 2.5,
          fill: row.tone,
        })
      );

      // Right percentage callout
      g.appendChild(
        svgEl(
          'text',
          {
            x: W - 12,
            y: y + 29,
            'text-anchor': 'end',
            fill: row.tone,
            'font-size': 11.5,
            'font-weight': 700,
            class: 'ca-mono',
          },
          `${row.pct.toFixed(1)}%`
        )
      );

      const showTip = (e, useElem) => {
        tooltip.style.setProperty('--tooltip-accent', row.tone);
        tooltip.innerHTML = `
          <div class="ca-tooltip-kicker">Appropriation-to-Delivery Lag · ${row.years.toFixed(1)} Yrs Elapsed</div>
          <div class="ca-tooltip-title">${escapeHtml(row.label)}</div>
          <div class="ca-tooltip-value">${escapeHtml(formatCurrencyShort(row.authUsd))} Authorized → ${row.pct.toFixed(1)}% Operational</div>
          <p class="ca-tooltip-body">${escapeHtml(row.detail)}</p>
        `;
        if (useElem) positionTooltipForElement(tooltip, shell, g);
        else positionTooltip(tooltip, shell, e.clientX, e.clientY);
      };

      g.addEventListener('pointerenter', (e) => showTip(e, false));
      g.addEventListener('pointermove', (e) => positionTooltip(tooltip, shell, e.clientX, e.clientY));
      g.addEventListener('pointerleave', () => hideTooltip(tooltip));
      g.addEventListener('focus', (e) => showTip(e, true));
      g.addEventListener('blur', () => hideTooltip(tooltip));

      svg.appendChild(g);
    });

    panelAWrap.appendChild(svg);
  }

  /* ---------------- Panel B: 39.00x Procurement Cap Cliff ---------------- */
  const panelBWrap = makePanelCard(
    'Panel B · DGS SCPRS',
    'tone-amber',
    '39.00× Procurement Cap Cliff',
    `${cliffRatio.toFixed(2)}×`,
    `PO bunching right beneath CA's $250K SB/DVBE bid ceiling (${totalPos.toLocaleString('en-US')} POs).`
  );

  {
    const W = 380;
    const H = 228;
    const svg = svgEl('svg', {
      class: 'ca-chart-svg breakthrough-panel-svg',
      viewBox: `0 0 ${W} ${H}`,
      role: 'img',
      'aria-label': `Step-drop bar chart comparing ${belowCount} purchase orders between $249,000 and $249,999 against ${aboveCount} purchase orders between $250,000 and $250,999, a ${cliffRatio.toFixed(2)}x drop at the $250K cap.`,
    });

    const baseY = 166;
    const topY = 26;
    const plotH = baseY - topY; // 140
    const maxCount = Math.max(belowCount, 120);

    // Subtle horizontal gridlines
    [0, 40, 80, 120].forEach((tick) => {
      const y = baseY - (tick / maxCount) * plotH;
      svg.appendChild(
        svgEl('line', {
          x1: 38,
          y1: y.toFixed(1),
          x2: W - 16,
          y2: y.toFixed(1),
          stroke: 'var(--rule, #dcd4c6)',
          'stroke-width': tick === 0 ? 1.2 : 0.75,
          'stroke-dasharray': tick === 0 ? null : '3 3',
        })
      );
      svg.appendChild(
        svgEl(
          'text',
          {
            x: 32,
            y: (y + 3.5).toFixed(1),
            'text-anchor': 'end',
            fill: 'var(--ink-muted, #444d5c)',
            'font-size': 9.2,
            class: 'ca-mono',
          },
          String(tick)
        )
      );
    });

    // Vertical dashed threshold line at $250K cap
    const capX = 204;
    svg.appendChild(
      svgEl('line', {
        x1: capX,
        y1: topY - 8,
        x2: capX,
        y2: baseY + 6,
        stroke: crimson,
        'stroke-width': 1.6,
        'stroke-dasharray': '4 3',
      })
    );
    appendBadgePill(svg, {
      x: capX - 48,
      y: 4,
      width: 96,
      height: 17,
      label: '$250K BID CAP',
      tone: crimson,
      tint: 'var(--tint-crimson, #fef2f2)',
    });

    // Left bar: 117 POs ($249K-$249,999)
    const hBelow = (belowCount / maxCount) * plotH;
    const gBelow = svgEl('g', {
      class: 'ca-interactive',
      tabindex: '0',
      role: 'group',
      'aria-label': `$249,000 to $249,999 bracket: ${belowCount} purchase orders just below the $250,000 SB/DVBE competitive-bid cap.`,
    });
    gBelow.appendChild(
      svgEl('rect', {
        x: 68,
        y: (baseY - hBelow).toFixed(1),
        width: 108,
        height: hBelow.toFixed(1),
        rx: 3,
        fill: crimson,
      })
    );
    gBelow.appendChild(
      svgEl(
        'text',
        {
          x: 122,
          y: (baseY - hBelow + 24).toFixed(1),
          'text-anchor': 'middle',
          fill: '#ffffff',
          'font-size': 18,
          'font-weight': 700,
          class: 'ca-mono',
        },
        `${belowCount} POs`
      )
    );
    gBelow.appendChild(
      svgEl(
        'text',
        {
          x: 122,
          y: baseY + 16,
          'text-anchor': 'middle',
          fill: 'var(--ink, #141820)',
          'font-size': 10,
          'font-weight': 700,
          class: 'ca-mono',
        },
        '$249K–$249,999'
      )
    );
    gBelow.appendChild(
      svgEl(
        'text',
        {
          x: 122,
          y: baseY + 29,
          'text-anchor': 'middle',
          fill: 'var(--ink-muted, #444d5c)',
          'font-size': 8.8,
        },
        'Just under cap'
      )
    );

    // Right bar: 3 POs ($250K-$250,999)
    const hAbove = Math.max(6, (aboveCount / maxCount) * plotH);
    const gAbove = svgEl('g', {
      class: 'ca-interactive',
      tabindex: '0',
      role: 'group',
      'aria-label': `$250,000 to $250,999 bracket: only ${aboveCount} purchase orders right above the $250,000 cap.`,
    });
    gAbove.appendChild(
      svgEl('rect', {
        x: 232,
        y: (baseY - hAbove).toFixed(1),
        width: 108,
        height: hAbove.toFixed(1),
        rx: 2,
        fill: cobalt,
      })
    );
    gAbove.appendChild(
      svgEl(
        'text',
        {
          x: 286,
          y: (baseY - hAbove - 8).toFixed(1),
          'text-anchor': 'middle',
          fill: cobalt,
          'font-size': 15,
          'font-weight': 700,
          class: 'ca-mono',
        },
        `${aboveCount} POs`
      )
    );
    gAbove.appendChild(
      svgEl(
        'text',
        {
          x: 286,
          y: baseY + 16,
          'text-anchor': 'middle',
          fill: 'var(--ink, #141820)',
          'font-size': 10,
          'font-weight': 700,
          class: 'ca-mono',
        },
        '$250K–$250,999'
      )
    );
    gAbove.appendChild(
      svgEl(
        'text',
        {
          x: 286,
          y: baseY + 29,
          'text-anchor': 'middle',
          fill: 'var(--ink-muted, #444d5c)',
          'font-size': 8.8,
        },
        'Full bid required'
      )
    );

    // Drop callout pill above right bar
    appendBadgePill(svg, {
      x: 228,
      y: 66,
      width: 118,
      height: 22,
      label: `↓ ${cliffRatio.toFixed(2)}× CLIFF DROP`,
      tone: amber,
      tint: 'var(--tint-amber, #fff7ed)',
    });

    // Bottom footer stat line inside SVG
    svg.appendChild(
      svgEl(
        'text',
        {
          x: W / 2,
          y: H - 8,
          'text-anchor': 'middle',
          fill: 'var(--ink-muted, #444d5c)',
          'font-size': 9.1,
          class: 'ca-mono',
        },
        `${cchcsSplits}× $249,999 same-day CCHCS split (${formatCurrencyShort(cchcsUsd)}) · ${splitClusters} split clusters`
      )
    );

    const bindCliffTip = (el, title, val, body, tone) => {
      const show = (e, useElem) => {
        tooltip.style.setProperty('--tooltip-accent', tone);
        tooltip.innerHTML = `
          <div class="ca-tooltip-kicker">DGS SCPRS Threshold Bunching · ${totalPos.toLocaleString('en-US')} POs</div>
          <div class="ca-tooltip-title">${escapeHtml(title)}</div>
          <div class="ca-tooltip-value">${escapeHtml(val)}</div>
          <p class="ca-tooltip-body">${escapeHtml(body)}</p>
        `;
        if (useElem) positionTooltipForElement(tooltip, shell, el);
        else positionTooltip(tooltip, shell, e.clientX, e.clientY);
      };
      el.addEventListener('pointerenter', (e) => show(e, false));
      el.addEventListener('pointermove', (e) => positionTooltip(tooltip, shell, e.clientX, e.clientY));
      el.addEventListener('pointerleave', () => hideTooltip(tooltip));
      el.addEventListener('focus', (e) => show(e, true));
      el.addEventListener('blur', () => hideTooltip(tooltip));
    };

    bindCliffTip(
      gBelow,
      '$249,000–$249,999 PO Bracket (Below Cap)',
      `${belowCount} Purchase Orders (${cliffRatio.toFixed(2)}× excess)`,
      `Includes ${cchcsSplits} same-day $249,999 POs at CCHCS (${formatCurrencyShort(cchcsUsd)}) and ${splitClusters} 7-day split clusters totaling ${formatCurrencyShort(splitClustersUsd)}.`,
      crimson
    );
    bindCliffTip(
      gAbove,
      '$250,000–$250,999 PO Bracket (Above Cap)',
      `Only ${aboveCount} Purchase Orders`,
      `Once orders cross $250,000, the informal SB/DVBE Option ceiling expires and formal competitive bidding applies.`,
      cobalt
    );

    svg.appendChild(gBelow);
    svg.appendChild(gAbove);
    panelBWrap.appendChild(svg);
  }

  /* ---- Panel C: Medicare Hospice Vanishing & Municipal Risk Blind Spot ---- */
  const panelCWrap = makePanelCard(
    'Panel C · Oversight Blind Spots',
    'tone-teal',
    'Hospice Vanishing & Municipal Risk Gap',
    '50.1% / 97.1%',
    'Medicare providers disappearing from active rolls & insolvent cities off CSA watchlist.'
  );

  {
    const W = 380;
    const H = 228;
    const svg = svgEl('svg', {
      class: 'ca-chart-svg breakthrough-panel-svg',
      viewBox: `0 0 ${W} ${H}`,
      role: 'img',
      'aria-label': `Proportion bars showing ${vanishedPct.toFixed(1)}% of FY24 CA hospices vanished, ${nppesActivePct.toFixed(1)}% of OIG-excluded entities still active in NPPES, and ${cityBlindspotPct.toFixed(1)}% of retirement-inverted cities absent from the CSA High-Risk list.`,
    });

    const rowH = 70;
    const startY = 12;
    const barX = 12;
    const barW = 282;

    blindspotRows.forEach((row, i) => {
      const y = startY + i * rowH;
      const g = svgEl('g', {
        class: 'ca-interactive',
        tabindex: '0',
        role: 'group',
        'aria-label': `${row.label}: ${row.pct.toFixed(1)}%. ${row.sub}.`,
      });

      g.appendChild(
        svgEl('rect', {
          class: 'ca-row-hit',
          x: 4,
          y: y - 4,
          width: W - 8,
          height: rowH - 6,
          rx: 4,
        })
      );

      g.appendChild(
        svgEl(
          'text',
          {
            x: barX,
            y: y + 13,
            fill: 'var(--ink, #141820)',
            'font-size': 11.4,
            'font-weight': 700,
          },
          row.label
        )
      );

      g.appendChild(
        svgEl(
          'text',
          {
            x: barX,
            y: y + 27,
            fill: 'var(--ink-muted, #444d5c)',
            'font-size': 9.4,
            class: 'ca-mono',
          },
          row.sub
        )
      );

      // Track
      g.appendChild(
        svgEl('rect', {
          x: barX,
          y: y + 36,
          width: barW,
          height: 14,
          rx: 3,
          fill: 'var(--surface-well, #f0eae0)',
          stroke: 'var(--rule, #dcd4c6)',
          'stroke-width': 0.9,
        })
      );

      // Fill
      const fillW = Math.max(4, (Math.min(100, row.pct) / 100) * barW);
      g.appendChild(
        svgEl('rect', {
          x: barX,
          y: y + 36,
          width: fillW.toFixed(1),
          height: 14,
          rx: 3,
          fill: row.tone,
        })
      );

      // Percentage readout
      g.appendChild(
        svgEl(
          'text',
          {
            x: W - 12,
            y: y + 48,
            'text-anchor': 'end',
            fill: row.tone,
            'font-size': 14,
            'font-weight': 700,
            class: 'ca-mono',
          },
          `${row.pct.toFixed(1)}%`
        )
      );

      const showTip = (e, useElem) => {
        tooltip.style.setProperty('--tooltip-accent', row.tone);
        tooltip.innerHTML = `
          <div class="ca-tooltip-kicker">Cross-Database Oversight Blind Spot</div>
          <div class="ca-tooltip-title">${escapeHtml(row.label)}</div>
          <div class="ca-tooltip-value">${row.pct.toFixed(1)}% · ${escapeHtml(row.sub)}</div>
          <p class="ca-tooltip-body">${escapeHtml(row.detail)}</p>
        `;
        if (useElem) positionTooltipForElement(tooltip, shell, g);
        else positionTooltip(tooltip, shell, e.clientX, e.clientY);
      };

      g.addEventListener('pointerenter', (e) => showTip(e, false));
      g.addEventListener('pointermove', (e) => positionTooltip(tooltip, shell, e.clientX, e.clientY));
      g.addEventListener('pointerleave', () => hideTooltip(tooltip));
      g.addEventListener('focus', (e) => showTip(e, true));
      g.addEventListener('blur', () => hideTooltip(tooltip));

      svg.appendChild(g);
    });

    panelCWrap.appendChild(svg);
  }

  /* -------- Panel D: Wave 11–12 Surges, Closeouts & Deterrence Gaps -------- */
  const wave1112Rows = [
    {
      label: 'CA Q4xxx Skin-Substitute Surge',
      stat: '6.66×',
      sub: '$150.1M → $999.55M (CY22–24) · 0 OIG excl.',
      pct: 100,
      tone: getColorVar('crimson'),
      detail: '400 CA Medicare NPIs billed $999.55M in Q4xxx skin substitutes in CY24; 10 unreported solo/PA/NP outliers collected $313.08M.',
    },
    {
      label: 'FEMA PA Unclosed CA Projects',
      stat: '$8.80B',
      sub: '42.6% unclosed · 100% CalRecycle debris open',
      pct: 42.6,
      tone: getColorVar('amber'),
      detail: 'Across 14,156 CA FEMA Public Assistance projects ($20.65B, 2017–2026), $8.80B remains unclosed — including 95.9% of 2018 Camp/Woolsey Fires.',
    },
    {
      label: 'FPPC Inverse Deterrence Gap',
      stat: '15.6×',
      sub: '4.40% mega-scale vs. 68.74% small-scale fine',
      pct: 78,
      tone: getColorVar('ochre'),
      detail: 'Flat $5,000/count statutory cap produced a 0.0004% fine on $2.25B conflicted CalPERS deals vs. 68.74% median on <$100K violations.',
    },
    {
      label: 'OAG/DA Embezzlement Detection Lag',
      stat: '4.53 yrs',
      sub: '75% of convicted thefts ran ≥3 yrs undetected',
      pct: 75,
      tone: getColorVar('cobalt'),
      detail: 'Across 8 newly compiled CA OAG & County DA public-theft convictions ($4.09M restitution), mean detection lag was 54.4 months.',
    },
  ];

  const panelDWrap = makePanelCard(
    'Panel D · Waves 11–12',
    'tone-cobalt',
    'Billing Surges & Deterrence Gaps',
    '6.66× · 15.6×',
    'Unreported CMS skin-graft surge, $8.80B FEMA closeout lag, FPPC cap gap & detection lag.'
  );

  {
    const W = 380;
    const H = 228;
    const svg = svgEl('svg', {
      class: 'ca-chart-svg breakthrough-panel-svg',
      viewBox: `0 0 ${W} ${H}`,
      role: 'img',
      'aria-label':
        'Wave 11-12 visual summary: 6.66x CA Q4xxx skin-substitute surge to $999.55M, $8.80B FEMA PA unclosed balance, 15.6x FPPC inverse deterrence gap, and 4.53-year OAG/DA embezzlement detection lag.',
    });

    const rowH = 54;
    const startY = 8;
    const barX = 12;
    const barW = 264;

    wave1112Rows.forEach((row, i) => {
      const y = startY + i * rowH;
      const g = svgEl('g', {
        class: 'ca-interactive',
        tabindex: '0',
        role: 'group',
        'aria-label': `${row.label}: ${row.stat} (${row.sub}).`,
      });

      g.appendChild(
        svgEl('rect', {
          class: 'ca-row-hit',
          x: 4,
          y: y - 2,
          width: W - 8,
          height: rowH - 4,
          rx: 4,
        })
      );

      g.appendChild(
        svgEl(
          'text',
          {
            x: barX,
            y: y + 13,
            fill: 'var(--ink, #141820)',
            'font-size': 11,
            'font-weight': 600,
          },
          row.label
        )
      );

      g.appendChild(
        svgEl(
          'text',
          {
            x: barX,
            y: y + 26,
            fill: 'var(--ink-muted, #444d5c)',
            'font-size': 9.4,
            class: 'ca-mono',
          },
          row.sub
        )
      );

      g.appendChild(
        svgEl('rect', {
          x: barX,
          y: y + 32,
          width: barW,
          height: 11,
          rx: 3,
          fill: 'var(--surface-well, #f0eae0)',
          stroke: 'var(--rule, #dcd4c6)',
          'stroke-width': 0.9,
        })
      );

      const fillW = Math.max(6, (Math.min(100, row.pct) / 100) * barW);
      g.appendChild(
        svgEl('rect', {
          x: barX,
          y: y + 32,
          width: fillW.toFixed(1),
          height: 11,
          rx: 3,
          fill: row.tone,
        })
      );

      g.appendChild(
        svgEl(
          'text',
          {
            x: W - 12,
            y: y + 42,
            'text-anchor': 'end',
            fill: row.tone,
            'font-size': 13,
            'font-weight': 700,
            class: 'ca-mono',
          },
          row.stat
        )
      );

      const showTip = (e, useElem) => {
        tooltip.style.setProperty('--tooltip-accent', row.tone);
        tooltip.innerHTML = `
          <div class="ca-tooltip-kicker">Waves 11–12 Verified Finding</div>
          <div class="ca-tooltip-title">${escapeHtml(row.label)}</div>
          <div class="ca-tooltip-value">${escapeHtml(row.stat)} · ${escapeHtml(row.sub)}</div>
          <p class="ca-tooltip-body">${escapeHtml(row.detail)}</p>
        `;
        if (useElem) positionTooltipForElement(tooltip, shell, g);
        else positionTooltip(tooltip, shell, e.clientX, e.clientY);
      };

      g.addEventListener('pointerenter', (e) => showTip(e, false));
      g.addEventListener('pointermove', (e) => positionTooltip(tooltip, shell, e.clientX, e.clientY));
      g.addEventListener('pointerleave', () => hideTooltip(tooltip));
      g.addEventListener('focus', (e) => showTip(e, true));
      g.addEventListener('blur', () => hideTooltip(tooltip));

      svg.appendChild(g);
    });

    panelDWrap.appendChild(svg);
  }

  // Accessible collapsible WCAG semantic data table covering all 4 panels
  const details = document.createElement('details');
  details.className = 'sr-table-toggle';
  details.innerHTML = `
    <summary>View At-a-Glance Visual Highlights data table (4 cross-database panels)</summary>
    <div class="sr-table-wrap">
      <table>
        <caption>Cross-Database Visual Highlights: Appropriation-to-Delivery Lag, 39.00x SCPRS Cap Cliff, Medicare Hospice & Municipal Blind Spots, and Wave 11–12 Surges & Deterrence Gaps</caption>
        <thead>
          <tr>
            <th scope="col">Panel</th>
            <th scope="col">Indicator / Program</th>
            <th scope="col" style="text-align:right">Key Metric</th>
            <th scope="col">Verified Empirical Context</th>
          </tr>
        </thead>
        <tbody>
          ${lagRows
            .map(
              (r) => `
              <tr>
                <td>Panel A: Delivery Lag</td>
                <td><strong>${escapeHtml(r.label)}</strong></td>
                <td class="ca-num"><strong>${r.pct.toFixed(1)}%</strong> (${escapeHtml(formatCurrencyShort(r.authUsd))})</td>
                <td>${escapeHtml(r.detail)}</td>
              </tr>`
            )
            .join('')}
          <tr>
            <td>Panel B: Cap Cliff</td>
            <td><strong>DGS SCPRS $249K–$249,999 vs. $250K–$250,999</strong></td>
            <td class="ca-num"><strong>${belowCount} vs. ${aboveCount} POs (${cliffRatio.toFixed(2)}×)</strong></td>
            <td>${cchcsSplits}× $249,999 same-day CCHCS split (${escapeHtml(formatCurrencyShort(cchcsUsd))}); ${splitClusters} 7-day split clusters (${escapeHtml(formatCurrencyShort(splitClustersUsd))}).</td>
          </tr>
          ${blindspotRows
            .map(
              (r) => `
              <tr>
                <td>Panel C: Blind Spots</td>
                <td><strong>${escapeHtml(r.label)}</strong></td>
                <td class="ca-num"><strong>${r.pct.toFixed(1)}%</strong></td>
                <td>${escapeHtml(r.detail)}</td>
              </tr>`
            )
            .join('')}
          ${wave1112Rows
            .map(
              (r) => `
              <tr>
                <td>Panel D: Waves 11–12</td>
                <td><strong>${escapeHtml(r.label)}</strong></td>
                <td class="ca-num"><strong>${escapeHtml(r.stat)}</strong></td>
                <td>${escapeHtml(r.detail)}</td>
              </tr>`
            )
            .join('')}
        </tbody>
      </table>
    </div>
  `;
  shell.appendChild(details);
}



