/**
 * Native <dialog> Editorial Dossier Modal
 * Supports Audit Case Dossiers, Corruption Case Dossiers, Entity Cross-Audit Profiles,
 * Sankey Flow Details, Lobbying Spender Details, and Ballot Measure Details.
 */

export function escapeHtml(value) {
  if (value === null || value === undefined) return '';
  return String(value)
    .replaceAll('&', '&amp;')
    .replaceAll('<', '&lt;')
    .replaceAll('>', '&gt;')
    .replaceAll('"', '&quot;')
    .replaceAll("'", '&#39;');
}

export function formatUsdCompact(num) {
  if (num === null || num === undefined || Number.isNaN(Number(num))) return '—';
  const n = Number(num);
  const abs = Math.abs(n);
  const sign = n < 0 ? '-' : '';
  if (abs >= 1e9) {
    const v = abs / 1e9;
    return `${sign}$${v >= 100 ? v.toFixed(0) : v >= 10 ? v.toFixed(1) : v.toFixed(2)}B`;
  }
  if (abs >= 1e6) {
    const v = abs / 1e6;
    return `${sign}$${v >= 100 ? v.toFixed(0) : v >= 10 ? v.toFixed(1) : v.toFixed(2)}M`;
  }
  if (abs >= 1e3) {
    return `${sign}$${(abs / 1e3).toFixed(0)}K`;
  }
  return `${sign}$${abs.toLocaleString('en-US')}`;
}

export function formatRangeShort(low, high) {
  if (low == null && high == null) return '—';
  if (low != null && high != null && low !== high) {
    return `${formatUsdCompact(low)}–${formatUsdCompact(high)}`;
  }
  return formatUsdCompact(high ?? low);
}

function renderSourcesList(sources) {
  if (!Array.isArray(sources) || sources.length === 0) {
    return '<p class="mono-meta">No direct primary sources attached.</p>';
  }
  const items = sources.map((src) => {
    const safeUrl = typeof src.url === 'string' && /^https?:\/\//i.test(src.url) ? src.url : '#';
    const metaParts = [src.publisher, src.date, src.report_id ? `Report ${src.report_id}` : '']
      .filter(Boolean)
      .map(escapeHtml)
      .join(' · ');
    return `
      <li>
        <a href="${escapeHtml(safeUrl)}" target="_blank" rel="noopener noreferrer">${escapeHtml(src.title)}</a>
        ${metaParts ? `<span class="dossier-sources-meta">${metaParts}</span>` : ''}
      </li>
    `;
  });
  return `<ul class="dossier-sources">${items.join('')}</ul>`;
}

function renderMoneyFlowSteps(flowText) {
  if (!flowText) return '';
  const parts = String(flowText).split(/\s*->\s*/).filter(Boolean);
  if (parts.length <= 1) {
    return `<div class="money-flow-chain"><span class="money-flow-label">Documented Money Flow</span><div>${escapeHtml(flowText)}</div></div>`;
  }
  const stepsHtml = parts
    .map((step, i) => `${i > 0 ? '<span class="flow-arrow" aria-hidden="true">→</span>' : ''}<span class="flow-step">${escapeHtml(step)}</span>`)
    .join('');
  return `
    <div class="money-flow-chain">
      <span class="money-flow-label">Documented Money Flow</span>
      <div class="flow-steps">${stepsHtml}</div>
    </div>
  `;
}

export function createDossierDialog(dialogEl, dataset, lookups) {
  const headerEl = dialogEl.querySelector('.dossier-header');
  const kickerEl = dialogEl.querySelector('#dossier-dialog-kicker');
  const titleEl = dialogEl.querySelector('#dossier-dialog-title');
  const bodyEl = dialogEl.querySelector('#dossier-dialog-body');
  const closeBtn = dialogEl.querySelector('#dossier-close-btn');

  // Journalist Toolbar (Copy Link, Copy Citation, Prev/Next Dossier Navigation)
  let toolbarEl = dialogEl.querySelector('#dossier-journalist-toolbar');
  if (!toolbarEl && headerEl) {
    toolbarEl = document.createElement('div');
    toolbarEl.id = 'dossier-journalist-toolbar';
    toolbarEl.className = 'dossier-toolbar';
    toolbarEl.innerHTML = `
      <div class="dossier-toolbar-nav" id="dossier-nav-group" hidden>
        <button type="button" class="dossier-tool-btn" id="dossier-prev-btn" aria-label="Previous dossier">← Prev</button>
        <span class="dossier-nav-pos mono" id="dossier-nav-pos"></span>
        <button type="button" class="dossier-tool-btn" id="dossier-next-btn" aria-label="Next dossier">Next →</button>
      </div>
      <div class="dossier-toolbar-actions">
        <button type="button" class="dossier-tool-btn" id="dossier-copy-link-btn">Copy Link</button>
        <button type="button" class="dossier-tool-btn" id="dossier-copy-cite-btn">Copy Citation</button>
      </div>
    `;
    headerEl.appendChild(toolbarEl);
  }

  const navGroupEl = dialogEl.querySelector('#dossier-nav-group');
  const prevBtn = dialogEl.querySelector('#dossier-prev-btn');
  const nextBtn = dialogEl.querySelector('#dossier-next-btn');
  const navPosEl = dialogEl.querySelector('#dossier-nav-pos');
  const copyLinkBtn = dialogEl.querySelector('#dossier-copy-link-btn');
  const copyCiteBtn = dialogEl.querySelector('#dossier-copy-cite-btn');

  let currentMeta = {
    shareUrl: window.location.href,
    citationText: '',
    navList: null,
    navIndex: -1,
    onNavigate: null,
  };

  async function copyWithFeedback(btn, text, successLabel) {
    const original = btn.dataset.origLabel || btn.textContent;
    btn.dataset.origLabel = original;
    try {
      if (navigator.clipboard?.writeText) {
        await navigator.clipboard.writeText(text);
      } else {
        const ta = document.createElement('textarea');
        ta.value = text;
        ta.style.position = 'fixed';
        ta.style.opacity = '0';
        document.body.appendChild(ta);
        ta.select();
        document.execCommand('copy');
        ta.remove();
      }
      btn.textContent = successLabel;
      btn.classList.add('is-copied');
      window.setTimeout(() => {
        btn.textContent = original;
        btn.classList.remove('is-copied');
      }, 1800);
    } catch {
      btn.textContent = 'Copy failed';
      window.setTimeout(() => {
        btn.textContent = original;
      }, 1500);
    }
  }

  copyLinkBtn?.addEventListener('click', () => {
    copyWithFeedback(copyLinkBtn, currentMeta.shareUrl || window.location.href, 'Link Copied ✓');
  });

  copyCiteBtn?.addEventListener('click', () => {
    const fallback = `California Public Spending Audit (2026). "${titleEl.textContent}." ${currentMeta.shareUrl || window.location.href}`;
    copyWithFeedback(copyCiteBtn, currentMeta.citationText || fallback, 'Citation Copied ✓');
  });

  function stepModal(delta) {
    if (!currentMeta.navList || currentMeta.navList.length <= 1 || !currentMeta.onNavigate) return;
    const len = currentMeta.navList.length;
    const nextIdx = (currentMeta.navIndex + delta + len) % len;
    currentMeta.onNavigate(currentMeta.navList[nextIdx], currentMeta.navList);
  }

  prevBtn?.addEventListener('click', () => stepModal(-1));
  nextBtn?.addEventListener('click', () => stepModal(1));

  dialogEl.addEventListener('keydown', (e) => {
    if (!dialogEl.open) return;
    const tag = document.activeElement?.tagName;
    if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT') return;
    if (e.key === 'ArrowLeft') {
      e.preventDefault();
      stepModal(-1);
    } else if (e.key === 'ArrowRight') {
      e.preventDefault();
      stepModal(1);
    }
  });

  closeBtn.addEventListener('click', () => {
    dialogEl.close('close-button');
  });

  dialogEl.addEventListener('close', () => {
    dialogEl.returnValue = '';
  });

  // Fallback for browsers without native <dialog closedby="any"> (per Modern Web Guidance)
  if (!('closedBy' in HTMLDialogElement.prototype)) {
    const isOutside = (e) => {
      const r = dialogEl.getBoundingClientRect();
      return e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom;
    };
    let pressedOutside = false;
    dialogEl.addEventListener('pointerdown', (e) => {
      pressedOutside = isOutside(e);
    });
    dialogEl.addEventListener('pointerup', (e) => {
      if (pressedOutside && isOutside(e)) dialogEl.close('backdrop');
      pressedOutside = false;
    });
  }

  function showModalWithContent(kickerHtml, titleText, bodyHtml, meta = {}) {
    kickerEl.innerHTML = kickerHtml;
    titleEl.textContent = titleText;
    bodyEl.innerHTML = bodyHtml;
    bodyEl.scrollTop = 0;

    const baseOrigin = 'https://california.co-dex.io';
    const shareUrl = meta.sharePath ? `${baseOrigin}${meta.sharePath}` : window.location.href;
    const asOf = dataset?.meta?.as_of_date || 'December 2026';
    const citationText =
      meta.citationText ||
      `California Public Spending Audit (${asOf}). "${titleText}." Primary-source verified audit dossier. ${shareUrl}`;

    currentMeta = {
      shareUrl,
      citationText,
      navList: Array.isArray(meta.navList) && meta.navList.length > 1 ? meta.navList : null,
      navIndex: typeof meta.navIndex === 'number' ? meta.navIndex : -1,
      onNavigate: typeof meta.onNavigate === 'function' ? meta.onNavigate : null,
    };

    if (navGroupEl && navPosEl) {
      if (currentMeta.navList && currentMeta.navIndex >= 0) {
        navGroupEl.hidden = false;
        navPosEl.textContent = `${currentMeta.navIndex + 1} / ${currentMeta.navList.length}`;
      } else {
        navGroupEl.hidden = true;
      }
    }

    if (!dialogEl.open) {
      dialogEl.showModal();
    }
    closeBtn.focus();
  }

  // Event delegation for cross-linking inside the dialog body
  bodyEl.addEventListener('click', (e) => {
    const caseBtn = e.target.closest('[data-open-case]');
    if (caseBtn) {
      const targetCase = lookups.casesById.get(caseBtn.dataset.openCase);
      if (targetCase) openCase(targetCase);
      return;
    }
    const entityBtn = e.target.closest('[data-open-entity]');
    if (entityBtn) {
      const targetEntity = lookups.entitiesById.get(entityBtn.dataset.openEntity);
      if (targetEntity) openEntity(targetEntity);
      return;
    }
    const corrBtn = e.target.closest('[data-open-corruption]');
    if (corrBtn) {
      const targetCorr = lookups.corruptionById.get(corrBtn.dataset.openCorruption);
      if (targetCorr) openCorruptionCase(targetCorr);
      return;
    }
    const netNodeBtn = e.target.closest('[data-open-network-node]');
    if (netNodeBtn && dataset.network_graph) {
      const targetNode = dataset.network_graph.nodes.find((n) => n.id === netNodeBtn.dataset.openNetworkNode);
      if (targetNode) openNetworkDetail('node', targetNode, { graph: dataset.network_graph });
    }
  });

  function openCase(caseItem, navList = null) {
    if (!caseItem) return;
    const tax = lookups.taxonomyMap.get(caseItem.taxonomy_id);
    const toneClass = tax ? `tone-${tax.color_key}` : 'tone-slate';

    const kickerHtml = `
      <span class="badge ${toneClass}"><span class="badge-dot" aria-hidden="true"></span>${escapeHtml(tax ? tax.label : caseItem.severity_label)}</span>
      <span class="badge badge-neutral">${escapeHtml(caseItem.domain)}</span>
      ${caseItem.is_subset ? '<span class="badge tone-amber">Subset Case — Do Not Double-Count</span>' : ''}
      ${caseItem.private_insurer_excluded ? '<span class="badge tone-amber">Private-Insurer Portion Excluded</span>' : ''}
    `;

    const notices = [];
    if (caseItem.is_subset && caseItem.subset_of) {
      const parent = lookups.casesById.get(caseItem.subset_of);
      notices.push(`
        <div class="presumption-notice">
          <strong>Non-Additive Subset Notice:</strong> This case is a verified subset of
          ${parent ? `<button type="button" class="btn-link-chip" data-open-case="${escapeHtml(parent.id)}">${escapeHtml(parent.short_title)}</button>` : escapeHtml(caseItem.subset_of)}.
          Exclude when summing fraud figures.
        </div>
      `);
    }
    if (caseItem.private_insurer_excluded && caseItem.private_insurer_excluded_note) {
      notices.push(`
        <div class="presumption-notice">
          <strong>Public vs. Private Boundary:</strong> ${escapeHtml(caseItem.private_insurer_excluded_note)}
        </div>
      `);
    }
    if (caseItem.overlap_note) {
      notices.push(`
        <div class="framing-banner tone-slate" style="margin-bottom:0">
          <strong>Scope &amp; Overlap Note:</strong> ${escapeHtml(caseItem.overlap_note)}
        </div>
      `);
    }

    const recipientsHtml = Array.isArray(caseItem.where_money_went) && caseItem.where_money_went.length > 0
      ? `<div class="dossier-recipient-list">${caseItem.where_money_went.map((r) => `
          <div class="dossier-recipient">
            <div class="dossier-recipient-head">
              <span class="dossier-recipient-name">${escapeHtml(r.entity)}</span>
              ${r.entity_type ? `<span class="dossier-recipient-type">${escapeHtml(r.entity_type)}</span>` : ''}
            </div>
            <p>${escapeHtml(r.role)}</p>
            ${r.amount_note ? `<p class="dossier-recipient-amount">${escapeHtml(r.amount_note)}</p>` : ''}
          </div>
        `).join('')}</div>`
      : '<p>No itemized recipient breakdown available.</p>';

    const findingsHtml = Array.isArray(caseItem.oversight_findings) && caseItem.oversight_findings.length > 0
      ? `<ul class="editorial-list">${caseItem.oversight_findings.map((f) => `<li>${escapeHtml(f)}</li>`).join('')}</ul>`
      : '<p>No itemized findings listed.</p>';

    const linkedEntities = dataset.entity_directory.filter((ent) =>
      Array.isArray(ent.case_ids) && ent.case_ids.includes(caseItem.id)
    );

    const bodyHtml = `
      ${notices.join('')}

      <div class="dossier-facts-grid">
        <div>
          <div class="dossier-fact-label">Verified Amount / Range</div>
          <div class="dossier-fact-value mono">${escapeHtml(formatRangeShort(caseItem.amount_low_usd, caseItem.amount_high_usd))}</div>
        </div>
        <div>
          <div class="dossier-fact-label">Primary Agency</div>
          <div class="dossier-fact-value">${escapeHtml(caseItem.agency)}</div>
        </div>
        <div>
          <div class="dossier-fact-label">Timeframe</div>
          <div class="dossier-fact-value">${escapeHtml(caseItem.timeframe)}</div>
        </div>
        <div>
          <div class="dossier-fact-label">Region</div>
          <div class="dossier-fact-value">${escapeHtml(caseItem.region)}</div>
        </div>
        ${caseItem.original_estimate_usd != null ? `
          <div>
            <div class="dossier-fact-label">Original Estimate</div>
            <div class="dossier-fact-value mono">${escapeHtml(formatUsdCompact(caseItem.original_estimate_usd))}</div>
          </div>
        ` : ''}
        ${caseItem.recovered_usd != null ? `
          <div>
            <div class="dossier-fact-label">Verified Recovery</div>
            <div class="dossier-fact-value mono" style="color:var(--tone-sage)">${escapeHtml(formatUsdCompact(caseItem.recovered_usd))}</div>
          </div>
        ` : ''}
      </div>

      <section class="dossier-section">
        <h3>Dollar Basis &amp; Evidentiary Summary</h3>
        <p><strong>Full Figure:</strong> ${escapeHtml(caseItem.amount_display)}</p>
        <p><strong>Basis:</strong> ${escapeHtml(caseItem.amount_basis)}</p>
        <p>${escapeHtml(caseItem.summary)}</p>
      </section>

      <section class="dossier-section">
        <h3>Where the Money Went</h3>
        ${recipientsHtml}
      </section>

      <section class="dossier-section">
        <h3>Audit &amp; Oversight Findings</h3>
        ${findingsHtml}
      </section>

      ${caseItem.agency_response ? `
        <section class="dossier-section">
          <h3>Agency &amp; Administration Response</h3>
          <p>${escapeHtml(caseItem.agency_response)}</p>
        </section>
      ` : ''}

      ${caseItem.reforms_status ? `
        <section class="dossier-section">
          <h3>Current Reforms &amp; Remediation Status</h3>
          <p>${escapeHtml(caseItem.reforms_status)}</p>
        </section>
      ` : ''}

      ${linkedEntities.length > 0 ? `
        <section class="dossier-section">
          <h3>Cross-Audit Entities Linked to This Case</h3>
          <div class="dossier-crosslinks">
            ${linkedEntities.map((ent) => `
              <button type="button" class="btn-link-chip" data-open-entity="${escapeHtml(ent.id)}">
                ${escapeHtml(ent.name)} (${escapeHtml(ent.type)})
              </button>
            `).join('')}
          </div>
        </section>
      ` : ''}

      <section class="dossier-section">
        <h3>Primary Sources (${caseItem.sources?.length ?? 0})</h3>
        ${renderSourcesList(caseItem.sources)}
      </section>
    `;

    const list = Array.isArray(navList) && navList.length ? navList : dataset.cases;
    const idx = list.findIndex((c) => c.id === caseItem.id);
    showModalWithContent(kickerHtml, caseItem.title, bodyHtml, {
      sharePath: `/cases?case=${encodeURIComponent(caseItem.id)}`,
      citationText: `California Public Spending Audit (${dataset?.meta?.as_of_date || 'December 2026'}). "${caseItem.title}" (${caseItem.agency}, ${caseItem.timeframe}; ${formatRangeShort(caseItem.amount_low_usd, caseItem.amount_high_usd)}). https://california.co-dex.io/cases?case=${encodeURIComponent(caseItem.id)}`,
      navList: list,
      navIndex: idx,
      onNavigate: (item, l) => openCase(item, l),
    });
  }

  function openCorruptionCase(corrItem, navList = null) {
    if (!corrItem) return;
    const isPending = corrItem.status_bucket === 'Pending Indictment';
    const isFppc = corrItem.status_bucket === 'FPPC Civil Fine';
    const toneClass = isPending ? 'tone-amber' : isFppc ? 'tone-ochre' : 'tone-crimson';

    const kickerHtml = `
      <span class="badge ${toneClass}"><span class="badge-dot" aria-hidden="true"></span>${escapeHtml(corrItem.status_bucket)}</span>
      <span class="badge badge-neutral">${escapeHtml(corrItem.party)}</span>
      <span class="badge badge-neutral mono">${escapeHtml(corrItem.id)}</span>
    `;

    const linkedEntities = dataset.entity_directory.filter((ent) =>
      Array.isArray(ent.corruption_ids) && ent.corruption_ids.includes(corrItem.id)
    );

    const bodyHtml = `
      ${isPending ? `
        <div class="presumption-notice">
          <strong>Presumption of Innocence:</strong> An indictment or criminal complaint is an accusation only. All defendants in pending proceedings are presumed innocent unless and until proven guilty in a court of law.
        </div>
      ` : ''}

      <div class="dossier-facts-grid">
        <div>
          <div class="dossier-fact-label">Role / Office</div>
          <div class="dossier-fact-value">${escapeHtml(corrItem.role)}</div>
        </div>
        <div>
          <div class="dossier-fact-label">Jurisdiction</div>
          <div class="dossier-fact-value">${escapeHtml(corrItem.jurisdiction)}</div>
        </div>
        <div>
          <div class="dossier-fact-label">Key Date</div>
          <div class="dossier-fact-value mono">${escapeHtml(corrItem.date)}</div>
        </div>
        <div>
          <div class="dossier-fact-label">Amount Involved</div>
          <div class="dossier-fact-value mono">${escapeHtml(corrItem.amount_usd ? formatUsdCompact(corrItem.amount_usd) : 'See breakdown')}</div>
        </div>
      </div>

      <section class="dossier-section">
        <h3>Legal Status &amp; Dollar Scope</h3>
        <p><strong>Disposition:</strong> ${escapeHtml(corrItem.legal_status)}</p>
        <p><strong>Amount Detail:</strong> ${escapeHtml(corrItem.amount_display)}</p>
        <p>${escapeHtml(corrItem.summary)}</p>
      </section>

      ${corrItem.money_flow ? `
        <section class="dossier-section">
          <h3>Traced Payment Chain</h3>
          ${renderMoneyFlowSteps(corrItem.money_flow)}
        </section>
      ` : ''}

      ${linkedEntities.length > 0 ? `
        <section class="dossier-section">
          <h3>Linked Directory Profiles</h3>
          <div class="dossier-crosslinks">
            ${linkedEntities.map((ent) => `
              <button type="button" class="btn-link-chip" data-open-entity="${escapeHtml(ent.id)}">${escapeHtml(ent.name)}</button>
            `).join('')}
          </div>
        </section>
      ` : ''}

      <section class="dossier-section">
        <h3>Primary Legal &amp; Enforcement Sources (${corrItem.sources?.length ?? 0})</h3>
        ${renderSourcesList(corrItem.sources)}
      </section>
    `;

    const list = Array.isArray(navList) && navList.length ? navList : dataset.politics.corruption_cases;
    const idx = list.findIndex((c) => c.id === corrItem.id);
    showModalWithContent(kickerHtml, corrItem.name, bodyHtml, {
      sharePath: `/politics?corruption=${encodeURIComponent(corrItem.id)}`,
      citationText: `California Public Spending Audit (${dataset?.meta?.as_of_date || 'December 2026'}). "${corrItem.name}" (${corrItem.status_bucket}, ${corrItem.date}; ${corrItem.amount_display}). https://california.co-dex.io/politics?corruption=${encodeURIComponent(corrItem.id)}`,
      navList: list,
      navIndex: idx,
      onNavigate: (item, l) => openCorruptionCase(item, l),
    });
  }

  function openEntity(entity) {
    if (!entity) return;
    const typeTone = {
      'Public Agency': 'tone-cobalt',
      'Private Contractor': 'tone-ochre',
      'Interest Group & Utility': 'tone-teal',
      'Corruption / Fraud Defendant': 'tone-crimson',
    }[entity.type] || 'tone-slate';

    const kickerHtml = `
      <span class="badge ${typeTone}"><span class="badge-dot" aria-hidden="true"></span>${escapeHtml(entity.type)}</span>
      <span class="badge badge-neutral">Cross-Audit Entity Profile</span>
    `;

    const linkedCases = (entity.case_ids || [])
      .map((id) => lookups.casesById.get(id))
      .filter(Boolean);
    const linkedCorr = (entity.corruption_ids || [])
      .map((id) => lookups.corruptionById.get(id))
      .filter(Boolean);

    const bodyHtml = `
      <section class="dossier-section">
        <h3>Institutional Role</h3>
        <p>${escapeHtml(entity.role)}</p>
      </section>

      <section class="dossier-section">
        <h3>Public Spending, Contracts &amp; Audit Exposure</h3>
        <p>${escapeHtml(entity.exposure_spend_note)}</p>
      </section>

      ${entity.political_activity_note ? `
        <section class="dossier-section">
          <h3>Political &amp; Regulatory Footprint (Strictly Separated)</h3>
          <p>${escapeHtml(entity.political_activity_note)}</p>
        </section>
      ` : ''}

      ${linkedCases.length > 0 ? `
        <section class="dossier-section">
          <h3>Linked Audit Cases (${linkedCases.length})</h3>
          <div class="dossier-recipient-list">
            ${linkedCases.map((c) => {
              const tax = lookups.taxonomyMap.get(c.taxonomy_id);
              return `
                <div class="dossier-recipient">
                  <div class="dossier-recipient-head">
                    <span class="dossier-recipient-name">${escapeHtml(c.title)}</span>
                    <span class="badge tone-${escapeHtml(tax?.color_key || 'slate')}">${escapeHtml(tax?.short_label || c.severity_label)}</span>
                  </div>
                  <p class="dossier-recipient-amount">${escapeHtml(c.amount_display)}</p>
                  <div style="margin-top:0.5rem">
                    <button type="button" class="btn-link-chip" data-open-case="${escapeHtml(c.id)}">Open Case Dossier →</button>
                  </div>
                </div>
              `;
            }).join('')}
          </div>
        </section>
      ` : ''}

      ${linkedCorr.length > 0 ? `
        <section class="dossier-section">
          <h3>Linked Legal / Corruption Proceedings (${linkedCorr.length})</h3>
          <div class="dossier-recipient-list">
            ${linkedCorr.map((cc) => `
              <div class="dossier-recipient">
                <div class="dossier-recipient-head">
                  <span class="dossier-recipient-name">${escapeHtml(cc.name)}</span>
                  <span class="badge tone-crimson">${escapeHtml(cc.status_bucket)}</span>
                </div>
                <p>${escapeHtml(cc.amount_display)}</p>
                <div style="margin-top:0.5rem">
                  <button type="button" class="btn-link-chip" data-open-corruption="${escapeHtml(cc.id)}">Open Legal Dossier →</button>
                </div>
              </div>
            `).join('')}
          </div>
        </section>
      ` : ''}
    `;

    showModalWithContent(kickerHtml, entity.name, bodyHtml);
  }

  function openSankeyDetail(kind, item, view) {
    if (!item) return;
    const colorKey = item.color_key || lookups.taxonomyMap.get(item.taxonomy_id)?.color_key || 'cobalt';
    const kickerHtml = `
      <span class="badge tone-${escapeHtml(colorKey)}"><span class="badge-dot" aria-hidden="true"></span>${kind === 'node' ? 'Flow Node' : 'Flow Ribbon'}</span>
      <span class="badge badge-neutral">${escapeHtml(view?.title || 'Money Flow')}</span>
    `;

    const linkedCases = (item.case_ids || [])
      .map((id) => lookups.casesById.get(id))
      .filter(Boolean);
    const linkedCorr = (item.case_ids || [])
      .map((id) => lookups.corruptionById.get(id))
      .filter(Boolean);

    const bodyHtml = `
      <div class="dossier-facts-grid">
        <div>
          <div class="dossier-fact-label">Displayed Flow</div>
          <div class="dossier-fact-value mono">${escapeHtml(item.display_value || formatUsdCompact((item.value_m || 0) * 1e6))}</div>
        </div>
        <div>
          <div class="dossier-fact-label">Exact Diagram Value</div>
          <div class="dossier-fact-value mono">$${Number(item.value_m || 0).toLocaleString('en-US')}M</div>
        </div>
        ${item.sublabel ? `
          <div>
            <div class="dossier-fact-label">Context</div>
            <div class="dossier-fact-value">${escapeHtml(item.sublabel)}</div>
          </div>
        ` : ''}
      </div>

      <section class="dossier-section">
        <h3>Flow Explanation</h3>
        <p>${escapeHtml(item.description || item.note || 'Flow component in the conserved diagram.')}</p>
        ${view?.unit_note ? `<p class="mono-meta">${escapeHtml(view.unit_note)}</p>` : ''}
      </section>

      ${linkedCases.length > 0 ? `
        <section class="dossier-section">
          <h3>Inspect Linked Audit Case Dossiers (${linkedCases.length})</h3>
          <div class="dossier-recipient-list">
            ${linkedCases.map((c) => {
              const tax = lookups.taxonomyMap.get(c.taxonomy_id);
              return `
                <div class="dossier-recipient">
                  <div class="dossier-recipient-head">
                    <span class="dossier-recipient-name">${escapeHtml(c.title)}</span>
                    <span class="badge tone-${escapeHtml(tax?.color_key || 'slate')}">${escapeHtml(tax?.short_label || c.severity_label)}</span>
                  </div>
                  <p class="dossier-recipient-amount">${escapeHtml(c.amount_display)}</p>
                  <div style="margin-top:0.5rem">
                    <button type="button" class="btn-link-chip" data-open-case="${escapeHtml(c.id)}">Open Full Case Dossier →</button>
                  </div>
                </div>
              `;
            }).join('')}
          </div>
        </section>
      ` : ''}

      ${linkedCorr.length > 0 ? `
        <section class="dossier-section">
          <h3>Inspect Linked Corruption Dossiers (${linkedCorr.length})</h3>
          <div class="dossier-crosslinks">
            ${linkedCorr.map((cc) => `
              <button type="button" class="btn-link-chip" data-open-corruption="${escapeHtml(cc.id)}">${escapeHtml(cc.name)} (${escapeHtml(cc.status_bucket)})</button>
            `).join('')}
          </div>
        </section>
      ` : ''}
    `;

    showModalWithContent(kickerHtml, item.label || 'Flow Detail', bodyHtml);
  }

  function openSpender(spender) {
    if (!spender) return;
    const kickerHtml = `
      <span class="badge tone-teal"><span class="badge-dot" aria-hidden="true"></span>Legal Lobbying Spend</span>
      <span class="badge badge-neutral">${escapeHtml(spender.sector)}</span>
    `;

    const bodyHtml = `
      <div class="framing-banner tone-teal" style="margin-bottom:0">
        <strong>Lawful Political Activity:</strong> Registered lobbying disclosures filed with the California Secretary of State (CAL-ACCESS) represent constitutionally protected advocacy—not criminal fraud or bribery.
      </div>
      <div class="dossier-facts-grid">
        <div>
          <div class="dossier-fact-label">Reported Spend</div>
          <div class="dossier-fact-value mono">${escapeHtml(formatUsdCompact(spender.amount_usd))}</div>
        </div>
        <div>
          <div class="dossier-fact-label">Session / Period</div>
          <div class="dossier-fact-value">${escapeHtml(spender.session_period)}</div>
        </div>
        <div>
          <div class="dossier-fact-label">Sector</div>
          <div class="dossier-fact-value">${escapeHtml(spender.sector)}</div>
        </div>
      </div>
      <section class="dossier-section">
        <h3>Public Budget &amp; Regulatory Nexus</h3>
        <p><strong>Disclosure Detail:</strong> ${escapeHtml(spender.amount_display)}</p>
        <p>${escapeHtml(spender.public_budget_nexus)}</p>
      </section>
      <section class="dossier-section">
        <h3>Primary Sources (${spender.sources?.length ?? 0})</h3>
        ${renderSourcesList(spender.sources)}
      </section>
    `;

    showModalWithContent(kickerHtml, spender.entity, bodyHtml);
  }

  function openMeasure(measure) {
    if (!measure) return;
    const passed = measure.outcome_bucket === 'Passed';
    const kickerHtml = `
      <span class="badge tone-teal"><span class="badge-dot" aria-hidden="true"></span>Ballot Measure Campaign</span>
      <span class="badge ${passed ? 'tone-sage' : 'tone-slate'}">${escapeHtml(measure.outcome_bucket)}</span>
    `;

    const bodyHtml = `
      <div class="dossier-facts-grid">
        <div>
          <div class="dossier-fact-label">Total Reported Spending</div>
          <div class="dossier-fact-value mono">${escapeHtml(formatUsdCompact(measure.total_spent_usd))}</div>
        </div>
        <div>
          <div class="dossier-fact-label">Election Date</div>
          <div class="dossier-fact-value mono">${escapeHtml(measure.election_date)}</div>
        </div>
        <div>
          <div class="dossier-fact-label">Outcome</div>
          <div class="dossier-fact-value">${escapeHtml(measure.outcome)}</div>
        </div>
      </div>
      <section class="dossier-section">
        <h3>Policy Issue &amp; Spending Total</h3>
        <p><strong>Topic:</strong> ${escapeHtml(measure.topic)}</p>
        <p><strong>Spending Breakdown:</strong> ${escapeHtml(measure.total_spent_display)}</p>
      </section>
      ${Array.isArray(measure.top_funders) && measure.top_funders.length > 0 ? `
        <section class="dossier-section">
          <h3>Top Campaign Funders</h3>
          <ul class="editorial-list">${measure.top_funders.map((f) => `<li>${escapeHtml(f)}</li>`).join('')}</ul>
        </section>
      ` : ''}
      <section class="dossier-section">
        <h3>Primary Sources (${measure.sources?.length ?? 0})</h3>
        ${renderSourcesList(measure.sources)}
      </section>
    `;

    showModalWithContent(kickerHtml, measure.proposition, bodyHtml);
  }

  function openNetworkDetail(kind, item, extra = {}) {
    if (!item) return;
    const graph = extra.graph || dataset.network_graph || { nodes: [], edges: [], groups: [], edge_types: [] };
    const groupsById = new Map((graph.groups || []).map((g) => [g.id, g]));
    const edgeTypesById = new Map((graph.edge_types || []).map((et) => [et.id, et]));
    const nodesById = new Map((graph.nodes || []).map((n) => [n.id, n]));

    const linkedCases = (item.case_ids || [])
      .map((id) => lookups.casesById.get(id))
      .filter(Boolean);
    const linkedCorr = (item.corruption_ids || [])
      .map((id) => lookups.corruptionById.get(id))
      .filter(Boolean);

    if (kind === 'node') {
      const grp = groupsById.get(item.group);
      const toneClass = grp ? `tone-${grp.color_key}` : 'tone-cobalt';
      const linkedEntity = item.entity_id ? lookups.entitiesById.get(item.entity_id) : null;
      const connectedEdges = (graph.edges || []).filter((e) => {
        const srcId = typeof e.source === 'object' ? e.source.id : e.source;
        const tgtId = typeof e.target === 'object' ? e.target.id : e.target;
        return srcId === item.id || tgtId === item.id;
      });

      const kickerHtml = `
        <span class="badge ${toneClass}"><span class="badge-dot" aria-hidden="true"></span>${escapeHtml(grp?.label || item.group)}</span>
        ${item.sector ? `<span class="badge badge-neutral">${escapeHtml(item.sector)}</span>` : ''}
        <span class="badge badge-neutral mono">${connectedEdges.length} verified connections</span>
      `;

      const bodyHtml = `
        <div class="dossier-facts-grid">
          <div>
            <div class="dossier-fact-label">Node Classification</div>
            <div class="dossier-fact-value">${escapeHtml(grp?.label || item.group)}</div>
          </div>
          ${item.sector ? `
            <div>
              <div class="dossier-fact-label">Sector / Domain</div>
              <div class="dossier-fact-value">${escapeHtml(item.sector)}</div>
            </div>
          ` : ''}
          ${item.amount_display ? `
            <div>
              <div class="dossier-fact-label">Documented Scale</div>
              <div class="dossier-fact-value mono">${escapeHtml(item.amount_display)}</div>
            </div>
          ` : ''}
          <div>
            <div class="dossier-fact-label">Verified Connections</div>
            <div class="dossier-fact-value mono">${connectedEdges.length} relationships</div>
          </div>
        </div>

        <section class="dossier-section">
          <h3>Node Summary</h3>
          <p>${escapeHtml(item.summary || grp?.description || '')}</p>
          ${linkedEntity ? `
            <div class="dossier-crosslinks" style="margin-top:0.65rem">
              <button type="button" class="btn-link-chip" data-open-entity="${escapeHtml(linkedEntity.id)}">
                Open Full Entity Profile: ${escapeHtml(linkedEntity.name)} →
              </button>
            </div>
          ` : ''}
        </section>

        ${connectedEdges.length > 0 ? `
          <section class="dossier-section">
            <h3>Connected Relationships (${connectedEdges.length})</h3>
            <div class="dossier-recipient-list">
              ${connectedEdges.map((edge) => {
                const srcId = typeof edge.source === 'object' ? edge.source.id : edge.source;
                const tgtId = typeof edge.target === 'object' ? edge.target.id : edge.target;
                const isOutgoing = srcId === item.id;
                const peerId = isOutgoing ? tgtId : srcId;
                const peer = nodesById.get(peerId);
                const et = edgeTypesById.get(edge.edge_type);
                const eTone = et ? `tone-${et.color_key}` : 'tone-slate';
                return `
                  <div class="dossier-recipient">
                    <div class="dossier-recipient-head">
                      <span class="dossier-recipient-name">
                        ${isOutgoing ? '→' : '←'}
                        ${peer ? `<button type="button" class="btn-link-chip" data-open-network-node="${escapeHtml(peer.id)}">${escapeHtml(peer.label)}</button>` : escapeHtml(peerId)}
                      </span>
                      <span class="badge ${eTone}"><span class="badge-dot" aria-hidden="true"></span>${escapeHtml(et?.label || edge.edge_type)}</span>
                    </div>
                    <p><strong>${escapeHtml(edge.label)}</strong>${edge.amount_display ? ` · <span class="mono">${escapeHtml(edge.amount_display)}</span>` : ''}</p>
                    ${edge.note ? `<p style="margin-top:0.2rem">${escapeHtml(edge.note)}</p>` : ''}
                  </div>
                `;
              }).join('')}
            </div>
          </section>
        ` : ''}

        ${linkedCases.length > 0 ? `
          <section class="dossier-section">
            <h3>Linked Audit Case Dossiers (${linkedCases.length})</h3>
            <div class="dossier-recipient-list">
              ${linkedCases.map((c) => {
                const tax = lookups.taxonomyMap.get(c.taxonomy_id);
                return `
                  <div class="dossier-recipient">
                    <div class="dossier-recipient-head">
                      <span class="dossier-recipient-name">${escapeHtml(c.title)}</span>
                      <span class="badge tone-${escapeHtml(tax?.color_key || 'slate')}">${escapeHtml(tax?.short_label || c.severity_label)}</span>
                    </div>
                    <p class="dossier-recipient-amount">${escapeHtml(c.amount_display)}</p>
                    <div style="margin-top:0.5rem">
                      <button type="button" class="btn-link-chip" data-open-case="${escapeHtml(c.id)}">Open Audit Dossier →</button>
                    </div>
                  </div>
                `;
              }).join('')}
            </div>
          </section>
        ` : ''}

        ${linkedCorr.length > 0 ? `
          <section class="dossier-section">
            <h3>Linked Criminal / Enforcement Proceedings (${linkedCorr.length})</h3>
            <div class="dossier-recipient-list">
              ${linkedCorr.map((cc) => `
                <div class="dossier-recipient">
                  <div class="dossier-recipient-head">
                    <span class="dossier-recipient-name">${escapeHtml(cc.name)}</span>
                    <span class="badge tone-crimson">${escapeHtml(cc.status_bucket)}</span>
                  </div>
                  <p>${escapeHtml(cc.amount_display)}</p>
                  <div style="margin-top:0.5rem">
                    <button type="button" class="btn-link-chip" data-open-corruption="${escapeHtml(cc.id)}">Open Legal Dossier →</button>
                  </div>
                </div>
              `).join('')}
            </div>
          </section>
        ` : ''}
      `;

      showModalWithContent(kickerHtml, item.label || 'Network Node', bodyHtml);
      return;
    }

    // kind === 'edge'
    const srcId = typeof item.source === 'object' ? item.source.id : item.source;
    const tgtId = typeof item.target === 'object' ? item.target.id : item.target;
    const srcNode = nodesById.get(srcId);
    const tgtNode = nodesById.get(tgtId);
    const et = edgeTypesById.get(item.edge_type);
    const eTone = et ? `tone-${et.color_key}` : 'tone-slate';

    const kickerHtml = `
      <span class="badge ${eTone}"><span class="badge-dot" aria-hidden="true"></span>${escapeHtml(et?.label || item.edge_type)}</span>
      <span class="badge badge-neutral">Verified Relationship Edge</span>
    `;

    const noticeHtml = item.edge_type === 'legal_political'
      ? `<div class="framing-banner tone-teal" style="margin-bottom:0"><strong>Legal Political Activity — Not Fraud:</strong> This edge represents constitutionally protected, publicly disclosed lobbying, campaign/IE spending, or Form 803 behested payments—not criminal bribery.</div>`
      : item.edge_type === 'criminal_case'
        ? `<div class="presumption-notice"><strong>Criminal / Bribery Enforcement Record:</strong> Reflects court-adjudicated convictions, guilty pleas, or federal indictments. Defendants in pending proceedings are presumed innocent unless proven guilty in court.</div>`
        : '';

    const bodyHtml = `
      ${noticeHtml}

      <div class="dossier-facts-grid">
        <div>
          <div class="dossier-fact-label">From Node</div>
          <div class="dossier-fact-value">
            ${srcNode ? `<button type="button" class="btn-link-chip" data-open-network-node="${escapeHtml(srcNode.id)}">${escapeHtml(srcNode.label)}</button>` : escapeHtml(srcId)}
          </div>
        </div>
        <div>
          <div class="dossier-fact-label">To Node</div>
          <div class="dossier-fact-value">
            ${tgtNode ? `<button type="button" class="btn-link-chip" data-open-network-node="${escapeHtml(tgtNode.id)}">${escapeHtml(tgtNode.label)}</button>` : escapeHtml(tgtId)}
          </div>
        </div>
        <div>
          <div class="dossier-fact-label">Documented Scale</div>
          <div class="dossier-fact-value mono">${escapeHtml(item.amount_display || 'See detail')}</div>
        </div>
        <div>
          <div class="dossier-fact-label">Evidentiary Category</div>
          <div class="dossier-fact-value">${escapeHtml(et?.label || item.edge_type)}</div>
        </div>
      </div>

      <section class="dossier-section">
        <h3>Relationship Detail</h3>
        <p>${escapeHtml(item.note || et?.description || '')}</p>
        ${et?.description ? `<p class="mono-meta">${escapeHtml(et.description)}</p>` : ''}
      </section>

      ${linkedCases.length > 0 ? `
        <section class="dossier-section">
          <h3>Linked Audit Case Dossiers (${linkedCases.length})</h3>
          <div class="dossier-recipient-list">
            ${linkedCases.map((c) => {
              const tax = lookups.taxonomyMap.get(c.taxonomy_id);
              return `
                <div class="dossier-recipient">
                  <div class="dossier-recipient-head">
                    <span class="dossier-recipient-name">${escapeHtml(c.title)}</span>
                    <span class="badge tone-${escapeHtml(tax?.color_key || 'slate')}">${escapeHtml(tax?.short_label || c.severity_label)}</span>
                  </div>
                  <p class="dossier-recipient-amount">${escapeHtml(c.amount_display)}</p>
                  <div style="margin-top:0.5rem">
                    <button type="button" class="btn-link-chip" data-open-case="${escapeHtml(c.id)}">Open Audit Dossier →</button>
                  </div>
                </div>
              `;
            }).join('')}
          </div>
        </section>
      ` : ''}

      ${linkedCorr.length > 0 ? `
        <section class="dossier-section">
          <h3>Linked Legal / Corruption Dossiers (${linkedCorr.length})</h3>
          <div class="dossier-crosslinks">
            ${linkedCorr.map((cc) => `
              <button type="button" class="btn-link-chip" data-open-corruption="${escapeHtml(cc.id)}">${escapeHtml(cc.name)} (${escapeHtml(cc.status_bucket)})</button>
            `).join('')}
          </div>
        </section>
      ` : ''}
    `;

    const edgeTitle = `${srcNode?.short_label || srcId} → ${tgtNode?.short_label || tgtId}: ${item.label}`;
    showModalWithContent(kickerHtml, edgeTitle, bodyHtml);
  }

  function formatExactUsd(val) {
    if (val === null || val === undefined || Number.isNaN(Number(val))) return '—';
    const n = Number(val);
    const sign = n < 0 ? '-' : '';
    return `${sign}$${Math.abs(Math.round(n)).toLocaleString('en-US')}`;
  }

  function openNonprofit990Dossier(org) {
    if (!org) return;
    const isFraud = org.cohort === 'fraud_comparator';
    const hasFacFlag = Boolean(org.has_fac_control_flags_2019_2025);
    const hasWatchlist = Boolean(org.has_municipal_or_doj_flag);

    const statusBadge = isFraud
      ? '<span class="badge tone-crimson"><span class="badge-dot" aria-hidden="true"></span>DOJ-Verified Fraud Comparator</span>'
      : hasFacFlag
        ? '<span class="badge tone-amber"><span class="badge-dot" aria-hidden="true"></span>Major CA Provider · FAC Audit Flags</span>'
        : hasWatchlist
          ? '<span class="badge tone-ochre"><span class="badge-dot" aria-hidden="true"></span>Major CA Provider · Watchlist / Conduit Exposure</span>'
          : '<span class="badge tone-sage"><span class="badge-dot" aria-hidden="true"></span>Major CA Provider · Clean FAC Single Audits</span>';

    const kickerHtml = `
      ${statusBadge}
      <span class="badge badge-neutral mono">EIN ${escapeHtml(org.ein || '—')}</span>
      <span class="badge badge-neutral">${escapeHtml(org.city || org.region || 'California')}</span>
      <span class="badge badge-neutral mono">${escapeHtml(org.latest_fy || '')}</span>
    `;

    const noticeHtml = isFraud
      ? `
        <div class="presumption-notice">
          <strong>DOJ-Verified Criminal Fraud Comparator:</strong> ${escapeHtml(org.accountability_tier)}.
          Included strictly as a documented forensic baseline to contrast fraudulent shells against lawful California homelessness nonprofits.
        </div>
      `
      : `
        <div class="framing-banner ${hasFacFlag ? 'tone-amber' : hasWatchlist ? 'tone-ochre' : 'tone-slate'}" style="margin-bottom:0">
          <strong>Accountability Tier:</strong> ${escapeHtml(org.accountability_tier)}.
          Rapid revenue growth, government-grant concentration, or Federal Single Audit internal-control findings do <em>not</em> constitute criminal fraud.
        </div>
      `;

    const restatement = org.prior_period_adjustment_part11_line8_usd;
    const hasMaterialRestatement = restatement !== null && restatement !== undefined && Math.abs(Number(restatement)) >= 100000;

    const restatementHtml = hasMaterialRestatement
      ? `
        <div class="framing-banner tone-amber" style="margin-bottom:0">
          <strong>Part XI Line 8 Prior-Period Restatement:</strong>
          <span class="mono">${escapeHtml(formatExactUsd(restatement))}</span> (${escapeHtml(formatUsdCompact(restatement))}) recorded on ${escapeHtml(org.latest_fy)} Form 990.
        </div>
      `
      : '';

    const series = Array.isArray(org.multi_year_series) ? org.multi_year_series : [];
    const safeProPublica = typeof org.propublica_url === 'string' && /^https?:\/\//i.test(org.propublica_url)
      ? org.propublica_url
      : null;

    const revGrowthStr = org.rev_multiple != null
      ? `${Number(org.rev_multiple).toFixed(2)}× (${org.rev_growth_pct >= 0 ? '+' : ''}${Number(org.rev_growth_pct).toFixed(1)}% since ${org.earliest_fy || 'baseline'})`
      : '—';

    const boardStr = org.board_independence_pct != null
      ? `${Number(org.board_independence_pct).toFixed(1)}% (${org.board_voting_independent ?? '—'}/${org.board_voting_total ?? '—'} independent)`
      : (isFraud ? '0% / Fabricated (DOJ)' : 'Not itemized');

    const govShareStr = org.gov_grant_share_pct != null
      ? `${Number(org.gov_grant_share_pct).toFixed(1)}%`
      : 'Not itemized on Line 1e';

    const payrollStr = org.non_exec_wages_pct_expenses != null
      ? `${Number(org.non_exec_wages_pct_expenses).toFixed(2)}%`
      : '—';

    const progStr = org.program_pct != null
      ? `${Number(org.program_pct).toFixed(2)}%`
      : '—';

    const overheadStr = org.combined_overhead_pct != null
      ? `${Number(org.combined_overhead_pct).toFixed(2)}%`
      : '—';

    const liabStr = org.liabilities_pct_assets != null
      ? `${Number(org.liabilities_pct_assets).toFixed(1)}%`
      : '—';

    const cashStr = org.months_cash_on_hand != null
      ? `${Number(org.months_cash_on_hand).toFixed(1)} mo`
      : '—';

    const bodyHtml = `
      ${noticeHtml}
      ${restatementHtml}

      <div class="dossier-facts-grid">
        <div>
          <div class="dossier-fact-label">Latest Revenue (${escapeHtml(org.latest_fy || 'Latest')})</div>
          <div class="dossier-fact-value mono">${escapeHtml(formatUsdCompact(org.latest_revenue_usd))}</div>
        </div>
        <div>
          <div class="dossier-fact-label">Multi-Year Growth</div>
          <div class="dossier-fact-value mono">${escapeHtml(revGrowthStr)}</div>
        </div>
        <div>
          <div class="dossier-fact-label">Part VIII Line 1e Gov Grants</div>
          <div class="dossier-fact-value mono">${escapeHtml(govShareStr)}</div>
        </div>
        <div>
          <div class="dossier-fact-label">Part IX Non-Exec Payroll %</div>
          <div class="dossier-fact-value mono">${escapeHtml(payrollStr)}${org.employees_w2_latest != null ? ` (${Number(org.employees_w2_latest).toLocaleString('en-US')} W-2)` : ''}</div>
        </div>
        <div>
          <div class="dossier-fact-label">Self-Reported Program / Overhead</div>
          <div class="dossier-fact-value mono">${escapeHtml(progStr)} / ${escapeHtml(overheadStr)}</div>
        </div>
        <div>
          <div class="dossier-fact-label">Board Independence (Part VI)</div>
          <div class="dossier-fact-value mono">${escapeHtml(boardStr)}</div>
        </div>
        <div>
          <div class="dossier-fact-label">Liabilities / Assets &amp; Cash</div>
          <div class="dossier-fact-value mono">${escapeHtml(liabStr)} · ${escapeHtml(cashStr)} cash</div>
        </div>
        <div>
          <div class="dossier-fact-label">Cumulative Reported Revenue</div>
          <div class="dossier-fact-value mono">${escapeHtml(formatUsdCompact(org.cumulative_reported_revenue_usd))}</div>
        </div>
      </div>

      <div class="dossier-crosslinks">
        ${safeProPublica ? `<a href="${escapeHtml(safeProPublica)}" target="_blank" rel="noopener noreferrer" class="btn-primary" style="min-height:36px;font-size:var(--text-xs);text-decoration:none;display:inline-flex;align-items:center">Inspect ProPublica Form 990 Filings ↗</a>` : ''}
        <span class="badge badge-neutral">${escapeHtml(org.tax_status || '501(c)(3)')}</span>
        ${org.fiscal_year_end ? `<span class="badge badge-neutral">FY End: ${escapeHtml(org.fiscal_year_end)}</span>` : ''}
        ${org.latest_filing_date ? `<span class="badge badge-neutral mono">Filed ${escapeHtml(org.latest_filing_date)}</span>` : ''}
        ${org.schedule_r_related_entities ? `<span class="badge badge-neutral mono">${org.schedule_r_related_entities} Schedule R Entities${org.schedule_r_group_revenue_usd ? ` (${escapeHtml(formatUsdCompact(org.schedule_r_group_revenue_usd))} group rev)` : ''}</span>` : ''}
      </div>

      <section class="dossier-section">
        <h3>Executive Compensation (Form 990 Part VII &amp; Part IX Line 5)</h3>
        <div class="dossier-recipient">
          <div class="dossier-recipient-head">
            <span class="dossier-recipient-name">${escapeHtml(org.top_exec_name || 'Not reported')}</span>
            <span class="dossier-recipient-amount mono">${escapeHtml(formatExactUsd(org.top_exec_comp_usd))} total comp</span>
          </div>
          <p>${escapeHtml(org.top_exec_title || '')}</p>
          <p class="mono-meta" style="margin-top:0.35rem">
            Reportable: ${escapeHtml(formatExactUsd(org.top_exec_reportable_usd))}
            ${org.top_exec_related_usd ? ` · Related Org: ${escapeHtml(formatExactUsd(org.top_exec_related_usd))}` : ''}
            ${org.top_exec_other_usd ? ` · Other/Benefits: ${escapeHtml(formatExactUsd(org.top_exec_other_usd))}` : ''}
            ${org.top_exec_baseline_fy && org.top_exec_baseline_reportable_usd != null ? ` · ${escapeHtml(org.top_exec_baseline_fy)} Baseline: ${escapeHtml(formatExactUsd(org.top_exec_baseline_reportable_usd))}` : ''}
          </p>
          ${org.exec_comp_part9_line5_usd != null ? `
            <p class="mono-meta" style="margin-top:0.2rem">
              All Officers &amp; Key Employees (Part IX Line 5): ${escapeHtml(formatExactUsd(org.exec_comp_part9_line5_usd))}
              ${org.exec_comp_pct_expenses != null ? ` (${Number(org.exec_comp_pct_expenses).toFixed(2)}% of total expenses)` : ''}
              ${org.grants_paid_part9_lines1_2_usd ? ` · Pass-Through Grants Paid (Lines 1–2): ${escapeHtml(formatUsdCompact(org.grants_paid_part9_lines1_2_usd))}` : ''}
            </p>
          ` : ''}
        </div>
      </section>

      ${series.length > 0 ? `
        <section class="dossier-section">
          <h3>Multi-Year IRS Form 990 Financial Trajectory (${escapeHtml(series[0].tax_year)} – ${escapeHtml(series[series.length - 1].tax_year)})</h3>
          <div class="table-wrapper dossier-990-table-wrap" tabindex="0" role="region" aria-label="Multi-year IRS Form 990 financial trajectory">
            <table class="dossier-990-table">
              <thead>
                <tr>
                  <th scope="col">Tax Year</th>
                  <th scope="col">Total Revenue</th>
                  <th scope="col">Total Expenses</th>
                  <th scope="col">Gov Grants (Line 1e)</th>
                  <th scope="col">Net Assets</th>
                </tr>
              </thead>
              <tbody>
                ${series.map((row) => `
                  <tr>
                    <th scope="row" class="mono">${escapeHtml(row.tax_year)}</th>
                    <td class="mono">${escapeHtml(formatExactUsd(row.total_revenue_usd))}</td>
                    <td class="mono">${escapeHtml(formatExactUsd(row.total_expenses_usd))}</td>
                    <td class="mono">${escapeHtml(formatExactUsd(row.gov_grants_usd))}</td>
                    <td class="mono">${escapeHtml(formatExactUsd(row.net_assets_usd))}</td>
                  </tr>
                `).join('')}
              </tbody>
            </table>
          </div>
          ${org.exact_series_note ? `<p class="mono-meta" style="margin-top:0.45rem">${escapeHtml(org.exact_series_note)}</p>` : ''}
        </section>
      ` : ''}

      <section class="dossier-section">
        <h3>Federal Single Audit (FAC) Status &amp; Forensic Flags</h3>
        <p><strong>FAC Single Audit Record:</strong> ${escapeHtml(org.fac_single_audit_status || 'Not reported')}</p>
        ${Array.isArray(org.audit_risk_flags) && org.audit_risk_flags.length > 0 ? `
          <ul class="editorial-list">
            ${org.audit_risk_flags.map((flag) => `<li>${escapeHtml(flag)}</li>`).join('')}
          </ul>
        ` : '<p class="mono-meta">No adverse FAC or municipal audit flags recorded.</p>'}
      </section>

      <section class="dossier-section">
        <h3>Operating Model &amp; Structural Context</h3>
        ${org.operating_model ? `<p><strong>Operating Model:</strong> ${escapeHtml(org.operating_model)}</p>` : ''}
        <p>${escapeHtml(org.context_note || '')}</p>
      </section>

      <section class="dossier-section">
        <h3>Verified Primary Sources (${org.sources?.length ?? 0})</h3>
        ${renderSourcesList(org.sources)}
      </section>
    `;

    showModalWithContent(kickerHtml, org.name, bodyHtml);
  }

  return {
    openCase,
    openCorruptionCase,
    openEntity,
    openSankeyDetail,
    openSpender,
    openMeasure,
    openNetworkDetail,
    openNonprofit990Dossier,
  };
}
