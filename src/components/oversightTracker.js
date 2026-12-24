/**
 * Oversight Ecosystem, High-Risk Designations, Root Causes, Reforms Tracker
 * & 192-Source Verified Primary Bibliography
 */
import { escapeHtml } from './caseDialog.js';

const REFORM_STATUSES = ['All', 'Enacted', 'Implemented', 'In Progress', 'Proposed'];

const REFORM_TONES = {
  Enacted: 'tone-sage',
  Implemented: 'tone-teal',
  'In Progress': 'tone-cobalt',
  Proposed: 'tone-amber',
};

export function renderOversightTracker(
  container,
  oversight,
  allSources,
  casesById,
  { onSelectCase } = {}
) {
  const hr = oversight.high_risk_list;
  const monitored = hr.other_area_monitored_not_yet_designated;
  const sourceCategories = ['All', ...new Set(allSources.map((s) => s.category))];

  let activeReformStatus = 'All';
  let activeSourceCat = 'All';
  let sourceQuery = '';
  let showAllSources = false;

  container.innerHTML = `
    <!-- 1. HIGH-RISK LIST -->
    <div class="oversight-jumps">
      <button class="btn-primary" id="find-sources">Search ${allSources.length.toLocaleString('en-US')} sources</button>
      <button class="btn-secondary" id="find-reforms">Track ${oversight.reforms_tracker.length} reforms</button>
    </div>
    <div class="oversight-block">
      <div class="oversight-block-header">
        <h3 class="oversight-block-title">California State Auditor Active High-Risk List (${hr.total_active_designations} Designations)</h3>
        <span class="mono-meta">${escapeHtml(hr.source)}</span>
      </div>

      <div class="high-risk-grid" id="high-risk-grid">
        ${hr.items.map((item) => {
          const linkedCases = (item.related_case_ids || [])
            .map((id) => casesById.get(id))
            .filter(Boolean);
          return `
            <article class="high-risk-card">
              <div class="high-risk-top">
                <span class="badge tone-crimson">On List Since ${escapeHtml(item.on_list_since)} · ${escapeHtml(item.years_on_list)} yrs</span>
                <span class="mono-meta">${escapeHtml((item.reports || []).join(', '))}</span>
              </div>
              <h4 class="high-risk-title">${escapeHtml(item.agency_or_issue)}</h4>
              <p class="mono-meta" style="color:var(--ink)">${escapeHtml(item.status_2026)}</p>
              <p class="high-risk-metrics">${escapeHtml(item.key_metrics)}</p>
              ${linkedCases.length > 0 ? `
                <div class="high-risk-links">
                  ${linkedCases.map((c) => `
                    <button type="button" class="btn-link-chip" data-hr-case="${escapeHtml(c.id)}">${escapeHtml(c.short_title)} →</button>
                  `).join('')}
                </div>
              ` : ''}
            </article>
          `;
        }).join('')}
      </div>

      ${monitored ? `
        <div class="framing-banner tone-amber" style="margin-top:1rem;margin-bottom:0">
          <strong>Monitored — Not Yet Formally Designated:</strong> ${escapeHtml(monitored.area)}
          (${escapeHtml(monitored.status)}). ${escapeHtml(monitored.reason)}
        </div>
      ` : ''}
    </div>

    <!-- 2. OVERSIGHT INSTITUTIONS -->
    <div class="oversight-block">
      <div class="oversight-block-header">
        <h3 class="oversight-block-title">Oversight Institutions &amp; Structural Enforcement Gaps (${oversight.oversight_bodies.length})</h3>
        <span class="mono-meta">Note: Zero dedicated Inspector General for DHCS (~$220B Medi-Cal) or statewide homelessness</span>
      </div>
      <div class="oversight-bodies-grid">
        ${oversight.oversight_bodies.map((b) => `
          <article class="body-card">
            <h4 class="body-card-name">${escapeHtml(b.entity)}</h4>
            <div class="body-card-meta">${escapeHtml(b.branch_or_type)} · Leader (2026): ${escapeHtml(b.leader_2026)}</div>
            <div class="body-card-meta">Budget: ${escapeHtml(b.budget_note)}</div>
            <p style="margin:0;font-size:var(--text-xs);line-height:1.52;color:var(--ink-secondary)"><strong>Mandate:</strong> ${escapeHtml(b.core_mandate)}</p>
            <p class="body-card-limit"><strong>Key Limitation:</strong> ${escapeHtml(b.key_limitations)}</p>
          </article>
        `).join('')}
      </div>
    </div>

    <!-- 3. STRUCTURAL ROOT CAUSES -->
    <div class="oversight-block">
      <div class="oversight-block-header">
        <h3 class="oversight-block-title">Five Structural Root Causes Across Audits</h3>
        <span class="mono-meta">Recurring systemic failure modes</span>
      </div>
      <div class="root-causes-grid">
        ${oversight.structural_root_causes.map((rc, i) => `
          <article class="root-cause-card">
            <div class="root-cause-num">ROOT CAUSE 0${i + 1}</div>
            <h4 class="root-cause-title">${escapeHtml(rc.title)}</h4>
            <p class="root-cause-desc">${escapeHtml(rc.summary)}</p>
          </article>
        `).join('')}
      </div>
    </div>

    <div class="oversight-block" id="reform-tracker">
      <div class="oversight-block-header">
        <h3 class="oversight-block-title">Accountability Reforms Tracker (${oversight.reforms_tracker.length})</h3>
        <span class="mono-meta" id="reforms-count-status" role="status"></span>
      </div>
      <div class="pill-row" role="group" aria-label="Filter reforms by status" id="reform-status-pills">
        ${REFORM_STATUSES.map((st) => {
          const cnt = st === 'All'
            ? oversight.reforms_tracker.length
            : oversight.reforms_tracker.filter((r) => r.status_bucket === st).length;
          return `
            <button type="button" class="pill-btn ${st === 'All' ? 'is-active' : ''}" data-reform-status="${escapeHtml(st)}" aria-pressed="${st === 'All' ? 'true' : 'false'}">
              ${escapeHtml(st)} (${cnt})
            </button>
          `;
        }).join('')}
      </div>
      <div class="reforms-grid" id="reforms-grid"></div>
    </div>

    <!-- 5. 192 PRIMARY SOURCES ARCHIVE -->
    <div class="oversight-block">
      <details class="sources-disclosure" id="sources-archive-details">
        <summary>
          <span>Verified Primary Sources Bibliography (${allSources.length} Clickable Citations)</span>
          <span class="btn-link-chip" aria-hidden="true">Expand / Search Archive</span>
        </summary>
        <div class="sources-disclosure-inner">
          <div class="filter-bar" style="margin-top:1rem">
            <div class="filter-field filter-field-grow">
              <label for="sources-search-input">Search ${allSources.length} primary sources</label>
              <input type="search" id="sources-search-input" placeholder="Search by report ID (e.g., 2023-102.1), publisher (DOJ, LAO, CSA), or keyword…">
            </div>
            <div class="pill-row" role="group" aria-label="Filter sources by category" id="sources-cat-pills" style="margin-bottom:0">
              ${sourceCategories.map((cat) => `
                <button type="button" class="pill-btn ${cat === 'All' ? 'is-active' : ''}" data-source-cat="${escapeHtml(cat)}" aria-pressed="${cat === 'All' ? 'true' : 'false'}">${escapeHtml(cat)}</button>
              `).join('')}
            </div>
          </div>
          <div class="ledger-toolbar">
            <p class="mono-meta" id="sources-count-status" role="status"></p>
            <button type="button" class="btn-secondary" id="sources-toggle-all-btn" style="min-height:34px;font-size:var(--text-xs)">Show all matching</button>
          </div>
          <ol class="sources-list" id="sources-list-el"></ol>
        </div>
      </details>
    </div>
  `;

  // Wire High-Risk linked case clicks
  container.querySelector('#high-risk-grid').addEventListener('click', (e) => {
    const btn = e.target.closest('[data-hr-case]');
    if (!btn) return;
    const target = casesById.get(btn.dataset.hrCase);
    if (target && onSelectCase) onSelectCase(target);
  });

  // Reforms filter
  const reformPills = container.querySelector('#reform-status-pills');
  const reformsGrid = container.querySelector('#reforms-grid');
  const reformsCountEl = container.querySelector('#reforms-count-status');

  function updateReforms() {
    const filtered = oversight.reforms_tracker.filter((r) =>
      activeReformStatus === 'All' || r.status_bucket === activeReformStatus
    );
    reformsCountEl.textContent = `Showing ${filtered.length} of ${oversight.reforms_tracker.length} tracked reforms`;
    reformsGrid.innerHTML = filtered.map((r) => {
      const tone = REFORM_TONES[r.status_bucket] || 'tone-slate';
      return `
        <article class="reform-card ${tone}">
          <div class="high-risk-top">
            <span class="badge ${tone}"><span class="badge-dot" aria-hidden="true"></span>${escapeHtml(r.status_bucket)}</span>
            <span class="mono-meta">${escapeHtml(r.year)} · ${escapeHtml(r.domain)}</span>
          </div>
          <h4 class="reform-title">${escapeHtml(r.name)}</h4>
          <p class="mono-meta" style="color:var(--ink)">${escapeHtml(r.status)}</p>
          <p style="margin:0;font-size:var(--text-xs);line-height:1.52;color:var(--ink-secondary)">${escapeHtml(r.summary)}</p>
          <p class="reform-assessment"><strong>Audit Assessment:</strong> ${escapeHtml(r.assessment)}</p>
        </article>
      `;
    }).join('');
  }

  reformPills.addEventListener('click', (e) => {
    const btn = e.target.closest('[data-reform-status]');
    if (!btn) return;
    activeReformStatus = btn.dataset.reformStatus;
    for (const b of reformPills.querySelectorAll('[data-reform-status]')) {
      const active = b === btn;
      b.classList.toggle('is-active', active);
      b.setAttribute('aria-pressed', String(active));
    }
    updateReforms();
  });

  // Sources archive filter
  const sourceSearchInput = container.querySelector('#sources-search-input');
  container.querySelector('#find-sources').addEventListener('click', () => {
    const archive = container.querySelector('#sources-archive-details');
    archive.open = true;
    sourceSearchInput.focus({ preventScroll: true });
    archive.scrollIntoView();
  });
  container.querySelector('#find-reforms').addEventListener('click', () => {
    container.querySelector('#reform-tracker').scrollIntoView();
  });
  const sourceCatPills = container.querySelector('#sources-cat-pills');
  const sourceCountEl = container.querySelector('#sources-count-status');
  const sourceListEl = container.querySelector('#sources-list-el');
  const toggleAllBtn = container.querySelector('#sources-toggle-all-btn');

  function updateSources() {
    const q = sourceQuery.trim().toLowerCase();
    const filtered = allSources.filter((s) => {
      if (activeSourceCat !== 'All' && s.category !== activeSourceCat) return false;
      if (!q) return true;
      const hay = `${s.id} ${s.title} ${s.publisher} ${s.date} ${s.report_id} ${s.category}`.toLowerCase();
      return hay.includes(q);
    });

    const limit = showAllSources || q.length > 0 ? filtered.length : 30;
    const visible = filtered.slice(0, limit);

    sourceCountEl.textContent = `Showing ${visible.length} of ${filtered.length} matching sources (${allSources.length} total verified)`;
    toggleAllBtn.hidden = filtered.length <= 30 || q.length > 0;
    toggleAllBtn.textContent = showAllSources ? 'Show first 30' : `Show all ${filtered.length} sources`;

    sourceListEl.innerHTML = visible.map((s) => {
      const safeUrl = typeof s.url === 'string' && /^https?:\/\//i.test(s.url) ? s.url : '#';
      const meta = [s.id.toUpperCase(), s.publisher, s.date, s.report_id ? `Report ${s.report_id}` : '', s.category]
        .filter(Boolean)
        .map(escapeHtml)
        .join(' · ');
      return `
        <li class="source-item">
          <a href="${escapeHtml(safeUrl)}" target="_blank" rel="noopener noreferrer">${escapeHtml(s.title)}</a>
          <span class="source-item-meta">${meta}</span>
        </li>
      `;
    }).join('');
  }

  sourceCatPills.addEventListener('click', (e) => {
    const btn = e.target.closest('[data-source-cat]');
    if (!btn) return;
    activeSourceCat = btn.dataset.sourceCat;
    for (const b of sourceCatPills.querySelectorAll('[data-source-cat]')) {
      const active = b === btn;
      b.classList.toggle('is-active', active);
      b.setAttribute('aria-pressed', String(active));
    }
    updateSources();
  });

  sourceSearchInput.addEventListener('input', () => {
    sourceQuery = sourceSearchInput.value;
    updateSources();
  });

  toggleAllBtn.addEventListener('click', () => {
    showAllSources = !showAllSources;
    updateSources();
  });

  updateReforms();
  updateSources();
}
