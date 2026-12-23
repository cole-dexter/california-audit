/**
 * California State Budget Trajectory & Breakdown Charts (Pure SVG + Vanilla ES Module)
 *
 * Exports:
 *  - renderBudgetTrajectoryChart(container, budgetContext)
 *  - renderBudgetBreakdownChart(container, budgetContext)
 */

import {
  createTooltip,
  ensureChartStyles,
  escapeHtml,
  formatBillions,
  getColorVar,
  hideTooltip,
  positionTooltip,
  positionTooltipForElement,
  svgEl,
  truncateText,
} from './helpers.js';

let budgetInstanceCounter = 0;

/**
 * Render interactive FY 2019–20 through FY 2026–27 budget trajectory chart with
 * built-in toggle between:
 *  1) "Total Budget Composition" (General Fund + Special/Bond + Federal Funds)
 *  2) "Boom-Bust Surplus & Deficit Swings" (+ LAO FY 27–28 & FY 28–29+ projections)
 *
 * @param {HTMLElement} container
 * @param {any} budgetContext
 */
export function renderBudgetTrajectoryChart(container, budgetContext) {
  if (!container) return;
  ensureChartStyles();
  container.innerHTML = '';

  const history = Array.isArray(budgetContext?.historical_budgets)
    ? budgetContext.historical_budgets
    : [];
  const outyear = budgetContext?.outyear_fiscal_outlook || {};

  if (history.length === 0) {
    container.innerHTML = '<div class="ca-empty-state">No historical budget data available.</div>';
    return;
  }

  const instanceId = ++budgetInstanceCounter;
  const shell = document.createElement('div');
  shell.className = 'ca-chart-shell';
  container.appendChild(shell);

  const tooltip = createTooltip(shell);

  // Header + Segmented Toggle
  const header = document.createElement('div');
  header.className = 'ca-chart-header';

  const titleGroup = document.createElement('div');
  titleGroup.className = 'ca-chart-title-group';
  const kicker = document.createElement('div');
  kicker.className = 'ca-chart-kicker';
  kicker.textContent = 'FY 2019–20 TO FY 2026–27 ENACTED (+ LAO OUTLOOK)';
  const subtitle = document.createElement('p');
  subtitle.className = 'ca-chart-subtitle';
  titleGroup.append(kicker, subtitle);

  const toggleGroup = document.createElement('div');
  toggleGroup.className = 'ca-segmented';
  toggleGroup.setAttribute('role', 'group');
  toggleGroup.setAttribute('aria-label', 'Budget trajectory chart mode');

  const btnComposition = document.createElement('button');
  btnComposition.type = 'button';
  btnComposition.className = 'ca-segmented-btn';
  btnComposition.textContent = 'Total Budget Composition';

  const btnSwings = document.createElement('button');
  btnSwings.type = 'button';
  btnSwings.className = 'ca-segmented-btn';
  btnSwings.textContent = 'Boom-Bust Surplus & Deficit Swings';

  toggleGroup.append(btnComposition, btnSwings);
  header.append(titleGroup, toggleGroup);
  shell.appendChild(header);

  const legendEl = document.createElement('div');
  legendEl.className = 'ca-chart-legend';
  shell.appendChild(legendEl);

  const svgWrap = document.createElement('div');
  svgWrap.className = 'ca-chart-svg-wrap';
  shell.appendChild(svgWrap);

  let mode = 'composition';

  function renderComposition() {
    subtitle.textContent =
      'Stacked General Fund, Special & Bond Funds, and Federal Funds ($ Billions) with BSA Rainy Day Reserve line.';

    legendEl.innerHTML = `
      <span class="ca-legend-item"><span class="ca-legend-swatch" style="background:${getColorVar('cobalt')}"></span>General Fund</span>
      <span class="ca-legend-item"><span class="ca-legend-swatch" style="background:${getColorVar('teal')}"></span>Special &amp; Bond Funds</span>
      <span class="ca-legend-item"><span class="ca-legend-swatch" style="background:${getColorVar('amber')};opacity:0.78"></span>Federal Funds</span>
      <span class="ca-legend-item"><span class="ca-legend-swatch" style="background:${getColorVar('sage')};height:3px;border-radius:1px"></span>BSA Reserve (Ending)</span>
    `;

    const W = 740;
    const H = 370;
    const M = { top: 34, right: 24, bottom: 48, left: 58 };
    const plotW = W - M.left - M.right;
    const plotH = H - M.top - M.bottom;
    const maxY = Math.ceil(Math.max(...history.map(r => r.total_all_funds_billions)) / 100) * 100;

    const yScale = (val) => M.top + plotH - (val / maxY) * plotH;
    const slotW = plotW / history.length;
    const barW = Math.min(52, slotW * 0.62);

    const svg = svgEl('svg', {
      class: 'ca-chart-svg',
      viewBox: `0 0 ${W} ${H}`,
      role: 'img',
      'aria-label':
        `Stacked bar chart of California enacted and revised budgets from FY ${history[0].fiscal_year} (${formatBillions(history[0].total_all_funds_billions)}) to FY ${history.at(-1).fiscal_year} (${formatBillions(history.at(-1).total_all_funds_billions)}), segmented by General Fund, Special and Bond Funds, and Federal Funds.`,
    });
    svg.appendChild(
      svgEl(
        'title',
        {},
        'California Total Budget Composition, FY 2019-20 to FY 2026-27'
      )
    );

    // Horizontal gridlines ($0 to $500B)
    const ticks = Array.from({length: maxY / 100 + 1}, (_, i) => i * 100);
    for (const t of ticks) {
      const y = yScale(t);
      svg.appendChild(
        svgEl('line', {
          x1: M.left,
          y1: y.toFixed(1),
          x2: W - M.right,
          y2: y.toFixed(1),
          stroke: 'var(--rule, #dcd5c9)',
          'stroke-width': t === 0 ? 1.25 : 0.85,
          'stroke-dasharray': t === 0 ? null : '3 3',
        })
      );
      svg.appendChild(
        svgEl(
          'text',
          {
            x: M.left - 10,
            y: (y + 4).toFixed(1),
            'text-anchor': 'end',
            fill: 'var(--ink-muted, #4e5664)',
            'font-size': 11,
            class: 'ca-mono',
          },
          t === 0 ? '$0' : `$${t}B`
        )
      );
    }

    const barsLayer = svgEl('g');
    const bsaPoints = [];

    history.forEach((d, idx) => {
      const cx = M.left + slotW * idx + slotW / 2;
      const bx = cx - barW / 2;

      const gf = Number(d.general_fund_billions) || 0;
      const spBond =
        (Number(d.special_funds_billions) || 0) + (Number(d.bond_funds_billions) || 0);
      const fed = Number(d.federal_funds_billions) || 0;
      const total = Number(d.total_all_funds_billions) || gf + spBond + fed;
      const bsa = Number(d.ending_bsa_reserve_billions) || 0;

      bsaPoints.push({ x: cx, y: yScale(bsa), bsa, fy: d.fiscal_year });

      const y0 = yScale(0);
      const yGf = yScale(gf);
      const yState = yScale(gf + spBond);
      const yTotal = yScale(total);

      const g = svgEl('g', {
        class: 'ca-interactive',
        tabindex: '0',
        role: 'group',
        'aria-label': `FY ${d.fiscal_year}: Total all funds ${formatBillions(total)}, General Fund ${formatBillions(gf)}, Special and Bond ${formatBillions(spBond)}, Federal ${formatBillions(fed)}, BSA Reserve ${formatBillions(bsa)}`,
      });

      // Hover hit target column
      g.appendChild(
        svgEl('rect', {
          class: 'ca-row-hit',
          x: (M.left + slotW * idx + 3).toFixed(1),
          y: M.top,
          width: (slotW - 6).toFixed(1),
          height: plotH,
          rx: 2,
        })
      );

      // General Fund
      g.appendChild(
        svgEl('rect', {
          x: bx.toFixed(1),
          y: yGf.toFixed(1),
          width: barW.toFixed(1),
          height: Math.max(0, y0 - yGf).toFixed(1),
          fill: getColorVar('cobalt'),
          opacity: '0.88',
        })
      );

      // Special & Bond Funds
      g.appendChild(
        svgEl('rect', {
          x: bx.toFixed(1),
          y: yState.toFixed(1),
          width: barW.toFixed(1),
          height: Math.max(0, yGf - yState).toFixed(1),
          fill: getColorVar('teal'),
          opacity: '0.85',
        })
      );

      // Federal Funds
      g.appendChild(
        svgEl('rect', {
          x: bx.toFixed(1),
          y: yTotal.toFixed(1),
          width: barW.toFixed(1),
          height: Math.max(0, yState - yTotal).toFixed(1),
          fill: getColorVar('amber'),
          opacity: '0.72',
          rx: 1.5,
        })
      );

      // Top total value label
      g.appendChild(
        svgEl(
          'text',
          {
            x: cx.toFixed(1),
            y: (yTotal - 8).toFixed(1),
            'text-anchor': 'middle',
            fill: 'var(--ink, #151921)',
            'font-size': 11,
            'font-weight': idx === history.length - 1 ? 700 : 600,
            class: 'ca-mono',
          },
          `$${total.toFixed(1)}B`
        )
      );

      // X-axis Fiscal Year label
      g.appendChild(
        svgEl(
          'text',
          {
            x: cx.toFixed(1),
            y: (H - M.bottom + 20).toFixed(1),
            'text-anchor': 'middle',
            fill: idx === history.length - 1 ? 'var(--ink, #151921)' : 'var(--ink-muted, #4e5664)',
            'font-size': 11,
            'font-weight': idx === history.length - 1 ? 700 : 500,
            class: 'ca-mono',
          },
          `FY ${d.fiscal_year.slice(2)}`
        )
      );

      const showTip = (e, useElem) => {
        const sd = Number(d.surplus_or_deficit_billions);
        const sdColor = sd >= 0 ? getColorVar('sage') : getColorVar('crimson');
        tooltip.style.setProperty('--tooltip-accent', getColorVar('cobalt'));
        tooltip.innerHTML = `
          <div class="ca-tooltip-kicker">Enacted Budget · ${escapeHtml(d.enacted_date || '')}</div>
          <div class="ca-tooltip-title">FY ${escapeHtml(d.fiscal_year)} All-Funds Total</div>
          <div class="ca-tooltip-value">${formatBillions(total)} All Funds (${formatBillions(d.total_state_funds_billions)} State)</div>
          <div class="ca-tooltip-meta">
            <div><strong>General Fund:</strong> ${formatBillions(gf)}</div>
            <div><strong>Special + Bond Funds:</strong> ${formatBillions(spBond)} (${formatBillions(d.special_funds_billions)} + ${formatBillions(d.bond_funds_billions)})</div>
            <div><strong>Federal Funds:</strong> ${formatBillions(fed)}</div>
            <div><strong>Ending BSA Reserve:</strong> ${formatBillions(bsa)}</div>
            <div><strong>Budget Balance:</strong> <span style="color:${sdColor};font-weight:700">${formatBillions(sd, { signed: true })}</span> (${escapeHtml(d.fiscal_position || '')})</div>
          </div>
          ${d.notes ? `<p class="ca-tooltip-body" style="margin-top:0.35rem">${escapeHtml(d.notes)}</p>` : ''}
        `;
        if (useElem) {
          positionTooltipForElement(tooltip, shell, g);
        } else {
          positionTooltip(tooltip, shell, e.clientX, e.clientY);
        }
      };

      g.addEventListener('pointerenter', (e) => showTip(e, false));
      g.addEventListener('pointermove', (e) => positionTooltip(tooltip, shell, e.clientX, e.clientY));
      g.addEventListener('pointerleave', () => hideTooltip(tooltip));
      g.addEventListener('focus', (e) => showTip(e, true));
      g.addEventListener('blur', () => hideTooltip(tooltip));

      barsLayer.appendChild(g);
    });

    svg.appendChild(barsLayer);

    // Subtle BSA Rainy Day Reserve trajectory line across the bottom
    if (bsaPoints.length > 1) {
      const pathD = bsaPoints
        .map((p, i) => `${i === 0 ? 'M' : 'L'} ${p.x.toFixed(1)},${p.y.toFixed(1)}`)
        .join(' ');
      svg.appendChild(
        svgEl('path', {
          d: pathD,
          fill: 'none',
          stroke: 'var(--surface-card, #ffffff)',
          'stroke-width': 4,
          'pointer-events': 'none',
        })
      );
      svg.appendChild(
        svgEl('path', {
          d: pathD,
          fill: 'none',
          stroke: getColorVar('sage'),
          'stroke-width': 2.25,
          'pointer-events': 'none',
        })
      );
      for (const p of bsaPoints) {
        svg.appendChild(
          svgEl('circle', {
            cx: p.x.toFixed(1),
            cy: p.y.toFixed(1),
            r: 3.5,
            fill: getColorVar('sage'),
            stroke: 'var(--surface-card, #ffffff)',
            'stroke-width': 1.5,
            'pointer-events': 'none',
          })
        );
      }
    }

    svgWrap.innerHTML = '';
    svgWrap.appendChild(svg);
  }

  function renderSwings() {
    subtitle.textContent =
      'General Fund surplus & deficit swings (+$97.5B peak in FY 21–22 to −$55.0B budget shortfall in FY 24–25) plus LAO Nov 2026 projected outyear deficits.';

    legendEl.innerHTML = `
      <span class="ca-legend-item"><span class="ca-legend-swatch" style="background:${getColorVar('sage')}"></span>Enacted Surplus</span>
      <span class="ca-legend-item"><span class="ca-legend-swatch" style="background:${getColorVar('crimson')}"></span>Enacted Deficit</span>
      <span class="ca-legend-item"><span class="ca-legend-swatch ca-legend-swatch--hatched" style="border-color:${getColorVar('crimson')}"></span>LAO Projected Deficit (Report 5214)</span>
    `;

    const fy27Deficit = Number(outyear.fy2027_28_projected_deficit_billions ?? -2);
    const items = [
      ...history.map((d) => ({
        label: `FY ${d.fiscal_year.slice(2)}`,
        fullFy: `FY ${d.fiscal_year}`,
        val: Number(d.surplus_or_deficit_billions) || 0,
        display: formatBillions(Number(d.surplus_or_deficit_billions) || 0, { signed: true }),
        projected: false,
        bsa: d.ending_bsa_reserve_billions,
        position: d.fiscal_position,
        notes: d.notes,
        total: d.total_all_funds_billions,
      })),
      {
        label: '27–28*',
        fullFy: 'FY 2027–28 (LAO Projected)',
        val: fy27Deficit,
        display: formatBillions(fy27Deficit, { signed: true }),
        projected: true,
        bsa: null,
        position: `Projected ${formatBillions(fy27Deficit)} shortfall (${formatBillions(outyear.fy2027_28_solutions_needed_for_4b_sfeu_billions ?? 6)} solutions needed for $4B SFEU)`,
        notes: outyear.source || 'LAO Nov 2026 Fiscal Outlook (Report 5214).',
        risks: outyear.key_downside_risks,
      },
      {
        label: '28–29+*',
        fullFy: 'FY 2028–29+ (LAO Projected)',
        val: -15.0,
        display: '−$15.0B+',
        projected: true,
        bsa: null,
        position: `Annual structural deficits of $${outyear.fy2028_29_onward_annual_structural_deficits_billions || '15.0B+ annually'}`,
        notes: outyear.source || 'LAO Nov 2026 Fiscal Outlook (Report 5214).',
        risks: outyear.key_downside_risks,
      },
    ];

    const W = 740;
    const H = 370;
    const M = { top: 34, right: 24, bottom: 52, left: 60 };
    const plotW = W - M.left - M.right;
    const plotH = H - M.top - M.bottom;
    const maxPos = 110;
    const minNeg = -60;
    const range = maxPos - minNeg;

    const yScale = (val) => M.top + ((maxPos - val) / range) * plotH;
    const yZero = yScale(0);
    const slotW = plotW / items.length;
    const barW = Math.min(44, slotW * 0.62);

    const svg = svgEl('svg', {
      class: 'ca-chart-svg',
      viewBox: `0 0 ${W} ${H}`,
      role: 'img',
      'aria-label':
        'Diverging bar chart of California General Fund surpluses and deficits from FY 2019-20 through FY 2026-27 (+$97.5B peak to -$55.0B shortfall), plus LAO projected deficits of -$2.0B in FY 2027-28 and -$15.0B+ in FY 2028-29.',
    });
    svg.appendChild(
      svgEl(
        'title',
        {},
        'California Boom-Bust Surplus and Deficit Swings, FY 2019-20 to FY 2028-29+'
      )
    );

    // Hatched pattern for LAO projected deficits
    const hatchId = `budget-proj-hatch-${instanceId}`;
    const defs = svgEl('defs');
    const pat = svgEl('pattern', {
      id: hatchId,
      width: 7,
      height: 7,
      patternUnits: 'userSpaceOnUse',
      patternTransform: 'rotate(45)',
    });
    pat.appendChild(
      svgEl('rect', {
        width: 7,
        height: 7,
        fill: getColorVar('crimson'),
        'fill-opacity': '0.16',
      })
    );
    pat.appendChild(
      svgEl('line', {
        x1: 0,
        y1: 0,
        x2: 0,
        y2: 7,
        stroke: getColorVar('crimson'),
        'stroke-width': 2.2,
        'stroke-opacity': '0.78',
      })
    );
    defs.appendChild(pat);
    svg.appendChild(defs);

    // Horizontal gridlines
    const ticks = [-50, -25, 0, 25, 50, 75, 100];
    for (const t of ticks) {
      const y = yScale(t);
      svg.appendChild(
        svgEl('line', {
          x1: M.left,
          y1: y.toFixed(1),
          x2: W - M.right,
          y2: y.toFixed(1),
          stroke: t === 0 ? 'var(--ink, #151921)' : 'var(--rule, #dcd5c9)',
          'stroke-width': t === 0 ? 1.5 : 0.85,
          'stroke-dasharray': t === 0 ? null : '3 3',
        })
      );
      svg.appendChild(
        svgEl(
          'text',
          {
            x: M.left - 10,
            y: (y + 4).toFixed(1),
            'text-anchor': 'end',
            fill: t === 0 ? 'var(--ink, #151921)' : 'var(--ink-muted, #4e5664)',
            'font-size': 11,
            'font-weight': t === 0 ? 700 : 400,
            class: 'ca-mono',
          },
          t === 0 ? '$0' : `${t > 0 ? '+' : '−'}$${Math.abs(t)}B`
        )
      );
    }

    // Vertical divider separating enacted budgets from LAO projected outyears
    const dividerX = M.left + slotW * history.length;
    svg.appendChild(
      svgEl('line', {
        x1: dividerX.toFixed(1),
        y1: M.top,
        x2: dividerX.toFixed(1),
        y2: H - M.bottom,
        stroke: 'var(--ink-muted, #4e5664)',
        'stroke-width': 1,
        'stroke-dasharray': '4 3',
      })
    );
    svg.appendChild(
      svgEl(
        'text',
        {
          x: (dividerX + (W - M.right - dividerX) / 2).toFixed(1),
          y: M.top + 12,
          'text-anchor': 'middle',
          fill: 'var(--ink-muted, #4e5664)',
          'font-size': 10,
          'font-weight': 700,
          'letter-spacing': '0.05em',
          class: 'ca-mono',
        },
        'LAO PROJECTED'
      )
    );

    items.forEach((item, idx) => {
      const cx = M.left + slotW * idx + slotW / 2;
      const bx = cx - barW / 2;
      const isPos = item.val >= 0;
      const rawH = Math.abs(yScale(item.val) - yZero);
      const barH = Math.max(item.projected ? 7 : 4, rawH);
      const barTop = isPos ? yZero - barH : yZero + 0.75;
      const barBot = barTop + barH;
      const toneColor = isPos ? getColorVar('sage') : getColorVar('crimson');
      const useHatch = item.projected && barH >= 14;

      const g = svgEl('g', {
        class: 'ca-interactive',
        tabindex: '0',
        role: 'group',
        'aria-label': `${item.fullFy}: ${item.display}. ${item.position || ''}`,
      });

      g.appendChild(
        svgEl('rect', {
          class: 'ca-row-hit',
          x: (M.left + slotW * idx + 2).toFixed(1),
          y: M.top,
          width: (slotW - 4).toFixed(1),
          height: plotH,
          rx: 2,
        })
      );

      g.appendChild(
        svgEl('rect', {
          x: bx.toFixed(1),
          y: barTop.toFixed(1),
          width: barW.toFixed(1),
          height: barH.toFixed(1),
          fill: useHatch ? `url(#${hatchId})` : toneColor,
          'fill-opacity': item.projected && !useHatch ? '0.28' : item.projected ? '1' : '0.88',
          stroke: item.projected ? toneColor : 'none',
          'stroke-width': item.projected ? 1.25 : 0,
          'stroke-dasharray': item.projected ? '3 2' : null,
          rx: 1.5,
        })
      );

      // Direct value label above positive bars / below negative bars
      const labelY = isPos ? barTop - 7 : barBot + 15;
      g.appendChild(
        svgEl(
          'text',
          {
            x: cx.toFixed(1),
            y: labelY.toFixed(1),
            'text-anchor': 'middle',
            fill: toneColor,
            'font-size': 10.5,
            'font-weight': 700,
            class: 'ca-mono',
          },
          item.display
        )
      );

      // X-axis FY label
      g.appendChild(
        svgEl(
          'text',
          {
            x: cx.toFixed(1),
            y: (H - M.bottom + 20).toFixed(1),
            'text-anchor': 'middle',
            fill: item.projected ? toneColor : 'var(--ink-muted, #4e5664)',
            'font-size': 10.5,
            'font-weight': item.projected ? 700 : 500,
            class: 'ca-mono',
          },
          item.label
        )
      );

      const showTip = (e, useElem) => {
        tooltip.style.setProperty('--tooltip-accent', toneColor);
        const risksHtml =
          Array.isArray(item.risks) && item.risks.length
            ? `<div class="ca-tooltip-meta"><div><strong>LAO Key Risks:</strong> ${escapeHtml(item.risks[0])}</div></div>`
            : '';
        tooltip.innerHTML = `
          <div class="ca-tooltip-kicker">${item.projected ? 'LAO Nov 2026 Outlook' : 'Enacted General Fund Balance'}</div>
          <div class="ca-tooltip-title">${escapeHtml(item.fullFy)}</div>
          <div class="ca-tooltip-value">${escapeHtml(item.display)}</div>
          ${item.position ? `<div class="ca-tooltip-body"><strong>${escapeHtml(item.position)}</strong></div>` : ''}
          ${
            !item.projected
              ? `<div class="ca-tooltip-meta">
                  <div><strong>All-Funds Total:</strong> ${formatBillions(item.total)}</div>
                  <div><strong>Ending BSA Reserve:</strong> ${formatBillions(item.bsa)}</div>
                </div>`
              : ''
          }
          ${item.notes ? `<p class="ca-tooltip-body" style="margin-top:0.35rem">${escapeHtml(item.notes)}</p>` : ''}
          ${risksHtml}
        `;
        if (useElem) {
          positionTooltipForElement(tooltip, shell, g);
        } else {
          positionTooltip(tooltip, shell, e.clientX, e.clientY);
        }
      };

      g.addEventListener('pointerenter', (e) => showTip(e, false));
      g.addEventListener('pointermove', (e) => positionTooltip(tooltip, shell, e.clientX, e.clientY));
      g.addEventListener('pointerleave', () => hideTooltip(tooltip));
      g.addEventListener('focus', (e) => showTip(e, true));
      g.addEventListener('blur', () => hideTooltip(tooltip));

      svg.appendChild(g);
    });

    svgWrap.innerHTML = '';
    svgWrap.appendChild(svg);
  }

  function setMode(nextMode) {
    mode = nextMode;
    hideTooltip(tooltip);
    btnComposition.setAttribute('aria-pressed', String(mode === 'composition'));
    btnSwings.setAttribute('aria-pressed', String(mode === 'swings'));
    if (mode === 'composition') {
      renderComposition();
    } else {
      renderSwings();
    }
  }

  btnComposition.addEventListener('click', () => setMode('composition'));
  btnSwings.addEventListener('click', () => setMode('swings'));

  setMode('composition');

  // Accessible collapsible tabular breakdown
  const details = document.createElement('details');
  details.className = 'sr-table-toggle';
  details.innerHTML = `
    <summary>View 8-year California budget table (FY 2019–20 to FY 2026–27)</summary>
    <div class="sr-table-wrap">
      <table>
        <caption>California Enacted Budgets ($ Billions), FY 2019–20 through FY 2026–27</caption>
        <thead>
          <tr>
            <th scope="col">Fiscal Year</th>
            <th scope="col" style="text-align:right">General Fund</th>
            <th scope="col" style="text-align:right">Special + Bond</th>
            <th scope="col" style="text-align:right">Federal</th>
            <th scope="col" style="text-align:right">All Funds</th>
            <th scope="col" style="text-align:right">BSA Reserve</th>
            <th scope="col" style="text-align:right">Surplus / Deficit</th>
          </tr>
        </thead>
        <tbody>
          ${history
            .map((d) => {
              const spBond =
                (Number(d.special_funds_billions) || 0) + (Number(d.bond_funds_billions) || 0);
              return `
                <tr>
                  <td>FY ${escapeHtml(d.fiscal_year)}</td>
                  <td class="ca-num">${formatBillions(d.general_fund_billions)}</td>
                  <td class="ca-num">${formatBillions(spBond)}</td>
                  <td class="ca-num">${formatBillions(d.federal_funds_billions)}</td>
                  <td class="ca-num"><strong>${formatBillions(d.total_all_funds_billions)}</strong></td>
                  <td class="ca-num">${formatBillions(d.ending_bsa_reserve_billions)}</td>
                  <td class="ca-num">${formatBillions(d.surplus_or_deficit_billions, { signed: true })}</td>
                </tr>`;
            })
            .join('')}
        </tbody>
      </table>
    </div>
  `;
  shell.appendChild(details);
}

/**
 * Render General Fund spending breakdown (5-area FY 2026–27 with HHS > K-12 shift
 * + toggle to 15 detailed agencies FY 2025–26) AND interactive scale comparison
 * placing audited totals next to California's $351.7B State / $538.9B All-Funds budget.
 *
 * @param {HTMLElement} container
 * @param {any} budgetContext
 */
export function renderBudgetBreakdownChart(container, budgetContext) {
  if (!container) return;
  ensureChartStyles();
  container.innerHTML = '';

  const fiveAreaList = Array.isArray(budgetContext?.spending_by_category_5area_general_fund)
    ? budgetContext.spending_by_category_5area_general_fund
    : [];
  const detailedObj = budgetContext?.spending_by_agency_detailed_gf || {};
  const detailedCats = Array.isArray(detailedObj.categories) ? detailedObj.categories : [];
  const macro = budgetContext?.macro_context || {};
  const history = Array.isArray(budgetContext?.historical_budgets)
    ? budgetContext.historical_budgets
    : [];

  if (fiveAreaList.length === 0 && detailedCats.length === 0) {
    container.innerHTML = '<div class="ca-empty-state">No budget breakdown data available.</div>';
    return;
  }

  const shell = document.createElement('div');
  shell.className = 'ca-chart-shell';
  container.appendChild(shell);

  const tooltip = createTooltip(shell);

  const latest5 = fiveAreaList[fiveAreaList.length - 1] || {};
  const first5 = fiveAreaList[0] || {};
  const latestBudget = history[history.length - 1] || {};

  // Header + Toggle
  const header = document.createElement('div');
  header.className = 'ca-chart-header';

  const titleGroup = document.createElement('div');
  titleGroup.className = 'ca-chart-title-group';
  const kicker = document.createElement('div');
  kicker.className = 'ca-chart-kicker';
  kicker.textContent = 'GENERAL FUND ALLOCATION & STRUCTURAL SHIFT';
  const subtitle = document.createElement('p');
  subtitle.className = 'ca-chart-subtitle';
  titleGroup.append(kicker, subtitle);

  const toggleGroup = document.createElement('div');
  toggleGroup.className = 'ca-segmented';
  toggleGroup.setAttribute('role', 'group');
  toggleGroup.setAttribute('aria-label', 'General Fund breakdown granularity');

  const btn5 = document.createElement('button');
  btn5.type = 'button';
  btn5.className = 'ca-segmented-btn';
  btn5.textContent = `5 Major Areas (FY ${latest5.fiscal_year || '26-27'})`;

  const btn15 = document.createElement('button');
  btn15.type = 'button';
  btn15.className = 'ca-segmented-btn';
  btn15.textContent = '15 Agencies (FY 25–26)';

  toggleGroup.append(btn5, btn15);
  header.append(titleGroup, toggleGroup);
  shell.appendChild(header);

  // Editorial callout highlighting HHS overtaking K-12
  const callout = document.createElement('div');
  callout.className = 'ca-callout-strip';
  callout.style.setProperty('--callout-accent', getColorVar('crimson'));
  const hhsNow = Number(latest5.health_and_human_services_billions) || 93.7;
  const k12Now = Number(latest5.k12_education_billions) || 91.1;
  const hhsFirst = Number(first5.health_and_human_services_billions) || 41.9;
  const hhsGrowthPct = hhsFirst > 0 ? Math.round(((hhsNow - hhsFirst) / hhsFirst) * 100) : 124;
  callout.innerHTML = `
    <div>
      <strong>Historic Shift:</strong> Health &amp; Human Services (driven by Medi-Cal) overtook K–12 Education as California's #1 General Fund category — rising <strong>+${hhsGrowthPct}%</strong> since FY ${escapeHtml(first5.fiscal_year || '2019-20')}.
    </div>
    <span class="ca-callout-metric">${formatBillions(hhsNow)} vs. ${formatBillions(k12Now)}</span>
  `;
  shell.appendChild(callout);

  const breakdownWrap = document.createElement('div');
  breakdownWrap.className = 'ca-chart-svg-wrap';
  shell.appendChild(breakdownWrap);

  function renderFiveAreas() {
    const gfTotal = Number(latest5.total_general_fund_billions) || 251.5;
    subtitle.textContent = `FY ${latest5.fiscal_year || '2026-27'} Enacted General Fund (${formatBillions(gfTotal)}) by major program area. Vertical tick marks show FY ${first5.fiscal_year || '2019-20'} levels.`;

    const rows = [
      {
        label: 'Health & Human Services (Medi-Cal)',
        val: Number(latest5.health_and_human_services_billions) || 0,
        prev: Number(first5.health_and_human_services_billions) || 0,
        color: getColorVar('crimson'),
        note: 'Now #1 General Fund category (#1 since FY 2025–26). All-funds Medi-Cal reaches ~$220B/yr with federal matching.',
      },
      {
        label: 'K–12 Education (Prop 98)',
        val: Number(latest5.k12_education_billions) || 0,
        prev: Number(first5.k12_education_billions) || 0,
        color: getColorVar('cobalt'),
        note: 'Constitutionally guaranteed Proposition 98 funding floor across ~1,000 K–12 districts.',
      },
      {
        label: 'Higher Education (UC, CSU, CCC)',
        val: Number(latest5.higher_education_billions) || 0,
        prev: Number(first5.higher_education_billions) || 0,
        color: getColorVar('teal'),
        note: 'University of California, California State University, Community Colleges, and student financial aid.',
      },
      {
        label: 'Other State Operations & Housing',
        val: Number(latest5.other_billions) || 0,
        prev: Number(first5.other_billions) || 0,
        color: getColorVar('amber'),
        note: 'Natural resources, CalFIRE, housing & homelessness, judicial branch, debt service, labor, IT, and general government.',
      },
      {
        label: 'Corrections & Rehabilitation (CDCR)',
        val: Number(latest5.corrections_and_rehabilitation_billions) || 0,
        prev: Number(first5.corrections_and_rehabilitation_billions) || 0,
        color: getColorVar('slate'),
        note: 'Adult prison operations & healthcare (~$142K+ per incarcerated person annually despite shrinking population).',
      },
    ].sort((a, b) => b.val - a.val);

    const W = 720;
    const rowH = 44;
    const M = { top: 18, right: 112, bottom: 26, left: 230 };
    const H = M.top + rows.length * rowH + M.bottom;
    const plotW = W - M.left - M.right;
    const maxVal = Math.max(...rows.map((r) => r.val), 100) * 1.05;
    const xScale = (v) => M.left + (v / maxVal) * plotW;

    const svg = svgEl('svg', {
      class: 'ca-chart-svg',
      viewBox: `0 0 ${W} ${H}`,
      role: 'img',
      'aria-label': `Horizontal bar chart of California FY ${latest5.fiscal_year || '2026-27'} General Fund spending by 5 major categories, led by Health and Human Services at ${formatBillions(hhsNow)}.`,
    });
    svg.appendChild(
      svgEl(
        'title',
        {},
        `California General Fund Spending by Major Area, FY ${latest5.fiscal_year || '2026-27'}`
      )
    );

    // Light gridlines
    for (const t of [0, 25, 50, 75, 100]) {
      const x = xScale(t);
      if (x > W - M.right + 2) continue;
      svg.appendChild(
        svgEl('line', {
          x1: x.toFixed(1),
          y1: M.top,
          x2: x.toFixed(1),
          y2: H - M.bottom,
          stroke: 'var(--rule, #dcd5c9)',
          'stroke-width': t === 0 ? 1.25 : 0.85,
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
          `$${t}B`
        )
      );
    }

    rows.forEach((r, idx) => {
      const y = M.top + idx * rowH;
      const barY = y + 10;
      const barH = 22;
      const sharePct = gfTotal > 0 ? (r.val / gfTotal) * 100 : 0;
      const growthPct = r.prev > 0 ? ((r.val - r.prev) / r.prev) * 100 : 0;
      const xEnd = xScale(r.val);
      const xPrev = xScale(r.prev);

      const g = svgEl('g', {
        class: 'ca-interactive',
        tabindex: '0',
        role: 'group',
        'aria-label': `${r.label}: ${formatBillions(r.val)}, ${sharePct.toFixed(1)}% of General Fund (up ${growthPct.toFixed(0)}% from ${formatBillions(r.prev)} in FY ${first5.fiscal_year || '2019-20'})`,
      });

      g.appendChild(
        svgEl('rect', {
          class: 'ca-row-hit',
          x: 0,
          y: y + 2,
          width: W,
          height: rowH - 4,
          rx: 3,
        })
      );

      // Category label
      g.appendChild(
        svgEl(
          'text',
          {
            x: M.left - 12,
            y: barY + 15,
            'text-anchor': 'end',
            fill: 'var(--ink, #151921)',
            'font-size': 12,
            'font-weight': idx === 0 ? 700 : 500,
          },
          r.label
        )
      );

      // Bar fill
      g.appendChild(
        svgEl('rect', {
          x: M.left,
          y: barY,
          width: Math.max(2, xEnd - M.left).toFixed(1),
          height: barH,
          rx: 2,
          fill: r.color,
          opacity: '0.88',
        })
      );

      // FY 19-20 baseline tick mark overlaid on bar
      if (r.prev > 0) {
        g.appendChild(
          svgEl('line', {
            x1: xPrev.toFixed(1),
            y1: barY - 3,
            x2: xPrev.toFixed(1),
            y2: barY + barH + 3,
            stroke: 'var(--ink, #151921)',
            'stroke-width': 2,
            opacity: '0.85',
          })
        );
      }

      // Value + Share label on right
      g.appendChild(
        svgEl(
          'text',
          {
            x: (xEnd + 8).toFixed(1),
            y: barY + 15,
            'text-anchor': 'start',
            fill: 'var(--ink, #151921)',
            'font-size': 11.5,
            'font-weight': 700,
            class: 'ca-mono',
          },
          `${formatBillions(r.val)} (${sharePct.toFixed(1)}%)`
        )
      );

      const showTip = (e, useElem) => {
        tooltip.style.setProperty('--tooltip-accent', r.color);
        tooltip.innerHTML = `
          <div class="ca-tooltip-kicker">FY ${escapeHtml(latest5.fiscal_year || '2026-27')} General Fund</div>
          <div class="ca-tooltip-title">${escapeHtml(r.label)}</div>
          <div class="ca-tooltip-value">${formatBillions(r.val)} · ${sharePct.toFixed(1)}% of GF</div>
          <div class="ca-tooltip-meta">
            <div><strong>FY ${escapeHtml(first5.fiscal_year || '2019-20')} Baseline:</strong> ${formatBillions(r.prev)}</div>
            <div><strong>7-Year Change:</strong> ${growthPct >= 0 ? '+' : ''}${growthPct.toFixed(1)}% (${formatBillions(r.val - r.prev, { signed: true })})</div>
          </div>
          <p class="ca-tooltip-body" style="margin-top:0.35rem">${escapeHtml(r.note)}</p>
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

    breakdownWrap.innerHTML = '';
    breakdownWrap.appendChild(svg);
  }

  function renderDetailedAgencies() {
    const totalB = (Number(detailedObj.fy2025_26_enacted_total_millions) || 228366) / 1000;
    subtitle.textContent = `FY 2025–26 Enacted General Fund (${formatBillions(totalB)}) across all 15 Department of Finance agency groups with YoY changes.`;

    const sorted = [...detailedCats].sort(
      (a, b) => (Number(b.fy2025_26_gf_millions) || 0) - (Number(a.fy2025_26_gf_millions) || 0)
    );

    const W = 720;
    const rowH = 29;
    const M = { top: 14, right: 118, bottom: 24, left: 248 };
    const H = M.top + sorted.length * rowH + M.bottom;
    const plotW = W - M.left - M.right;
    const maxB =
      Math.max(...sorted.map((c) => (Number(c.fy2025_26_gf_millions) || 0) / 1000), 90) * 1.06;
    const xScale = (b) => M.left + (b / maxB) * plotW;

    const svg = svgEl('svg', {
      class: 'ca-chart-svg',
      viewBox: `0 0 ${W} ${H}`,
      role: 'img',
      'aria-label':
        'Horizontal bar chart of California FY 2025-26 enacted General Fund spending across 15 state agency categories.',
    });
    svg.appendChild(
      svgEl('title', {}, 'California Detailed General Fund Spending by Agency, FY 2025-26')
    );

    for (const t of [0, 20, 40, 60, 80]) {
      const x = xScale(t);
      if (x > W - M.right + 2) continue;
      svg.appendChild(
        svgEl('line', {
          x1: x.toFixed(1),
          y1: M.top,
          x2: x.toFixed(1),
          y2: H - M.bottom,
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
            y: H - 5,
            'text-anchor': 'middle',
            fill: 'var(--ink-muted, #4e5664)',
            'font-size': 10,
            class: 'ca-mono',
          },
          `$${t}B`
        )
      );
    }

    sorted.forEach((cat, idx) => {
      const valM = Number(cat.fy2025_26_gf_millions) || 0;
      const valB = valM / 1000;
      const prevM = Number(cat.fy2024_25_gf_millions) || 0;
      const share = Number(cat.fy2025_26_gf_share_pct) || 0;
      const yoyPct = Number(cat.yoy_gf_change_pct);
      const y = M.top + idx * rowH;
      const barH = 16;
      const barY = y + 6;
      const xEnd = xScale(valB);

      const barColor =
        idx === 0
          ? getColorVar('crimson')
          : idx === 1
            ? getColorVar('cobalt')
            : idx === 2
              ? getColorVar('teal')
              : idx === 3
                ? getColorVar('slate')
                : getColorVar('ochre');

      const g = svgEl('g', {
        class: 'ca-interactive',
        tabindex: '0',
        role: 'group',
        'aria-label': `${cat.agency}: ${formatBillions(valB)} (${share.toFixed(1)}% of General Fund)`,
      });

      g.appendChild(
        svgEl('rect', {
          class: 'ca-row-hit',
          x: 0,
          y: y + 1,
          width: W,
          height: rowH - 2,
          rx: 2,
        })
      );

      g.appendChild(
        svgEl(
          'text',
          {
            x: M.left - 10,
            y: barY + 12,
            'text-anchor': 'end',
            fill: 'var(--ink, #151921)',
            'font-size': 11,
            'font-weight': idx < 2 ? 700 : 500,
          },
          truncateText(cat.agency, 36)
        )
      );

      g.appendChild(
        svgEl('rect', {
          x: M.left,
          y: barY,
          width: Math.max(2, xEnd - M.left).toFixed(1),
          height: barH,
          rx: 2,
          fill: barColor,
          opacity: '0.86',
        })
      );

      const valLabel = valB >= 1 ? `$${valB.toFixed(1)}B` : `$${Math.round(valM)}M`;
      g.appendChild(
        svgEl(
          'text',
          {
            x: (xEnd + 7).toFixed(1),
            y: barY + 12,
            'text-anchor': 'start',
            fill: 'var(--ink, #151921)',
            'font-size': 10.5,
            'font-weight': 600,
            class: 'ca-mono',
          },
          `${valLabel} (${share.toFixed(1)}%)`
        )
      );

      const showTip = (e, useElem) => {
        tooltip.style.setProperty('--tooltip-accent', barColor);
        const yoyText = Number.isFinite(yoyPct)
          ? `${yoyPct >= 0 ? '+' : ''}${yoyPct.toFixed(1)}% (${formatBillions((Number(cat.yoy_gf_change_millions) || 0) / 1000, { signed: true })})`
          : 'N/A';
        tooltip.innerHTML = `
          <div class="ca-tooltip-kicker">FY 2025–26 Detailed Agency GF</div>
          <div class="ca-tooltip-title">${escapeHtml(cat.agency)}</div>
          <div class="ca-tooltip-value">${valLabel} · ${share.toFixed(1)}% share</div>
          <div class="ca-tooltip-meta">
            <div><strong>FY 2024–25 GF:</strong> ${formatBillions(prevM / 1000)}</div>
            <div><strong>YoY Change:</strong> ${escapeHtml(yoyText)}</div>
            ${cat.fy2025_26_total_state_funds_billions ? `<div><strong>Total State Funds (incl. Special/Bond):</strong> ${formatBillions(cat.fy2025_26_total_state_funds_billions)}</div>` : ''}
          </div>
          ${cat.notes ? `<p class="ca-tooltip-body" style="margin-top:0.35rem">${escapeHtml(cat.notes)}</p>` : ''}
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

    breakdownWrap.innerHTML = '';
    breakdownWrap.appendChild(svg);
  }

  function setBreakdownMode(next) {
    hideTooltip(tooltip);
    btn5.setAttribute('aria-pressed', String(next === 'five'));
    btn15.setAttribute('aria-pressed', String(next === 'detailed'));
    if (next === 'five') renderFiveAreas();
    else renderDetailedAgencies();
  }

  btn5.addEventListener('click', () => setBreakdownMode('five'));
  btn15.addEventListener('click', () => setBreakdownMode('detailed'));
  setBreakdownMode('five');

  // Interactive Visual Scale Comparison Box (Audited figures vs $351.7B State / $538.9B All-Funds)
  const scaleBox = document.createElement('div');
  scaleBox.className = 'ca-scale-box';

  const allFundsB = Number(latestBudget.total_all_funds_billions) || 538.9;
  const stateFundsB = Number(latestBudget.total_state_funds_billions) || 351.7;
  const gfB = Number(latestBudget.general_fund_billions) || 251.5;
  const mediCalB = Number(macro?.scale_benchmarks?.medi_cal_annual_all_funds_fy2026_27_billions) || 220;

  scaleBox.innerHTML = `
    <div class="ca-scale-heading">Scale Context: Audited Figures Next to California's Annual Budget</div>
    <p class="ca-scale-sub">
      Plotted on a shared <strong>$0 – ${formatBillions(allFundsB)}</strong> scale. Multi-year audit totals (18 months to 8 years) are clearly labeled so they are not confused with single-year budget appropriations.
    </p>
  `;

  const scaleRows = [
    {
      label: 'FY 26–27 All-Funds Budget (1 yr)',
      low: allFundsB,
      high: allFundsB,
      display: `$${allFundsB.toFixed(1)}B`,
      color: getColorVar('teal'),
      note: 'Total enacted FY 2026–27 State + Federal funds (100% reference baseline).',
    },
    {
      label: 'FY 26–27 State Funds (GF+Spec+Bond)',
      low: stateFundsB,
      high: stateFundsB,
      display: `$${stateFundsB.toFixed(1)}B`,
      color: getColorVar('cobalt'),
      note: `${((stateFundsB / allFundsB) * 100).toFixed(1)}% of All-Funds budget (excludes federal funds).`,
    },
    {
      label: 'FY 26–27 General Fund (1 yr)',
      low: gfB,
      high: gfB,
      display: `$${gfB.toFixed(1)}B`,
      color: getColorVar('cobalt'),
      note: `${((gfB / allFundsB) * 100).toFixed(1)}% of All-Funds budget; primary discretionary state operating fund.`,
    },
    {
      label: 'Medi-Cal All-Funds (1 yr)',
      low: mediCalB,
      high: mediCalB,
      display: `~$${mediCalB.toFixed(0)}B`,
      color: getColorVar('slate'),
      note: 'Single largest public program in California (federal + state funds combined).',
    },
    {
      label: 'EDD Pandemic UI Fraud (2020–21)',
      low: 20.0,
      high: 32.6,
      display: '$20.0B–$32.6B',
      color: getColorVar('amber'),
      note: `Estimated fraud out of ~$177B paid over 18 months (${(20 / allFundsB * 100).toFixed(1)}%–${(32.6 / allFundsB * 100).toFixed(1)}% of one year’s All-Funds budget; ~$5.9B recovered).`,
    },
    {
      label: 'Homelessness Unverified (5 yrs)',
      low: 24.0,
      high: 24.0,
      display: '$24.0B',
      color: getColorVar('slate'),
      note: '5-year statewide allocation FY 2018–23 ($4.8B/yr avg; State Auditor found Cal ICH lacked consistent outcome tracking).',
    },
    {
      label: 'Confirmed Non-EDD Fraud (2018–26)',
      low: 1.9,
      high: 2.07,
      display: '$1.90B–$2.07B',
      color: getColorVar('crimson'),
      note: '8-year total of prosecuted / adjudicated criminal fraud cases outside pandemic UI (~0.4% of one year’s All-Funds budget).',
    },
    {
      label: 'Statewide Lobbying (2 yrs, Legal)',
      low: 1.025,
      high: 1.025,
      display: '$1.025B',
      color: getColorVar('teal'),
      note: '2023–2024 legal lobbying across 3,500+ employers (~0.2% of one year’s All-Funds budget). Strictly legal political activity.',
    },
  ];

  const SW = 720;
  const sRowH = 27;
  const SM = { top: 6, right: 112, bottom: 20, left: 236 };
  const SH = SM.top + scaleRows.length * sRowH + SM.bottom;
  const sPlotW = SW - SM.left - SM.right;
  const sx = (b) => SM.left + (b / allFundsB) * sPlotW;

  const scaleSvg = svgEl('svg', {
    class: 'ca-chart-svg',
    viewBox: `0 0 ${SW} ${SH}`,
    role: 'img',
    'aria-label':
      `Proportional visual scale comparison placing audited fraud, unverified homelessness spending, and lobbying totals alongside California’s ${formatBillions(allFundsB)} All-Funds and ${formatBillions(stateFundsB)} State Funds annual budgets.`,
  });
  scaleSvg.appendChild(
    svgEl('title', {}, `Visual Scale Comparison Against California’s ${formatBillions(allFundsB)} Annual Budget`)
  );

  for (const t of [0, 100, 200, 300, 400, 500]) {
    const x = sx(t);
    scaleSvg.appendChild(
      svgEl('line', {
        x1: x.toFixed(1),
        y1: SM.top,
        x2: x.toFixed(1),
        y2: SH - SM.bottom,
        stroke: 'var(--rule, #dcd5c9)',
        'stroke-width': t === 0 ? 1.2 : 0.75,
        'stroke-dasharray': t === 0 ? null : '2 3',
      })
    );
    scaleSvg.appendChild(
      svgEl(
        'text',
        {
          x: x.toFixed(1),
          y: SH - 4,
          'text-anchor': 'middle',
          fill: 'var(--ink-muted, #4e5664)',
          'font-size': 9.5,
          class: 'ca-mono',
        },
        `$${t}B`
      )
    );
  }

  scaleRows.forEach((r, idx) => {
    const y = SM.top + idx * sRowH;
    const barY = y + 6;
    const barH = 14;
    const xLow = sx(r.low);
    const xHigh = sx(r.high);

    const g = svgEl('g', {
      class: 'ca-interactive',
      tabindex: '0',
      role: 'group',
      'aria-label': `${r.label}: ${r.display}. ${r.note}`,
    });

    g.appendChild(
      svgEl('rect', {
        class: 'ca-row-hit',
        x: 0,
        y: y + 1,
        width: SW,
        height: sRowH - 2,
        rx: 2,
      })
    );

    g.appendChild(
      svgEl(
        'text',
        {
          x: SM.left - 10,
          y: barY + 11,
          'text-anchor': 'end',
          fill: idx < 4 ? 'var(--ink-muted, #4e5664)' : 'var(--ink, #151921)',
          'font-size': 10.5,
          'font-weight': idx < 4 ? 500 : 600,
        },
        r.label
      )
    );

    // Solid low bar (min 3px so $1B remains clearly visible on $538.9B scale)
    g.appendChild(
      svgEl('rect', {
        x: SM.left,
        y: barY,
        width: Math.max(3, xLow - SM.left).toFixed(1),
        height: barH,
        rx: 1.5,
        fill: r.color,
        opacity: idx < 4 ? '0.45' : '0.9',
      })
    );

    // Range extension if high > low
    if (r.high > r.low) {
      g.appendChild(
        svgEl('rect', {
          x: xLow.toFixed(1),
          y: barY,
          width: Math.max(2, xHigh - xLow).toFixed(1),
          height: barH,
          fill: r.color,
          opacity: '0.32',
        })
      );
      g.appendChild(
        svgEl('line', {
          x1: xHigh.toFixed(1),
          y1: barY - 1,
          x2: xHigh.toFixed(1),
          y2: barY + barH + 1,
          stroke: r.color,
          'stroke-width': 2,
        })
      );
    }

    const labelX = Math.max(xHigh, SM.left + 4) + 7;
    g.appendChild(
      svgEl(
        'text',
        {
          x: labelX.toFixed(1),
          y: barY + 11,
          'text-anchor': 'start',
          fill: idx < 4 ? 'var(--ink-muted, #4e5664)' : r.color,
          'font-size': 10.5,
          'font-weight': 700,
          class: 'ca-mono',
        },
        r.display
      )
    );

    const showTip = (e, useElem) => {
      const pctOfAll = ((r.low / allFundsB) * 100).toFixed(1);
      tooltip.style.setProperty('--tooltip-accent', r.color);
      tooltip.innerHTML = `
        <div class="ca-tooltip-kicker">Relative Budget Scale</div>
        <div class="ca-tooltip-title">${escapeHtml(r.label)}</div>
        <div class="ca-tooltip-value">${escapeHtml(r.display)} (${pctOfAll}% of 1-yr All-Funds)</div>
        <p class="ca-tooltip-body">${escapeHtml(r.note)}</p>
      `;
      if (useElem) positionTooltipForElement(tooltip, shell, g);
      else positionTooltip(tooltip, shell, e.clientX, e.clientY);
    };

    g.addEventListener('pointerenter', (e) => showTip(e, false));
    g.addEventListener('pointermove', (e) => positionTooltip(tooltip, shell, e.clientX, e.clientY));
    g.addEventListener('pointerleave', () => hideTooltip(tooltip));
    g.addEventListener('focus', (e) => showTip(e, true));
    g.addEventListener('blur', () => hideTooltip(tooltip));

    scaleSvg.appendChild(g);
  });

  const scaleWrap = document.createElement('div');
  scaleWrap.className = 'ca-chart-svg-wrap';
  scaleWrap.appendChild(scaleSvg);
  scaleBox.appendChild(scaleWrap);

  // Macro benchmarks strip
  const gdp25 = macro?.gdp_2025_trillions ?? 4.5;
  const pop26 = macro?.population?.july_2026 ?? 39234686;
  const perCap = macro?.per_capita_and_gdp_ratios?.fy2026_27_enacted;
  const macroStrip = document.createElement('div');
  macroStrip.className = 'ca-macro-strip';
  macroStrip.innerHTML = `
    <span>GDP (2025): <strong>$${Number(gdp25).toFixed(2)}T</strong> (#${escapeHtml(macro?.global_economy_rank ?? 4)} globally)</span>
    <span>Population (Jul 2026): <strong>${(Number(pop26) / 1e6).toFixed(2)}M</strong></span>
    <span>FY 26–27 All-Funds / Capita: <strong>$${Number(perCap?.all_funds_incl_federal_per_capita_dollars ?? 13735).toLocaleString('en-US')}</strong></span>
    <span>All-Funds Share of GDP: <strong>${Number(perCap?.all_funds_pct_of_2025_gdp ?? 11.98).toFixed(1)}%</strong></span>
  `;
  scaleBox.appendChild(macroStrip);

  shell.appendChild(scaleBox);
}
