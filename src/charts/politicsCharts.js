/**
 * California Political Money & Ballot Measure Charts (Pure SVG + Vanilla ES Module)
 *
 * Strictly frames all lobbying and ballot measure expenditures as LEGAL political
 * spending under California law — never conflated with criminal fraud or bribery.
 *
 * Exports:
 *  - renderLobbyingChart(container, spenders, { onSelectSpender } = {})
 *  - renderBallotChart(container, measures, { onSelectMeasure } = {})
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

let politicsInstanceCounter = 0;

/**
 * Map a lobbying spender's `sector` string to a consistent editorial palette bucket.
 */
function classifyLobbyingSector(spender) {
  if (spender.is_collective) {
    return { key: 'slate', label: 'Intergovernmental (Collective)' };
  }
  const s = String(spender.sector || '').toLowerCase();
  if (s.includes('oil') || s.includes('petroleum') || s.includes('gas industry')) {
    return { key: 'ochre', label: 'Oil & Gas' };
  }
  if (s.includes('utility') || s.includes('utilities')) {
    return { key: 'amber', label: 'Investor-Owned Utilities' };
  }
  if (s.includes('tech') || s.includes('ai') || s.includes('autonomous')) {
    return { key: 'cobalt', label: 'Big Tech & AI' };
  }
  if (s.includes('labor') || s.includes('union') || s.includes('healthcare') || s.includes('hospital')) {
    return { key: 'teal', label: 'Healthcare & Public Unions' };
  }
  return { key: 'sage', label: 'Business, Gaming & Advocacy' };
}

/**
 * Produce a clean short entity label for left-axis display.
 */
function shortenEntityName(name) {
  return String(name || '')
    .replace(' (Collectively — Cities, Counties, Special Districts)', ' (Collective)')
    .replace(' (Direct, CCIA Pass-Through & Waymo)', ' (Direct/CCIA/Waymo)')
    .replace('California State Council of Service Employees (SEIU California)', 'SEIU California')
    .replace('Edison International (Southern California Edison) & Sempra Energy', 'Edison & Sempra Energy')
    .replace('Western States Petroleum Association (WSPA)', 'Western States Petroleum (WSPA)')
    .replace('California Chamber of Commerce (CalChamber)', 'CalChamber')
    .replace('California Hospital Association (CHA)', 'CA Hospital Assoc. (CHA)')
    .replace('California Teachers Association (CTA)', 'CA Teachers Assoc. (CTA)')
    .replace('PacifiCorp (Berkshire Hathaway Energy)', 'PacifiCorp (Berkshire)')
    .replace('Chevron U.S.A., Inc. and Affiliates', 'Chevron U.S.A. & Affiliates');
}

/**
 * Render horizontal sorted bar chart of top California lobbying spenders.
 * Filters out `is_aggregate === true` and displays the $1.025B aggregate as a
 * crisp chart header callout instead of distorting individual entity bars.
 *
 * @param {HTMLElement} container
 * @param {Array<any>} spenders
 * @param {{ onSelectSpender?: (spender: any) => void }} [options]
 */
export function renderLobbyingChart(container, spenders, { onSelectSpender } = {}) {
  if (!container) return;
  ensureChartStyles();
  container.innerHTML = '';

  const list = Array.isArray(spenders) ? spenders : [];
  const aggregate = list.find((item) => item && item.is_aggregate === true);
  const items = list
    .filter((item) => item && item.is_aggregate !== true)
    .sort((a, b) => (Number(b.amount_usd) || 0) - (Number(a.amount_usd) || 0));

  if (items.length === 0) {
    container.innerHTML = '<div class="ca-empty-state">No lobbying spender records available.</div>';
    return;
  }

  const instanceId = ++politicsInstanceCounter;
  const shell = document.createElement('div');
  shell.className = 'ca-chart-shell';
  container.appendChild(shell);

  const tooltip = createTooltip(shell);

  // Header callout for the $1.025B statewide aggregate (excluded from bars)
  const aggCallout = document.createElement('div');
  aggCallout.className = 'ca-callout-strip';
  aggCallout.style.setProperty('--callout-accent', getColorVar('teal'));
  const aggAmountStr = aggregate ? formatCurrencyShort(aggregate.amount_usd) : '$1.03B';
  const aggDetail = aggregate?.amount_display || '~$1.025B total ($485M in 2023 + ~$540M record in 2024)';
  const aggPeriod = aggregate?.session_period || '2023–2024 Legislative Session';
  aggCallout.innerHTML = `
    <div>
      <strong>Statewide Registered Lobbying Aggregate (${escapeHtml(aggPeriod)}):</strong>
      ${escapeHtml(aggDetail)} across 3,500+ employers. <em>Legal political advocacy — shown as context, not plotted against individual entities below.</em>
    </div>
    <span class="ca-callout-metric">${escapeHtml(aggAmountStr)}</span>
  `;
  shell.appendChild(aggCallout);

  // Sector Legend
  const sectorBuckets = [
    { key: 'ochre', label: 'Oil & Gas' },
    { key: 'amber', label: 'Investor Utilities' },
    { key: 'cobalt', label: 'Big Tech & AI' },
    { key: 'teal', label: 'Healthcare & Public Unions' },
    { key: 'sage', label: 'Business, Gaming & Advocacy' },
    { key: 'slate', label: 'Intergovernmental (Collective)', hatched: true },
  ];
  const legend = document.createElement('div');
  legend.className = 'ca-chart-legend';
  legend.innerHTML = sectorBuckets
    .map((b) =>
      b.hatched
        ? `<span class="ca-legend-item"><span class="ca-legend-swatch ca-legend-swatch--hatched" style="border-color:${getColorVar(b.key)}"></span>${escapeHtml(b.label)}</span>`
        : `<span class="ca-legend-item"><span class="ca-legend-swatch" style="background:${getColorVar(b.key)}"></span>${escapeHtml(b.label)}</span>`
    )
    .join('');
  shell.appendChild(legend);

  // Dimensions
  const W = 820;
  const ROW_H = 38;
  const M = { top: 20, right: 112, bottom: 26, left: 248 };
  const plotW = W - M.left - M.right;
  const plotH = items.length * ROW_H;
  const H = M.top + plotH + M.bottom;

  const maxUsd = Math.max(...items.map((i) => Number(i.amount_usd) || 0), 25e6);
  const domainMax = Math.ceil((maxUsd * 1.08) / 10e6) * 10e6;
  const xScale = (usd) => M.left + (Math.max(0, Number(usd) || 0) / domainMax) * plotW;

  const svgWrap = document.createElement('div');
  svgWrap.className = 'ca-chart-svg-wrap';
  shell.appendChild(svgWrap);

  const svg = svgEl('svg', {
    class: 'ca-chart-svg',
    viewBox: `0 0 ${W} ${H}`,
    role: 'img',
    'aria-label': `Horizontal bar chart of top ${items.length} California registered lobbying spenders, excluding the $1.025B statewide aggregate.`,
  });
  svg.appendChild(svgEl('title', {}, 'Top California Registered Lobbying Spenders (Legal Activity)'));

  // Hatched pattern for collective intergovernmental bar
  const collHatchId = `lob-coll-hatch-${instanceId}`;
  const defs = svgEl('defs');
  const pat = svgEl('pattern', {
    id: collHatchId,
    width: 7,
    height: 7,
    patternUnits: 'userSpaceOnUse',
    patternTransform: 'rotate(45)',
  });
  pat.appendChild(
    svgEl('rect', {
      width: 7,
      height: 7,
      fill: getColorVar('slate'),
      'fill-opacity': '0.22',
    })
  );
  pat.appendChild(
    svgEl('line', {
      x1: 0,
      y1: 0,
      x2: 0,
      y2: 7,
      stroke: getColorVar('slate'),
      'stroke-width': 2.2,
      'stroke-opacity': '0.78',
    })
  );
  defs.appendChild(pat);
  svg.appendChild(defs);

  // Vertical gridlines
  const step = domainMax > 45e6 ? 10e6 : 5e6;
  for (let t = 0; t <= domainMax + 1; t += step) {
    const x = xScale(t);
    svg.appendChild(
      svgEl('line', {
        x1: x.toFixed(1),
        y1: M.top,
        x2: x.toFixed(1),
        y2: M.top + plotH,
        stroke: 'var(--rule, #dcd5c9)',
        'stroke-width': t === 0 ? 1.25 : 0.8,
        'stroke-dasharray': t === 0 ? null : '3 3',
      })
    );
    svg.appendChild(
      svgEl(
        'text',
        {
          x: x.toFixed(1),
          y: H - 6,
          'text-anchor': 'middle',
          fill: 'var(--ink-muted, #4e5664)',
          'font-size': 10.5,
          class: 'ca-mono',
        },
        t === 0 ? '$0' : formatCurrencyShort(t)
      )
    );
  }

  items.forEach((item, idx) => {
    const sectorInfo = classifyLobbyingSector(item);
    const color = getColorVar(sectorInfo.key);
    const y = M.top + idx * ROW_H;
    const barH = 16;
    const barY = y + 6;
    const xEnd = xScale(item.amount_usd);
    const shortName = truncateText(shortenEntityName(item.entity), 33);
    const periodShort = truncateText(item.session_period || '', 30);
    const shortAmt = formatCurrencyShort(item.amount_usd);

    const g = svgEl('g', {
      class: 'ca-interactive',
      role: typeof onSelectSpender === 'function' ? 'button' : 'group',
      tabindex: '0',
      'aria-label': `${item.entity}: ${item.amount_display || shortAmt} (${item.session_period || ''}). Sector: ${item.sector || ''}.`,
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
          opacity: '0.5',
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

    // Entity name + subtle period line
    g.appendChild(
      svgEl(
        'text',
        {
          x: M.left - 10,
          y: y + 16,
          'text-anchor': 'end',
          fill: 'var(--ink, #151921)',
          'font-size': 11.5,
          'font-weight': 600,
        },
        shortName
      )
    );

    g.appendChild(
      svgEl(
        'text',
        {
          x: M.left - 10,
          y: y + 29,
          'text-anchor': 'end',
          fill: 'var(--ink-muted, #4e5664)',
          'font-size': 9.5,
          class: 'ca-mono',
        },
        periodShort
      )
    );

    // Bar
    g.appendChild(
      svgEl('rect', {
        x: M.left,
        y: barY + 4,
        width: Math.max(3, xEnd - M.left).toFixed(1),
        height: barH,
        rx: 2,
        fill: item.is_collective ? `url(#${collHatchId})` : color,
        stroke: item.is_collective ? color : 'none',
        'stroke-width': item.is_collective ? 1.25 : 0,
        opacity: item.is_collective ? '1' : '0.88',
      })
    );

    // Value label
    g.appendChild(
      svgEl(
        'text',
        {
          x: (xEnd + 8).toFixed(1),
          y: barY + 16,
          'text-anchor': 'start',
          fill: 'var(--ink, #151921)',
          'font-size': 11,
          'font-weight': 700,
          class: 'ca-mono',
        },
        item.is_collective ? `${shortAmt}+ (group)` : shortAmt
      )
    );

    const showTip = (e, useElem) => {
      tooltip.style.setProperty('--tooltip-accent', color);
      tooltip.innerHTML = `
        <div class="ca-tooltip-kicker">${escapeHtml(item.sector || sectorInfo.label)} · Legal Lobbying</div>
        <div class="ca-tooltip-title">${escapeHtml(item.entity)}</div>
        <div class="ca-tooltip-value">${escapeHtml(item.amount_display || shortAmt)}</div>
        <div class="ca-tooltip-meta">
          <div><strong>Period:</strong> ${escapeHtml(item.session_period || 'N/A')}</div>
          ${item.is_collective ? '<div><strong>Note:</strong> Collective total across hundreds of cities, counties &amp; special districts.</div>' : ''}
        </div>
        ${item.public_budget_nexus ? `<p class="ca-tooltip-body" style="margin-top:0.35rem"><strong>Public-Budget Nexus:</strong> ${escapeHtml(item.public_budget_nexus)}</p>` : ''}
        ${typeof onSelectSpender === 'function' ? '<div class="ca-tooltip-cta">Click to inspect spender details →</div>' : ''}
      `;
      if (useElem) positionTooltipForElement(tooltip, shell, g);
      else positionTooltip(tooltip, shell, e.clientX, e.clientY);
    };

    g.addEventListener('pointerenter', (e) => showTip(e, false));
    g.addEventListener('pointermove', (e) => positionTooltip(tooltip, shell, e.clientX, e.clientY));
    g.addEventListener('pointerleave', () => hideTooltip(tooltip));
    g.addEventListener('focus', (e) => showTip(e, true));
    g.addEventListener('blur', () => hideTooltip(tooltip));
    if (typeof onSelectSpender === 'function') {
      g.addEventListener('click', () => onSelectSpender(item));
      bindKeyboardActivate(g, () => onSelectSpender(item));
    }

    svg.appendChild(g);
  });

  svgWrap.appendChild(svg);

  // Accessible collapsible tabular breakdown
  const details = document.createElement('details');
  details.className = 'sr-table-toggle';
  details.innerHTML = `
    <summary>View lobbying spenders table (${items.length} entities + statewide aggregate)</summary>
    <div class="sr-table-wrap">
      <table>
        <caption>California Registered Lobbying Spenders (Legal Political Activity)</caption>
        <thead>
          <tr>
            <th scope="col">Entity / Group</th>
            <th scope="col">Sector</th>
            <th scope="col">Period</th>
            <th scope="col" style="text-align:right">Reported Spend</th>
          </tr>
        </thead>
        <tbody>
          ${
            aggregate
              ? `<tr>
                  <td><strong>${escapeHtml(aggregate.entity)}</strong></td>
                  <td>${escapeHtml(aggregate.sector || '')}</td>
                  <td>${escapeHtml(aggregate.session_period || '')}</td>
                  <td class="ca-num"><strong>${escapeHtml(formatCurrencyShort(aggregate.amount_usd))}</strong></td>
                </tr>`
              : ''
          }
          ${items
            .map(
              (s) => `
              <tr>
                <td>${escapeHtml(s.entity)}</td>
                <td>${escapeHtml(s.sector || '')}</td>
                <td>${escapeHtml(s.session_period || '')}</td>
                <td class="ca-num">${escapeHtml(formatCurrencyShort(s.amount_usd))}</td>
              </tr>`
            )
            .join('')}
        </tbody>
      </table>
    </div>
  `;
  shell.appendChild(details);
}

/**
 * Shorten ballot proposition titles for clean left-axis alignment while keeping year clear.
 */
function shortenProposition(m) {
  let label = String(m.proposition || '').trim();
  label = label
    .replace('Propositions 26 & 27 (Combined Sports Betting Battle)', 'Props 26 & 27 · Sports Betting')
    .replace('Proposition 40 (2026 Billionaire Wealth Tax)', 'Prop 40 · Billionaire Wealth Tax')
    .replace('Proposition 50 (2025 Special Election)', 'Prop 50 · Special Election')
    .replace('Proposition 3 (2026 High-Income Education Tax)', 'Prop 3 · High-Income Ed Tax')
    .replace(
      'Proposition 2 & Proposition 4 (2024 State General Obligation Bonds)',
      'Props 2 & 4 · $20B State Bonds'
    )
    .replace('Proposition 1 (March 2024)', 'Prop 1 · Behavioral Health Bond');

  // Add brief topic cue for bare proposition numbers (Props 22, 33, 34, 35, 36)
  if (/^Proposition \d+$/.test(label)) {
    const shortTopics = {
      'Proposition 22': 'Prop 22 · Gig Driver Status',
      'Proposition 33': 'Prop 33 · Rent Control Expansion',
      'Proposition 34': 'Prop 34 · Healthcare Rx Spending',
      'Proposition 35': 'Prop 35 · Medi-Cal MCO Tax',
      'Proposition 36': 'Prop 36 · Theft & Drug Penalties',
    };
    if (shortTopics[label]) label = shortTopics[label];
  }

  return label;
}

/**
 * Render horizontal bar chart of major California Ballot Measures (2020–2026)
 * sorted descending by `total_spent_usd`, clearly badged Passed vs Defeated.
 *
 * @param {HTMLElement} container
 * @param {Array<any>} measures
 * @param {{ onSelectMeasure?: (measure: any) => void }} [options]
 */
export function renderBallotChart(container, measures, { onSelectMeasure } = {}) {
  if (!container) return;
  ensureChartStyles();
  container.innerHTML = '';

  const list = Array.isArray(measures) ? measures : [];
  if (list.length === 0) {
    container.innerHTML = '<div class="ca-empty-state">No ballot measure spending records available.</div>';
    return;
  }

  const sorted = [...list].sort(
    (a, b) => (Number(b.total_spent_usd) || 0) - (Number(a.total_spent_usd) || 0)
  );

  const shell = document.createElement('div');
  shell.className = 'ca-chart-shell';
  container.appendChild(shell);

  const tooltip = createTooltip(shell);

  const totalSpent = sorted.reduce((acc, m) => acc + (Number(m.total_spent_usd) || 0), 0);
  const passedCount = sorted.filter(
    (m) => String(m.outcome_bucket || '').toLowerCase() === 'passed'
  ).length;
  const defeatedCount = sorted.length - passedCount;

  // Header summary callout
  const callout = document.createElement('div');
  callout.className = 'ca-callout-strip';
  callout.style.setProperty('--callout-accent', getColorVar('cobalt'));
  callout.innerHTML = `
    <div>
      <strong>Major California Ballot Measure Battles (2020–2026):</strong>
      ${sorted.length} landmark propositions tracked — <strong>${passedCount} Passed</strong>, <strong>${defeatedCount} Defeated</strong>. Spending figures combine Yes + No campaign committees (legal independent political activity).
    </div>
    <span class="ca-callout-metric">${escapeHtml(formatCurrencyShort(totalSpent))}+</span>
  `;
  shell.appendChild(callout);

  // Legend
  const legend = document.createElement('div');
  legend.className = 'ca-chart-legend';
  legend.innerHTML = `
    <span class="ca-legend-item"><span class="ca-legend-swatch" style="background:${getColorVar('sage')}"></span>Passed (Enacted by Voters)</span>
    <span class="ca-legend-item"><span class="ca-legend-swatch" style="background:${getColorVar('crimson')}"></span>Defeated (Rejected by Voters)</span>
  `;
  shell.appendChild(legend);

  // Dimensions
  const W = 820;
  const ROW_H = 40;
  const M = { top: 18, right: 98, bottom: 26, left: 312 };
  const plotW = W - M.left - M.right;
  const plotH = sorted.length * ROW_H;
  const H = M.top + plotH + M.bottom;

  const maxUsd = Math.max(...sorted.map((m) => Number(m.total_spent_usd) || 0), 500e6);
  const domainMax = Math.ceil((maxUsd * 1.06) / 100e6) * 100e6;
  const xScale = (usd) => M.left + (Math.max(0, Number(usd) || 0) / domainMax) * plotW;

  const svgWrap = document.createElement('div');
  svgWrap.className = 'ca-chart-svg-wrap';
  shell.appendChild(svgWrap);

  const svg = svgEl('svg', {
    class: 'ca-chart-svg',
    viewBox: `0 0 ${W} ${H}`,
    role: 'img',
    'aria-label': `Horizontal bar chart of ${sorted.length} major California ballot measures from 2020 to 2026 sorted by total campaign spending, badged Passed or Defeated.`,
  });
  svg.appendChild(svgEl('title', {}, 'Major California Ballot Measure Campaign Spending (2020–2026)'));

  // Vertical gridlines
  for (let t = 0; t <= domainMax + 1; t += 100e6) {
    const x = xScale(t);
    svg.appendChild(
      svgEl('line', {
        x1: x.toFixed(1),
        y1: M.top,
        x2: x.toFixed(1),
        y2: M.top + plotH,
        stroke: 'var(--rule, #dcd5c9)',
        'stroke-width': t === 0 ? 1.25 : 0.8,
        'stroke-dasharray': t === 0 ? null : '3 3',
      })
    );
    svg.appendChild(
      svgEl(
        'text',
        {
          x: x.toFixed(1),
          y: H - 6,
          'text-anchor': 'middle',
          fill: 'var(--ink-muted, #4e5664)',
          'font-size': 10.5,
          class: 'ca-mono',
        },
        t === 0 ? '$0' : formatCurrencyShort(t)
      )
    );
  }

  sorted.forEach((m, idx) => {
    const isPassed = String(m.outcome_bucket || '').toLowerCase() === 'passed';
    const color = isPassed ? getColorVar('sage') : getColorVar('crimson');
    const badgeText = isPassed ? 'PASSED' : 'DEFEATED';

    const y = M.top + idx * ROW_H;
    const midY = y + ROW_H / 2;
    const barH = 17;
    const barY = midY - barH / 2;
    const xEnd = xScale(m.total_spent_usd);
    const shortLabel = truncateText(shortenProposition(m), 30);
    const shortAmt = formatCurrencyShort(m.total_spent_usd);

    const g = svgEl('g', {
      class: 'ca-interactive',
      role: typeof onSelectMeasure === 'function' ? 'button' : 'group',
      tabindex: '0',
      'aria-label': `${m.proposition} (${m.year}): ${shortAmt} spent, ${m.outcome_bucket}. ${m.topic || ''}`,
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
          opacity: '0.5',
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

    // Year pill on far left
    g.appendChild(
      svgEl(
        'text',
        {
          x: 4,
          y: midY + 4,
          'text-anchor': 'start',
          fill: 'var(--ink-muted, #4e5664)',
          'font-size': 10.5,
          'font-weight': 600,
          class: 'ca-mono',
        },
        String(m.year || '')
      )
    );

    // Proposition label
    g.appendChild(
      svgEl(
        'text',
        {
          x: M.left - 78,
          y: midY + 4,
          'text-anchor': 'end',
          fill: 'var(--ink, #151921)',
          'font-size': 11.5,
          'font-weight': 600,
        },
        shortLabel
      )
    );

    // Outcome badge pill (Passed vs Defeated — text + border + fill)
    const badgeW = 62;
    const badgeH = 18;
    const badgeX = M.left - 70;
    const badgeY = midY - badgeH / 2;
    g.appendChild(
      svgEl('rect', {
        x: badgeX,
        y: badgeY,
        width: badgeW,
        height: badgeH,
        rx: 3,
        fill: color,
        'fill-opacity': '0.14',
        stroke: color,
        'stroke-width': 1,
      })
    );
    g.appendChild(
      svgEl(
        'text',
        {
          x: badgeX + badgeW / 2,
          y: midY + 3.4,
          'text-anchor': 'middle',
          fill: color,
          'font-size': 8.8,
          'font-weight': 700,
          'letter-spacing': '0.04em',
          class: 'ca-mono',
        },
        badgeText
      )
    );

    // Horizontal spend bar
    g.appendChild(
      svgEl('rect', {
        x: M.left,
        y: barY,
        width: Math.max(4, xEnd - M.left).toFixed(1),
        height: barH,
        rx: 2,
        fill: color,
        opacity: '0.86',
      })
    );

    // Formatted amount on right
    g.appendChild(
      svgEl(
        'text',
        {
          x: (xEnd + 8).toFixed(1),
          y: midY + 4,
          'text-anchor': 'start',
          fill: 'var(--ink, #151921)',
          'font-size': 11,
          'font-weight': 700,
          class: 'ca-mono',
        },
        shortAmt
      )
    );

    const showTip = (e, useElem) => {
      tooltip.style.setProperty('--tooltip-accent', color);
      const funders = Array.isArray(m.top_funders) ? m.top_funders : [];
      const fundersHtml = funders.length
        ? `<div class="ca-tooltip-meta">${funders.map((f) => `<div>• ${escapeHtml(f)}</div>`).join('')}</div>`
        : '';

      tooltip.innerHTML = `
        <div class="ca-tooltip-kicker">${escapeHtml(m.election_date || String(m.year || ''))} · ${escapeHtml(badgeText)}</div>
        <div class="ca-tooltip-title">${escapeHtml(m.proposition)}</div>
        <div class="ca-tooltip-value">${escapeHtml(m.total_spent_display || shortAmt)}</div>
        ${m.topic ? `<p class="ca-tooltip-body"><strong>Subject:</strong> ${escapeHtml(m.topic)}</p>` : ''}
        ${m.outcome ? `<p class="ca-tooltip-body" style="margin-top:0.25rem"><strong>Outcome:</strong> ${escapeHtml(m.outcome)}</p>` : ''}
        ${fundersHtml}
        ${typeof onSelectMeasure === 'function' ? '<div class="ca-tooltip-cta">Click to inspect ballot measure →</div>' : ''}
      `;
      if (useElem) positionTooltipForElement(tooltip, shell, g);
      else positionTooltip(tooltip, shell, e.clientX, e.clientY);
    };

    g.addEventListener('pointerenter', (e) => showTip(e, false));
    g.addEventListener('pointermove', (e) => positionTooltip(tooltip, shell, e.clientX, e.clientY));
    g.addEventListener('pointerleave', () => hideTooltip(tooltip));
    g.addEventListener('focus', (e) => showTip(e, true));
    g.addEventListener('blur', () => hideTooltip(tooltip));
    if (typeof onSelectMeasure === 'function') {
      g.addEventListener('click', () => onSelectMeasure(m));
      bindKeyboardActivate(g, () => onSelectMeasure(m));
    }

    svg.appendChild(g);
  });

  svgWrap.appendChild(svg);

  // Collapsible semantic table for WCAG accessibility
  const details = document.createElement('details');
  details.className = 'sr-table-toggle';
  details.innerHTML = `
    <summary>View ballot measure spending table (${sorted.length} propositions)</summary>
    <div class="sr-table-wrap">
      <table>
        <caption>Major California Ballot Measure Campaign Spending (2020–2026)</caption>
        <thead>
          <tr>
            <th scope="col">Year</th>
            <th scope="col">Proposition</th>
            <th scope="col">Outcome</th>
            <th scope="col" style="text-align:right">Total Spend</th>
            <th scope="col">Topic</th>
          </tr>
        </thead>
        <tbody>
          ${sorted
            .map(
              (m) => `
              <tr>
                <td class="ca-num">${escapeHtml(m.year)}</td>
                <td>${escapeHtml(m.proposition)}</td>
                <td>${escapeHtml(m.outcome_bucket)}</td>
                <td class="ca-num">${escapeHtml(formatCurrencyShort(m.total_spent_usd))}</td>
                <td>${escapeHtml(m.topic || '')}</td>
              </tr>`
            )
            .join('')}
        </tbody>
      </table>
    </div>
  `;
  shell.appendChild(details);
}
