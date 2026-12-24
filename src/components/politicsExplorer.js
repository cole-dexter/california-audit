/**
 * Politicians, Interest Groups & Power Map — 5-Tab Accessible Explorer
 * Strictly follows Modern Web Guidance for accessible tabs:
 * - Single-row horizontally scrollable ARIA role="tablist" with edge fades & scroll-snap
 * - Keyboard ArrowLeft / ArrowRight / Home / End + scrollIntoView({ container: 'nearest' })
 * - aria-selected="true" with ::after border indicator (no color-only state)
 * - role="tabpanel" with hidden="until-found" + beforematch sync
 * - Styling on inner .tab-panel-body wrapper (never padding/borders on panel itself)
 */
import { escapeHtml, formatUsdCompact } from './caseDialog.js';
import { renderLobbyingChart, renderBallotChart } from '../charts/politicsCharts.js';

const PARTY_FILTERS = ['All', 'Democrat', 'Republican', 'Nonpartisan / Private'];
const STATUS_FILTERS = ['All', 'Convicted / Sentenced', 'Guilty Plea', 'Pending Indictment', 'FPPC Civil Fine'];

const VENDOR_SECTOR_GROUPS = [
  { id: 'all', label: 'All Contractor Sectors' },
  { id: 'it', label: 'IT Systems & Consulting' },
  { id: 'health', label: 'Healthcare & Medi-Cal Plans' },
  { id: 'infra', label: 'Transit, Rail & Engineering' },
  { id: 'utilities', label: 'Regulated Utilities (IOUs)' },
];

function classifyVendorGroup(sector) {
  const s = String(sector || '').toLowerCase();
  if (s.includes('utility') || s.includes('utilities')) return 'utilities';
  if (s.includes('health') || s.includes('medi-cal') || s.includes('insurer')) return 'health';
  if (s.includes('rail') || s.includes('civil') || s.includes('transportation') || s.includes('engineering')) return 'infra';
  return 'it';
}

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

function formatDomainFromUrl(url) {
  try {
    return new URL(url).hostname.replace(/^www\./, '');
  } catch {
    return 'Primary Source';
  }
}

function renderElection2026Html(election, topPacs) {
  if (!election) {
    return '<p class="mono-meta">2026 election finance records unavailable.</p>';
  }
  const metrics = election.cycle_headline_metrics || {};
  const gov = election.governor_race || {};
  const sw = election.statewide_and_party_spending || {};
  const certResults = gov.general_election_certified_results || [];
  const histSpend = gov.historical_ad_spend_comparison || [];
  const maxHistSpend = Math.max(...histSpend.map((h) => Number(h.ad_spend_usd || 0)), 1);
  const candidates = gov.candidates || [];
  const ies = gov.top_gubernatorial_ie_committees || [];
  const parties = sw.party_comparison_2025_2026 || [];
  const highlights = sw.legislative_and_ballot_highlights_2026 || [];
  const pacSectors = [...new Set((topPacs || []).map((p) => p.sector).filter(Boolean))].sort();

  const headlineCards = [
    {
      val: formatUsdCompact(metrics.gubernatorial_primary_ad_spend_usd),
      label: '2026 Gov. Primary Ad Spend',
      note: metrics.gubernatorial_primary_ad_spend_display,
    },
    {
      val: formatUsdCompact(metrics.gubernatorial_primary_outside_ie_usd),
      label: 'Primary Outside IE Spending',
      note: metrics.gubernatorial_primary_outside_ie_display,
    },
    {
      val: `${formatUsdCompact(metrics.steyer_self_funding_usd)}+`,
      label: 'Tom Steyer Primary Self-Funding',
      note: metrics.steyer_self_funding_display,
    },
    {
      val: `${formatUsdCompact(metrics.nov_2026_ballot_measure_spend_usd)}+`,
      label: 'Nov 2026 Ballot Prop Donations',
      note: metrics.nov_2026_ballot_measure_spend_display,
    },
    {
      val: `~${formatUsdCompact(metrics.calmatters_classified_cycle_contributions_usd)}`,
      label: '2025–26 Itemized Cycle Total',
      note: metrics.calmatters_classified_cycle_contributions_display,
    },
  ];

  return `
    <div class="framing-banner tone-teal">
      <div class="framing-banner-top">
        <span class="badge tone-teal"><span class="badge-dot" aria-hidden="true"></span>Legal Political Activity — Not Fraud</span>
        <span class="mono-meta">2025–2026 Election Cycle · Certified Dec 11, 2026</span>
      </div>
      <p style="margin:0.45rem 0 0">${escapeHtml(election.non_fraud_disclaimer)}</p>
    </div>

    <!-- Certified Nov 3, 2026 Governor's Race Result -->
    <section class="election-cert-panel" aria-labelledby="gov-cert-heading">
      <div class="oversight-block-header" style="margin-bottom:0.85rem">
        <div>
          <h3 id="gov-cert-heading" class="oversight-block-title">2026 California Governor's Race — Certified General Election</h3>
          <p class="mono-meta" style="margin-top:0.2rem">
            Primary: ${escapeHtml(gov.primary_date || '2026-06-02')} (${escapeHtml(gov.primary_candidate_count || 32)} candidates) ·
            General: ${escapeHtml(gov.general_election_date || '2026-11-03')} ·
            Certified: ${escapeHtml(gov.certification_date || '2026-12-11')} ·
            Inauguration: ${escapeHtml(gov.inauguration_date || '2027-01-04')}
          </p>
        </div>
        <span class="badge tone-teal">Legal Political Activity — Not Fraud</span>
      </div>

      <p class="election-summary-copy">${escapeHtml(gov.outcome_summary)}</p>

      <div class="cert-results-grid">
        ${certResults.map((r) => {
          const isWinner = String(r.result || '').toLowerCase().includes('elected');
          const tone = isWinner ? 'tone-cobalt' : 'tone-slate';
          return `
            <div class="cert-result-card ${tone}">
              <div class="cert-result-top">
                <div>
                  <span class="cert-candidate-name">${escapeHtml(r.candidate)}</span>
                  <span class="badge badge-neutral">${escapeHtml(r.party)}</span>
                </div>
                <span class="badge ${isWinner ? 'tone-sage' : 'badge-neutral'}">${escapeHtml(r.result)}</span>
              </div>
              <div class="cert-vote-row">
                <span class="cert-vote-pct mono">${Number(r.vote_pct).toFixed(2)}%</span>
                <span class="mono-meta">${Number(r.votes).toLocaleString('en-US')} certified votes</span>
              </div>
              <div class="revenue-track" aria-hidden="true">
                <div class="revenue-fill" style="width:${Math.min(100, Number(r.vote_pct))}%;background:${isWinner ? 'var(--tone-cobalt)' : 'var(--tone-slate)'}"></div>
              </div>
            </div>
          `;
        }).join('')}
      </div>
    </section>

    <!-- Cycle Headline Metrics -->
    <div class="highlights-strip election-kpis-strip">
      ${headlineCards.map((c) => `
        <div class="highlight-box">
          <div class="highlight-box-val">${escapeHtml(c.val)}</div>
          <div class="highlight-box-label">${escapeHtml(c.label)}</div>
          <p class="highlight-box-note">${escapeHtml(c.note)}</p>
        </div>
      `).join('')}
    </div>

    <!-- Historical Ad Spend Escalation -->
    ${histSpend.length > 0 ? `
      <section class="editorial-panel" style="margin-bottom:1.5rem" aria-labelledby="hist-ad-heading">
        <div class="oversight-block-header" style="margin-bottom:0.75rem">
          <h3 id="hist-ad-heading" class="oversight-block-title" style="font-size:1.15rem">Gubernatorial TV &amp; Digital Ad Spend Surge (2018–2026)</h3>
          <span class="mono-meta">Source: AdImpact</span>
        </div>
        <div class="ad-spend-bars">
          ${histSpend.map((h, i) => {
            const pct = Math.max(4, Math.round((Number(h.ad_spend_usd || 0) / maxHistSpend) * 100));
            const isRecord = i === histSpend.length - 1;
            return `
              <div class="ad-spend-row">
                <span class="ad-spend-cycle">${escapeHtml(h.cycle)}</span>
                <div class="revenue-track" aria-hidden="true">
                  <div class="revenue-fill" style="width:${pct}%;background:${isRecord ? 'var(--tone-teal)' : 'var(--ink-muted)'}"></div>
                </div>
                <span class="mono ad-spend-val">${escapeHtml(formatUsdCompact(h.ad_spend_usd))}</span>
              </div>
            `;
          }).join('')}
        </div>
      </section>
    ` : ''}

    <!-- 8 Gubernatorial Candidate Spending Cards -->
    <section class="election-subblock" aria-labelledby="gov-candidates-heading">
      <div class="oversight-block-header">
        <h3 id="gov-candidates-heading" class="oversight-block-title">2026 Gubernatorial Candidate Fundraising &amp; IE Spending (${candidates.length})</h3>
        <span class="badge tone-teal">Legal Political Activity — Not Fraud</span>
      </div>
      <div class="candidates-grid">
        ${candidates.map((cand) => {
          const isWon = String(cand.outcome || '').toLowerCase().includes('won');
          const isGeneral = String(cand.outcome || '').toLowerCase().includes('general');
          const outcomeTone = isWon ? 'tone-sage' : isGeneral ? 'tone-cobalt' : 'badge-neutral';
          return `
            <article class="candidate-card">
              <div class="candidate-card-head">
                <div>
                  <h4 class="candidate-name">${escapeHtml(cand.name)}</h4>
                  <p class="candidate-role">${escapeHtml(cand.role_background)}</p>
                </div>
                <span class="badge ${outcomeTone}">${escapeHtml(cand.outcome)}</span>
              </div>
              <div class="case-card-badges" style="margin-bottom:0">
                <span class="badge badge-neutral">${escapeHtml(cand.party)}</span>
                ${cand.primary_pct != null ? `<span class="badge badge-neutral mono">Primary: ${cand.primary_pct}%${cand.primary_votes ? ` (${Number(cand.primary_votes).toLocaleString('en-US')})` : ''}</span>` : ''}
                ${cand.general_pct != null ? `<span class="badge tone-cobalt mono">General: ${cand.general_pct}%</span>` : ''}
              </div>
              <div class="candidate-money-grid">
                <div>
                  <span class="dossier-fact-label">Committee Raised / Self</span>
                  <span class="mono candidate-money-val">${escapeHtml(formatUsdCompact(cand.committee_raised_usd))}</span>
                </div>
                <div>
                  <span class="dossier-fact-label">IE Support</span>
                  <span class="mono candidate-money-val">${cand.ie_support_usd ? escapeHtml(formatUsdCompact(cand.ie_support_usd)) : '$0'}</span>
                </div>
                <div>
                  <span class="dossier-fact-label">IE Oppose</span>
                  <span class="mono candidate-money-val">${cand.ie_oppose_usd ? escapeHtml(formatUsdCompact(cand.ie_oppose_usd)) : '$0'}</span>
                </div>
              </div>
              <p class="candidate-detail-note"><strong>Reported Total:</strong> ${escapeHtml(cand.committee_raised_display)}</p>
              <p class="candidate-detail-note"><strong>Donor Profile:</strong> ${escapeHtml(cand.donor_profile)}</p>
            </article>
          `;
        }).join('')}
      </div>
    </section>

    <!-- 7 Major Gubernatorial IE Committees -->
    <section class="election-subblock" aria-labelledby="gov-ies-heading">
      <div class="oversight-block-header">
        <h3 id="gov-ies-heading" class="oversight-block-title">Top Gubernatorial Independent Expenditure (IE) Committees (${ies.length})</h3>
        <span class="badge tone-teal">Legal Political Activity — Not Fraud</span>
      </div>
      <div class="ie-committees-grid">
        ${ies.map((ie) => {
          const isOppose = String(ie.position || '').toLowerCase() === 'oppose';
          return `
            <article class="ie-card">
              <div class="ie-card-top">
                <span class="badge ${isOppose ? 'tone-amber' : 'tone-teal'}">${escapeHtml(ie.position)} · ${escapeHtml(ie.target_candidate)}</span>
                <span class="mono ie-amount">${escapeHtml(formatUsdCompact(ie.amount_spent_usd))}</span>
              </div>
              <h4 class="ie-name">${escapeHtml(ie.committee_name)}</h4>
              <p class="ie-note">${escapeHtml(ie.amount_display)}</p>
              <p class="ie-funders"><strong>Major Funders:</strong> ${escapeHtml(ie.major_funders)}</p>
            </article>
          `;
        }).join('')}
      </div>
    </section>

    <!-- CDP vs. CAGOP & $1B+ Ballot / Legislative Highlights -->
    <section class="election-subblock" aria-labelledby="party-comp-heading">
      <div class="oversight-block-header">
        <h3 id="party-comp-heading" class="oversight-block-title">State Party Committees (CDP vs. CAGOP) &amp; $1B+ Nov 2026 Ballot Totals</h3>
        <span class="badge tone-teal">Legal Political Activity — Not Fraud</span>
      </div>
      <div class="party-comparison-grid">
        ${parties.map((p) => `
          <article class="editorial-panel party-card">
            <div class="ie-card-top" style="margin-bottom:0.45rem">
              <span class="badge ${p.party === 'Democratic' ? 'tone-cobalt' : 'tone-crimson'}">${escapeHtml(p.party)} Party Committee</span>
              <span class="badge tone-teal">Legal Political</span>
            </div>
            <h4 class="party-card-title">${escapeHtml(p.party_committee)}</h4>
            <div class="candidate-money-grid" style="margin-block:0.65rem">
              <div>
                <span class="dossier-fact-label">2025–26 Raised</span>
                <span class="mono candidate-money-val">${escapeHtml(formatUsdCompact(p.cycle_2025_2026_contributions_usd))}</span>
              </div>
              <div>
                <span class="dossier-fact-label">2025–26 Spent</span>
                <span class="mono candidate-money-val">${escapeHtml(formatUsdCompact(p.cycle_2025_2026_expenditures_usd))}</span>
              </div>
              <div>
                <span class="dossier-fact-label">Cash on Hand</span>
                <span class="mono candidate-money-val">${escapeHtml(formatUsdCompact(p.cash_on_hand_usd))}</span>
              </div>
            </div>
            <p class="candidate-detail-note">${escapeHtml(p.notable_2026_deployments)}</p>
            ${p.source_url ? `
              <div style="margin-top:0.65rem">
                <a href="${escapeHtml(p.source_url)}" target="_blank" rel="noopener noreferrer" class="btn-link-chip">CAL-ACCESS / Transparency USA ↗</a>
              </div>
            ` : ''}
          </article>
        `).join('')}
      </div>

      ${highlights.length > 0 ? `
        <div class="editorial-panel" style="margin-top:1rem">
          <h4 style="margin:0 0 0.5rem;font-family:var(--font-serif);font-size:1.08rem">2026 Statewide Ballot ($1B+) &amp; Legislative Spending Highlights</h4>
          <ul class="editorial-list">
            ${highlights.map((item) => `<li>${escapeHtml(item)}</li>`).join('')}
          </ul>
        </div>
      ` : ''}
    </section>

    <!-- Searchable / Sector-Filterable Grid of Top 12 California PACs & IE Coalitions -->
    <section class="election-subblock" aria-labelledby="top-pacs-heading">
      <div class="oversight-block-header">
        <h3 id="top-pacs-heading" class="oversight-block-title">Top California PACs &amp; Independent Expenditure Coalitions (${(topPacs || []).length})</h3>
        <span class="badge tone-teal"><span class="badge-dot" aria-hidden="true"></span>Legal Political Activity — Not Fraud</span>
      </div>

      <div class="filter-bar">
        <div class="filter-field">
          <label for="pac-sector-filter">Sector</label>
          <select id="pac-sector-filter">
            <option value="all">All Sectors (${(topPacs || []).length})</option>
            ${pacSectors.map((sec) => `<option value="${escapeHtml(sec)}">${escapeHtml(sec)}</option>`).join('')}
          </select>
        </div>
        <div class="filter-field filter-field-grow">
          <label for="pac-search-input">Search PACs, priorities, or budget nexus</label>
          <input type="search" id="pac-search-input" placeholder="e.g., Prop 40, CTA, SEIU, CalChamber, Tech, Real Estate…">
        </div>
        <button type="button" id="pac-reset-btn" class="btn-secondary">Reset</button>
      </div>

      <p class="mono-meta" id="pac-count-status" role="status" style="margin-bottom:0.85rem"></p>
      <div class="pacs-grid" id="pacs-cards-grid"></div>
    </section>
  `;
}

export function renderPoliticsExplorer(
  container,
  politics,
  {
    onSelectCorruption,
    onSelectSpender,
    onSelectMeasure,
    onOpenCase,
    onOpenEntity,
    casesById,
    entitiesById,
  } = {}
) {
  let partyFilter = 'All';
  let statusFilter = 'All';
  let eraFilter = 'all';
  let chartsMounted = false;
  const corrEraOrder = ['2018–2026', '2010–2017', '2000–2009'];

  const prop40 = politics.ballot_measure_spending.find((m) => m.proposition.includes('40'));
  const prop3 = politics.ballot_measure_spending.find((m) => m.proposition.includes('Proposition 3'));
  const aggLobby = politics.top_lobbying_spenders.find((s) => s.is_aggregate);
  const beh = politics.behested_payments;
  const topPacs = politics.top_pacs_ies || [];
  const vendorMatrix = politics.vendor_political_matrix || [];

  container.innerHTML = `
    <div class="tabs-container" id="politics-tabs">
      <div class="tablist tablist-scroll" role="tablist" aria-label="Political money, elections, vendors, and corruption views">
        <button type="button" role="tab" id="tab-corruption" aria-selected="true" tabindex="0">
          Verified Corruption &amp; Bribery (${politics.corruption_cases.length})
        </button>
        <button type="button" role="tab" id="tab-lobbying" aria-selected="false" tabindex="-1">
          Legal Lobbying &amp; Ballots
        </button>
        <button type="button" role="tab" id="tab-election-2026" aria-selected="false" tabindex="-1">
          2026 Election &amp; Top PACs
        </button>
        <button type="button" role="tab" id="tab-vendor-matrix" aria-selected="false" tabindex="-1">
          Vendors vs. Political Footprint (${vendorMatrix.length})
        </button>
        <button type="button" role="tab" id="tab-nexus" aria-selected="false" tabindex="-1">
          Budget Nexus &amp; Behested Payments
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
            <div class="filter-field">
              <label for="corr-era-filter">Historical Era</label>
              <select id="corr-era-filter">
                <option value="all">All Eras (2000–2026)</option>
                ${corrEraOrder.map((era) => {
                  const cnt = politics.corruption_cases.filter((c) => c.era === era).length;
                  return `<option value="${escapeHtml(era)}">${escapeHtml(era)} (${cnt})</option>`;
                }).join('')}
              </select>
            </div>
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

      <!-- TAB 3: 2026 ELECTION & TOP PACS -->
      <div role="tabpanel" id="panel-election-2026" aria-labelledby="tab-election-2026" hidden="until-found">
        <div class="tab-panel-body">
          ${renderElection2026Html(politics.election_2026_money, topPacs)}
        </div>
      </div>

      <!-- TAB 4: VENDORS VS. POLITICAL FOOTPRINT (12) -->
      <div role="tabpanel" id="panel-vendor-matrix" aria-labelledby="tab-vendor-matrix" hidden="until-found">
        <div class="tab-panel-body">
          <div class="framing-banner tone-teal">
            <div class="framing-banner-top">
              <span class="badge tone-teal"><span class="badge-dot" aria-hidden="true"></span>Strict Separation · No Quid Pro Quo Implied</span>
              <span class="mono-meta">${vendorMatrix.length} Major California State &amp; Local Contractors</span>
            </div>
            <p style="margin:0.45rem 0 0">
              Cross-references California's largest IT integrators, Medi-Cal managed care insurers, heavy-civil rail builders, and regulated
              utilities across three strictly separated columns: <strong>Public Contracts Received</strong>, <strong>Audited Overruns / Settlements</strong>,
              and <strong>Legal Political Footprint</strong>. Documented Sacramento lobbying and PAC giving are constitutionally protected and do
              not establish any illegal quid pro quo.
            </p>
          </div>

          <div class="filter-bar">
            <div class="filter-field">
              <label for="vendor-sector-filter">Contractor Sector</label>
              <select id="vendor-sector-filter">
                ${VENDOR_SECTOR_GROUPS.map((g) => `<option value="${escapeHtml(g.id)}">${escapeHtml(g.label)}</option>`).join('')}
              </select>
            </div>
            <div class="filter-field filter-field-grow">
              <label for="vendor-search-input">Search vendor, agency, overrun finding, or PAC</label>
              <input type="search" id="vendor-search-input" placeholder="e.g., Deloitte, Centene, Tutor Perini, PG&amp;E, EDD, HSR…">
            </div>
            <button type="button" id="vendor-reset-btn" class="btn-secondary">Reset</button>
          </div>

          <p class="mono-meta" id="vendor-count-status" role="status" style="margin-bottom:0.85rem"></p>

          <div tabindex="0" role="region" aria-labelledby="vendor-matrix-caption" class="table-wrapper vendor-matrix-wrapper">
            <table class="vendor-matrix-table">
              <caption id="vendor-matrix-caption">
                Major California Public Contractors: Public Contract Scale vs. Audited Overruns/Settlements vs. Lawful Political Activity (12 Vendors)
              </caption>
              <thead>
                <tr>
                  <th scope="col">Contractor &amp; Agencies</th>
                  <th scope="col">Public Contracts Received</th>
                  <th scope="col">Audited Overruns &amp; Settlements</th>
                  <th scope="col">Legal Political Footprint (Not Fraud)</th>
                </tr>
              </thead>
              <tbody id="vendor-matrix-tbody"></tbody>
            </table>
          </div>
        </div>
      </div>

      <!-- TAB 5: PUBLIC-BUDGET NEXUS & BEHESTED PAYMENTS -->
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
  const tablistEl = tabsContainer.querySelector('[role="tablist"]');
  const tabButtons = [...tabsContainer.querySelectorAll('[role="tab"]')];
  const tabPanels = [...tabsContainer.querySelectorAll('[role="tabpanel"]')];

  // Fallback for scrollability edge fades when animation-timeline: scroll() is unsupported
  if (tablistEl && typeof CSS !== 'undefined' && !CSS.supports('animation-timeline', 'scroll()')) {
    const first = tablistEl.firstElementChild;
    const last = tablistEl.lastElementChild;
    if (first && last && 'IntersectionObserver' in window) {
      const obs = new IntersectionObserver(
        (entries) => {
          for (const { target, intersectionRatio } of entries) {
            tablistEl.classList.toggle(target === first ? 'more-start' : 'more-end', intersectionRatio < 1);
          }
        },
        { root: tablistEl, threshold: 1, rootMargin: '1px' }
      );
      obs.observe(first);
      obs.observe(last);
    }
  }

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
    if (index < 0 || index >= tabButtons.length) return;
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

    // Keep selected tab visible within single-row horizontal scroller without scrolling page
    try {
      tabButtons[index].scrollIntoView({ block: 'nearest', inline: 'nearest', container: 'nearest' });
    } catch {
      tabButtons[index].scrollIntoView({ block: 'nearest', inline: 'nearest' });
    }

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

  // =========================================================================
  // Tab 1 Filtering & Rendering (Corruption & Bribery)
  // =========================================================================
  const eraSel = container.querySelector('#corr-era-filter');
  const partyPills = container.querySelector('#corr-party-pills');
  const statusPills = container.querySelector('#corr-status-pills');
  const corrStatusEl = container.querySelector('#corr-count-status');
  const corrGridEl = container.querySelector('#corruption-cards-grid');

  const CORR_PAGE_SIZE = 18;
  let corrVisibleLimit = CORR_PAGE_SIZE;
  let corrFilteredList = [];

  let corrDisclosure = container.querySelector('#corr-disclosure');
  if (!corrDisclosure && corrGridEl?.parentNode) {
    corrDisclosure = document.createElement('div');
    corrDisclosure.id = 'corr-disclosure';
    corrDisclosure.className = 'cards-disclosure';
    corrGridEl.parentNode.insertBefore(corrDisclosure, corrGridEl.nextSibling);
  }

  function renderCorruptionCards() {
    const filtered = politics.corruption_cases.filter((c) => {
      if (eraFilter !== 'all' && c.era !== eraFilter) return false;
      if (!matchesParty(c.party, partyFilter)) return false;
      if (statusFilter !== 'All' && c.status_bucket !== statusFilter) return false;
      return true;
    });
    corrFilteredList = filtered;

    const visible = filtered.slice(0, corrVisibleLimit);
    corrStatusEl.textContent = `Showing ${visible.length} of ${filtered.length} matching legal & enforcement cases (${politics.corruption_cases.length} total)${eraFilter !== 'all' ? ` · Era ${eraFilter}` : ''}`;

    if (filtered.length === 0) {
      corrGridEl.innerHTML = '<p class="mono-meta">No cases match the selected era, party, and disposition filters.</p>';
      if (corrDisclosure) {
        corrDisclosure.innerHTML = '';
        corrDisclosure.hidden = true;
      }
      return;
    }

    corrGridEl.innerHTML = visible.map((c) => {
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
            ${c.era ? `<span class="badge badge-era mono">${escapeHtml(c.era)}</span>` : ''}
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

    if (corrDisclosure) {
      if (filtered.length > CORR_PAGE_SIZE) {
        const remaining = Math.max(0, filtered.length - visible.length);
        corrDisclosure.hidden = false;
        corrDisclosure.innerHTML = `
          <span class="mono-meta">Showing ${visible.length} of ${filtered.length} matching legal cases</span>
          <div class="disclosure-btn-group">
            ${remaining > 0 ? `<button type="button" id="corr-load-more-btn" class="btn-disclosure">Load ${Math.min(CORR_PAGE_SIZE, remaining)} More</button>` : ''}
            <button type="button" id="corr-show-all-btn" class="btn-disclosure btn-disclosure-subtle" aria-expanded="${remaining === 0 ? 'true' : 'false'}">
              ${remaining === 0 ? `Collapse to Top ${CORR_PAGE_SIZE}` : `Show All ${filtered.length}`}
            </button>
          </div>
        `;
      } else {
        corrDisclosure.innerHTML = '';
        corrDisclosure.hidden = true;
      }
    }
  }

  corrDisclosure?.addEventListener('click', (e) => {
    if (e.target.closest('#corr-load-more-btn')) {
      corrVisibleLimit += CORR_PAGE_SIZE;
      renderCorruptionCards();
      return;
    }
    if (e.target.closest('#corr-show-all-btn')) {
      corrVisibleLimit = corrVisibleLimit >= corrFilteredList.length ? CORR_PAGE_SIZE : corrFilteredList.length;
      renderCorruptionCards();
    }
  });

  eraSel?.addEventListener('change', () => {
    eraFilter = eraSel.value || 'all';
    corrVisibleLimit = CORR_PAGE_SIZE;
    renderCorruptionCards();
  });

  partyPills.addEventListener('click', (e) => {
    const btn = e.target.closest('[data-party]');
    if (!btn) return;
    partyFilter = btn.dataset.party;
    corrVisibleLimit = CORR_PAGE_SIZE;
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
    corrVisibleLimit = CORR_PAGE_SIZE;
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
    if (found && onSelectCorruption) onSelectCorruption(found, corrFilteredList);
  });

  renderCorruptionCards();

  // =========================================================================
  // Tab 3 Filtering & Rendering (Top 12 California PACs & IE Coalitions)
  // =========================================================================
  const pacSectorSel = container.querySelector('#pac-sector-filter');
  const pacSearchInput = container.querySelector('#pac-search-input');
  const pacResetBtn = container.querySelector('#pac-reset-btn');
  const pacStatusEl = container.querySelector('#pac-count-status');
  const pacGridEl = container.querySelector('#pacs-cards-grid');

  function renderPacsGrid() {
    if (!pacGridEl) return;
    const sectorVal = pacSectorSel?.value || 'all';
    const q = (pacSearchInput?.value || '').trim().toLowerCase();

    const filtered = topPacs.filter((p) => {
      if (sectorVal !== 'all' && p.sector !== sectorVal) return false;
      if (q) {
        const hay = `${p.name} ${p.sector} ${p.political_orientation} ${p.policy_priorities} ${p.public_budget_nexus} ${p.verified_spend_display}`.toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });

    if (pacStatusEl) {
      pacStatusEl.textContent = `Showing ${filtered.length} of ${topPacs.length} major California PACs & IE coalitions (All legal political activity)`;
    }

    if (filtered.length === 0) {
      pacGridEl.innerHTML = '<p class="mono-meta">No PACs match the active search or sector filter.</p>';
      return;
    }

    pacGridEl.innerHTML = filtered.map((p) => {
      const linkedEnt = p.linked_entity_id && entitiesById ? entitiesById.get(p.linked_entity_id) : null;
      return `
        <article class="pac-card">
          <div>
            <div class="case-card-badges">
              <span class="badge tone-teal"><span class="badge-dot" aria-hidden="true"></span>Legal Political Activity — Not Fraud</span>
              <span class="badge badge-neutral">${escapeHtml(p.sector)}</span>
            </div>
            <h4 class="pac-card-name">${escapeHtml(p.name)}</h4>
            <p class="pac-card-spend mono">${escapeHtml(formatUsdCompact(p.verified_spend_usd))} · ${escapeHtml(p.documented_period)}</p>
            <p class="pac-card-meta">${escapeHtml(p.political_orientation)}</p>
            <p class="pac-card-detail"><strong>Verified Spend:</strong> ${escapeHtml(p.verified_spend_display)}</p>
            <p class="pac-card-detail"><strong>Policy Priorities:</strong> ${escapeHtml(p.policy_priorities)}</p>
            <p class="pac-card-detail"><strong>Public-Budget Nexus:</strong> ${escapeHtml(p.public_budget_nexus)}</p>
          </div>
          <div class="case-card-footer">
            <div class="dossier-crosslinks">
              ${linkedEnt ? `<button type="button" class="btn-link-chip" data-pol-entity="${escapeHtml(linkedEnt.id)}">Entity Profile →</button>` : ''}
              ${p.source_url ? `<a href="${escapeHtml(p.source_url)}" target="_blank" rel="noopener noreferrer" class="btn-link-chip">${escapeHtml(p.source_label || 'Primary Source')} ↗</a>` : ''}
            </div>
          </div>
        </article>
      `;
    }).join('');
  }

  pacSectorSel?.addEventListener('change', renderPacsGrid);
  pacSearchInput?.addEventListener('input', renderPacsGrid);
  pacResetBtn?.addEventListener('click', () => {
    if (pacSectorSel) pacSectorSel.value = 'all';
    if (pacSearchInput) pacSearchInput.value = '';
    renderPacsGrid();
  });
  pacGridEl?.addEventListener('click', (e) => {
    const entBtn = e.target.closest('[data-pol-entity]');
    if (!entBtn || !onOpenEntity || !entitiesById) return;
    const ent = entitiesById.get(entBtn.dataset.polEntity);
    if (ent) onOpenEntity(ent);
  });

  renderPacsGrid();

  // =========================================================================
  // Tab 4 Filtering & Rendering (Vendors vs. Political Footprint Matrix)
  // =========================================================================
  const vendorSectorSel = container.querySelector('#vendor-sector-filter');
  const vendorSearchInput = container.querySelector('#vendor-search-input');
  const vendorResetBtn = container.querySelector('#vendor-reset-btn');
  const vendorStatusEl = container.querySelector('#vendor-count-status');
  const vendorTbody = container.querySelector('#vendor-matrix-tbody');

  function renderVendorMatrix() {
    if (!vendorTbody) return;
    const grpVal = vendorSectorSel?.value || 'all';
    const q = (vendorSearchInput?.value || '').trim().toLowerCase();

    const filtered = vendorMatrix.filter((v) => {
      if (grpVal !== 'all' && classifyVendorGroup(v.sector) !== grpVal) return false;
      if (q) {
        const agencies = (v.public_contract_funding?.primary_agencies || []).join(' ');
        const hay = `${v.vendor_name} ${v.sector} ${agencies} ${v.public_contract_funding?.verified_scale_display || ''} ${v.audited_overruns_or_findings || ''} ${v.legal_political_footprint?.summary || ''}`.toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });

    if (vendorStatusEl) {
      vendorStatusEl.textContent = `Showing ${filtered.length} of ${vendorMatrix.length} major California public contractors`;
    }

    if (filtered.length === 0) {
      vendorTbody.innerHTML = '<tr><td colspan="4" class="mono-meta" style="padding:1rem">No state contractors match the active filters.</td></tr>';
      return;
    }

    vendorTbody.innerHTML = filtered.map((v) => {
      const linkedEnt = v.linked_entity_id && entitiesById ? entitiesById.get(v.linked_entity_id) : null;
      const linkedCases = (v.linked_case_ids || [])
        .map((id) => (casesById ? casesById.get(id) : null))
        .filter(Boolean);
      const agencies = v.public_contract_funding?.primary_agencies || [];
      const sources = Array.isArray(v.sources) ? v.sources : [];

      return `
        <tr>
          <th scope="row">
            <div class="vendor-row-head">
              <span class="vendor-name">${escapeHtml(v.vendor_name)}</span>
              <span class="vendor-sector">${escapeHtml(v.sector)}</span>
              <div class="entity-tags" style="margin-top:0.4rem">
                ${agencies.map((a) => `<span class="entity-tag">${escapeHtml(a)}</span>`).join('')}
              </div>
              <div class="dossier-crosslinks" style="margin-top:0.55rem">
                ${linkedEnt ? `<button type="button" class="btn-link-chip" data-vendor-entity="${escapeHtml(linkedEnt.id)}">Entity Profile →</button>` : ''}
                ${linkedCases.map((c) => `<button type="button" class="btn-link-chip" data-vendor-case="${escapeHtml(c.id)}">${escapeHtml(c.short_title)} →</button>`).join('')}
              </div>
            </div>
          </th>
          <td class="vendor-col-contracts">
            <p class="vendor-cell-copy">${escapeHtml(v.public_contract_funding?.verified_scale_display || '')}</p>
          </td>
          <td class="vendor-col-overruns">
            <p class="vendor-cell-copy">${escapeHtml(v.audited_overruns_or_findings || '')}</p>
          </td>
          <td class="vendor-col-political">
            <span class="badge tone-teal" style="margin-bottom:0.4rem"><span class="badge-dot" aria-hidden="true"></span>Legal Political Activity — Not Fraud</span>
            <p class="vendor-cell-copy">${escapeHtml(v.legal_political_footprint?.summary || '')}</p>
            ${v.legal_political_footprint?.quid_pro_quo_note ? `
              <p class="vendor-qpq-note">${escapeHtml(v.legal_political_footprint.quid_pro_quo_note)}</p>
            ` : ''}
            ${sources.length > 0 ? `
              <div class="dossier-crosslinks" style="margin-top:0.5rem">
                ${sources.slice(0, 3).map((src) => {
                  const url = typeof src === 'string' ? src : src?.url;
                  const label = typeof src === 'string' ? formatDomainFromUrl(src) : (src?.publisher || 'Source');
                  return url ? `<a href="${escapeHtml(url)}" target="_blank" rel="noopener noreferrer" class="btn-link-chip">${escapeHtml(label)} ↗</a>` : '';
                }).join('')}
              </div>
            ` : ''}
          </td>
        </tr>
      `;
    }).join('');
  }

  vendorSectorSel?.addEventListener('change', renderVendorMatrix);
  vendorSearchInput?.addEventListener('input', renderVendorMatrix);
  vendorResetBtn?.addEventListener('click', () => {
    if (vendorSectorSel) vendorSectorSel.value = 'all';
    if (vendorSearchInput) vendorSearchInput.value = '';
    renderVendorMatrix();
  });

  vendorTbody?.addEventListener('click', (e) => {
    const caseBtn = e.target.closest('[data-vendor-case]');
    if (caseBtn && onOpenCase && casesById) {
      const c = casesById.get(caseBtn.dataset.vendorCase);
      if (c) onOpenCase(c);
      return;
    }
    const entBtn = e.target.closest('[data-vendor-entity]');
    if (entBtn && onOpenEntity && entitiesById) {
      const ent = entitiesById.get(entBtn.dataset.vendorEntity);
      if (ent) onOpenEntity(ent);
    }
  });

  renderVendorMatrix();

  return {
    activateTab(index) {
      selectTab(index);
    },
  };
}
