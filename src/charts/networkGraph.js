/**
 * Interactive 5-Band Editorial Relationship Network ("Follow the Money" Explorer)
 * Pure SVG + Vanilla ES Module rendering all 40 verified nodes across 5 groups
 * in a deterministic 4-column structured matrix/band layout with 68 dual-encoded
 * curved Bézier edges (color + stroke dash pattern), neighborhood illumination,
 * group/edge-type filtering, bounded tooltips, and WCAG semantic table fallback.
 */

import {
  bindKeyboardActivate,
  createTooltip,
  ensureChartStyles,
  escapeHtml,
  getColorVar,
  hideTooltip,
  positionTooltip,
  positionTooltipForElement,
  svgEl,
  truncateText,
} from './helpers.js';

const VIEW_W = 1120;
const VIEW_H = 680;
const PILL_W = 166;
const HALF_PILL_W = PILL_W / 2;

// 4-column editorial x centers (Col 0: Agency, Col 1: Vendor, Col 2: Interest Groups + Corruption Cases, Col 3: Political Arenas)
const COL_CENTER_X = [132, 415, 705, 985];

// Strict visual encoding for the 4 non-equivalent edge types (color + stroke pattern + stroke width)
const EDGE_STYLE_MAP = Object.freeze({
  public_contract: {
    colorVar: 'var(--tone-cobalt, #1d4ed8)',
    dasharray: null,
    width: 1.8,
    shortLabel: 'Public Contract',
    distinction: 'Public Funding',
  },
  audit_finding: {
    colorVar: 'var(--tone-amber, #b54708)',
    dasharray: '6 3',
    width: 1.8,
    shortLabel: 'Audit Finding / Overrun',
    distinction: 'Non-Criminal Audit',
  },
  legal_political: {
    colorVar: 'var(--tone-teal, #0f6b74)',
    dasharray: '2.5 3',
    width: 1.8,
    shortLabel: 'Legal Political Spend',
    distinction: 'Not Fraud (Protected)',
  },
  criminal_case: {
    colorVar: 'var(--tone-crimson, #b42318)',
    dasharray: null,
    width: 2.6,
    shortLabel: 'Criminal / Bribery Case',
    distinction: 'Criminal Prosecution',
  },
});

const GROUP_FALLBACK_COLORS = Object.freeze({
  agency: 'cobalt',
  vendor: 'ochre',
  interest_group: 'teal',
  corruption_case: 'crimson',
  political_arena: 'slate',
});

// Deterministic vertical ordering within each band to minimize edge crossings
// and align domain clusters horizontally (IT, Transit/HSR, Utilities, Healthcare, Local/Homelessness).
const PREFERRED_ORDER = Object.freeze({
  agency: [
    'ng-ag-edd',
    'ng-ag-fiscal-dmv',
    'ng-ag-lametro-sandag',
    'ng-ag-chsra',
    'ng-ag-cpuc-dwr',
    'ng-ag-dhcs',
    'ng-ag-cdcr',
    'ng-ag-sf-city',
    'ng-ag-calich',
    'ng-ag-lahsa',
    'ng-ag-local-gov',
  ],
  vendor: [
    'ng-vn-deloitte',
    'ng-vn-accenture',
    'ng-vn-cgi-sap',
    'ng-vn-tutor-perini',
    'ng-vn-dragados',
    'ng-vn-wsp',
    'ng-vn-mckinsey',
    'ng-vn-centene',
    'ng-vn-kaiser',
    'ng-vn-molina',
  ],
  interest_group: [
    'ng-ig-wspa-chevron',
    'ng-ig-ious',
    'ng-ig-seiu',
    'ng-ig-cta',
    'ng-ig-realtors-caa',
    'ng-ig-ccpoa',
    'ng-ig-tech-vc',
    'ng-ig-cha-cma',
  ],
  corruption_case: [
    'ng-cc-sf-dpw',
    'ng-cc-la-homeless',
    'ng-cc-andrew-do',
    'ng-cc-thao-duong',
    'ng-cc-la-cityhall',
    'ng-cc-williamson',
  ],
  political_arena: [
    'ng-pa-lobbying',
    'ng-pa-gov2026',
    'ng-pa-ballot',
    'ng-pa-behested',
    'ng-pa-parties',
  ],
});

/**
 * Inject minimal network-graph-specific CSS once.
 */
function ensureNetworkStyles() {
  if (typeof document === 'undefined') return;
  if (document.getElementById('ca-network-styles')) return;
  const style = document.createElement('style');
  style.id = 'ca-network-styles';
  style.textContent = `
    .ca-net-svg-wrap {
      width: 100%;
      overflow-x: auto;
      -webkit-overflow-scrolling: touch;
    }
    .ca-net-svg {
      display: block;
      width: 100%;
      min-width: 820px;
      height: auto;
      overflow: visible;
      font-family: var(--font-sans, sans-serif);
    }
    .ca-net-node {
      cursor: pointer;
      outline: none;
      transition: opacity 140ms ease;
    }
    .ca-net-node rect.ca-net-pill-bg {
      transition: fill 120ms ease, stroke 120ms ease, stroke-width 120ms ease;
    }
    .ca-net-node:hover rect.ca-net-pill-bg,
    .ca-net-node:focus-visible rect.ca-net-pill-bg {
      fill: var(--surface-hover, #ece6da);
    }
    .ca-net-node:focus-visible rect.ca-net-pill-bg {
      stroke: var(--accent, #1a365d);
      stroke-width: 2;
    }
    .ca-net-edge-group {
      cursor: pointer;
      outline: none;
    }
    .ca-net-edge-vis {
      transition: opacity 140ms ease, stroke-width 140ms ease;
    }
    .ca-net-edge-group:focus-visible .ca-net-edge-vis {
      opacity: 1 !important;
    }
    .ca-net-legend-line {
      flex: none;
      display: inline-block;
      vertical-align: middle;
    }
    .ca-net-legend-tag {
      font-family: var(--font-mono, ui-monospace, monospace);
      font-size: 0.68rem;
      color: var(--ink-muted, #4e5664);
      padding: 0.08rem 0.32rem;
      border: 1px solid var(--rule, #dcd5c9);
      border-radius: 2px;
      background: var(--surface-well, #f2ede4);
    }
    .ca-net-legend-count {
      margin-left: auto;
      font-family: var(--font-mono, ui-monospace, monospace);
      font-size: 0.74rem;
      color: var(--ink-muted, #4e5664);
    }
    .ca-net-mobile-hint {
      display: none;
      margin: 0.45rem 0 0;
      font-size: 0.75rem;
      color: var(--ink-muted, #4e5664);
    }
    @media (max-width: 860px) {
      .ca-net-mobile-hint {
        display: block;
      }
    }
    @media (prefers-reduced-motion: reduce) {
      .ca-net-node,
      .ca-net-node rect.ca-net-pill-bg,
      .ca-net-edge-vis {
        transition: none !important;
      }
    }
  `;
  document.head.appendChild(style);
}

/**
 * Order nodes in a group deterministically according to PREFERRED_ORDER,
 * appending any additional nodes stably by weight descending.
 */
function orderGroupNodes(nodes, groupId) {
  const orderList = PREFERRED_ORDER[groupId] || [];
  const rankMap = new Map(orderList.map((id, idx) => [id, idx]));
  return [...nodes].sort((a, b) => {
    const ra = rankMap.has(a.id) ? rankMap.get(a.id) : 999;
    const rb = rankMap.has(b.id) ? rankMap.get(b.id) : 999;
    if (ra !== rb) return ra - rb;
    return (Number(b.weight) || 0) - (Number(a.weight) || 0);
  });
}

/**
 * Lay out a single column's nodes evenly within [yStart, yEnd].
 */
function placeVerticalBand(nodes, colIdx, pillH, yStart, yEnd) {
  const n = nodes.length;
  if (n === 0) return;
  const cx = COL_CENTER_X[colIdx];
  const avail = Math.max(n * pillH, yEnd - yStart);
  const gap = n > 1 ? (avail - n * pillH) / (n - 1) : 0;
  let y = n === 1 ? yStart + (avail - pillH) / 2 : yStart;
  for (const node of nodes) {
    node.col = colIdx;
    node.cx = cx;
    node.x = cx - HALF_PILL_W;
    node.y = Number(y.toFixed(1));
    node.w = PILL_W;
    node.h = pillH;
    node.cy = Number((y + pillH / 2).toFixed(1));
    node.leftX = Number((cx - HALF_PILL_W).toFixed(1));
    node.rightX = Number((cx + HALF_PILL_W).toFixed(1));
    y += pillH + gap;
  }
}

/**
 * Build a smooth, legible cubic Bézier SVG path between source and target nodes.
 * Handles:
 *  - Adjacent-column edges (clean S-curves across open gutter)
 *  - Parallel edges between the same unordered node pair (vertical port + curvature separation)
 *  - Same-column edges (gentle outward arcs on outer column side, never touching node text)
 *  - Skip-column edges (graceful curved arc behind intermediate column pills)
 */
function buildEdgePath(src, tgt, parallelIndex, parallelTotal, edgeIdx) {
  const f = (v) => v.toFixed(1);
  // Symmetric offset when multiple edges connect the same two nodes (e.g. contract + audit)
  const pOffset =
    parallelTotal > 1 ? (parallelIndex - (parallelTotal - 1) / 2) * 9.5 : 0;

  // Same-column edges: route outward so the curve NEVER crosses any node pill text
  if (src.col === tgt.col) {
    const dy = Math.abs(tgt.cy - src.cy);
    const arcDepth = Math.min(44, 18 + dy * 0.12 + Math.abs(pOffset) * 1.1);
    const y0 = src.cy + pOffset * 0.45;
    const y1 = tgt.cy + pOffset * 0.45;

    if (src.col === 0) {
      const x = src.leftX;
      const ctrlX = Math.max(6, x - arcDepth);
      return `M ${f(x)},${f(y0)} C ${f(ctrlX)},${f(y0)} ${f(ctrlX)},${f(y1)} ${f(x)},${f(y1)}`;
    }
    if (src.col === 3) {
      const x = src.rightX;
      const ctrlX = Math.min(VIEW_W - 6, x + arcDepth);
      return `M ${f(x)},${f(y0)} C ${f(ctrlX)},${f(y0)} ${f(ctrlX)},${f(y1)} ${f(x)},${f(y1)}`;
    }
    // Fallback for any future same-column edge in inner columns
    const x = src.rightX;
    const ctrlX = x + Math.min(34, arcDepth);
    return `M ${f(x)},${f(y0)} C ${f(ctrlX)},${f(y0)} ${f(ctrlX)},${f(y1)} ${f(x)},${f(y1)}`;
  }

  // Cross-column edges: always orient leftNode -> rightNode for clean symmetric Bézier handles
  const leftNode = src.col < tgt.col ? src : tgt;
  const rightNode = src.col < tgt.col ? tgt : src;
  const colSpan = rightNode.col - leftNode.col;

  const x0 = leftNode.rightX;
  const x1 = rightNode.leftX;
  const y0 = leftNode.cy + pOffset * 0.55;
  const y1 = rightNode.cy + pOffset * 0.55;
  const dx = x1 - x0;

  if (colSpan === 1) {
    const handle = dx * 0.44;
    const curveShift = pOffset * 0.9;
    return `M ${f(x0)},${f(y0)} C ${f(x0 + handle)},${f(y0 + curveShift)} ${f(x1 - handle)},${f(y1 + curveShift)} ${f(x1)},${f(y1)}`;
  }

  // Skip-column edge (colSpan >= 2): gentle vertical bow so curves stay airy and distinct
  const bowDir = y0 <= y1 ? -1 : 1;
  const stagger = ((edgeIdx % 3) - 1) * 8;
  const bow = bowDir * (14 + colSpan * 5) + pOffset * 1.15 + stagger;
  const c0x = x0 + dx * 0.34;
  const c1x = x1 - dx * 0.34;
  const c0y = Math.max(54, Math.min(VIEW_H - 18, y0 + bow));
  const c1y = Math.max(54, Math.min(VIEW_H - 18, y1 + bow));

  return `M ${f(x0)},${f(y0)} C ${f(c0x)},${f(c0y)} ${f(c1x)},${f(c1y)} ${f(x1)},${f(y1)}`;
}

/**
 * Render an interactive pure-SVG 5-band editorial relationship network + WCAG table fallback.
 *
 * @param {HTMLElement} container
 * @param {{
 *   title?: string,
 *   subtitle?: string,
 *   disclaimer?: string,
 *   groups?: Array<{ id: string, label: string, color_key?: string, description?: string }>,
 *   edge_types?: Array<{ id: string, label: string, color_key?: string, is_illegal?: boolean, description?: string }>,
 *   nodes: Array<any>,
 *   edges: Array<any>
 * }} networkGraph
 * @param {{
 *   activeGroup?: string,
 *   activeEdgeType?: string,
 *   selectedNodeId?: string | null,
 *   onSelectNode?: (node: any, connectedEdges: any[], neighborNodes: any[]) => void,
 *   onSelectEdge?: (edge: any, sourceNode: any, targetNode: any) => void
 * }} [options]
 */
export function renderNetworkGraph(
  container,
  networkGraph,
  {
    activeGroup = 'all',
    activeEdgeType = 'all',
    selectedNodeId = null,
    onSelectNode,
    onSelectEdge,
  } = {}
) {
  if (!container) return;
  ensureChartStyles();
  ensureNetworkStyles();
  container.innerHTML = '';

  if (
    !networkGraph ||
    !Array.isArray(networkGraph.nodes) ||
    networkGraph.nodes.length === 0
  ) {
    const empty = document.createElement('div');
    empty.className = 'ca-empty-state';
    empty.textContent = 'No relationship network data available.';
    container.appendChild(empty);
    return;
  }

  const shell = document.createElement('div');
  shell.className = 'ca-chart-shell ca-network-shell';
  container.appendChild(shell);

  const tooltip = createTooltip(shell);

  // Build metadata lookup maps
  const groupMetaMap = new Map(
    (Array.isArray(networkGraph.groups) ? networkGraph.groups : []).map((g) => [g.id, g])
  );
  const edgeTypeMetaMap = new Map(
    (Array.isArray(networkGraph.edge_types) ? networkGraph.edge_types : []).map((et) => [et.id, et])
  );

  // Clone nodes into layout records
  const nodes = networkGraph.nodes.map((raw) => {
    const gMeta = groupMetaMap.get(raw.group);
    const colorKey = gMeta?.color_key || GROUP_FALLBACK_COLORS[raw.group] || 'slate';
    return {
      ...raw,
      _raw: raw,
      colorKey,
      color: getColorVar(colorKey),
      groupLabel: gMeta?.label || raw.group,
      connectedEdges: [],
      neighborIds: new Set(),
    };
  });

  const nodeMap = new Map(nodes.map((n) => [n.id, n]));

  // Partition nodes into the 4 structured editorial columns
  const agencies = orderGroupNodes(
    nodes.filter((n) => n.group === 'agency'),
    'agency'
  );
  const vendors = orderGroupNodes(
    nodes.filter((n) => n.group === 'vendor'),
    'vendor'
  );
  const interestGroups = orderGroupNodes(
    nodes.filter((n) => n.group === 'interest_group'),
    'interest_group'
  );
  const corruptionCases = orderGroupNodes(
    nodes.filter((n) => n.group === 'corruption_case'),
    'corruption_case'
  );
  const politicalArenas = orderGroupNodes(
    nodes.filter((n) => n.group === 'political_arena'),
    'political_arena'
  );

  // Place each band cleanly with zero text overlap
  placeVerticalBand(agencies, 0, 34, 68, 650);
  placeVerticalBand(vendors, 1, 34, 78, 640);
  placeVerticalBand(interestGroups, 2, 31, 66, 368);
  placeVerticalBand(corruptionCases, 2, 31, 418, 648);
  placeVerticalBand(politicalArenas, 3, 42, 128, 578);

  // Resolve valid edges & compute parallel pair indices
  const rawEdges = Array.isArray(networkGraph.edges) ? networkGraph.edges : [];
  const pairCounts = new Map();
  const resolvedEdges = [];

  for (const raw of rawEdges) {
    const src = nodeMap.get(raw.source);
    const tgt = nodeMap.get(raw.target);
    if (!src || !tgt) continue;
    const pairKey = [src.id, tgt.id].sort().join('||');
    const idxInPair = pairCounts.get(pairKey) || 0;
    pairCounts.set(pairKey, idxInPair + 1);

    const style = EDGE_STYLE_MAP[raw.edge_type] || EDGE_STYLE_MAP.public_contract;
    const etMeta = edgeTypeMetaMap.get(raw.edge_type);

    const rec = {
      ...raw,
      _raw: raw,
      src,
      tgt,
      pairKey,
      parallelIndex: idxInPair,
      parallelTotal: 1,
      style,
      typeLabel: etMeta?.label || style.shortLabel,
      isIllegal: Boolean(etMeta?.is_illegal ?? raw.edge_type === 'criminal_case'),
      typeDescription: etMeta?.description || '',
    };
    resolvedEdges.push(rec);
    src.connectedEdges.push(rec);
    tgt.connectedEdges.push(rec);
    src.neighborIds.add(tgt.id);
    tgt.neighborIds.add(src.id);
  }

  for (const edge of resolvedEdges) {
    edge.parallelTotal = pairCounts.get(edge.pairKey) || 1;
  }

  // Evaluate active filter matching
  const hasGroupFilter = Boolean(activeGroup && activeGroup !== 'all');
  const hasEdgeFilter = Boolean(activeEdgeType && activeEdgeType !== 'all');

  const activeEdgeIds = new Set();
  const activeNodeIds = new Set();
  const primaryGroupNodeIds = new Set();

  for (const node of nodes) {
    if (!hasGroupFilter || node.group === activeGroup) {
      primaryGroupNodeIds.add(node.id);
    }
  }

  for (const edge of resolvedEdges) {
    const edgeTypeOk = !hasEdgeFilter || edge.edge_type === activeEdgeType;
    const groupOk =
      !hasGroupFilter || edge.src.group === activeGroup || edge.tgt.group === activeGroup;
    if (edgeTypeOk && groupOk) {
      activeEdgeIds.add(edge.id);
      activeNodeIds.add(edge.src.id);
      activeNodeIds.add(edge.tgt.id);
    }
  }

  // Always keep nodes of the explicitly selected group visible even if an edge filter excludes their edges
  if (hasGroupFilter) {
    for (const id of primaryGroupNodeIds) {
      activeNodeIds.add(id);
    }
  }

  const visibleEdgeList = resolvedEdges.filter((e) => activeEdgeIds.has(e.id));

  // Crisp inline legend showing all 4 non-equivalent edge types (color + dash pattern + legal/criminal distinction)
  const legendOrder = ['public_contract', 'audit_finding', 'legal_political', 'criminal_case'];
  const legend = document.createElement('div');
  legend.className = 'ca-chart-legend';
  legend.setAttribute('aria-label', 'Connection type legend');
  legend.innerHTML =
    legendOrder
      .map((typeId) => {
        const st = EDGE_STYLE_MAP[typeId];
        const meta = edgeTypeMetaMap.get(typeId);
        const label = meta?.label || st.shortLabel;
        const dashAttr = st.dasharray ? ` stroke-dasharray="${st.dasharray}"` : '';
        const dimStyle =
          hasEdgeFilter && activeEdgeType !== typeId ? ' style="opacity:0.42;"' : '';
        return `
          <span class="ca-legend-item"${dimStyle}>
            <svg class="ca-net-legend-line" width="26" height="12" viewBox="0 0 26 12" aria-hidden="true">
              <line x1="1" y1="6" x2="25" y2="6" stroke="${st.colorVar}" stroke-width="${st.width}" stroke-linecap="round"${dashAttr} />
            </svg>
            <span>${escapeHtml(label)}</span>
            <span class="ca-net-legend-tag">${escapeHtml(st.distinction)}</span>
          </span>
        `;
      })
      .join('') +
    `<span class="ca-net-legend-count">Showing ${visibleEdgeList.length} of ${resolvedEdges.length} connections</span>`;
  shell.appendChild(legend);

  const svgWrap = document.createElement('div');
  svgWrap.className = 'ca-net-svg-wrap';
  shell.appendChild(svgWrap);

  const svg = svgEl('svg', {
    class: 'ca-net-svg',
    viewBox: `0 0 ${VIEW_W} ${VIEW_H}`,
    role: 'img',
    'aria-label': `California Follow the Money relationship network with ${nodes.length} entities and ${visibleEdgeList.length} active connections across 4 non-equivalent edge types`,
  });

  // Subtle column guide bands & editorial headers
  const chromeLayer = svgEl('g', { 'aria-hidden': 'true' });

  const colHeaders = [
    { col: 0, title: 'PUBLIC AGENCIES', count: agencies.length, colorKey: 'cobalt' },
    { col: 1, title: 'MAJOR CONTRACTORS', count: vendors.length, colorKey: 'ochre' },
    { col: 2, title: 'INTEREST GROUPS & UNIONS', count: interestGroups.length, colorKey: 'teal' },
    { col: 3, title: 'LEGAL POLITICAL ARENAS', count: politicalArenas.length, colorKey: 'slate' },
  ];

  for (const h of colHeaders) {
    const cx = COL_CENTER_X[h.col];
    const xLeft = cx - HALF_PILL_W;
    // Subtle vertical column backing tint
    chromeLayer.appendChild(
      svgEl('rect', {
        x: (xLeft - 6).toFixed(1),
        y: 52,
        width: PILL_W + 12,
        height: VIEW_H - 64,
        rx: 4,
        fill: 'var(--surface-well, #f2ede4)',
        'fill-opacity': 0.38,
      })
    );
    // Column header title + count
    chromeLayer.appendChild(
      svgEl(
        'text',
        {
          x: cx,
          y: 26,
          'text-anchor': 'middle',
          fill: 'var(--ink, #151921)',
          'font-size': 10.5,
          'font-weight': 700,
          'letter-spacing': '0.07em',
          class: 'ca-mono',
        },
        `${h.title} (${h.count})`
      )
    );
    // Crisp accent underline rule under header
    chromeLayer.appendChild(
      svgEl('line', {
        x1: xLeft,
        y1: 36,
        x2: xLeft + PILL_W,
        y2: 36,
        stroke: getColorVar(h.colorKey),
        'stroke-width': 2.2,
      })
    );
  }

  // Subtle divider rule separating Interest Groups (top) from Prosecuted Corruption Cases (bottom) inside Col 2
  const col2Left = COL_CENTER_X[2] - HALF_PILL_W;
  chromeLayer.appendChild(
    svgEl('line', {
      x1: col2Left,
      y1: 386,
      x2: col2Left + PILL_W,
      y2: 386,
      stroke: 'var(--tone-crimson, #b42318)',
      'stroke-width': 1.4,
      'stroke-dasharray': '4 3',
      'stroke-opacity': 0.75,
    })
  );
  chromeLayer.appendChild(
    svgEl(
      'text',
      {
        x: COL_CENTER_X[2],
        y: 405,
        'text-anchor': 'middle',
        fill: 'var(--tone-crimson, #b42318)',
        'font-size': 9.6,
        'font-weight': 700,
        'letter-spacing': '0.06em',
        class: 'ca-mono',
      },
      `PROSECUTED CORRUPTION (${corruptionCases.length})`
    )
  );

  svg.appendChild(chromeLayer);

  // Edges layer sits cleanly beneath opaque node pills
  const edgesLayer = svgEl('g', { class: 'ca-net-edges' });
  svg.appendChild(edgesLayer);

  const nodesLayer = svgEl('g', { class: 'ca-net-nodes' });
  svg.appendChild(nodesLayer);

  // Track DOM elements for fast O(V+E) highlight updates without re-rendering SVG
  const edgeDomMap = new Map();
  const nodeDomMap = new Map();

  // Helper: build rich bounded tooltip HTML for a node
  function buildNodeTooltipHtml(node) {
    const edgeCounts = { public_contract: 0, audit_finding: 0, legal_political: 0, criminal_case: 0 };
    for (const e of node.connectedEdges) {
      if (edgeCounts[e.edge_type] !== undefined) edgeCounts[e.edge_type]++;
    }
    const breakdownParts = [];
    if (edgeCounts.public_contract) breakdownParts.push(`${edgeCounts.public_contract} contract`);
    if (edgeCounts.audit_finding) breakdownParts.push(`${edgeCounts.audit_finding} audit`);
    if (edgeCounts.legal_political) breakdownParts.push(`${edgeCounts.legal_political} legal political`);
    if (edgeCounts.criminal_case) breakdownParts.push(`${edgeCounts.criminal_case} criminal`);

    return `
      <div class="ca-tooltip-kicker">${escapeHtml(node.groupLabel)}${node.sector ? ` · ${escapeHtml(node.sector)}` : ''}</div>
      <div class="ca-tooltip-title">${escapeHtml(node.label || node.short_label)}</div>
      ${node.amount_display ? `<div class="ca-tooltip-value" style="color:${node.color};">${escapeHtml(node.amount_display)}</div>` : ''}
      <p class="ca-tooltip-body">${escapeHtml(truncateText(node.summary || '', 200))}</p>
      <div class="ca-tooltip-meta">
        <div><strong>Connections (${node.connectedEdges.length}):</strong> ${escapeHtml(breakdownParts.join(' · ') || 'None')}</div>
      </div>
      <div class="ca-tooltip-cta">Click to inspect entity connections →</div>
    `;
  }

  // Helper: build rich bounded tooltip HTML for an edge
  function buildEdgeTooltipHtml(edge) {
    const legalBadge = edge.isIllegal
      ? 'Criminal Prosecution (Court Record / Indictment)'
      : edge.edge_type === 'legal_political'
        ? 'Legal Political Spend — Not Fraud'
        : edge.edge_type === 'audit_finding'
          ? 'Audited Finding / Overrun — Not Criminal Bribery'
          : 'Documented Public Contract / Budget Flow';
    return `
      <div class="ca-tooltip-kicker">${escapeHtml(edge.typeLabel)}</div>
      <div class="ca-tooltip-title">${escapeHtml(edge.src.short_label)} → ${escapeHtml(edge.tgt.short_label)}</div>
      <div class="ca-tooltip-value" style="color:${edge.style.colorVar};">${escapeHtml(edge.amount_display || edge.label || '')}</div>
      <p class="ca-tooltip-body"><strong>${escapeHtml(edge.label || '')}:</strong> ${escapeHtml(truncateText(edge.note || '', 195))}</p>
      <div class="ca-tooltip-meta">
        <div><strong>Classification:</strong> ${escapeHtml(legalBadge)}</div>
      </div>
      <div class="ca-tooltip-cta">Click to inspect relationship →</div>
    `;
  }

  // Compute resting opacity for an edge given current filters
  function getRestingEdgeOpacity(edge) {
    if (!activeEdgeIds.has(edge.id)) {
      return hasGroupFilter || hasEdgeFilter ? 0.05 : 0.28;
    }
    if (hasEdgeFilter) return 0.78;
    if (hasGroupFilter) return 0.54;
    return 0.28;
  }

  // Compute resting opacity for a node given current filters
  function getRestingNodeOpacity(node) {
    if (!hasGroupFilter && !hasEdgeFilter) return 1;
    if (hasGroupFilter && node.group === activeGroup) return 1;
    if (activeNodeIds.has(node.id)) return hasGroupFilter ? 0.78 : 1;
    return 0.16;
  }

  // Apply interactive highlight state across all nodes & edges
  function applyFocusState(focus) {
    const effective =
      focus || (selectedNodeId && nodeMap.has(selectedNodeId) ? { kind: 'node', id: selectedNodeId } : null);

    if (!effective) {
      // Resting state
      for (const edge of resolvedEdges) {
        const entry = edgeDomMap.get(edge.id);
        if (!entry) continue;
        const op = getRestingEdgeOpacity(edge);
        entry.vis.setAttribute('opacity', String(op));
        entry.vis.setAttribute('stroke-width', String(edge.style.width));
        entry.group.style.pointerEvents = activeEdgeIds.has(edge.id) ? 'auto' : 'none';
      }
      for (const node of nodes) {
        const entry = nodeDomMap.get(node.id);
        if (!entry) continue;
        entry.group.setAttribute('opacity', String(getRestingNodeOpacity(node)));
        entry.bg.setAttribute('stroke', 'var(--rule, #dcd5c9)');
        entry.bg.setAttribute('stroke-width', '1');
      }
      return;
    }

    if (effective.kind === 'node') {
      const targetNode = nodeMap.get(effective.id);
      if (!targetNode) return;

      // Determine which edges incident to targetNode should illuminate
      const incidentEdgeIds = new Set();
      const litNodeIds = new Set([targetNode.id]);
      for (const e of targetNode.connectedEdges) {
        if (!hasEdgeFilter || e.edge_type === activeEdgeType) {
          incidentEdgeIds.add(e.id);
          litNodeIds.add(e.src.id);
          litNodeIds.add(e.tgt.id);
        }
      }

      for (const edge of resolvedEdges) {
        const entry = edgeDomMap.get(edge.id);
        if (!entry) continue;
        if (incidentEdgeIds.has(edge.id)) {
          entry.vis.setAttribute('opacity', '0.95');
          entry.vis.setAttribute('stroke-width', String(Number((edge.style.width + 1).toFixed(1))));
          entry.group.style.pointerEvents = 'auto';
        } else {
          entry.vis.setAttribute('opacity', activeEdgeIds.has(edge.id) ? '0.12' : '0.04');
          entry.vis.setAttribute('stroke-width', String(edge.style.width));
        }
      }

      for (const node of nodes) {
        const entry = nodeDomMap.get(node.id);
        if (!entry) continue;
        const isTarget = node.id === targetNode.id;
        const isNeighbor = litNodeIds.has(node.id);
        entry.group.setAttribute('opacity', isNeighbor ? '1' : '0.12');
        entry.bg.setAttribute('stroke', isTarget ? node.color : isNeighbor ? 'var(--ink-muted, #4e5664)' : 'var(--rule, #dcd5c9)');
        entry.bg.setAttribute('stroke-width', isTarget ? '2' : isNeighbor ? '1.2' : '1');
      }
      return;
    }

    if (effective.kind === 'edge') {
      const targetEdge = resolvedEdges.find((e) => e.id === effective.id);
      if (!targetEdge) return;

      for (const edge of resolvedEdges) {
        const entry = edgeDomMap.get(edge.id);
        if (!entry) continue;
        if (edge.id === targetEdge.id) {
          entry.vis.setAttribute('opacity', '1');
          entry.vis.setAttribute('stroke-width', String(Number((edge.style.width + 1.4).toFixed(1))));
        } else {
          entry.vis.setAttribute('opacity', activeEdgeIds.has(edge.id) ? '0.12' : '0.04');
          entry.vis.setAttribute('stroke-width', String(edge.style.width));
        }
      }

      for (const node of nodes) {
        const entry = nodeDomMap.get(node.id);
        if (!entry) continue;
        const isEndpoint = node.id === targetEdge.src.id || node.id === targetEdge.tgt.id;
        entry.group.setAttribute('opacity', isEndpoint ? '1' : '0.12');
        entry.bg.setAttribute('stroke', isEndpoint ? targetEdge.style.colorVar : 'var(--rule, #dcd5c9)');
        entry.bg.setAttribute('stroke-width', isEndpoint ? '1.8' : '1');
      }
    }
  }

  // Render all 68 curved Bézier edges (with invisible 11px hit targets for effortless hover/click)
  resolvedEdges.forEach((edge, idx) => {
    const d = buildEdgePath(edge.src, edge.tgt, edge.parallelIndex, edge.parallelTotal, idx);
    const isActive = activeEdgeIds.has(edge.id);

    const g = svgEl('g', {
      class: 'ca-net-edge-group',
      tabindex: isActive ? '0' : '-1',
      role: 'button',
      'aria-label': `${edge.typeLabel}: ${edge.src.short_label} to ${edge.tgt.short_label} — ${edge.label || ''} (${edge.amount_display || ''})`,
      'data-edge-id': edge.id,
      'data-edge-type': edge.edge_type,
    });

    // Wide transparent hit path so thin curves are easy to hover and click
    const hit = svgEl('path', {
      d,
      fill: 'none',
      stroke: 'transparent',
      'stroke-width': 11,
      'stroke-linecap': 'round',
    });

    const vis = svgEl('path', {
      class: 'ca-net-edge-vis',
      d,
      fill: 'none',
      stroke: edge.style.colorVar,
      'stroke-width': edge.style.width,
      'stroke-dasharray': edge.style.dasharray,
      'stroke-linecap': 'round',
      opacity: getRestingEdgeOpacity(edge),
    });

    g.appendChild(hit);
    g.appendChild(vis);

    const handleSelect = () => {
      if (typeof onSelectEdge === 'function') {
        onSelectEdge(edge._raw, edge.src._raw, edge.tgt._raw);
      }
    };

    g.addEventListener('pointerenter', (e) => {
      applyFocusState({ kind: 'edge', id: edge.id });
      tooltip.style.setProperty('--tooltip-accent', edge.style.colorVar);
      tooltip.innerHTML = buildEdgeTooltipHtml(edge);
      positionTooltip(tooltip, shell, e.clientX, e.clientY);
    });
    g.addEventListener('pointermove', (e) => {
      positionTooltip(tooltip, shell, e.clientX, e.clientY);
    });
    g.addEventListener('pointerleave', () => {
      applyFocusState(null);
      hideTooltip(tooltip);
    });
    g.addEventListener('focus', () => {
      applyFocusState({ kind: 'edge', id: edge.id });
      tooltip.style.setProperty('--tooltip-accent', edge.style.colorVar);
      tooltip.innerHTML = buildEdgeTooltipHtml(edge);
      positionTooltipForElement(tooltip, shell, g);
    });
    g.addEventListener('blur', () => {
      applyFocusState(null);
      hideTooltip(tooltip);
    });
    g.addEventListener('click', handleSelect);
    bindKeyboardActivate(g, handleSelect);

    edgeDomMap.set(edge.id, { group: g, vis });
    edgesLayer.appendChild(g);
  });

  // Render all 40 editorial node pills cleanly on top of edges
  for (const node of nodes) {
    const isSelected = Boolean(selectedNodeId && node.id === selectedNodeId);
    const deg = node.connectedEdges.length;

    const g = svgEl('g', {
      class: `ca-net-node${isSelected ? ' is-selected' : ''}`,
      tabindex: '0',
      role: 'button',
      'aria-pressed': isSelected ? 'true' : 'false',
      'aria-label': `${node.label || node.short_label} (${node.groupLabel}, ${deg} connections). Click to inspect.`,
      'data-node-id': node.id,
      'data-group': node.group,
    });

    // Crisp opaque editorial card pill
    const bg = svgEl('rect', {
      class: 'ca-net-pill-bg',
      x: node.x,
      y: node.y,
      width: node.w,
      height: node.h,
      rx: 3,
      fill: 'var(--surface-card, #ffffff)',
      stroke: isSelected ? node.color : 'var(--rule, #dcd5c9)',
      'stroke-width': isSelected ? 2 : 1,
    });
    g.appendChild(bg);

    // Selected outer editorial halo frame (static, zero pulse)
    if (isSelected) {
      g.appendChild(
        svgEl('rect', {
          x: (node.x - 3).toFixed(1),
          y: (node.y - 3).toFixed(1),
          width: node.w + 6,
          height: node.h + 6,
          rx: 5,
          fill: 'none',
          stroke: node.color,
          'stroke-width': 1,
          'stroke-dasharray': '3 2.5',
          'stroke-opacity': 0.78,
          'pointer-events': 'none',
        })
      );
    }

    // Left vertical group-color bar
    g.appendChild(
      svgEl('rect', {
        x: node.x,
        y: node.y,
        width: 4.5,
        height: node.h,
        rx: 2,
        fill: node.color,
        'pointer-events': 'none',
      })
    );

    // Primary crisp short_label text (guaranteed fit inside 166px pill)
    const labelText = truncateText(node.short_label || node.label, 20);
    const isArena = node.group === 'political_arena';

    g.appendChild(
      svgEl(
        'text',
        {
          x: (node.x + 11).toFixed(1),
          y: isArena ? (node.y + 17.5).toFixed(1) : (node.cy + 3.8).toFixed(1),
          'text-anchor': 'start',
          fill: 'var(--ink, #151921)',
          'font-size': 11,
          'font-weight': 600,
          'pointer-events': 'none',
        },
        labelText
      )
    );

    // Political arena pills are taller (42px) — show compact second-line legal channel descriptor
    if (isArena && node.amount_display) {
      g.appendChild(
        svgEl(
          'text',
          {
            x: (node.x + 11).toFixed(1),
            y: (node.y + 32).toFixed(1),
            'text-anchor': 'start',
            fill: 'var(--ink-muted, #4e5664)',
            'font-size': 9.2,
            class: 'ca-mono',
            'pointer-events': 'none',
          },
          truncateText(node.amount_display, 21)
        )
      );
    }

    // Compact right-aligned degree badge (shows exact number of verified links)
    const badgeW = 20;
    const badgeH = 15;
    const badgeX = node.rightX - badgeW - 6;
    const badgeY = isArena ? node.y + 7 : node.cy - badgeH / 2;

    g.appendChild(
      svgEl('rect', {
        x: badgeX.toFixed(1),
        y: badgeY.toFixed(1),
        width: badgeW,
        height: badgeH,
        rx: 2.5,
        fill: 'var(--surface-well, #f2ede4)',
        'pointer-events': 'none',
      })
    );
    g.appendChild(
      svgEl(
        'text',
        {
          x: (badgeX + badgeW / 2).toFixed(1),
          y: (badgeY + 10.6).toFixed(1),
          'text-anchor': 'middle',
          fill: 'var(--ink-muted, #4e5664)',
          'font-size': 9,
          'font-weight': 600,
          class: 'ca-mono',
          'pointer-events': 'none',
        },
        String(deg)
      )
    );

    const handleSelect = () => {
      if (typeof onSelectNode === 'function') {
        const connectedRawEdges = node.connectedEdges.map((e) => e._raw);
        const neighborRawNodes = [...node.neighborIds]
          .map((id) => nodeMap.get(id)?._raw)
          .filter(Boolean);
        onSelectNode(node._raw, connectedRawEdges, neighborRawNodes);
      }
    };

    g.addEventListener('pointerenter', (e) => {
      applyFocusState({ kind: 'node', id: node.id });
      tooltip.style.setProperty('--tooltip-accent', node.color);
      tooltip.innerHTML = buildNodeTooltipHtml(node);
      positionTooltip(tooltip, shell, e.clientX, e.clientY);
    });
    g.addEventListener('pointermove', (e) => {
      positionTooltip(tooltip, shell, e.clientX, e.clientY);
    });
    g.addEventListener('pointerleave', () => {
      applyFocusState(null);
      hideTooltip(tooltip);
    });
    g.addEventListener('focus', () => {
      applyFocusState({ kind: 'node', id: node.id });
      tooltip.style.setProperty('--tooltip-accent', node.color);
      tooltip.innerHTML = buildNodeTooltipHtml(node);
      positionTooltipForElement(tooltip, shell, g);
    });
    g.addEventListener('blur', () => {
      applyFocusState(null);
      hideTooltip(tooltip);
    });
    g.addEventListener('click', handleSelect);
    bindKeyboardActivate(g, handleSelect);

    nodeDomMap.set(node.id, { group: g, bg });
    nodesLayer.appendChild(g);
  }

  // Apply initial resting or selected-node visual state
  applyFocusState(null);

  svgWrap.appendChild(svg);

  // Subtle mobile pan hint (hidden on desktop via CSS)
  const mobileHint = document.createElement('p');
  mobileHint.className = 'ca-net-mobile-hint';
  mobileHint.textContent =
    'Tip: Swipe horizontally across the network to inspect all four columns, tap any entity or connection to highlight links, or expand the table below.';
  shell.appendChild(mobileHint);

  // Collapsible WCAG semantic table fallback
  const details = document.createElement('details');
  details.className = 'sr-table-toggle';
  const summary = document.createElement('summary');
  const countText =
    visibleEdgeList.length === resolvedEdges.length
      ? `${resolvedEdges.length} connections`
      : `${visibleEdgeList.length} of ${resolvedEdges.length} connections`;
  summary.textContent = `View network relationships table (${countText})`;
  details.appendChild(summary);

  const tableWrap = document.createElement('div');
  tableWrap.className = 'sr-table-wrap';

  const rowsHtml = visibleEdgeList
    .map(
      (e) => `
      <tr>
        <td><strong>${escapeHtml(e.src.label || e.src.short_label)}</strong><br><span style="color:var(--ink-muted);font-size:0.72rem;">${escapeHtml(e.src.groupLabel)}</span></td>
        <td>${escapeHtml(e.typeLabel)}</td>
        <td><strong>${escapeHtml(e.tgt.label || e.tgt.short_label)}</strong><br><span style="color:var(--ink-muted);font-size:0.72rem;">${escapeHtml(e.tgt.groupLabel)}</span></td>
        <td class="ca-num">${escapeHtml(e.amount_display || '—')}</td>
        <td>${escapeHtml(e.note || e.label || '')}</td>
      </tr>`
    )
    .join('');

  tableWrap.innerHTML = `
    <table>
      <caption>${escapeHtml(networkGraph.title || 'California Follow the Money Relationship Network')} — ${escapeHtml(countText)} (Legal political activity strictly separated from audited overruns and criminal prosecutions)</caption>
      <thead>
        <tr>
          <th scope="col">Source Entity</th>
          <th scope="col">Relationship Type</th>
          <th scope="col">Target Entity / Arena</th>
          <th scope="col" style="text-align:right;">Documented Scale</th>
          <th scope="col">Verified Context</th>
        </tr>
      </thead>
      <tbody>${rowsHtml}</tbody>
    </table>
  `;

  details.appendChild(tableWrap);
  shell.appendChild(details);
}
