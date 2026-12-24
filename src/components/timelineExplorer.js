/**
 * Chronological California Audit & Accountability Timeline (2008–Dec 2026)
 * Displays all 32 verified milestones with track filtering, chronological ordering,
 * direct dossier links, and primary source citations.
 */
import { escapeHtml } from './caseDialog.js';

const TRACK_CONFIG = [
  { id: 'all', label: 'All', tone: 'tone-slate' },
  { id: 'fraud', label: 'Fraud & Prosecutions', tone: 'tone-crimson' },
  { id: 'waste', label: 'Waste & Cost Overruns', tone: 'tone-cobalt' },
  { id: 'politics', label: 'Political Money & Corruption', tone: 'tone-teal' },
  { id: 'reforms', label: 'Oversight & Reforms', tone: 'tone-sage' },
];

const TRACK_MAP = new Map(TRACK_CONFIG.map((t) => [t.id, t]));

function safeExternalUrl(url) {
  return typeof url === 'string' && /^https?:\/\//i.test(url) ? url : null;
}

export function initTimelineExplorer(container, dataset, callbacks = {}) {
  if (!container) return { setTrack() {}, setOrder() {}, focusEvent() {} };

  const events = Array.isArray(dataset?.timeline_events) ? dataset.timeline_events : [];
  if (events.length === 0) {
    container.innerHTML = '<p class="mono-meta">No timeline milestones available in this dataset.</p>';
    return { setTrack() {}, setOrder() {}, focusEvent() {} };
  }

  const casesById = callbacks.casesById
    || new Map((dataset.cases || []).map((c) => [c.id, c]));
  const corruptionById = callbacks.corruptionById
    || new Map((dataset.politics?.corruption_cases || []).map((c) => [c.id, c]));

  const trackCounts = new Map([['all', events.length]]);
  for (const ev of events) {
    trackCounts.set(ev.track, (trackCounts.get(ev.track) || 0) + 1);
  }

  let activeTrack = 'all';
  let sortOrder = 'desc'; // 'desc' = Newest First, 'asc' = Chronological
  let showAllEvents = false;
  const DEFAULT_LIMIT = 14;

  container.innerHTML = `
    <div class="filter-bar timeline-toolbar">
      <div class="pill-row timeline-track-pills" role="group" aria-label="Filter timeline by audit track" id="timeline-track-pills">
        ${TRACK_CONFIG.map((tr) => {
          const cnt = trackCounts.get(tr.id) || 0;
          const active = tr.id === activeTrack;
          return `
            <button
              type="button"
              class="pill-btn ${active ? 'is-active' : ''}"
              data-timeline-track="${escapeHtml(tr.id)}"
              aria-pressed="${active ? 'true' : 'false'}"
            >
              ${escapeHtml(tr.label)} (${cnt})
            </button>
          `;
        }).join('')}
      </div>

      <div class="filter-field filter-field-grow">
        <label for="event-search">Search milestones</label>
        <input type="search" id="event-search" placeholder="Year, agency or keyword…">
      </div>
      <div class="timeline-order-wrap">
        <span class="filter-label-text" id="timeline-order-label">Order</span>
        <div class="segmented-control" role="group" aria-labelledby="timeline-order-label" id="timeline-order-toggle">
          <button type="button" class="seg-btn is-active" data-timeline-order="desc" aria-pressed="true">Newest First</button>
          <button type="button" class="seg-btn" data-timeline-order="asc" aria-pressed="false">Chronological</button>
        </div>
      </div>
    </div>

    <div class="timeline-status-row">
      <p class="mono-meta" id="timeline-count-status" role="status"></p>
    </div>

    <ol class="timeline-list" id="timeline-list" aria-label="California audit and accountability milestones"></ol>
    <div class="disclosure-footer" id="timeline-disclosure"></div>
  `;

  const trackPillsEl = container.querySelector('#timeline-track-pills');
  const orderToggleEl = container.querySelector('#timeline-order-toggle');
  const countStatusEl = container.querySelector('#timeline-count-status');
  const listEl = container.querySelector('#timeline-list');
  const disclosureEl = container.querySelector('#timeline-disclosure');

  const search = container.querySelector('#event-search');
  search.addEventListener('input', () => {
    showAllEvents = false;
    renderTimeline();
  });

  function renderTimeline() {
    const query = search.value.trim().toLowerCase();
    const filtered = events
      .filter((ev) => activeTrack === 'all' || ev.track === activeTrack)
      .filter(ev => !query || [ev.date, ev.title, ev.summary, ev.source_label, ev.amount_display]
        .some(field => field?.toLowerCase().includes(query)))
      .sort((a, b) => {
        const cmp = String(a.date || '').localeCompare(String(b.date || ''));
        return sortOrder === 'desc' ? -cmp : cmp;
      });

    const needsToggle = filtered.length > DEFAULT_LIMIT;
    const visible = needsToggle && !showAllEvents ? filtered.slice(0, DEFAULT_LIMIT) : filtered;

    const orderLabel = sortOrder === 'desc' ? 'Newest First (2026 → 2001)' : 'Chronological (2001 → 2026)';
    const trackMeta = TRACK_MAP.get(activeTrack);
    const trackSuffix = activeTrack === 'all' ? '' : ` · Track: ${trackMeta?.label || activeTrack}`;
    countStatusEl.textContent = needsToggle && !showAllEvents
      ? `Showing ${visible.length} of ${filtered.length} verified milestones · ${orderLabel}${trackSuffix}`
      : `Showing ${filtered.length} of ${events.length} verified milestones · ${orderLabel}${trackSuffix}`;

    if (filtered.length === 0) {
      listEl.innerHTML = '<li class="mono-meta">No milestones found. Try another keyword or track.</li>';
      disclosureEl.innerHTML = '';
      disclosureEl.hidden = true;
      return;
    }

    listEl.innerHTML = visible.map((ev) => {
      const trackInfo = TRACK_MAP.get(ev.track) || { label: ev.track, tone: 'tone-slate' };
      const toneClass = trackInfo.tone;
      const linkedCases = (ev.linked_case_ids || [])
        .map((id) => casesById.get(id))
        .filter(Boolean);
      const linkedCorruption = (ev.linked_corruption_ids || [])
        .map((id) => corruptionById.get(id))
        .filter(Boolean);
      const sourceUrl = safeExternalUrl(ev.source_url);

      const caseChips = linkedCases.map((c) => `
        <button type="button" class="btn-link-chip" data-tl-case="${escapeHtml(c.id)}">
          ${escapeHtml(c.short_title || c.title)} →
        </button>
      `).join('');

      const corrChips = linkedCorruption.map((cc) => `
        <button type="button" class="btn-link-chip" data-tl-corr="${escapeHtml(cc.id)}">
          ${escapeHtml(cc.name)} (${escapeHtml(cc.status_bucket)}) →
        </button>
      `).join('');

      const sourceLink = sourceUrl
        ? `<a class="timeline-source-link" href="${escapeHtml(sourceUrl)}" target="_blank" rel="noopener noreferrer">${escapeHtml(ev.source_label || 'Primary Source')} ↗</a>`
        : '';

      return `
        <li class="timeline-item ${toneClass}" id="timeline-event-${escapeHtml(ev.id)}" data-event-id="${escapeHtml(ev.id)}">
          <span class="timeline-node" aria-hidden="true"></span>
          <article class="timeline-card ${toneClass}">
            <header class="timeline-card-meta">
              <time class="timeline-date mono" datetime="${escapeHtml(ev.date)}">${escapeHtml(ev.date)}</time>
              <span class="badge ${toneClass}">
                <span class="badge-dot" aria-hidden="true"></span>
                ${escapeHtml(trackInfo.label)}
              </span>
              ${ev.amount_display ? `<span class="timeline-amount mono">${escapeHtml(ev.amount_display)}</span>` : ''}
            </header>

            <h3 class="timeline-title">${escapeHtml(ev.title)}</h3>
            <p class="timeline-summary">${escapeHtml(ev.summary)}</p>

            ${(caseChips || corrChips || sourceLink) ? `
              <footer class="timeline-actions">
                <div class="timeline-action-chips">
                  ${caseChips}
                  ${corrChips}
                </div>
                ${sourceLink}
              </footer>
            ` : ''}
          </article>
        </li>
      `;
    }).join('');

    if (needsToggle) {
      disclosureEl.hidden = false;
      disclosureEl.innerHTML = `
        <button
          type="button"
          id="timeline-show-all-btn"
          class="btn-disclosure"
          aria-expanded="${showAllEvents ? 'true' : 'false'}"
          aria-controls="timeline-list"
        >
          ${showAllEvents
            ? `Show fewer milestones (top ${DEFAULT_LIMIT} of ${filtered.length})`
            : `Show all ${filtered.length} milestones (2001–2026)`}
        </button>
      `;
    } else {
      disclosureEl.innerHTML = '';
      disclosureEl.hidden = true;
    }
  }

  function setTrack(trackId) {
    if (!TRACK_MAP.has(trackId)) return;
    activeTrack = trackId;
    showAllEvents = false;
    for (const btn of trackPillsEl.querySelectorAll('[data-timeline-track]')) {
      const active = btn.dataset.timelineTrack === activeTrack;
      btn.classList.toggle('is-active', active);
      btn.setAttribute('aria-pressed', String(active));
    }
    renderTimeline();
  }

  function setOrder(order) {
    if (order !== 'asc' && order !== 'desc') return;
    sortOrder = order;
    for (const btn of orderToggleEl.querySelectorAll('[data-timeline-order]')) {
      const active = btn.dataset.timelineOrder === sortOrder;
      btn.classList.toggle('is-active', active);
      btn.setAttribute('aria-pressed', String(active));
    }
    renderTimeline();
  }

  function focusEvent(eventId) {
    if (!eventId) return;
    if (search.value) {
      search.value = '';
      renderTimeline();
    }
    if (activeTrack !== 'all') {
      const ev = events.find((item) => item.id === eventId);
      if (ev && ev.track !== activeTrack) {
        setTrack('all');
      }
    }
    let el = listEl.querySelector(`[data-event-id="${CSS.escape(eventId)}"]`);
    if (!el && !showAllEvents) {
      showAllEvents = true;
      renderTimeline();
      el = listEl.querySelector(`[data-event-id="${CSS.escape(eventId)}"]`);
    }
    if (el) {
      el.scrollIntoView({ behavior: 'smooth', block: 'center' });
      el.classList.add('is-highlighted');
      window.setTimeout(() => el.classList.remove('is-highlighted'), 2200);
    }
  }

  trackPillsEl.addEventListener('click', (e) => {
    const btn = e.target.closest('[data-timeline-track]');
    if (!btn) return;
    setTrack(btn.dataset.timelineTrack);
  });

  orderToggleEl.addEventListener('click', (e) => {
    const btn = e.target.closest('[data-timeline-order]');
    if (!btn) return;
    setOrder(btn.dataset.timelineOrder);
  });

  disclosureEl.addEventListener('click', (e) => {
    if (!e.target.closest('#timeline-show-all-btn')) return;
    showAllEvents = !showAllEvents;
    renderTimeline();
  });

  listEl.addEventListener('click', (e) => {
    const caseBtn = e.target.closest('[data-tl-case]');
    if (caseBtn) {
      const target = casesById.get(caseBtn.dataset.tlCase);
      if (target && callbacks.onOpenCase) callbacks.onOpenCase(target);
      return;
    }

    const corrBtn = e.target.closest('[data-tl-corr]');
    if (corrBtn) {
      const target = corruptionById.get(corrBtn.dataset.tlCorr);
      if (target && callbacks.onOpenCorruption) callbacks.onOpenCorruption(target);
    }
  });

  renderTimeline();

  return {
    setTrack,
    setOrder,
    focusEvent,
  };
}
