/**
 * Interactive Horizontal Range / Dumbbell & Bar Comparison Chart
 * Supports Log10 ($100K–$300B) and Linear scale modes, encoding:
 *  - Verified floor / point estimate (solid bar to `amount_low_usd`)
 *  - Verified upper-bound range (hatched extension to `amount_high_usd`)
 *  - Original project estimate (diamond marker at `original_estimate_usd`)
 *  - Funds recovered / ordered restitution (sage-green check badge at `recovered_usd`)
 *  - `(subset)` pill badge when `is_subset === true`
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

let compInstanceCounter = 0;

/**
 * Resolve taxonomy metadata whether caller passes a Map, plain object, or array.
 */
function resolveTaxonomy(taxonomyMap, taxonomyId) {
  if (!taxonomyMap || !taxonomyId) {
    return {
      id: taxonomyId || 'unverified_spending',
      label: taxonomyId || 'Audited Case',
      color_key: taxonomyId || 'slate',
    };
  }
  if (taxonomyMap instanceof Map) {
    return (
      taxonomyMap.get(taxonomyId) || {
        id: taxonomyId,
        label: taxonomyId,
        color_key: taxonomyId,
      }
    );
  }
  if (Array.isArray(taxonomyMap)) {
    return (
      taxonomyMap.find((t) => t.id === taxonomyId) || {
        id: taxonomyId,
        label: taxonomyId,
        color_key: taxonomyId,
      }
    );
  }
  return (
    taxonomyMap[taxonomyId] || {
      id: taxonomyId,
      label: taxonomyId,
      color_key: taxonomyId,
    }
  );
}

/**
 * Build clean human-readable ticks for linear scale mode.
 */
function computeLinearScale(maxUsd) {
  const safeMax = Math.max(100000, maxUsd * 1.06);
  const exp = Math.pow(10, Math.floor(Math.log10(safeMax)));
  const frac = safeMax / exp;
  let step;
  if (frac <= 1.25) step = 0.25 * exp;
  else if (frac <= 2.5) step = 0.5 * exp;
  else if (frac <= 6) step = 1 * exp;
  else step = 2 * exp;

  const domainMax = Math.ceil(safeMax / step) * step;
  const ticks = [];
  for (let v = 0; v <= domainMax + step * 0.01; v += step) {
    ticks.push(v);
  }
  return { domainMax, ticks };
}

/**
 * Render the interactive Audit Case Comparison Chart.
 *
 * @param {HTMLElement} container
 * @param {Array<any>} cases
 * @param {Map<string, any> | Record<string, any> | Array<any>} taxonomyMap
 * @param {{ scaleMode?: 'log' | 'linear', onSelectCase?: (caseItem: any) => void }} [options]
 */
export function renderComparisonChart(
  container,
  cases,
  taxonomyMap,
  { scaleMode = 'log', onSelectCase } = {}
) {
  if (!container) return;
  ensureChartStyles();
  container.innerHTML = '';

  const list = Array.isArray(cases) ? cases : [];
  if (list.length === 0) {
    const empty = document.createElement('div');
    empty.className = 'ca-empty-state';
    empty.textContent = 'No audit cases match the current filters. Try broadening your selection.';
    container.appendChild(empty);
    return;
  }

  const instanceId = ++compInstanceCounter;
  const isLog = scaleMode !== 'linear';

  // Sort descending by amount_high_usd, then amount_low_usd
  const sorted = [...list].sort((a, b) => {
    const hiDiff = (Number(b.amount_high_usd) || 0) - (Number(a.amount_high_usd) || 0);
    if (hiDiff !== 0) return hiDiff;
    const loDiff = (Number(b.amount_low_usd) || 0) - (Number(a.amount_low_usd) || 0);
    if (loDiff !== 0) return loDiff;
    return String(a.short_title || a.title || '').localeCompare(
      String(b.short_title || b.title || '')
    );
  });

  const shell = document.createElement('div');
  shell.className = 'ca-chart-shell';
  container.appendChild(shell);

  const tooltip = createTooltip(shell);

  // Legend & scale indicator bar
  const compact = window.matchMedia('(max-width: 760px)').matches;
  const legend = document.createElement('div');
  legend.className = 'ca-chart-legend';
  legend.innerHTML = `
    <span class="ca-legend-item"><span class="ca-legend-swatch" style="background:var(--ink, #151921);opacity:0.8"></span>Lower bound or estimate</span>
    <span class="ca-legend-item"><span class="ca-legend-swatch ca-legend-swatch--hatched"></span>Upper range</span>
    <span class="ca-legend-item"><span class="ca-legend-swatch--diamond"></span>Original estimate</span>
    <span class="ca-legend-item"><span class="ca-legend-swatch--check" aria-hidden="true">✓</span>Recovered / Restitution</span>
    <span class="ca-legend-item ca-mono" style="margin-left:auto;font-size:0.72rem;color:var(--ink-muted, #4e5664)">
      ${isLog ? (compact ? 'Each step is 100×' : 'Each step is 10×') : 'Equal dollar intervals'}
    </span>
  `;
  shell.appendChild(legend);

  // Dimensions
  const W = compact ? 360 : 1080;
  const ROW_H = compact ? 60 : 35;
  const M = compact ? { top: 28, right: 25, bottom: 30, left: 25 } : { top: 28, right: 156, bottom: 30, left: 292 };
  const plotW = W - M.left - M.right;
  const plotH = sorted.length * ROW_H;
  const H = M.top + plotH + M.bottom;

  // Domain & X scale
  const LOG_MIN = 1e5; // $100K
  const LOG_MAX = 3e11; // $300B (headroom above $231B HSR ceiling)
  const logMinVal = Math.log10(LOG_MIN);
  const logMaxVal = Math.log10(LOG_MAX);

  const maxVisibleUsd = Math.max(
    ...sorted.map((c) =>
      Math.max(
        Number(c.amount_high_usd) || 0,
        Number(c.amount_low_usd) || 0,
        Number(c.original_estimate_usd) || 0,
        Number(c.recovered_usd) || 0
      )
    ),
    1e6
  );

  const linearConfig = computeLinearScale(maxVisibleUsd);

  const xScale = (usd) => {
    const val = Number(usd) || 0;
    if (isLog) {
      if (val <= 0) return M.left;
      const clamped = Math.max(LOG_MIN, Math.min(LOG_MAX, val));
      const t = (Math.log10(clamped) - logMinVal) / (logMaxVal - logMinVal);
      return M.left + t * plotW;
    }
    const clamped = Math.max(0, Math.min(linearConfig.domainMax, val));
    return M.left + (clamped / linearConfig.domainMax) * plotW;
  };

  const ticks = isLog
    ? [1e5, 1e6, 1e7, 1e8, 1e9, 1e10, 1e11]
    : linearConfig.ticks;

  const svgWrap = document.createElement('div');
  svgWrap.className = 'ca-chart-svg-wrap';
  shell.appendChild(svgWrap);

  const ariaLabel = `Horizontal comparison chart of ${sorted.length} California audit cases on a ${isLog ? 'logarithmic ($100K to $300B)' : 'linear'} dollar scale, sorted from largest to smallest.`;
  const svg = svgEl('svg', {
    class: 'ca-chart-svg',
    viewBox: `0 0 ${W} ${H}`,
    role: 'img',
    'aria-label': ariaLabel,
  });
  svg.appendChild(svgEl('title', {}, ariaLabel));

  // Define per-taxonomy diagonal stripe patterns for range extensions
  const defs = svgEl('defs');
  const patternKeys = ['crimson', 'amber', 'ochre', 'slate', 'cobalt', 'teal', 'sage'];
  for (const key of patternKeys) {
    const pat = svgEl('pattern', {
      id: `comp-stripe-${instanceId}-${key}`,
      width: 6,
      height: 6,
      patternUnits: 'userSpaceOnUse',
      patternTransform: 'rotate(45)',
    });
    pat.appendChild(
      svgEl('rect', {
        width: 6,
        height: 6,
        fill: getColorVar(key),
        'fill-opacity': '0.18',
      })
    );
    pat.appendChild(
      svgEl('line', {
        x1: 0,
        y1: 0,
        x2: 0,
        y2: 6,
        stroke: getColorVar(key),
        'stroke-width': 2,
        'stroke-opacity': '0.58',
      })
    );
    defs.appendChild(pat);
  }
  svg.appendChild(defs);

  // Vertical gridlines & top + bottom tick labels
  const gridLayer = svgEl('g', { 'aria-hidden': 'true' });
  for (const t of ticks) {
    const x = xScale(t);
    const isOrigin = (!isLog && t === 0) || (isLog && t === LOG_MIN);
    gridLayer.appendChild(
      svgEl('line', {
        x1: x.toFixed(1),
        y1: M.top - 4,
        x2: x.toFixed(1),
        y2: M.top + plotH + 4,
        stroke: 'var(--rule, #dcd5c9)',
        'stroke-width': isOrigin ? 1.25 : 0.85,
        'stroke-dasharray': isOrigin ? null : '3 3',
      })
    );

    if (compact && ticks.length > 5 && ticks.indexOf(t) % 2) continue;
    const tickLabel = t === 0 ? '$0' : formatCurrencyShort(t);
    // Top tick label
    gridLayer.appendChild(
      svgEl(
        'text',
        {
          x: x.toFixed(1),
          y: M.top - 10,
          'text-anchor': 'middle',
          fill: 'var(--ink-muted, #4e5664)',
          'font-size': 10.5,
          class: 'ca-mono',
        },
        tickLabel
      )
    );
    // Bottom tick label (helpful when 20-31 rows are rendered)
    if (sorted.length > 8) {
      gridLayer.appendChild(
        svgEl(
          'text',
          {
            x: x.toFixed(1),
            y: H - 8,
            'text-anchor': 'middle',
            fill: 'var(--ink-muted, #4e5664)',
            'font-size': 10.5,
            class: 'ca-mono',
          },
          tickLabel
        )
      );
    }
  }
  svg.appendChild(gridLayer);

  // Render each case row
  const rowsLayer = svgEl('g');
  sorted.forEach((c, idx) => {
    const tax = resolveTaxonomy(taxonomyMap, c.taxonomy_id);
    const colorKey = tax.color_key || c.taxonomy_id || 'slate';
    const color = getColorVar(colorKey);
    const stripeKey = patternKeys.includes(colorKey) ? colorKey : 'slate';

    const y = M.top + idx * ROW_H;
    const midY = y + (compact ? 41 : ROW_H / 2);
    const labelY = compact ? y + 14 : midY;
    const barH = 14;
    const barY = midY - barH / 2;

    const low = Number(c.amount_low_usd) || 0;
    const high = Math.max(low, Number(c.amount_high_usd) || low);
    const orig = c.original_estimate_usd ? Number(c.original_estimate_usd) : null;
    const rec = c.recovered_usd ? Number(c.recovered_usd) : null;

    const xLow = xScale(low);
    const xHigh = xScale(high);
    const hasRange = high > low && xHigh - xLow > 1.5;

    const shortLabel = c.short_title || c.title || c.id;
    const formattedAmount =
      high > low
        ? `${formatCurrencyShort(low)}–${formatCurrencyShort(high)}`
        : formatCurrencyShort(high);

    const g = svgEl('g', {
      class: 'ca-interactive',
      role: 'button',
      tabindex: '0',
      'aria-label': `${shortLabel}${c.is_subset ? ' (subset)' : ''}: ${formattedAmount}, ${tax.label}. Press Enter to inspect dossier.`,
    });

    // Subtle alternating hairline separator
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

    // Full-row hover/focus highlight target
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

    // Taxonomy dot indicator on left
    g.appendChild(
      svgEl('circle', {
        cx: 10,
        cy: labelY,
        r: 4,
        fill: color,
      })
    );

    // Case title + optional `(subset)` pill tag
    const maxTitleChars = compact ? Math.min(29, 45 - formattedAmount.length) : c.is_subset ? 30 : 38;
    const titleStr = truncateText(compact && c.is_subset ? '(Subset) ' + shortLabel : shortLabel, maxTitleChars);
    const titleX = compact ? 20 : c.is_subset ? M.left - 62 : M.left - 12;

    g.appendChild(
      svgEl(
        'text',
        {
          x: titleX,
          y: (labelY + 4).toFixed(1),
          'text-anchor': compact ? 'start' : 'end',
          fill: c.is_subset ? 'var(--ink-muted, #4e5664)' : 'var(--ink, #151921)',
          'font-size': 11.5,
          'font-weight': c.is_subset ? 500 : 600,
          'font-style': c.is_subset ? 'italic' : null,
        },
        titleStr
      )
    );

    if (c.is_subset && !compact) {
      const pillX = M.left - 56;
      const pillY = midY - 8.5;
      g.appendChild(
        svgEl('rect', {
          x: pillX,
          y: pillY,
          width: 46,
          height: 17,
          rx: 8.5,
          fill: 'var(--surface-well, #f2ede4)',
          stroke: 'var(--rule, #dcd5c9)',
          'stroke-width': 1,
        })
      );
      g.appendChild(
        svgEl(
          'text',
          {
            x: pillX + 23,
            y: pillY + 11.7,
            'text-anchor': 'middle',
            fill: 'var(--ink-muted, #4e5664)',
            'font-size': 9,
            'font-weight': 600,
            class: 'ca-mono',
          },
          'subset'
        )
      );
    }

    // Solid bar to amount_low_usd
    const lowW = Math.max(3, xLow - M.left);
    g.appendChild(
      svgEl('rect', {
        x: M.left,
        y: barY,
        width: lowW.toFixed(1),
        height: barH,
        rx: hasRange ? 0 : 2,
        fill: color,
        opacity: c.is_subset ? '0.52' : '0.86',
      })
    );

    // Hatched / translucent range extension from amount_low_usd to amount_high_usd
    if (hasRange) {
      const extW = Math.max(2, xHigh - xLow);
      g.appendChild(
        svgEl('rect', {
          x: xLow.toFixed(1),
          y: barY,
          width: extW.toFixed(1),
          height: barH,
          fill: `url(#comp-stripe-${instanceId}-${stripeKey})`,
          stroke: color,
          'stroke-width': 1,
          'stroke-opacity': '0.75',
        })
      );
      // Crisp vertical cap at amount_high_usd
      g.appendChild(
        svgEl('line', {
          x1: xHigh.toFixed(1),
          y1: barY - 2,
          x2: xHigh.toFixed(1),
          y2: barY + barH + 2,
          stroke: color,
          'stroke-width': 2.2,
        })
      );
    }

    // Original Estimate diamond marker (shows cost overrun jump!)
    if (orig && orig > 0) {
      const xOrig = xScale(orig);
      const r = 5.5;
      // Subtle connector line if original estimate is outside the bar
      if (xOrig > xHigh + 4) {
        g.appendChild(
          svgEl('line', {
            x1: xHigh.toFixed(1),
            y1: midY,
            x2: xOrig.toFixed(1),
            y2: midY,
            stroke: 'var(--ink-muted, #4e5664)',
            'stroke-width': 1.2,
            'stroke-dasharray': '2 2',
          })
        );
      }
      g.appendChild(
        svgEl('polygon', {
          points: `${xOrig.toFixed(1)},${(midY - r).toFixed(1)} ${(xOrig + r).toFixed(1)},${midY.toFixed(1)} ${xOrig.toFixed(1)},${(midY + r).toFixed(1)} ${(xOrig - r).toFixed(1)},${midY.toFixed(1)}`,
          fill: 'var(--surface-card, #ffffff)',
          stroke: 'var(--ink, #151921)',
          'stroke-width': 2,
        })
      );
    }

    // Recovered / Restitution sage-green checkmark badge
    if (rec && rec > 0) {
      const xRec = xScale(rec);
      const recGroup = svgEl('g');
      recGroup.appendChild(
        svgEl('circle', {
          cx: xRec.toFixed(1),
          cy: midY.toFixed(1),
          r: 6.5,
          fill: getColorVar('sage'),
          stroke: 'var(--surface-card, #ffffff)',
          'stroke-width': 1.5,
        })
      );
      recGroup.appendChild(
        svgEl('path', {
          d: `M ${(xRec - 2.8).toFixed(1)},${(midY + 0.2).toFixed(1)} L ${(xRec - 0.7).toFixed(1)},${(midY + 2.4).toFixed(1)} L ${(xRec + 3.0).toFixed(1)},${(midY - 2.3).toFixed(1)}`,
          fill: 'none',
          stroke: '#ffffff',
          'stroke-width': 1.7,
          'stroke-linecap': 'round',
          'stroke-linejoin': 'round',
        })
      );
      g.appendChild(recGroup);
    }

    // Right-aligned formatted dollar amount in clean gutter column
    g.appendChild(
      svgEl(
        'text',
        {
          x: (W - 8).toFixed(1),
          y: (labelY + 4).toFixed(1),
          'text-anchor': 'end',
          fill: 'var(--ink, #151921)',
          'font-size': 11,
          'font-weight': 700,
          class: 'ca-mono',
        },
        formattedAmount
      )
    );

    const showTip = (e, useElem) => {
      tooltip.style.setProperty('--tooltip-accent', color);
      const metaLines = [];
      if (c.agency) {
        metaLines.push(`<div><strong>Agency:</strong> ${escapeHtml(c.agency)}</div>`);
      }
      if (orig && orig > 0) {
        const mult = high > orig ? ` (${(high / orig).toFixed(1)}× ceiling)` : '';
        metaLines.push(
          `<div><strong>Original Estimate:</strong> ${formatCurrencyShort(orig)}${escapeHtml(mult)}</div>`
        );
      }
      if (rec && rec > 0) {
        metaLines.push(
          `<div><strong>Recovered / Restitution:</strong> <span style="color:${getColorVar('sage')};font-weight:700">${formatCurrencyShort(rec)}</span></div>`
        );
      }
      if (c.is_subset) {
        metaLines.push(
          `<div><strong>Subset Note:</strong> Subset of <code>${escapeHtml(c.subset_of || 'parent case')}</code> (excluded from aggregate sums).</div>`
        );
      }
      if (c.timeframe) {
        metaLines.push(`<div><strong>Timeframe:</strong> ${escapeHtml(c.timeframe)}</div>`);
      }

      tooltip.innerHTML = `
        <div class="ca-tooltip-kicker">${escapeHtml(tax.label)} · ${escapeHtml(c.domain || '')}</div>
        <div class="ca-tooltip-title">${escapeHtml(c.title || shortLabel)}</div>
        <div class="ca-tooltip-value">${escapeHtml(formattedAmount)}</div>
        ${c.amount_display ? `<p class="ca-tooltip-body">${escapeHtml(c.amount_display)}</p>` : ''}
        ${metaLines.length ? `<div class="ca-tooltip-meta">${metaLines.join('')}</div>` : ''}
        <div class="ca-tooltip-cta">Click or press Enter to inspect dossier →</div>
      `;

      if (useElem) positionTooltipForElement(tooltip, shell, g);
      else positionTooltip(tooltip, shell, e.clientX, e.clientY);
    };

    g.addEventListener('pointerenter', (e) => showTip(e, false));
    g.addEventListener('pointermove', (e) => positionTooltip(tooltip, shell, e.clientX, e.clientY));
    g.addEventListener('pointerleave', () => hideTooltip(tooltip));
    g.addEventListener('focus', (e) => showTip(e, true));
    g.addEventListener('blur', () => hideTooltip(tooltip));
    g.addEventListener('click', () => {
      if (typeof onSelectCase === 'function') onSelectCase(c);
    });
    bindKeyboardActivate(g, () => {
      if (typeof onSelectCase === 'function') onSelectCase(c);
    });

    rowsLayer.appendChild(g);
  });

  svg.appendChild(rowsLayer);
  svgWrap.appendChild(svg);
}
