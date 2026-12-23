/**
 * Global Audit Search Modal (/ or Cmd/Ctrl+K)
 * Native <dialog> command search across all 7 dataset collections with
 * IME-safe Enter navigation, keyboard arrow selection, and closedby="any" fallback.
 */
import { escapeHtml, formatRangeShort } from './caseDialog.js';

const QUICK_SUGGESTIONS = [
  'LADWP',
  'Poway CABs',
  'Urban Alchemy',
  'Form 803',
  'Deloitte',
  'LAHSA',
  'High-Speed Rail',
  'City of Bell',
  'Beaumont',
  '2026 Governor',
  'Hospice',
  'Andrew Do',
  'CWS-CARES',
  'Dream Keeper',
];

const TRACK_LABELS = {
  fraud: { label: 'Fraud & Prosecutions', tone: 'tone-crimson' },
  waste: { label: 'Waste & Cost Overruns', tone: 'tone-cobalt' },
  politics: { label: 'Political Money & Corruption', tone: 'tone-teal' },
  reforms: { label: 'Oversight & Reforms', tone: 'tone-sage' },
};

const ENTITY_TONES = {
  'Public Agency': 'tone-cobalt',
  'Private Contractor': 'tone-ochre',
  'Interest Group & Utility': 'tone-teal',
  'Corruption / Fraud Defendant': 'tone-crimson',
};

function safeExternalUrl(url) {
  return typeof url === 'string' && /^https?:\/\//i.test(url) ? url : null;
}

function isEditableTarget(el) {
  if (!el || !(el instanceof Element)) return false;
  const tag = el.tagName;
  if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT') return true;
  if (el.isContentEditable) return true;
  return Boolean(el.closest('[contenteditable="true"]'));
}

function scoreEntry(entry, rawQuery, tokens) {
  const title = entry.titleLower;
  const hay = entry.haystack;
  if (!tokens.every((t) => hay.includes(t))) return 0;

  let score = 10;
  if (title === rawQuery) score += 200;
  else if (title.startsWith(rawQuery)) score += 120;
  else if (title.includes(rawQuery)) score += 80;
  else if (tokens.every((t) => title.includes(t))) score += 45;

  if (entry.subtitleLower.includes(rawQuery)) score += 20;
  return score;
}

function buildSearchIndex(dataset) {
  const taxonomyMap = new Map((dataset.taxonomy || []).map((t) => [t.id, t]));
  const entitiesById = new Map((dataset.entity_directory || []).map((e) => [e.id, e]));

  const casesEntries = (dataset.cases || []).map((c) => {
    const tax = taxonomyMap.get(c.taxonomy_id);
    const recipients = (c.where_money_went || []).map((w) => `${w.entity} ${w.role}`).join(' ');
    const subtitle = `${c.agency} · ${formatRangeShort(c.amount_low_usd, c.amount_high_usd)}`;
    return {
      key: `case:${c.id}`,
      category: 'cases',
      title: c.title,
      subtitle,
      badge: tax?.short_label || c.severity_label || c.domain,
      tone: tax ? `tone-${tax.color_key}` : 'tone-slate',
      titleLower: `${c.title} ${c.short_title || ''}`.toLowerCase(),
      subtitleLower: subtitle.toLowerCase(),
      haystack: `${c.id} ${c.title} ${c.short_title || ''} ${c.agency} ${c.domain} ${c.severity_label} ${c.region} ${c.amount_display} ${c.summary} ${recipients}`.toLowerCase(),
      item: c,
    };
  });

  const corruptionEntries = (dataset.politics?.corruption_cases || []).map((cc) => {
    const tone = cc.status_bucket === 'Pending Indictment'
      ? 'tone-amber'
      : cc.status_bucket === 'FPPC Civil Fine'
        ? 'tone-ochre'
        : 'tone-crimson';
    const subtitle = `${cc.role} · ${cc.amount_display}`;
    return {
      key: `corr:${cc.id}`,
      category: 'corruption',
      title: cc.name,
      subtitle,
      badge: cc.status_bucket,
      tone,
      titleLower: `${cc.name} ${cc.id}`.toLowerCase(),
      subtitleLower: subtitle.toLowerCase(),
      haystack: `${cc.id} ${cc.name} ${cc.role} ${cc.party} ${cc.jurisdiction} ${cc.status_bucket} ${cc.legal_status} ${cc.amount_display} ${cc.summary} ${cc.money_flow || ''}`.toLowerCase(),
      item: cc,
    };
  });

  const regionEntries = (dataset.regions || []).map((r) => {
    const tax = taxonomyMap.get(r.top_taxonomy_id);
    const counties = Array.isArray(r.counties) ? r.counties.join(', ') : '';
    const subtitle = `${counties} · ${r.case_count ?? r.linked_case_ids?.length ?? 0} audit cases, ${r.corruption_count ?? r.linked_corruption_ids?.length ?? 0} legal cases`;
    return {
      key: `region:${r.id}`,
      category: 'regions',
      title: r.name,
      subtitle,
      badge: r.short_name || 'Region',
      tone: tax ? `tone-${tax.color_key}` : 'tone-cobalt',
      titleLower: `${r.name} ${r.short_name || ''} ${counties}`.toLowerCase(),
      subtitleLower: subtitle.toLowerCase(),
      haystack: `${r.id} ${r.name} ${r.short_name} ${counties} ${r.population_note} ${r.local_budget_note} ${r.headline_finding} ${r.exposure_summary} ${(r.key_entities || []).join(' ')}`.toLowerCase(),
      item: r,
    };
  });

  const entityEntries = (dataset.entity_directory || []).map((ent) => {
    const subtitle = ent.role || ent.exposure_spend_note || '';
    return {
      key: `entity:${ent.id}`,
      category: 'entities',
      title: ent.name,
      subtitle,
      badge: ent.type,
      tone: ENTITY_TONES[ent.type] || 'tone-slate',
      titleLower: `${ent.name} ${ent.id}`.toLowerCase(),
      subtitleLower: subtitle.toLowerCase(),
      haystack: `${ent.id} ${ent.name} ${ent.type} ${ent.role} ${ent.exposure_spend_note} ${ent.political_activity_note || ''}`.toLowerCase(),
      item: ent,
    };
  });

  const pacEntries = (dataset.politics?.top_pacs_ies || []).map((pac) => {
    const subtitle = `${pac.sector} · ${pac.verified_spend_display}`;
    return {
      key: `pac:${pac.id}`,
      category: 'pacs_vendors',
      subkind: 'pac',
      title: pac.name,
      subtitle,
      badge: 'PAC / IE · Legal',
      tone: 'tone-teal',
      titleLower: `${pac.name} ${pac.sector}`.toLowerCase(),
      subtitleLower: subtitle.toLowerCase(),
      haystack: `${pac.id} ${pac.name} ${pac.sector} ${pac.political_orientation} ${pac.documented_period} ${pac.verified_spend_display} ${pac.policy_priorities} ${pac.public_budget_nexus}`.toLowerCase(),
      item: pac,
      linkedEntity: pac.linked_entity_id ? entitiesById.get(pac.linked_entity_id) : null,
    };
  });

  const vendorEntries = (dataset.politics?.vendor_political_matrix || []).map((v) => {
    const agencies = (v.public_contract_funding?.primary_agencies || []).join(', ');
    const subtitle = `${v.sector} · ${v.public_contract_funding?.verified_scale_display || agencies}`;
    return {
      key: `vendor:${v.id}`,
      category: 'pacs_vendors',
      subkind: 'vendor',
      title: v.vendor_name,
      subtitle,
      badge: 'Vendor Matrix',
      tone: 'tone-ochre',
      titleLower: `${v.vendor_name} ${v.sector}`.toLowerCase(),
      subtitleLower: subtitle.toLowerCase(),
      haystack: `${v.id} ${v.vendor_name} ${v.sector} ${agencies} ${v.public_contract_funding?.verified_scale_display || ''} ${v.audited_overruns_or_findings || ''} ${v.legal_political_footprint?.summary || ''}`.toLowerCase(),
      item: v,
      linkedEntity: v.linked_entity_id ? entitiesById.get(v.linked_entity_id) : null,
    };
  });

  const govRace = dataset.politics?.election_2026_money?.governor_race;
  const govCandidateEntries = (govRace?.candidates || []).map((cand, idx) => {
    const subtitle = `2026 Governor's Race (${cand.party}) · ${cand.outcome} · ${cand.committee_raised_display}`;
    return {
      key: `govcand:${idx}`,
      category: 'pacs_vendors',
      subkind: 'election2026',
      title: `${cand.name} — 2026 CA Governor Candidate`,
      subtitle,
      badge: '2026 Election · Legal',
      tone: 'tone-teal',
      titleLower: `${cand.name} 2026 governor candidate ${cand.party}`.toLowerCase(),
      subtitleLower: subtitle.toLowerCase(),
      haystack: `2026 governor gubernatorial election ${cand.name} ${cand.party} ${cand.role_background} ${cand.outcome} ${cand.committee_raised_display} ${cand.donor_profile}`.toLowerCase(),
      item: cand,
    };
  });

  const govIeEntries = (govRace?.top_gubernatorial_ie_committees || []).map((ie, idx) => {
    const subtitle = `2026 Governor IE (${ie.position} ${ie.target_candidate}) · ${ie.amount_display}`;
    return {
      key: `govie:${idx}`,
      category: 'pacs_vendors',
      subkind: 'election2026',
      title: ie.committee_name,
      subtitle,
      badge: '2026 Gov IE · Legal',
      tone: 'tone-teal',
      titleLower: `${ie.committee_name} 2026 governor ie ${ie.target_candidate}`.toLowerCase(),
      subtitleLower: subtitle.toLowerCase(),
      haystack: `2026 governor gubernatorial election ie ${ie.committee_name} ${ie.target_candidate} ${ie.position} ${ie.amount_display} ${ie.major_funders}`.toLowerCase(),
      item: ie,
    };
  });

  const timelineEntries = (dataset.timeline_events || []).map((ev) => {
    const tr = TRACK_LABELS[ev.track] || { label: ev.track, tone: 'tone-slate' };
    const subtitle = `${ev.date}${ev.amount_display ? ` · ${ev.amount_display}` : ''}`;
    return {
      key: `timeline:${ev.id}`,
      category: 'timeline',
      title: ev.title,
      subtitle,
      badge: tr.label,
      tone: tr.tone,
      titleLower: `${ev.title} ${ev.date}`.toLowerCase(),
      subtitleLower: subtitle.toLowerCase(),
      haystack: `${ev.id} ${ev.date} ${ev.year} ${ev.track} ${ev.title} ${ev.amount_display || ''} ${ev.summary} ${ev.source_label || ''}`.toLowerCase(),
      item: ev,
    };
  });

  const sourceEntries = (dataset.all_sources || []).map((src) => {
    const meta = [src.publisher, src.date, src.report_id ? `Report ${src.report_id}` : ''].filter(Boolean).join(' · ');
    return {
      key: `source:${src.id}`,
      category: 'sources',
      title: src.title,
      subtitle: meta || src.url,
      badge: src.category || 'Primary Source',
      tone: 'tone-slate',
      titleLower: `${src.title} ${src.report_id || ''}`.toLowerCase(),
      subtitleLower: meta.toLowerCase(),
      haystack: `${src.id} ${src.title} ${src.publisher} ${src.date} ${src.report_id || ''} ${src.category || ''} ${src.url}`.toLowerCase(),
      item: src,
    };
  });

  const lab = dataset.forensic_lab || {};
  const npOrgs = lab.nonprofit_990?.organizations || [];
  const itProjects = lab.payroll_and_it?.it_overrun_portfolio || [];
  const otOutliers = lab.payroll_and_it?.overtime_outliers || [];
  const behestedDonors = lab.political_nexus?.behested_overlaps?.records || [];
  const long26 = lab.longitudinal_26yr || {};
  const watchlistEntities = long26.local_high_risk_watchlist?.entities || [];
  const failurePlaybooks = long26.failure_playbooks?.archetypes || [];
  const hiddenBlindspots = lab.hidden_blindspots || {};
  const cabDistricts = hiddenBlindspots.cab_bond_multiples?.districts || [];
  const healthcareWaves = hiddenBlindspots.healthcare_fraud_waves?.waves || [];

  const org990Entries = npOrgs.map((org) => {
    const isFraud = org.cohort === 'fraud_comparator';
    const mult = org.rev_multiple != null ? `${Number(org.rev_multiple).toFixed(2)}×` : '';
    const subtitle = `EIN ${org.ein} · ${org.city} · ${org.latest_fy} Rev ${org.latest_revenue_usd != null ? `$${Math.round(org.latest_revenue_usd / 1e6)}M` : '—'}${mult ? ` (${mult})` : ''} · ${org.accountability_tier}`;
    return {
      key: `org990:${org.id}`,
      category: 'forensic_lab',
      subkind: 'org990',
      forensicTab: 0,
      title: org.name,
      subtitle,
      badge: isFraud ? '990 Fraud Comparator' : 'IRS Form 990 Org',
      tone: isFraud ? 'tone-crimson' : org.has_fac_control_flags_2019_2025 ? 'tone-amber' : 'tone-cobalt',
      titleLower: `${org.name} ${org.ein} ${org.city}`.toLowerCase(),
      subtitleLower: subtitle.toLowerCase(),
      haystack: `form 990 single audit nonprofit ${org.id} ${org.name} ${org.ein} ${org.city} ${org.region} ${org.cohort} ${org.accountability_tier} ${org.top_exec_name || ''} ${org.fac_single_audit_status || ''} ${(org.audit_risk_flags || []).join(' ')} ${org.context_note || ''}`.toLowerCase(),
      item: org,
    };
  });

  const itProjectEntries = itProjects.map((proj) => {
    const subtitle = `${proj.agency} · ${proj.vendor_group} · +$${Number(proj.overrun_usd_m || 0).toFixed(1)}M (+${Number(proj.overrun_pct || 0).toFixed(1)}%, ${proj.schedule_slip_years}y slip)`;
    return {
      key: `itproj:${proj.id}`,
      category: 'forensic_lab',
      subkind: 'it_project',
      forensicTab: 1,
      title: proj.project_name,
      subtitle,
      badge: 'IT Overrun · Forensic',
      tone: proj.vendor_group === 'Deloitte' ? 'tone-crimson' : proj.vendor_group === 'Accenture' ? 'tone-amber' : 'tone-cobalt',
      titleLower: `${proj.project_name} ${proj.project_code || ''} ${proj.vendor_group}`.toLowerCase(),
      subtitleLower: subtitle.toLowerCase(),
      haystack: `it project overrun ${proj.id} ${proj.project_name} ${proj.agency} ${proj.project_code || ''} ${proj.status} ${proj.primary_systems_integrator} ${proj.vendor_group} ${proj.notes || ''}`.toLowerCase(),
      item: proj,
    };
  });

  const behestedEntries = behestedDonors.map((rec) => {
    const officials = (rec.soliciting_officials || []).map((o) => o.name).join(', ');
    const subtitle = `Form 803 · ${rec.verified_form803_display} · ${officials} · ${rec.sector}`;
    return {
      key: `form803:${rec.id}`,
      category: 'forensic_lab',
      subkind: 'behested',
      forensicTab: 3,
      title: `${rec.donor} — Form 803 Behested Donor`,
      subtitle,
      badge: 'Form 803 · Legal',
      tone: 'tone-teal',
      titleLower: `${rec.donor} form 803 behested ${rec.sector}`.toLowerCase(),
      subtitleLower: subtitle.toLowerCase(),
      haystack: `fppc form 803 behested payment ${rec.id} ${rec.donor} ${rec.sector} ${rec.years} ${officials} ${(rec.recipient_nonprofits || []).join(' ')} ${rec.simultaneous_state_nexus?.nexus_summary || ''}`.toLowerCase(),
      item: rec,
    };
  });

  const otEntries = otOutliers.map((ot, i) => {
    const subtitle = `${ot.job_title} · ${ot.agency} (${ot.year}) · $${Math.round(ot.overtime_pay_usd || 0).toLocaleString('en-US')} OT (${Number(ot.overtime_to_base_multiple || 0).toFixed(2)}× base)`;
    return {
      key: `overtime:${i}`,
      category: 'forensic_lab',
      subkind: 'overtime',
      forensicTab: 2,
      title: `${ot.name} — Public Payroll Overtime Outlier`,
      subtitle,
      badge: 'Payroll OT · Lawful',
      tone: 'tone-cobalt',
      titleLower: `${ot.name} ${ot.job_title} ${ot.agency} overtime`.toLowerCase(),
      subtitleLower: subtitle.toLowerCase(),
      haystack: `payroll overtime outlier ${ot.name} ${ot.agency} ${ot.sector} ${ot.job_title} ${ot.year} ${ot.structural_context || ''}`.toLowerCase(),
      item: ot,
    };
  });

  const watchlistEntries = watchlistEntities.map((w) => {
    const statusUpper = String(w.current_status || '').toUpperCase();
    const tone = statusUpper.includes('RETAINED')
      ? 'tone-crimson'
      : statusUpper.includes('REMOVED')
        ? 'tone-sage'
        : 'tone-amber';
    const subtitle = `${w.county} County · ${w.csa_or_agency_report_id} · ${w.current_status} · ${w.key_metric_display}`;
    return {
      key: `watchlist:${w.id}`,
      category: 'forensic_lab',
      subkind: 'watchlist_entity',
      forensicTab: 4,
      linkedCaseId: w.linked_case_id || null,
      linkedCorruptionId: w.linked_corruption_id || null,
      title: `${w.entity} — Local High-Risk Watchlist`,
      subtitle,
      badge: w.linked_case_id ? 'Local Watchlist · Dossier' : 'Local High-Risk Watchlist',
      tone,
      titleLower: `${w.entity} ${w.county} ${w.csa_or_agency_report_id}`.toLowerCase(),
      subtitleLower: subtitle.toLowerCase(),
      haystack: `local high-risk watchlist special district ${w.id} ${w.entity} ${w.entity_type} ${w.county} ${w.csa_or_agency_report_id} ${w.current_status} ${w.key_metric_display} ${w.core_red_flags} ${w.official_response_and_remediation || ''}`.toLowerCase(),
      item: w,
    };
  });

  const playbookEntries = failurePlaybooks.map((pb) => {
    const subtitle = `${pb.case_count_total} cases (${pb.share_of_26yr_cases_pct}% of 26-yr record) · ${pb.documented_exposure_band_display}`;
    return {
      key: `playbook:${pb.archetype_id}`,
      category: 'forensic_lab',
      subkind: 'failure_playbook',
      forensicTab: 4,
      title: `${pb.name} — 26-Year Failure Playbook`,
      subtitle,
      badge: 'Failure Playbook (26-Yr)',
      tone: 'tone-amber',
      titleLower: `${pb.name} ${pb.short_name || ''} playbook`.toLowerCase(),
      subtitleLower: subtitle.toLowerCase(),
      haystack: `26-year failure playbook archetype ${pb.archetype_id} ${pb.name} ${pb.short_name || ''} ${pb.structural_mechanism || ''} ${pb.documented_exposure_band_display || ''} ${(pb.recurring_agencies_and_actors || []).join(' ')} ${pb.proven_remediation_lesson || ''}`.toLowerCase(),
      item: pb,
    };
  });

  const cabEntries = cabDistricts.map((d, i) => {
    const mult = Number(d.computed_multiple || 0).toFixed(2);
    const subtitle = `${d.county} County (${d.sale_year}) · ${formatRangeShort(d.principal_usd, d.principal_usd)} → ${formatRangeShort(d.total_repayment_usd, d.total_repayment_usd)} (${mult}× · ${d.term_years}y term)`;
    return {
      key: `cab:${i}`,
      category: 'forensic_lab',
      subkind: 'cab_district',
      forensicTab: 5,
      title: `${d.district} — School CAB (${mult}×)`,
      subtitle,
      badge: 'School CAB · Pre-AB 182',
      tone: Number(d.computed_multiple) >= 13 ? 'tone-crimson' : 'tone-amber',
      titleLower: `${d.district} cab cabs capital appreciation bond ${d.county}`.toLowerCase(),
      subtitleLower: subtitle.toLowerCase(),
      haystack: `hidden blind spots school bond cab cabs capital appreciation bonds ab 182 ${d.district} ${d.county} ${d.sale_year} ${d.callable_note || ''} ${d.source_label || ''}`.toLowerCase(),
      item: d,
    };
  });

  const hcWaveEntries = healthcareWaves.map((w) => {
    const subtitle = `Wave ${w.wave_number} (${w.timeframe}) · ${w.estimated_scale_display}`;
    return {
      key: `hcwave:${w.wave_id}`,
      category: 'forensic_lab',
      subkind: 'healthcare_wave',
      forensicTab: 5,
      linkedCaseId: Array.isArray(w.linked_case_ids) && w.linked_case_ids.length > 0 ? w.linked_case_ids[0] : null,
      title: `Wave ${w.wave_number}: ${w.sector}`,
      subtitle,
      badge: 'Healthcare Fraud Wave',
      tone: w.wave_number >= 4 ? 'tone-crimson' : 'tone-amber',
      titleLower: `wave ${w.wave_number} ${w.sector} ${w.timeframe}`.toLowerCase(),
      subtitleLower: subtitle.toLowerCase(),
      haystack: `hidden blind spots healthcare fraud migration whack-a-mole medi-cal workers comp dhcs ${w.wave_id} ${w.sector} ${w.timeframe} ${w.estimated_scale_display} ${w.trigger_mechanism} ${w.enforcement_response} ${w.source_label || ''}`.toLowerCase(),
      item: w,
    };
  });

  const moduleDiscoveries = [
    ...(lab.nonprofit_990?.headline_discoveries || []).map((d) => ({ ...d, forensicTab: 0, moduleLabel: '990 Discovery' })),
    ...(lab.payroll_and_it?.headline_discoveries || []).map((d) => ({
      ...d,
      forensicTab: String(d.id || '').includes('01') || String(d.title || '').toLowerCase().includes('overtime') ? 2 : 1,
      moduleLabel: 'Payroll / IT Discovery',
    })),
    ...(lab.political_nexus?.headline_discoveries || []).map((d) => ({ ...d, forensicTab: 3, moduleLabel: 'Political Nexus Discovery' })),
    ...(long26.headline_discoveries || []).map((d) => ({
      ...d,
      summary: d.finding || d.summary || '',
      category: d.metric_display || d.source_short || '26-Year Longitudinal',
      forensicTab: 4,
      moduleLabel: '26-Year Discovery',
    })),
    ...(hiddenBlindspots.headline_discoveries || []).map((d) => ({
      ...d,
      summary: d.finding || d.summary || '',
      category: d.metric_display || d.source_short || 'Hidden Blind Spots',
      forensicTab: 5,
      moduleLabel: 'Blind Spot Discovery',
    })),
  ];

  const discoveryEntries = moduleDiscoveries.map((disc, i) => {
    const subtitle = `${disc.category || disc.moduleLabel} · ${disc.summary || ''}`;
    return {
      key: `fdisc:${disc.id || i}`,
      category: 'forensic_lab',
      subkind: 'discovery',
      forensicTab: disc.forensicTab,
      title: disc.title,
      subtitle,
      badge: disc.moduleLabel,
      tone: disc.forensicTab === 3 ? 'tone-teal' : disc.forensicTab === 0 || disc.forensicTab === 5 ? 'tone-amber' : 'tone-cobalt',
      titleLower: `${disc.title} ${disc.id || ''}`.toLowerCase(),
      subtitleLower: subtitle.toLowerCase(),
      haystack: `forensic discovery form 803 single audit smoking gun vacancy trap 26-year longitudinal boom-bust local high-risk hidden blind spots cab cabs special districts healthcare waves ${disc.id || ''} ${disc.title} ${disc.category || ''} ${disc.summary || ''}`.toLowerCase(),
      item: disc,
    };
  });

  const forensicEntries = [
    ...org990Entries,
    ...cabEntries,
    ...hcWaveEntries,
    ...watchlistEntries,
    ...playbookEntries,
    ...discoveryEntries,
    ...itProjectEntries,
    ...behestedEntries,
    ...otEntries,
  ];

  return [
    {
      id: 'forensic_lab',
      label: 'Original Forensic Lab (990s, IT, Payroll, Form 803, 26-Yr, Blind Spots)',
      total: forensicEntries.length,
      limit: 8,
      entries: forensicEntries,
    },
    {
      id: 'cases',
      label: 'Audited Cases',
      total: casesEntries.length,
      limit: 6,
      entries: casesEntries,
    },
    {
      id: 'corruption',
      label: 'Verified Corruption & FPPC Cases',
      total: corruptionEntries.length,
      limit: 5,
      entries: corruptionEntries,
    },
    {
      id: 'regions',
      label: 'California Regions',
      total: regionEntries.length,
      limit: 4,
      entries: regionEntries,
    },
    {
      id: 'entities',
      label: 'Cross-Audit Entities',
      total: entityEntries.length,
      limit: 6,
      entries: entityEntries,
    },
    {
      id: 'pacs_vendors',
      label: '2026 Election, Top PACs & Vendor Matrix',
      total: pacEntries.length + vendorEntries.length + govCandidateEntries.length + govIeEntries.length,
      limit: 6,
      entries: [...vendorEntries, ...pacEntries, ...govCandidateEntries, ...govIeEntries],
    },
    {
      id: 'timeline',
      label: 'Timeline Milestones',
      total: timelineEntries.length,
      limit: 5,
      entries: timelineEntries,
    },
    {
      id: 'sources',
      label: 'Primary Sources',
      total: sourceEntries.length,
      limit: 6,
      entries: sourceEntries,
    },
  ];
}

export function initGlobalSearch(dialogEl, triggerBtn, dataset, callbacks = {}) {
  if (!dialogEl) return { open() {}, close() {} };

  dialogEl.classList.add('search-dialog');
  if (!dialogEl.hasAttribute('closedby')) {
    dialogEl.setAttribute('closedby', 'any');
  }
  if (!dialogEl.hasAttribute('aria-labelledby')) {
    dialogEl.setAttribute('aria-labelledby', 'search-dialog-title');
  }

  const groups = buildSearchIndex(dataset || {});
  const totalIndexed = groups.reduce((acc, g) => acc + g.total, 0);

  dialogEl.innerHTML = `
    <div class="dossier-shell search-dialog-shell">
      <header class="dossier-header search-dialog-header">
        <div class="dossier-header-row">
          <div>
            <p class="mono-meta search-dialog-kicker">Instant Cross-Audit Search · ${totalIndexed} Indexed Records</p>
            <h2 id="search-dialog-title" class="dossier-title">Search the California Spending Audit</h2>
          </div>
          <button type="button" class="dossier-close-btn" id="search-close-btn" aria-label="Close global search">
            <span aria-hidden="true">×</span> Close
          </button>
        </div>

        <div class="search-input-wrap">
          <label for="global-search-input" class="sr-only">Search cases, corruption filings, regions, entities, PACs, vendors, timeline, and sources</label>
          <input
            type="search"
            id="global-search-input"
            class="search-input"
            placeholder="Search cases, entities, local watchlist, regions, 2026 election, PACs, vendors, timeline, or primary sources…"
            autocomplete="off"
            spellcheck="false"
            autofocus
          >
          <button type="button" class="btn-secondary search-clear-btn" id="search-clear-btn" hidden>Clear</button>
        </div>
        <div class="search-meta-bar">
          <p class="mono-meta" id="search-status-text" role="status"></p>
          <span class="mono-meta search-kbd-hint">↑↓ Navigate · Enter Open · Esc Close</span>
        </div>
      </header>

      <div class="dossier-body search-dialog-body" id="search-results-region"></div>
    </div>
  `;

  const closeBtn = dialogEl.querySelector('#search-close-btn');
  const inputEl = dialogEl.querySelector('#global-search-input');
  const clearBtn = dialogEl.querySelector('#search-clear-btn');
  const statusEl = dialogEl.querySelector('#search-status-text');
  const resultsEl = dialogEl.querySelector('#search-results-region');

  let debounceTimer = null;
  let activeIndex = -1;
  let renderedEntries = [];

  // Fallback for browsers without native <dialog closedby="any"> (Modern Web Guidance)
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

  dialogEl.addEventListener('close', () => {
    dialogEl.returnValue = '';
  });

  closeBtn.addEventListener('click', () => {
    dialogEl.close('close-button');
  });

  function open(initialQuery) {
    if (!dialogEl.open) {
      dialogEl.showModal();
    }
    if (typeof initialQuery === 'string') {
      inputEl.value = initialQuery;
    }
    renderResults(inputEl.value);
    inputEl.focus();
    inputEl.select();
  }

  function close() {
    if (dialogEl.open) {
      dialogEl.close('programmatic');
    }
  }

  if (triggerBtn) {
    triggerBtn.addEventListener('click', () => open());
  }

  // Global keyboard shortcuts: Cmd/Ctrl+K or '/'
  document.addEventListener('keydown', (e) => {
    if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
      e.preventDefault();
      if (dialogEl.open) close();
      else open();
      return;
    }

    if (
      e.key === '/'
      && !e.metaKey
      && !e.ctrlKey
      && !e.altKey
      && !isEditableTarget(e.target)
      && !document.querySelector('dialog[open]')
    ) {
      e.preventDefault();
      open();
    }
  });

  function setSelectedIndex(nextIdx) {
    const items = [...resultsEl.querySelectorAll('[data-search-idx]')];
    if (items.length === 0) {
      activeIndex = -1;
      return;
    }
    if (nextIdx < 0) nextIdx = items.length - 1;
    if (nextIdx >= items.length) nextIdx = 0;
    activeIndex = nextIdx;

    for (let i = 0; i < items.length; i += 1) {
      const selected = i === activeIndex;
      items[i].classList.toggle('is-selected', selected);
      items[i].setAttribute('aria-current', selected ? 'true' : 'false');
    }
    items[activeIndex]?.scrollIntoView({ block: 'nearest' });
  }

  function activateEntry(entry) {
    if (!entry) return;

    if (entry.category === 'sources') {
      const url = safeExternalUrl(entry.item?.url);
      close();
      if (url) {
        window.open(url, '_blank', 'noopener,noreferrer');
      }
      return;
    }

    close();

    if (entry.category === 'forensic_lab') {
      if (entry.subkind === 'org990' && callbacks.onOpenOrg990) {
        callbacks.onOpenOrg990(entry.item);
        return;
      }
      if (entry.subkind === 'watchlist_entity' && entry.linkedCaseId && callbacks.onOpenCase) {
        callbacks.onOpenCase(entry.linkedCaseId);
        return;
      }
      if (callbacks.onJumpSection) {
        callbacks.onJumpSection('#discoveries', { forensicTab: entry.forensicTab ?? 0 });
      } else {
        document.getElementById('discoveries')?.scrollIntoView({ behavior: 'smooth' });
      }
      return;
    }
    if (entry.category === 'cases') {
      callbacks.onOpenCase?.(entry.item);
      return;
    }
    if (entry.category === 'corruption') {
      callbacks.onOpenCorruption?.(entry.item);
      return;
    }
    if (entry.category === 'entities') {
      callbacks.onOpenEntity?.(entry.item);
      return;
    }
    if (entry.category === 'regions') {
      callbacks.onSelectRegion?.(entry.item.id);
      callbacks.onJumpSection?.('#regions');
      return;
    }
    if (entry.category === 'timeline') {
      if (callbacks.onJumpSection) {
        callbacks.onJumpSection('#timeline', { eventId: entry.item.id });
      } else {
        document.getElementById(`timeline-event-${entry.item.id}`)?.scrollIntoView({ behavior: 'smooth', block: 'center' })
          || document.getElementById('timeline')?.scrollIntoView({ behavior: 'smooth' });
      }
      return;
    }
    if (entry.category === 'pacs_vendors') {
      if (entry.subkind === 'vendor') {
        if (callbacks.onJumpSection) {
          callbacks.onJumpSection('#politics', { politicsTab: 3 });
        } else if (entry.linkedEntity && callbacks.onOpenEntity) {
          callbacks.onOpenEntity(entry.linkedEntity);
        }
      } else {
        callbacks.onJumpSection?.('#politics', { politicsTab: 2 });
      }
    }
  }

  function renderEmptyState() {
    renderedEntries = [];
    activeIndex = -1;
    clearBtn.hidden = true;
    statusEl.textContent = `Search across ${groups.length} collections (${groups.map((g) => `${g.total} ${g.label.toLowerCase()}`).slice(0, 3).join(', ')} & more)`;

    resultsEl.innerHTML = `
      <div class="search-empty-state">
        <p class="search-section-label">Quick Audit Searches</p>
        <div class="pill-row search-suggestions" role="group" aria-label="Suggested audit searches">
          ${QUICK_SUGGESTIONS.map((term) => `
            <button type="button" class="pill-btn search-suggestion-chip" data-suggest-query="${escapeHtml(term)}">
              ${escapeHtml(term)}
            </button>
          `).join('')}
        </div>

        <p class="search-section-label" style="margin-top:1.25rem">Indexed Collections</p>
        <div class="search-collections-grid">
          ${groups.map((g) => `
            <div class="search-collection-card">
              <span class="mono search-collection-num">${g.total}</span>
              <span class="search-collection-name">${escapeHtml(g.label)}</span>
            </div>
          `).join('')}
        </div>
      </div>
    `;
  }

  function renderResults(rawValue) {
    const query = (rawValue || '').trim();
    clearBtn.hidden = query.length === 0;

    if (!query) {
      renderEmptyState();
      return;
    }

    const qLower = query.toLowerCase();
    const tokens = qLower.split(/\s+/).filter(Boolean);

    const matchedGroups = [];
    let totalMatches = 0;

    for (const group of groups) {
      const scored = [];
      for (const entry of group.entries) {
        const s = scoreEntry(entry, qLower, tokens);
        if (s > 0) scored.push({ entry, score: s });
      }
      if (scored.length > 0) {
        scored.sort((a, b) => b.score - a.score);
        totalMatches += scored.length;
        matchedGroups.push({
          ...group,
          totalFound: scored.length,
          visible: scored.slice(0, group.limit).map((x) => x.entry),
        });
      }
    }

    if (totalMatches === 0) {
      renderedEntries = [];
      activeIndex = -1;
      statusEl.textContent = `0 matches for "${query}"`;
      resultsEl.innerHTML = `
        <div class="search-no-results">
          <p>No records matched <strong>"${escapeHtml(query)}"</strong> across cases, corruption filings, regions, entities, PACs/vendors, timeline, or primary sources.</p>
          <p class="mono-meta">Try a broader keyword or select a quick search:</p>
          <div class="pill-row search-suggestions" style="margin-top:0.75rem">
            ${QUICK_SUGGESTIONS.slice(0, 6).map((term) => `
              <button type="button" class="pill-btn search-suggestion-chip" data-suggest-query="${escapeHtml(term)}">
                ${escapeHtml(term)}
              </button>
            `).join('')}
          </div>
        </div>
      `;
      return;
    }

    renderedEntries = [];
    let idx = 0;

    const groupsHtml = matchedGroups.map((mg) => {
      const itemsHtml = mg.visible.map((entry) => {
        const myIdx = idx;
        idx += 1;
        renderedEntries.push(entry);

        if (entry.category === 'sources') {
          const safeUrl = safeExternalUrl(entry.item?.url) || '#';
          return `
            <a
              class="search-result-item"
              data-search-idx="${myIdx}"
              href="${escapeHtml(safeUrl)}"
              target="_blank"
              rel="noopener noreferrer"
            >
              <div class="search-result-main">
                <span class="search-result-title">${escapeHtml(entry.title)}</span>
                <span class="search-result-sub">${escapeHtml(entry.subtitle)}</span>
              </div>
              <div class="search-result-right">
                <span class="badge ${entry.tone}">${escapeHtml(entry.badge)}</span>
                <span class="mono-meta search-result-arrow" aria-hidden="true">↗</span>
              </div>
            </a>
          `;
        }

        return `
          <button type="button" class="search-result-item" data-search-idx="${myIdx}">
            <div class="search-result-main">
              <span class="search-result-title">${escapeHtml(entry.title)}</span>
              <span class="search-result-sub">${escapeHtml(entry.subtitle)}</span>
            </div>
            <div class="search-result-right">
              <span class="badge ${entry.tone}">${escapeHtml(entry.badge)}</span>
              <span class="mono-meta search-result-arrow" aria-hidden="true">→</span>
            </div>
          </button>
        `;
      }).join('');

      const overflowNote = mg.totalFound > mg.visible.length
        ? `<p class="mono-meta search-group-more">+ ${mg.totalFound - mg.visible.length} more matching ${escapeHtml(mg.label.toLowerCase())} — refine query to narrow</p>`
        : '';

      return `
        <section class="search-results-group" aria-label="${escapeHtml(mg.label)}">
          <div class="search-group-header">
            <h3 class="search-group-title">${escapeHtml(mg.label)}</h3>
            <span class="mono-meta">${mg.totalFound} ${mg.totalFound === 1 ? 'match' : 'matches'}</span>
          </div>
          <div class="search-group-list">
            ${itemsHtml}
          </div>
          ${overflowNote}
        </section>
      `;
    }).join('');

    statusEl.textContent = `Found ${totalMatches} ${totalMatches === 1 ? 'result' : 'results'} across ${matchedGroups.length} ${matchedGroups.length === 1 ? 'category' : 'categories'} for "${query}"`;
    resultsEl.innerHTML = groupsHtml;
    setSelectedIndex(0);
  }

  inputEl.addEventListener('input', () => {
    window.clearTimeout(debounceTimer);
    debounceTimer = window.setTimeout(() => {
      renderResults(inputEl.value);
    }, 75);
  });

  // IME-safe Enter handling + ArrowUp/ArrowDown navigation (Modern Web Guidance)
  inputEl.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowDown') {
      if (renderedEntries.length > 0) {
        e.preventDefault();
        setSelectedIndex(activeIndex + 1);
      }
      return;
    }

    if (e.key === 'ArrowUp') {
      if (renderedEntries.length > 0) {
        e.preventDefault();
        setSelectedIndex(activeIndex - 1);
      }
      return;
    }

    if (e.key === 'Enter') {
      e.preventDefault();
      if (e.isComposing || e.keyCode === 229) return;
      if (renderedEntries.length > 0) {
        const chosen = renderedEntries[activeIndex >= 0 ? activeIndex : 0];
        activateEntry(chosen);
      }
    }
  });

  clearBtn.addEventListener('click', () => {
    inputEl.value = '';
    renderResults('');
    inputEl.focus();
  });

  resultsEl.addEventListener('click', (e) => {
    const suggestBtn = e.target.closest('[data-suggest-query]');
    if (suggestBtn) {
      inputEl.value = suggestBtn.dataset.suggestQuery;
      renderResults(inputEl.value);
      inputEl.focus();
      return;
    }

    const resultEl = e.target.closest('[data-search-idx]');
    if (!resultEl) return;
    const idx = Number(resultEl.dataset.searchIdx);
    const entry = renderedEntries[idx];
    if (!entry) return;

    if (entry.category === 'sources') {
      // Let native <a> open the external source in a new tab, and close the search dialog cleanly
      close();
      return;
    }

    e.preventDefault();
    activateEntry(entry);
  });

  renderEmptyState();

  return {
    open,
    close,
  };
}
