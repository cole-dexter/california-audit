/**
 * Politicians, Interest Groups & Power Map — 3-Tab Accessible Explorer
 * Strictly follows Modern Web Guidance for accessible tabs:
 * - ARIA role="tablist" with keyboard ArrowLeft / ArrowRight / Home / End
 * - aria-selected="true" with ::after border indicator (no color-only state)
 * - role="tabpanel" with hidden="until-found" + beforematch sync
 * - Styling on inner .tab-panel-body wrapper (never padding/borders on panel itself)
 */
import { escapeHtml, formatUsdCompact } from './caseDialog.js';
import { renderLobbyingChart, renderBallotChart } from '../charts/politicsCharts.js';

const PARTY_FILTERS = ['All', 'Democrat', 'Republican', 'Nonpartisan / Private'];
const STATUS_FILTERS = ['All', 'Convicted / Sentenced', 'Guilty Plea', 'Pending Indictment', 'FPPC Civil Fine'];

function matchesParty(partyStr, filter) {
  if (filter === 'All') return true;
  const p = String(partyStr || '');
  if (filter === 'Democrat') return p.includes('Democrat');
  if (filter === 'Republican') return p.includes('Republican');
  return !p.includes('Democrat') && !p.includes('Republican');
}

function renderFlowChainHtml(flowText) {
  if (!flowText) return '';
  const parts = String(flowText).split(/\s*->\s*/).filter(Boolean);
  if (parts.length <= 1) {
    return `<div class="money-flow-chain"><span class="money-flow-label">Documented Money Flow</span><span>${escapeHtml(flowText)}</span></div>`;
  }
  return `
    <div class="money-flow-chain">
      <span class="money-flow-label">Documented Money Flow</span>
      <div class="flow-steps">
        ${parts.map((step, idx) => `${idx > 0 ? '<span class="flow-arrow" aria-hidden="true">→</span>' : ''}<span class="flow-step">${escapeHtml(step)}</span>`).join('')}
      </div>
    </div>
  `;
}

function formatHistoricalLabel(key) {
  return String(key)
    .replaceAll('_R_then_D', ' (R → D)')
    .replaceAll('_D', ' (D)')
    .replaceAll('_R', ' (R)')
    .replaceAll('_', ' ');
}

export function renderPoliticsExplorer(
  container,
  politics,
  { onSelectCorruption, onSelectSpender, onSelectMeasure } = {}
) {
  let partyFilter = 'All';
  let statusFilter = 'All';
  let chartsMounted = false;

  const prop40 = politics.ballot_measure_spending.find((m) => m.proposition.includes('40'));
  const prop3 = politics.ballot_measure_spending.find((m) => m.proposition.includes('Proposition 3'));
  const aggLobby = politics.top_lobbying_spenders.find((s) => s.is_aggregate);
  const beh = politics.behested_payments;

  container.innerHTML = `
    <div class="tabs-container" id="politics-tabs">
      <div class="tablist" role="tablist" aria-label="Political money and corruption views">
        <button type="button" role="tab" id="tab-corruption" aria-selected="true" tabindex="0">
          Verified Corruption &amp; Bribery (${politics.corruption_cases.length})
        </button>
        <button type="button" role="tab" id="tab-lobbying" aria-selected="false" tabindex="-1">
          Legal Lobbying &amp; Ballot Measures
        </button>
        <button type="button" role="tab" id="tab-nexus" aria-selected="false" tabindex="-1">
          Public-Budget Nexus &amp; Behested Payments
        </button>
      </div>

      <!-- TAB 1: CORRUPTION & BRIBERY -->
      <div role="tabpanel" id="panel-corruption" aria-labelledby="tab-corruption">
        <div class="tab-panel-body">
          <div class="framing-banner tone-crimson">
            <strong>Bipartisan Enforcement Ledger:</strong> Includes federal and state criminal convictions, guilty pleas,
            active indictments, and FPPC Political Reform Act civil fines spanning Democrats, Republicans, nonpartisan appointees,
            and private contractors. Defendants in pending indictments are presumed innocent unless proven guilty in court.
          </div>

          <div class="filter-bar" style="align-items:center">
            <div>
              <span class="filter-label-text" id="corr-party-label">Party / Affiliation</span>
              <div class="pill-row" role="group" aria-labelledby="corr-party-label" id="corr-party-pills" style="margin:0.3rem 0 0">
                ${PARTY_FILTERS.map((f) => `
                  <button type="button" class="pill-btn ${f === 'All' ? 'is-active' : ''}" data-party="${escapeHtml(f)}" aria-pressed="${f === 'All' ? 'true' : 'false'}">${escapeHtml(f)}</button>
                `).join('')}
              </div>
            </div>
            <div>
              <span class="filter-label-text" id="corr-status-label">Legal Disposition</span>
              <div class="pill-row" role="group" aria-labelledby="corr-status-label" id="corr-status-pills" style="margin:0.3rem 0 0">
                ${STATUS_FILTERS.map((s) => `
                  <button type="button" class="pill-btn ${s === 'All' ? 'is-active' : ''}" data-status="${escapeHtml(s)}" aria-pressed="${s === 'All' ? 'true' : 'false'}">${escapeHtml(s)}</button>
                `).join('')}
              </div>
            </div>
          </div>

          <p class="mono-meta" id="corr-count-status" role="status" style="margin-bottom:0.85rem"></p>
          <div class="corruption-grid" id="corruption-cards-grid"></div>
        </div>
      </div>

      <!-- TAB 2: LEGAL LOBBYING & BALLOT MEASURES -->
      <div role="tabpanel" id="panel-lobbying" aria-labelledby="tab-lobbying" hidden="until-found">
        <div class="tab-panel-body">
          <div class="framing-banner tone-teal">
            <strong>Legal Political Activity (Not Criminal Fraud):</strong> Registered lobbying and ballot measure committee spending
            are constitutionally protected under the First Amendment and publicly disclosed via CAL-ACCESS. These flows are analyzed
            separately from bribery to illustrate how major regulated industries, utilities, unions, and contractors shape policy and budgets.
          </div>

          <div class="highlights-strip">
            <div class="highlight-box">
              <div class="highlight-box-val">${escapeHtml(aggLobby ? formatUsdCompact(aggLobby.amount_usd) : '$1.025B')}</div>
              <div class="highlight-box-label">2023–24 Statewide Lobbying Record</div>
              <p class="highlight-box-note">Across 3,500+ registered employers ($485M in 2023 + ~$540M record in 2024; CAL-ACCESS / CalMatters).</p>
            </div>
            ${prop40 ? `
              <div class="highlight-box">
                <div class="highlight-box-val">${escapeHtml(formatUsdCompact(prop40.total_spent_usd))}+</div>
                <div class="highlight-box-label">${escapeHtml(prop40.proposition)}</div>
                <p class="highlight-box-note">${escapeHtml(prop40.topic)} — ${escapeHtml(prop40.outcome)}.</p>
              </div>
            ` : ''}
            ${prop3 ? `
              <div class="highlight-box">
                <div class="highlight-box-val">${escapeHtml(formatUsdCompact(prop3.total_spent_usd))}</div>
                <div class="highlight-box-label">${escapeHtml(prop3.proposition)}</div>
                <p class="highlight-box-note">${escapeHtml(prop3.topic)} — ${escapeHtml(prop3.outcome)}.</p>
              </div>
            ` : ''}
          </div>

          <div class="politics-charts-stack">
            <div class="viz-frame">
              <div class="viz-frame-header">
                <div>
                  <h3 class="viz-title">Top California Lobbying Spenders (2023–2024 Session)</h3>
                  <p class="viz-subtitle">Individual employers &amp; associations plotted separately from the $1.025B statewide aggregate. Click any bar for regulatory nexus &amp; sources.</p>
                </div>
              </div>
              <div id="lobbying-chart-stage" class="chart-stage"></div>
            </div>

            <div class="viz-frame">
              <div class="viz-frame-header">
                <div>
                  <h3 class="viz-title">Major California Ballot Measure Spending (2020–2026)</h3>
                  <p class="viz-subtitle">Eleven highest-spending propositions including Nov 2026 Prop 40 &amp; Prop 3. Click any measure to inspect top funders &amp; primary sources.</p>
                </div>
              </div>
              <div id="ballot-chart-stage" class="chart-stage"></div>
            </div>
          </div>
        </div>
      </div>

      <!-- TAB 3: PUBLIC-BUDGET NEXUS & BEHESTED PAYMENTS -->
      <div role="tabpanel" id="panel-nexus" aria-labelledby="tab-nexus" hidden="until-found">
        <div class="tab-panel-body">
          <div class="framing-banner tone-teal">
            <strong>Public-Budget ↔ Political-Spend Feedback Loops:</strong> Examines six major recipient ecosystems where
            multi-billion-dollar state appropriations intersect with lawful lobbying, ballot initiatives, and independent expenditures—followed
            by California's unique FPPC Form 803 Behested Payments regime.
          </div>

          <div class="ecosystems-grid">
            ${politics.recipient_ecosystems.map((eco) => `
              <article class="ecosystem-card">
                <div>
                  <span class="badge tone-teal">${escapeHtml(eco.id)} · Legal Ecosystem</span>
                  <h3 class="ecosystem-title" style="margin-top:0.4rem">${escapeHtml(eco.sector)}</h3>
                </div>
                <div class="entity-tags">
                  ${(eco.key_entities || []).map((k) => `<span class="entity-tag">${escapeHtml(k)}</span>`).join('')}
                </div>
                <div class="ecosystem-block">
                  <h4>Public Budget Scale</h4>
                  <p>${escapeHtml(eco.public_budget_scale)}</p>
                </div>
                <div class="ecosystem-block">
                  <h4>Legal Political Footprint</h4>
                  <p>${escapeHtml(eco.legal_political_footprint)}</p>
                </div>
                <div class="ecosystem-block">
                  <h4>Feedback Loop Mechanism</h4>
                  <p>${escapeHtml(eco.feedback_loop_mechanism)}</p>
                </div>
                ${Array.isArray(eco.sources) && eco.sources.length > 0 ? `
                  <div class="dossier-crosslinks" style="padding-top:0.5rem;border-top:1px solid var(--rule)">
                    ${eco.sources.map((s) => `<a href="${escapeHtml(s.url)}" target="_blank" rel="noopener noreferrer" class="btn-link-chip">${escapeHtml(s.publisher || 'Source')} ↗</a>`).join('')}
                  </div>
                ` : ''}
              </article>
            `).join('')}
          </div>

          <section class="behested-panel" aria-labelledby="behested-heading">
            <div class="oversight-block-header" style="margin-bottom:0.85rem">
              <h3 id="behested-heading" class="oversight-block-title">FPPC Form 803 Behested Payments (Gov. Code § 84224)</h3>
              <span class="badge tone-teal">Uncapped · Lawful · $5K Disclosure Threshold</span>
            </div>
            <p style="margin:0 0 1rem;font-size:var(--text-sm);color:var(--ink-secondary)">${escapeHtml(beh.overview)}</p>

            <div class="behested-grid">
              <div>
                <h4 style="margin:0 0 0.5rem;font-family:var(--font-mono);font-size:0.74rem;text-transform:uppercase;color:var(--ink-muted)">Gov. Gavin Newsom Verified Form 803 Totals</h4>
                <table class="behested-table">
                  <thead><tr><th>Period</th><th>Verified Amount</th></tr></thead>
                  <tbody>
                    <tr><td>2018 (Transition / Pre-Office)</td><td>${escapeHtml(formatUsdCompact(beh.verified_totals.newsom_2018_usd))}</td></tr>
                    <tr><td>2019 (First Year)</td><td>${escapeHtml(formatUsdCompact(beh.verified_totals.newsom_2019_usd))}</td></tr>
                    <tr><td>2020 (COVID-19 Record Year)</td><td>${escapeHtml(formatUsdCompact(beh.verified_totals.newsom_2020_pandemic_record_usd))}</td></tr>
                    <tr><td>2011–Nov 2024 Cumulative</td><td>${escapeHtml(beh.verified_totals.newsom_2011_2024_cumulative_fppc_reports)}</td></tr>
                  </tbody>
                </table>
              </div>

              <div>
                <h4 style="margin:0 0 0.5rem;font-family:var(--font-mono);font-size:0.74rem;text-transform:uppercase;color:var(--ink-muted)">Historical Bipartisan Top Raisers (1997–2015)</h4>
                <table class="behested-table">
                  <thead><tr><th>Official</th><th>Reported Total</th></tr></thead>
                  <tbody>
                    ${Object.entries(beh.verified_totals.historical_bipartisan_top_raisers_1997_2015 || {}).map(([k, val]) => `
                      <tr>
                        <td>${escapeHtml(formatHistoricalLabel(k))}</td>
                        <td>$${Number(val).toLocaleString('en-US')}</td>
                      </tr>
                    `).join('')}
                  </tbody>
                </table>
              </div>
            </div>

            <h4 style="margin:1rem 0 0.5rem;font-family:var(--font-mono);font-size:0.74rem;text-transform:uppercase;color:var(--ink-muted)">Documented Bipartisan Examples</h4>
            <div class="dossier-recipient-list">
              ${(beh.notable_examples || []).map((ex) => `
                <div class="dossier-recipient">
                  <div class="dossier-recipient-name" style="margin-bottom:0.25rem">${escapeHtml(ex.official)}</div>
                  <p style="margin:0;font-size:var(--text-xs);color:var(--ink-secondary);line-height:1.55">${escapeHtml(ex.details)}</p>
                </div>
              `).join('')}
            </div>

            <div class="debate-grid">
              <div class="debate-col tone-amber">
                <h4>Good-Government Watchdog Critique</h4>
                <p>${escapeHtml(beh.watchdog_critique)}</p>
              </div>
              <div class="debate-col tone-cobalt">
                <h4>Official &amp; Legal Defense</h4>
                <p>${escapeHtml(beh.official_defense)}</p>
              </div>
            </div>

            ${Array.isArray(beh.sources) && beh.sources.length > 0 ? `
              <div class="dossier-crosslinks" style="margin-top:1rem;padding-top:0.85rem;border-top:1px solid var(--rule)">
                ${beh.sources.map((s) => `<a href="${escapeHtml(s.url)}" target="_blank" rel="noopener noreferrer" class="btn-link-chip">${escapeHtml(s.publisher)}: ${escapeHtml(s.title.slice(0, 48))}${s.title.length > 48 ? '…' : ''} ↗</a>`).join('')}
              </div>
            ` : ''}
          </section>
        </div>
      </div>
    </div>
  `;

  const tabsContainer = container.querySelector('#politics-tabs');
  const tabButtons = [...tabsContainer.querySelectorAll('[role="tab"]')];
  const tabPanels = [...tabsContainer.querySelectorAll('[role="tabpanel"]')];

  function ensureLobbyingCharts() {
    if (chartsMounted) return;
    chartsMounted = true;
    const lobEl = container.querySelector('#lobbying-chart-stage');
    const balEl = container.querySelector('#ballot-chart-stage');
    if (lobEl) {
      renderLobbyingChart(lobEl, politics.top_lobbying_spenders, { onSelectSpender });
    }
    if (balEl) {
      renderBallotChart(balEl, politics.ballot_measure_spending, { onSelectMeasure });
    }
  }

  function selectTab(index, { focusTab = false } = {}) {
    tabButtons.forEach((btn, i) => {
      const selected = i === index;
      btn.setAttribute('aria-selected', String(selected));
      btn.tabIndex = selected ? 0 : -1;
      const panel = tabPanels[i];
      if (selected) {
        panel.removeAttribute('hidden');
      } else {
        panel.hidden = 'until-found';
      }
    });

    if (index === 1) {
      ensureLobbyingCharts();
    }
    if (focusTab) {
      tabButtons[index].focus();
    }
  }

  tabButtons.forEach((btn, idx) => {
    btn.addEventListener('click', () => selectTab(idx));
    btn.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowRight') {
        e.preventDefault();
        selectTab((idx + 1) % tabButtons.length, { focusTab: true });
      } else if (e.key === 'ArrowLeft') {
        e.preventDefault();
        selectTab((idx - 1 + tabButtons.length) % tabButtons.length, { focusTab: true });
      } else if (e.key === 'Home') {
        e.preventDefault();
        selectTab(0, { focusTab: true });
      } else if (e.key === 'End') {
        e.preventDefault();
        selectTab(tabButtons.length - 1, { focusTab: true });
      }
    });
  });

  // Sync tab selection if browser Find-in-Page reveals a hidden="until-found" panel
  tabsContainer.addEventListener('beforematch', (e) => {
    const matchedPanel = e.target.closest('[role="tabpanel"]');
    const idx = tabPanels.indexOf(matchedPanel);
    if (idx >= 0) selectTab(idx);
  });

  // Tab 1 Filtering & Rendering
  const partyPills = container.querySelector('#corr-party-pills');
  const statusPills = container.querySelector('#corr-status-pills');
  const corrStatusEl = container.querySelector('#corr-count-status');
  const corrGridEl = container.querySelector('#corruption-cards-grid');

  function renderCorruptionCards() {
    const filtered = politics.corruption_cases.filter((c) => {
      if (!matchesParty(c.party, partyFilter)) return false;
      if (statusFilter !== 'All' && c.status_bucket !== statusFilter) return false;
      return true;
    });

    corrStatusEl.textContent = `Showing ${filtered.length} of ${politics.corruption_cases.length} documented legal & enforcement cases`;

    if (filtered.length === 0) {
      corrGridEl.innerHTML = '<p class="mono-meta">No cases match the selected party and disposition filters.</p>';
      return;
    }

    corrGridEl.innerHTML = filtered.map((c) => {
      const isPending = c.status_bucket === 'Pending Indictment';
      const isFppc = c.status_bucket === 'FPPC Civil Fine';
      const tone = isPending ? 'tone-amber' : isFppc ? 'tone-ochre' : 'tone-crimson';

      return `
        <article class="corruption-card ${tone}">
          <div class="corruption-head">
            <div>
              <h3 class="corruption-name">${escapeHtml(c.name)}</h3>
              <p class="corruption-role">${escapeHtml(c.role)} · ${escapeHtml(c.jurisdiction)}</p>
            </div>
            <span class="badge ${tone}"><span class="badge-dot" aria-hidden="true"></span>${escapeHtml(c.status_bucket)}</span>
          </div>

          <div class="case-card-badges" style="margin-bottom:0">
            <span class="badge badge-neutral">${escapeHtml(c.party)}</span>
            <span class="badge badge-neutral mono">${escapeHtml(c.date)}</span>
          </div>

          ${isPending ? `
            <div class="presumption-notice">
              <strong>Presumption of Innocence:</strong> Pending federal criminal indictment. Defendants are presumed innocent unless and until proven guilty in court.
            </div>
          ` : ''}

          <p class="corruption-amount">${escapeHtml(c.amount_display)}</p>
          <p style="margin:0;font-size:var(--text-xs);line-height:1.55;color:var(--ink-secondary)">${escapeHtml(c.summary)}</p>

          ${renderFlowChainHtml(c.money_flow)}

          <div class="case-card-footer">
            <div class="dossier-crosslinks">
              ${(c.sources || []).slice(0, 2).map((s) => `
                <a href="${escapeHtml(s.url)}" target="_blank" rel="noopener noreferrer" class="btn-link-chip">${escapeHtml(s.publisher || 'Source')} ↗</a>
              `).join('')}
            </div>
            <button type="button" class="btn-secondary" style="min-height:32px;padding:0.25rem 0.7rem;font-size:var(--text-xs)" data-corr-id="${escapeHtml(c.id)}">
              Full Dossier →
            </button>
          </div>
        </article>
      `;
    }).join('');
  }

  partyPills.addEventListener('click', (e) => {
    const btn = e.target.closest('[data-party]');
    if (!btn) return;
    partyFilter = btn.dataset.party;
    for (const b of partyPills.querySelectorAll('[data-party]')) {
      const active = b === btn;
      b.classList.toggle('is-active', active);
      b.setAttribute('aria-pressed', String(active));
    }
    renderCorruptionCards();
  });

  statusPills.addEventListener('click', (e) => {
    const btn = e.target.closest('[data-status]');
    if (!btn) return;
    statusFilter = btn.dataset.status;
    for (const b of statusPills.querySelectorAll('[data-status]')) {
      const active = b === btn;
      b.classList.toggle('is-active', active);
      b.setAttribute('aria-pressed', String(active));
    }
    renderCorruptionCards();
  });

  corrGridEl.addEventListener('click', (e) => {
    const btn = e.target.closest('[data-corr-id]');
    if (!btn) return;
    const found = politics.corruption_cases.find((item) => item.id === btn.dataset.corrId);
    if (found && onSelectCorruption) onSelectCorruption(found);
  });

  renderCorruptionCards();

  return {
    activateTab(index) {
      selectTab(index);
    },
  };
}
