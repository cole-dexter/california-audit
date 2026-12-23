/**
 * Follow-the-Entity Cross-Audit Directory (36 Recurring Entities)
 */
import { escapeHtml } from './caseDialog.js';

const TYPE_TONES = {
  'Public Agency': 'tone-cobalt',
  'Private Contractor': 'tone-ochre',
  'Interest Group & Utility': 'tone-teal',
  'Corruption / Fraud Defendant': 'tone-crimson',
};

const TYPE_ORDER = [
  'All',
  'Public Agency',
  'Private Contractor',
  'Interest Group & Utility',
  'Corruption / Fraud Defendant',
];

export function renderEntityDirectory(container, entities, { onSelectEntity } = {}) {
  let activeType = 'All';
  let searchQuery = '';
  let showAllEntities = false;
  const DEFAULT_LIMIT = 15;

  const counts = new Map([['All', entities.length]]);
  for (const ent of entities) {
    counts.set(ent.type, (counts.get(ent.type) || 0) + 1);
  }

  container.innerHTML = `
    <div class="filter-bar">
      <div class="filter-field filter-field-grow">
        <label for="entity-search-input">Search entities, contracts, or roles</label>
        <input type="search" id="entity-search-input" placeholder="e.g., Deloitte, Accenture, PG&amp;E, WSPA, Dragados, EDD, SEIU…">
      </div>
      <div class="pill-row" role="group" aria-label="Filter entities by type" id="entity-type-pills" style="margin-bottom:0">
        ${TYPE_ORDER.map((t) => `
          <button type="button" class="pill-btn ${t === 'All' ? 'is-active' : ''}" data-entity-type="${escapeHtml(t)}" aria-pressed="${t === 'All' ? 'true' : 'false'}">
            ${escapeHtml(t)} (${counts.get(t) || 0})
          </button>
        `).join('')}
      </div>
    </div>
    <p class="mono-meta" id="entity-count-status" role="status" style="margin-bottom:0.85rem"></p>
    <div class="entity-grid" id="entity-cards-container"></div>
    <div class="disclosure-footer" id="entity-disclosure"></div>
  `;

  const searchInput = container.querySelector('#entity-search-input');
  const pillsEl = container.querySelector('#entity-type-pills');
  const statusEl = container.querySelector('#entity-count-status');
  const gridEl = container.querySelector('#entity-cards-container');
  const disclosureEl = container.querySelector('#entity-disclosure');

  function update() {
    const q = searchQuery.trim().toLowerCase();
    const filtered = entities.filter((ent) => {
      if (activeType !== 'All' && ent.type !== activeType) return false;
      if (!q) return true;
      const hay = `${ent.name} ${ent.type} ${ent.role} ${ent.exposure_spend_note} ${ent.political_activity_note || ''}`.toLowerCase();
      return hay.includes(q);
    });

    const needsToggle = filtered.length > DEFAULT_LIMIT;
    const visible = needsToggle && !showAllEntities ? filtered.slice(0, DEFAULT_LIMIT) : filtered;

    statusEl.textContent = needsToggle && !showAllEntities
      ? `Showing ${visible.length} of ${filtered.length} matching entities (${entities.length} total tracked)`
      : `Showing ${filtered.length} of ${entities.length} tracked entities`;

    if (filtered.length === 0) {
      gridEl.innerHTML = `<p class="mono-meta">No entities match "${escapeHtml(searchQuery)}".</p>`;
      disclosureEl.innerHTML = '';
      disclosureEl.hidden = true;
      return;
    }

    gridEl.innerHTML = visible.map((ent) => {
      const tone = TYPE_TONES[ent.type] || 'tone-slate';
      const caseCount = (ent.case_ids || []).length;
      const corrCount = (ent.corruption_ids || []).length;
      const linkSummary = [
        caseCount > 0 ? `${caseCount} audit ${caseCount === 1 ? 'case' : 'cases'}` : '',
        corrCount > 0 ? `${corrCount} legal ${corrCount === 1 ? 'case' : 'cases'}` : '',
      ].filter(Boolean).join(' · ') || 'Cross-referenced profile';

      return `
        <article class="entity-card">
          <div>
            <span class="badge ${tone}"><span class="badge-dot" aria-hidden="true"></span>${escapeHtml(ent.type)}</span>
            <h3 class="entity-card-name">${escapeHtml(ent.name)}</h3>
            <p class="entity-card-role">${escapeHtml(ent.role)}</p>
          </div>
          <p class="entity-card-note">${escapeHtml(ent.exposure_spend_note)}</p>
          <div class="entity-card-footer">
            <span class="mono-meta">${escapeHtml(linkSummary)}</span>
            <button type="button" class="btn-link-chip" data-entity-id="${escapeHtml(ent.id)}">Cross-Audit Profile →</button>
          </div>
        </article>
      `;
    }).join('');

    if (needsToggle) {
      disclosureEl.hidden = false;
      disclosureEl.innerHTML = `
        <button
          type="button"
          id="entities-show-all-btn"
          class="btn-disclosure"
          aria-expanded="${showAllEntities ? 'true' : 'false'}"
          aria-controls="entity-cards-container"
        >
          ${showAllEntities
            ? `Show fewer entities (top ${DEFAULT_LIMIT} of ${filtered.length})`
            : `Show all ${filtered.length} matching entities`}
        </button>
      `;
    } else {
      disclosureEl.innerHTML = '';
      disclosureEl.hidden = true;
    }
  }

  pillsEl.addEventListener('click', (e) => {
    const btn = e.target.closest('[data-entity-type]');
    if (!btn) return;
    activeType = btn.dataset.entityType;
    showAllEntities = false;
    for (const b of pillsEl.querySelectorAll('[data-entity-type]')) {
      const active = b === btn;
      b.classList.toggle('is-active', active);
      b.setAttribute('aria-pressed', String(active));
    }
    update();
  });

  searchInput.addEventListener('input', () => {
    searchQuery = searchInput.value;
    showAllEntities = false;
    update();
  });

  disclosureEl.addEventListener('click', (e) => {
    if (!e.target.closest('#entities-show-all-btn')) return;
    showAllEntities = !showAllEntities;
    update();
  });

  gridEl.addEventListener('click', (e) => {
    const btn = e.target.closest('[data-entity-id]');
    if (!btn) return;
    const found = entities.find((item) => item.id === btn.dataset.entityId);
    if (found && onSelectEntity) onSelectEntity(found);
  });

  update();
}
