import { escapeHtml } from './caseDialog.js';
import { formatBillions } from '../charts/helpers.js';

export function renderOverview({ meta, counts, taxonomy }, filterCases) {
  const { total_cases, regions, unique_sources } = meta.stats;
  const scope = [
    ['cases', total_cases, 'audit cases', 'M3 5h7l2 3h9v12H3z M3 11h18'],
    [
      'regions',
      regions,
      'regions',
      'M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 1 1 16 0 M15 10a3 3 0 1 1-6 0 3 3 0 1 1 6 0',
    ],
    ['oversight', unique_sources, 'sources', 'M5 2h9l5 5v15H5z M14 2v6h5 M9 12h6 M9 16h6'],
  ];
  document.querySelector('#audit-scope').innerHTML = scope
    .map(
      ([route, number, label, path]) =>
        `<a href="/${route}" data-route="${route}">
      <svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" aria-hidden="true"><path d="${path}"/></svg>
      <strong>${Number(number).toLocaleString('en-US')}</strong> ${label}
    </a>`,
    )
    .join('');

  document.querySelector('#audit-scope [data-route="cases"]').addEventListener('click', (event) => {
    if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    filterCases('all');
  });

  const rows = taxonomy
    .map((t) => ({ ...t, count: counts.by_taxonomy[t.id] || 0 }))
    .sort((a, b) => b.count - a.count);
  const units = document.querySelector('#units');
  const bars = document.querySelector('#case-bars');
  function drawBars() {
    bars.innerHTML = rows
      .map(({ count, short_label, color_key, id }) => {
        const percent = units.value === 'percent';
        const label = id === 'legal_political' ? 'Legal political flows' : short_label;
        const value = percent ? ((100 * count) / total_cases).toFixed(1) + '%' : count;
        const width = (100 * count) / (percent ? total_cases : rows[0].count || 1);
        return `<button type="button" class="category-row tone-${escapeHtml(color_key)}" data-category="${escapeHtml(id)}">
        <span>${escapeHtml(label)}</span>
        <span class="track"><span style="width:${width}%"></span></span>
        <strong>${value}</strong>
      </button>`;
      })
      .join('');
  }
  drawBars();
  units.addEventListener('change', drawBars);
  bars.addEventListener('click', (event) => {
    const row = event.target.closest('[data-category]');
    if (row) filterCases(row.dataset.category);
  });
  document.querySelector('#all-cases').addEventListener('click', () => filterCases('all'));
}

export function renderBudgetTrend(series) {
  const fund = document.querySelector('#fund');
  const trend = document.querySelector('#budget-trend');
  const last = series.length - 1;
  trend.innerHTML = `
    <div class="budget-readout"><strong></strong><span></span></div>
    <div class="plot">
      <div class="axis"></div>
      <svg aria-hidden="true" viewBox="0 0 100 100" preserveAspectRatio="none">
        <defs><linearGradient id="budget-fill" x2="0" y2="1">
          <stop stop-color="currentColor" stop-opacity=".32"/>
          <stop offset="1" stop-color="currentColor" stop-opacity=".025"/>
        </linearGradient></defs>
        <path fill="url(#budget-fill)"/>
        <path stroke="currentColor" stroke-width="3" stroke-linejoin="round" vector-effect="non-scaling-stroke" fill="none"/>
      </svg>
      <div class="cursor"></div>
      <input type="range" min="0" max="${last}" value="${last}" aria-label="Budget by fiscal year">
      <div class="years">${series
        .map(({ start_year }, i) =>
          i === last || (i % 5 === 0 && last - i >= 4)
            ? `<span style="left:${(100 * i) / last}%">${start_year}</span>`
            : '',
        )
        .join('')}</div>
    </div>`;
  const slider = trend.querySelector('input');
  const plot = trend.querySelector('.plot');
  const paths = plot.querySelectorAll('path');
  let ceiling;
  const x = (i) => (100 * i) / last;
  const y = (i) => 100 - (100 * series[i][fund.value]) / ceiling;
  function show(i) {
    const year = series[i];
    const amount = formatBillions(year[fund.value]);
    const label = 'FY ' + year.fiscal_year.replace('-', '–');
    trend.querySelector('strong').textContent = amount;
    trend.querySelector('.budget-readout span').textContent = label;
    plot.style.setProperty('--x', x(i) + '%');
    plot.style.setProperty('--y', y(i) + '%');
    slider.setAttribute('aria-valuetext', label + ', ' + amount);
    slider.value = i;
  }
  function draw() {
    ceiling = Math.ceil(Math.max(...series.map((row) => row[fund.value])) / 150) * 150;
    plot.querySelector('.axis').innerHTML = [3, 2, 1, 0]
      .map((n) => `<span>${n ? '$' + (n * ceiling) / 3 + 'B' : '$0'}</span>`)
      .join('');
    const line = 'M' + series.map((_, i) => x(i) + ',' + y(i)).join(' L');
    paths[0].setAttribute('d', line + ' V100 H0 Z');
    paths[1].setAttribute('d', line);
    show(slider.valueAsNumber);
  }
  slider.addEventListener('input', () => show(slider.valueAsNumber));
  slider.addEventListener('pointermove', (event) => {
    if (event.pointerType !== 'mouse') return;
    const rect = plot.getBoundingClientRect();
    show(Math.round(last * Math.max(0, Math.min(1, (event.clientX - rect.left) / rect.width))));
  });
  slider.addEventListener('pointerleave', () => {
    if (!slider.matches(':focus')) show(last);
  });
  fund.disabled = false;
  fund.addEventListener('change', draw);
  draw();
}
