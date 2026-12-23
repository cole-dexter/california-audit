/**
 * Regional & County Audit Explorer (8 California Regions)
 * Pairs the interactive regional California SVG map with a live Regional Dossier Panel.
 */
import { renderCaliforniaMap } from '../charts/californiaMap.js';
import { escapeHtml, formatRangeShort } from './caseDialog.js';

const ENTITY_ALIAS_PATTERNS = [
  { pattern: /\blahoma|\blahsa\b|homeless services authority/i, entityId: 'ent-lahsa' },
  { pattern: /\bla metro\b|metropolitan transportation authority/i, entityId: 'ent-la-metro' },
  { pattern: /\btutor perini\b/i, entityId: 'ent-tutor-perini' },
  { pattern: /\bdragados\b|\bflatiron\b/i, entityId: 'ent-dragados-flatiron' },
  { pattern: /southern california edison|\bsce\b|\bbig-3 ious\b|\bpg&e\b/i, entityId: 'ent-pge-ious' },
  { pattern: /human rights commission|\bdream keeper\b|\bhsh\b/i, entityId: 'ent-sf-hrc' },
  { pattern: /\binfosys\b/i, entityId: 'ent-infosys' },
  { pattern: /\brecology\b|mohammed nuru/i, entityId: 'ent-recology-nuru' },
  { pattern: /\bsheng thao\b|california waste solutions|\bduong\b/i, entityId: 'ent-thao-duong' },
  { pattern: /\bcaloptima\b/i, entityId: 'ent-caloptima' },
  { pattern: /\bandrew do\b|viet america society/i, entityId: 'ent-andrew-do' },
  { pattern: /\bsandag\b/i, entityId: 'ent-sandag' },
  { pattern: /\bdeloitte\b/i, entityId: 'ent-deloitte' },
  { pattern: /\bhntb\b|\bwsp\b|\bkpmg\b/i, entityId: 'ent-wsp-kpmg' },
  { pattern: /fi\$cal|\bfiscal\b|state controller/i, entityId: 'ent-fiscal-sco' },
  { pattern: /\bedd\b/i, entityId: 'ent-edd' },
  { pattern: /\bdana williamson\b|sean mccluskie|greg campbell/i, entityId: 'ent-williamson' },
  { pattern: /\bchsra\b|high-speed rail authority/i, entityId: 'ent-chsra' },
  { pattern: /department of water resources|\bdwr\b/i, entityId: 'ent-dwr-caloes' },
  { pattern: /\baccenture\b/i, entityId: 'ent-accenture' },
  { pattern: /\bmckinsey\b/i, entityId: 'ent-mckinsey' },
  { pattern: /\bcentene\b/i, entityId: 'ent-centene' },
  { pattern: /\bkaiser\b/i, entityId: 'ent-kaiser' },
  { pattern: /\bmolina\b/i, entityId: 'ent-molina' },
  { pattern: /\bhuizar\b|raymond.*chan/i, entityId: 'ent-huizar-chan' },
  { pattern: /\bsoofer\b|abundant blessings|cody holmes|shangri-la/i, entityId: 'ent-soofer-holmes' },
];

function safeExternalUrl(url) {
  return typeof url === 'string' && /^https?:\/\//i.test(url) ? url : null;
}

function getCorruptionTone(statusBucket) {
  if (statusBucket === 'Pending Indictment') return 'tone-amber';
  if (statusBucket === 'FPPC Civil Fine') return 'tone-ochre';
  return 'tone-crimson';
}

function matchDirectoryEntity(label, entities, entitiesById) {
  if (!label || !Array.isArray(entities) || entities.length === 0) return null;
  const normalized = label.trim().toLowerCase();

  // 1. Direct match against entity ID or full name
  for (const ent of entities) {
    const entName = (ent.name || '').trim().toLowerCase();
    const entId = (ent.id || '').trim().toLowerCase();
    if (entName === normalized || entId === normalized) return ent;
    if (entName.length >= 8 && (normalized.includes(entName) || entName.includes(normalized))) {
      return ent;
    }
  }

  // 2. High-precision alias patterns (avoids false positives on generic county/city names)
  for (const rule of ENTITY_ALIAS_PATTERNS) {
    if (rule.pattern.test(label)) {
      const found = entitiesById.get(rule.entityId);
      if (found) return found;
    }
  }

  return null;
}

export function initRegionalExplorer(container, dataset, callbacks = {}) {
  if (!container) return { selectRegion() {}, getSelectedRegionId: () => null };

  const regions = Array.isArray(dataset?.regions) ? dataset.regions : [];
  if (regions.length === 0) {
    container.innerHTML = '<p class="mono-meta">Regional audit profiles are not available in this dataset.</p>';
    return { selectRegion() {}, getSelectedRegionId: () => null };
  }

  const taxonomyMap = callbacks.taxonomyMap
    || new Map((dataset.taxonomy || []).map((t) => [t.id, t]));
  const casesById = callbacks.casesById
    || new Map((dataset.cases || []).map((c) => [c.id, c]));
  const corruptionById = callbacks.corruptionById
    || new Map((dataset.politics?.corruption_cases || []).map((c) => [c.id, c]));
  const entities = Array.isArray(dataset.entity_directory) ? dataset.entity_directory : [];
  const entitiesById = callbacks.entitiesById
    || new Map(entities.map((e) => [e.id, e]));
  const regionsById = new Map(regions.map((r) => [r.id, r]));

  let selectedRegionId = regionsById.has('los-angeles') ? 'los-angeles' : regions[0].id;

  container.innerHTML = `
    <div class="regional-layout">
      <div class="regional-map-panel viz-frame">
        <div class="viz-frame-header regional-map-header">
          <div>
            <h3 class="viz-title">Select a California Region (${regions.length} Audited Regions)</h3>
            <p class="viz-subtitle">Choose a region pill or click directly on the California audit map to inspect local budgets, linked cases, and verified county findings.</p>
          </div>
        </div>
        <div class="pill-row regional-pills" role="group" aria-label="Select California region" id="regional-pills">
          ${regions.map((r) => {
            const active = r.id === selectedRegionId;
            const totalLinked = (r.case_count ?? r.linked_case_ids?.length ?? 0)
              + (r.corruption_count ?? r.linked_corruption_ids?.length ?? 0);
            return `
              <button
                type="button"
                class="pill-btn regional-pill-btn ${active ? 'is-active' : ''}"
                data-region-id="${escapeHtml(r.id)}"
                aria-pressed="${active ? 'true' : 'false'}"
              >
                ${escapeHtml(r.short_name || r.name)}
                <span class="mono regional-pill-count">(${totalLinked})</span>
              </button>
            `;
          }).join('')}
        </div>
        <div id="regional-map-stage" class="chart-stage regional-map-stage"></div>
      </div>

      <aside
        class="regional-dossier-panel editorial-panel"
        id="regional-dossier-panel"
        aria-label="Selected Region Audit Dossier"
        aria-live="polite"
      ></aside>
    </div>
  `;

  const pillsEl = container.querySelector('#regional-pills');
  const mapStageEl = container.querySelector('#regional-map-stage');
  const dossierEl = container.querySelector('#regional-dossier-panel');

  function syncPills() {
    for (const btn of pillsEl.querySelectorAll('[data-region-id]')) {
      const active = btn.dataset.regionId === selectedRegionId;
      btn.classList.toggle('is-active', active);
      btn.setAttribute('aria-pressed', String(active));
    }
  }

  function renderMap() {
    renderCaliforniaMap(mapStageEl, regions, taxonomyMap, {
      selectedRegionId,
      onSelectRegion(regionOrId) {
        const nextId = typeof regionOrId === 'string' ? regionOrId : regionOrId?.id;
        if (nextId && regionsById.has(nextId)) {
          selectRegion(nextId);
        }
      },
    });
  }

  function renderDossier(region) {
    if (!region) return;
    const tax = taxonomyMap.get(region.top_taxonomy_id);
    const toneClass = tax ? `tone-${tax.color_key}` : 'tone-slate';

    const linkedCases = (region.linked_case_ids || [])
      .map((id) => casesById.get(id))
      .filter(Boolean);
    const linkedCorruption = (region.linked_corruption_ids || [])
      .map((id) => corruptionById.get(id))
      .filter(Boolean);
    const keyEntities = Array.isArray(region.key_entities) ? region.key_entities : [];
    const sources = Array.isArray(region.sources) ? region.sources : [];
    const countiesText = Array.isArray(region.counties) && region.counties.length > 0
      ? region.counties.join(', ')
      : region.name;

    const entityChipsHtml = keyEntities.map((label) => {
      const matched = matchDirectoryEntity(label, entities, entitiesById);
      if (matched) {
        return `
          <button
            type="button"
            class="btn-link-chip regional-entity-chip"
            data-reg-entity="${escapeHtml(matched.id)}"
            title="Open cross-audit profile: ${escapeHtml(matched.name)}"
          >${escapeHtml(label)} →</button>
        `;
      }
      return `<span class="entity-tag">${escapeHtml(label)}</span>`;
    }).join('');

    const sourcesHtml = sources.length > 0
      ? `<ul class="dossier-sources">${sources.map((src) => {
          const url = safeExternalUrl(src.url);
          const metaParts = [
            src.publisher,
            src.date,
            src.report_id ? `Report ${src.report_id}` : '',
          ].filter(Boolean).map(escapeHtml).join(' · ');

          return `
            <li>
              ${url
                ? `<a href="${escapeHtml(url)}" target="_blank" rel="noopener noreferrer">${escapeHtml(src.title || url)}</a>`
                : `<span>${escapeHtml(src.title || 'Primary Source')}</span>`
              }
              ${metaParts ? `<span class="dossier-sources-meta">${metaParts}</span>` : ''}
            </li>
          `;
        }).join('')}</ul>`
      : '<p class="mono-meta">No regional primary sources attached.</p>';

    dossierEl.innerHTML = `
      <div class="regional-dossier-header">
        <div class="case-card-badges">
          <span class="badge ${toneClass}">
            <span class="badge-dot" aria-hidden="true"></span>
            ${escapeHtml(tax ? tax.label : (region.top_taxonomy_id || 'Regional Profile'))}
          </span>
          <span class="badge badge-neutral mono">${linkedCases.length} Audit ${linkedCases.length === 1 ? 'Case' : 'Cases'}</span>
          <span class="badge badge-neutral mono">${linkedCorruption.length} Legal ${linkedCorruption.length === 1 ? 'Case' : 'Cases'}</span>
        </div>
        <h3 class="regional-dossier-title">${escapeHtml(region.name)}</h3>
        <p class="mono-meta regional-counties">Counties Covered: ${escapeHtml(countiesText)}</p>
      </div>

      <div class="dossier-facts-grid regional-facts-grid">
        <div>
          <div class="dossier-fact-label">Population &amp; Jurisdiction</div>
          <div class="dossier-fact-value regional-fact-prose">${escapeHtml(region.population_note)}</div>
        </div>
        <div>
          <div class="dossier-fact-label">Local Budget Scale</div>
          <div class="dossier-fact-value regional-fact-prose">${escapeHtml(region.local_budget_note)}</div>
        </div>
      </div>

      <div class="framing-banner ${toneClass} regional-headline-banner">
        <strong>Headline Finding:</strong> ${escapeHtml(region.headline_finding)}
      </div>

      <section class="dossier-section regional-section">
        <h4>Non-Additive Regional Exposure Summary</h4>
        <p class="regional-exposure-summary">${escapeHtml(region.exposure_summary)}</p>
      </section>

      <section class="dossier-section regional-section">
        <h4>Linked Audited Cases (${linkedCases.length})</h4>
        ${linkedCases.length > 0 ? `
          <div class="dossier-recipient-list regional-linked-list">
            ${linkedCases.map((c) => {
              const cTax = taxonomyMap.get(c.taxonomy_id);
              const cTone = cTax ? `tone-${cTax.color_key}` : 'tone-slate';
              return `
                <div class="dossier-recipient regional-linked-item">
                  <div class="dossier-recipient-head">
                    <span class="dossier-recipient-name">${escapeHtml(c.short_title || c.title)}</span>
                    <span class="badge ${cTone}">${escapeHtml(cTax?.short_label || c.severity_label)}</span>
                  </div>
                  <div class="regional-linked-meta">
                    <span class="dossier-recipient-amount">${escapeHtml(formatRangeShort(c.amount_low_usd, c.amount_high_usd))}</span>
                    <button type="button" class="btn-link-chip" data-reg-case="${escapeHtml(c.id)}">Open Case Dossier →</button>
                  </div>
                </div>
              `;
            }).join('')}
          </div>
        ` : '<p class="mono-meta">No individual audit cases linked to this region.</p>'}
      </section>

      <section class="dossier-section regional-section">
        <h4>Linked Corruption &amp; Legal Cases (${linkedCorruption.length})</h4>
        ${linkedCorruption.length > 0 ? `
          <div class="dossier-recipient-list regional-linked-list">
            ${linkedCorruption.map((cc) => {
              const corrTone = getCorruptionTone(cc.status_bucket);
              return `
                <div class="dossier-recipient regional-linked-item">
                  <div class="dossier-recipient-head">
                    <span class="dossier-recipient-name">${escapeHtml(cc.name)}</span>
                    <span class="badge ${corrTone}">${escapeHtml(cc.status_bucket)}</span>
                  </div>
                  <p class="regional-corr-role">${escapeHtml(cc.role)}</p>
                  <div class="regional-linked-meta">
                    <span class="dossier-recipient-amount">${escapeHtml(cc.amount_display)}</span>
                    <button type="button" class="btn-link-chip" data-reg-corr="${escapeHtml(cc.id)}">Open Legal Dossier →</button>
                  </div>
                </div>
              `;
            }).join('')}
          </div>
        ` : '<p class="mono-meta">No federal or state criminal corruption cases linked in this regional docket.</p>'}
      </section>

      <section class="dossier-section regional-section">
        <h4>Key Local Entities (${keyEntities.length})</h4>
        <div class="entity-tags regional-entity-chips">
          ${entityChipsHtml}
        </div>
      </section>

      <section class="dossier-section regional-section">
        <h4>Verified Regional Primary Sources (${sources.length})</h4>
        ${sourcesHtml}
      </section>
    `;
  }

  function selectRegion(regionId) {
    if (!regionId || !regionsById.has(regionId)) return;
    selectedRegionId = regionId;
    syncPills();
    renderMap();
    renderDossier(regionsById.get(selectedRegionId));
  }

  pillsEl.addEventListener('click', (e) => {
    const btn = e.target.closest('[data-region-id]');
    if (!btn) return;
    selectRegion(btn.dataset.regionId);
  });

  dossierEl.addEventListener('click', (e) => {
    const caseBtn = e.target.closest('[data-reg-case]');
    if (caseBtn) {
      const target = casesById.get(caseBtn.dataset.regCase);
      if (target && callbacks.onOpenCase) callbacks.onOpenCase(target);
      return;
    }

    const corrBtn = e.target.closest('[data-reg-corr]');
    if (corrBtn) {
      const target = corruptionById.get(corrBtn.dataset.regCorr);
      if (target && callbacks.onOpenCorruption) callbacks.onOpenCorruption(target);
      return;
    }

    const entBtn = e.target.closest('[data-reg-entity]');
    if (entBtn) {
      const target = entitiesById.get(entBtn.dataset.regEntity);
      if (target && callbacks.onOpenEntity) callbacks.onOpenEntity(target);
    }
  });

  // Initial render
  syncPills();
  renderMap();
  renderDossier(regionsById.get(selectedRegionId));

  return {
    selectRegion,
    getSelectedRegionId: () => selectedRegionId,
  };
}
