/**
 * Accessible Sortable, Filterable & Responsive Master Audit Ledger
 * Strictly follows Modern Web Guidance:
 * - Semantic <table> inside tabindex="0" role="region" aria-labelledby="ledger-caption"
 * - <th scope="col"> with <button type="button" commandfor="..." command="--sort" aria-description="Sortable">
 * - aria-sort="ascending"|"descending" ONLY on the active <th>
 * - Intl.Collator + numeric data-value comparison
 * - In-place <tr> DOM reordering (moveBefore / appendChild) — never rebuilding innerHTML on sort
 * - Live role="status" announcement + RFC-4180 CSV download
 */
import { escapeHtml, formatRangeShort, formatUsdCompact } from './caseDialog.js';

const collator = new Intl.Collator(undefined, { numeric: true, sensitivity: 'base' });

function csvCell(val) {
  const str = val === null || val === undefined ? '' : String(val);
  if (/[",\n\r]/.test(str)) {
    return `"${str.replaceAll('"', '""')}"`;
  }
  return str;
}

export function renderMasterLedger(container, cases, taxonomyMap, { onSelectCase } = {}) {
  const domains = [...new Set(cases.map((c) => c.domain))].sort(collator.compare);
  const taxOptions = [...taxonomyMap.values()].filter((t) =>
    cases.some((c) => c.taxonomy_id === t.id)
  );
  const eraOrder = ['2018–2026', '2010–2017', '2000–2009'];

  const initialSorted = [...cases].sort((a, b) => (b.amount_high_usd || 0) - (a.amount_high_usd || 0));

  container.innerHTML = `
    <div id="ledger-selection" hidden></div>
    <div class="filter-bar">
      <div class="filter-field">
        <label for="ledger-era-filter">Period</label>
        <select id="ledger-era-filter">
          <option value="all">All periods</option>
          ${eraOrder.map((era) => {
            const cnt = cases.filter((c) => c.era === era).length;
            return `<option value="${escapeHtml(era)}">${escapeHtml(era)} (${cnt})</option>`;
          }).join('')}
        </select>
      </div>
      <div class="filter-field">
        <label for="ledger-domain-filter">Domain</label>
        <select id="ledger-domain-filter">
          <option value="all">All Domains (${cases.length})</option>
          ${domains.map((d) => `<option value="${escapeHtml(d)}">${escapeHtml(d)}</option>`).join('')}
        </select>
      </div>
      <div class="filter-field">
        <label for="ledger-taxonomy-filter">Evidence category</label>
        <select id="ledger-taxonomy-filter">
          <option value="all">All Categories</option>
          ${taxOptions.map((t) => `<option value="${escapeHtml(t.id)}">${escapeHtml(t.label)}</option>`).join('')}
        </select>
      </div>
      <div class="filter-field filter-field-grow">
        <label for="ledger-search-input">Search ledger</label>
        <input type="search" id="ledger-search-input" placeholder="Filter by title, agency, domain, era, or timeframe…">
      </div>
      <div class="filter-check">
        <input type="checkbox" id="ledger-exclude-subsets">
        <label for="ledger-exclude-subsets">Exclude subsets</label>
      </div>
      <button type="button" class="btn-secondary" id="ledger-reset">Reset</button>
      <button type="button" id="ledger-csv-btn" class="btn-primary">Download CSV</button>
    </div>

    <div class="ledger-toolbar">
      <p id="ledger-visible-count" class="mono-meta"></p>
      <p class="mono-meta ledger-sort-hint">Select a column heading to sort</p>
      <label class="ledger-sort-menu">Sort by <select id="ledger-sort"></select></label>
    </div>

    <div id="ledger-live-status" class="sr-only" role="status"></div>

    <div class="table-wrapper" tabindex="0" role="region" aria-labelledby="ledger-caption">
      <table id="master-ledger-table" class="ledger-table">
        <caption class="sr-only" id="ledger-caption">Master Ledger of ${cases.length} Audited California Public Spending Cases (2000–2026)</caption>
        <thead>
          <tr>
            <th scope="col" data-type="text">
              <button type="button" commandfor="master-ledger-table" command="--sort" aria-description="Sortable">
                <span>Case / Program</span>
                <span class="sort-icon" aria-hidden="true"></span>
              </button>
            </th>
            <th scope="col" data-type="text">
              <button type="button" commandfor="master-ledger-table" command="--sort" aria-description="Sortable">
                <span>Category</span>
                <span class="sort-icon" aria-hidden="true"></span>
              </button>
            </th>
            <th scope="col" data-type="text">
              <button type="button" commandfor="master-ledger-table" command="--sort" aria-description="Sortable">
                <span>Domain</span>
                <span class="sort-icon" aria-hidden="true"></span>
              </button>
            </th>
            <th scope="col" data-type="text">
              <button type="button" commandfor="master-ledger-table" command="--sort" aria-description="Sortable">
                <span>Primary Agency</span>
                <span class="sort-icon" aria-hidden="true"></span>
              </button>
            </th>
            <th scope="col" data-type="number" aria-sort="descending">
              <button type="button" commandfor="master-ledger-table" command="--sort" aria-description="Sortable">
                <span>Amount Range</span>
                <span class="sort-icon" aria-hidden="true"></span>
              </button>
            </th>
            <th scope="col" data-type="number">
              <button type="button" commandfor="master-ledger-table" command="--sort" aria-description="Sortable">
                <span>Recovered</span>
                <span class="sort-icon" aria-hidden="true"></span>
              </button>
            </th>
            <th scope="col" data-type="text">
              <button type="button" commandfor="master-ledger-table" command="--sort" aria-description="Sortable">
                <span>Timeframe</span>
                <span class="sort-icon" aria-hidden="true"></span>
              </button>
            </th>
            <th scope="col">Dossier</th>
          </tr>
        </thead>
        <tbody>
          ${initialSorted.map((c) => {
            const tax = taxonomyMap.get(c.taxonomy_id);
            const toneClass = tax ? `tone-${tax.color_key}` : 'tone-slate';
            const rangeText = formatRangeShort(c.amount_low_usd, c.amount_high_usd);
            const recoveredVal = c.recovered_usd != null ? c.recovered_usd : -1;
            const recoveredText = c.recovered_usd != null ? formatUsdCompact(c.recovered_usd) : '—';
            const searchBlob = `${c.title} ${c.short_title} ${c.agency} ${c.domain} ${c.era || ''} ${tax?.label || ''} ${c.timeframe} ${c.amount_display}`.toLowerCase();
            return `
              <tr
                data-case-id="${escapeHtml(c.id)}"
                data-era="${escapeHtml(c.era || '')}"
                data-domain="${escapeHtml(c.domain)}"
                data-taxonomy="${escapeHtml(c.taxonomy_id)}"
                data-subset="${c.is_subset ? 'true' : 'false'}"
                data-search="${escapeHtml(searchBlob)}"
              >
                <th scope="row" data-value="${escapeHtml(c.short_title)}">
                  <span class="ledger-case-title">${escapeHtml(c.short_title)}</span>
                  ${c.era ? `<span class="badge badge-era mono ledger-era-pill">${escapeHtml(c.era)}</span>` : ''}
                  ${c.is_subset ? '<span class="ledger-subset-note">Included in another case</span>' : ''}
                  ${c.private_insurer_excluded ? '<span class="ledger-subset-note">Excludes $1.6B private-insurer EKRA</span>' : ''}
                </th>
                <td data-value="${escapeHtml(tax?.label || c.severity_label)}">
                  <span class="badge ${toneClass}"><span class="badge-dot" aria-hidden="true"></span>${escapeHtml(tax?.short_label || c.severity_label)}</span>
                </td>
                <td data-value="${escapeHtml(c.domain)}">${escapeHtml(c.domain)}</td>
                <td data-value="${escapeHtml(c.agency)}">${escapeHtml(c.agency)}</td>
                <td class="ledger-amount-cell" data-value="${Number(c.amount_high_usd ?? c.amount_low_usd ?? 0)}" title="${escapeHtml(c.amount_display)}">${escapeHtml(rangeText)}</td>
                <td data-value="${recoveredVal}">${escapeHtml(recoveredText)}</td>
                <td data-value="${escapeHtml(c.timeframe)}">${escapeHtml(c.timeframe)}</td>
                <td>
                  <button type="button" class="btn-link-chip" data-inspect-case="${escapeHtml(c.id)}">Inspect</button>
                </td>
              </tr>
            `;
          }).join('')}
        </tbody>
      </table>
    </div>
  `;

  const table = container.querySelector('#master-ledger-table');
  const tbody = table.tBodies[0];
  const eraSel = container.querySelector('#ledger-era-filter');
  const domainSel = container.querySelector('#ledger-domain-filter');
  const taxSel = container.querySelector('#ledger-taxonomy-filter');
  const searchInput = container.querySelector('#ledger-search-input');
  const excludeSubsetsCb = container.querySelector('#ledger-exclude-subsets');
  const csvBtn = container.querySelector('#ledger-csv-btn');
  const countEl = container.querySelector('#ledger-visible-count');
  const liveStatusEl = container.querySelector('#ledger-live-status');
  const casesById = new Map(cases.map((c) => [c.id, c]));

  function reorderRows(orderedRows) {
    for (const row of orderedRows) {
      if (typeof tbody.moveBefore === 'function') {
        tbody.moveBefore(row, null);
      } else {
        tbody.appendChild(row);
      }
    }
  }

  const sortMenu = container.querySelector('#ledger-sort');
  const sortButtons = [...table.tHead.querySelectorAll('button')];
  sortButtons.forEach((button, index) => {
    const label = button.textContent.trim();
    sortMenu.add(new Option(label + ' ↑', index + '-ascending'));
    sortMenu.add(new Option(label + ' ↓', index + '-descending'));
  });
  sortMenu.value = '4-descending';
  sortMenu.addEventListener('change', () => {
    const [index, direction] = sortMenu.value.split('-');
    sortBy(sortButtons[index], direction);
  });

  function sortBy(button, requestedDirection) {
    const th = button.closest('th');
    if (!th) return;
    const current = th.getAttribute('aria-sort');
    const direction = requestedDirection || (current === 'ascending' ? 'descending' : 'ascending');
    sortMenu.value = th.cellIndex + '-' + direction;

    for (const header of table.tHead.rows[0].cells) {
      header.removeAttribute('aria-sort');
    }
    th.setAttribute('aria-sort', direction);

    const colIndex = th.cellIndex;
    const type = th.dataset.type || 'text';
    const factor = direction === 'ascending' ? 1 : -1;

    const allRows = [...tbody.rows];
    const readVal = (row) => {
      const cell = row.cells[colIndex];
      return cell.dataset.value ?? cell.textContent.trim();
    };

    allRows.sort((a, b) => {
      const va = readVal(a);
      const vb = readVal(b);
      if (type === 'number') {
        return factor * (Number(va) - Number(vb));
      }
      return factor * collator.compare(va, vb);
    });

    reorderRows(allRows);
    const visibleCount = allRows.filter((r) => !r.hidden).length;
    liveStatusEl.textContent = `Sorted by ${button.textContent.trim()}, ${direction}, ${visibleCount} visible rows`;
  }

  // Invoker command listener + fallback when commandForElement is not supported
  table.addEventListener('command', (event) => {
    if (event.command === '--sort' && event.source) {
      sortBy(event.source);
    }
  });

  if (!('commandForElement' in HTMLButtonElement.prototype)) {
    for (const button of table.tHead.querySelectorAll('button[command="--sort"]')) {
      button.addEventListener('click', () => sortBy(button));
    }
  }

  let selection = null;
  function showResults(ids) {
    selection = ids ? new Set(ids) : null;
    const note = container.querySelector('#ledger-selection');
    note.hidden = !selection;
    note.textContent = selection ? `Limited to ${selection.size} results from Case explorer. Reset to see all cases.` : '';
    eraSel.value = domainSel.value = taxSel.value = 'all';
    searchInput.value = '';
    excludeSubsetsCb.checked = false;
    applyFilters();
  }
  container.querySelector('#ledger-reset').addEventListener('click', () => showResults());

  function applyFilters() {
    const era = eraSel?.value || 'all';
    const domain = domainSel.value;
    const tax = taxSel.value;
    const q = searchInput.value.trim().toLowerCase();
    const excludeSubsets = excludeSubsetsCb.checked;

    let visible = 0;
    for (const row of tbody.rows) {
      let show = !selection || selection.has(row.dataset.caseId);
      if (era !== 'all' && row.dataset.era !== era) show = false;
      if (domain !== 'all' && row.dataset.domain !== domain) show = false;
      if (tax !== 'all' && row.dataset.taxonomy !== tax) show = false;
      if (excludeSubsets && row.dataset.subset === 'true') show = false;
      if (q && !row.dataset.search.includes(q)) show = false;
      row.hidden = !show;
      if (show) visible += 1;
    }

    table.parentElement.scrollTop = 0;
    csvBtn.disabled = !visible;
    countEl.textContent = `Showing ${visible} of ${cases.length} audited cases${era !== 'all' ? ` · Era ${era}` : ''}`;
  }

  eraSel?.addEventListener('change', applyFilters);
  domainSel.addEventListener('change', applyFilters);
  taxSel.addEventListener('change', applyFilters);
  searchInput.addEventListener('input', applyFilters);
  excludeSubsetsCb.addEventListener('change', applyFilters);

  tbody.addEventListener('click', (e) => {
    const btn = e.target.closest('[data-inspect-case]');
    if (!btn) return;
    const item = casesById.get(btn.dataset.inspectCase);
    if (item && onSelectCase) onSelectCase(item);
  });

  csvBtn.addEventListener('click', () => {
    const visibleIds = [...tbody.rows].filter((r) => !r.hidden).map((r) => r.dataset.caseId);
    const headers = [
      'ID',
      'Title',
      'Era',
      'Evidentiary Category',
      'Domain',
      'Agency',
      'Amount Low (USD)',
      'Amount High (USD)',
      'Amount Display',
      'Original Estimate (USD)',
      'Recovered (USD)',
      'Timeframe',
      'Region',
      'Is Subset',
      'Private Insurer Excluded',
      'Overlap Note',
      'Primary Source URLs',
    ];
    const lines = [headers.map(csvCell).join(',')];
    for (const id of visibleIds) {
      const c = casesById.get(id);
      if (!c) continue;
      const tax = taxonomyMap.get(c.taxonomy_id);
      const urls = (c.sources || []).map((s) => s.url).join(' | ');
      lines.push([
        c.id,
        c.title,
        c.era || '',
        tax?.label || c.severity_label,
        c.domain,
        c.agency,
        c.amount_low_usd ?? '',
        c.amount_high_usd ?? '',
        c.amount_display,
        c.original_estimate_usd ?? '',
        c.recovered_usd ?? '',
        c.timeframe,
        c.region,
        c.is_subset ? 'Yes' : 'No',
        c.private_insurer_excluded ? 'Yes' : 'No',
        c.overlap_note || '',
        urls,
      ].map(csvCell).join(','));
    }

    const blob = new Blob(['\uFEFF' + lines.join('\r\n')], { type: 'text/csv;charset=utf-8;' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'california-public-spending-audit-ledger.csv';
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
    liveStatusEl.textContent = `Downloaded CSV with ${visibleIds.length} audited cases`;
  });

  applyFilters();
  return showResults;
}
