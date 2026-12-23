/**
 * Interactive Editorial SVG Map of California (Pure SVG + Vanilla ES Module)
 * Renders an accurate, cartographically projected California silhouette,
 * Central Valley High-Speed Rail Merced–Bakersfield corridor, and all 8 audited
 * regional profiles with zero-overlap editorial leader callouts, static double-ring
 * selection reticle, bounded hover/focus tooltips, and WCAG semantic table fallback.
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

// Equirectangular projection tuned to California's mid-latitude (37.2° N)
// inside viewBox="0 0 560 640", leaving generous open ocean & border margins
// for editorial callout tags without colliding with the state silhouette.
const VIEW_W = 560;
const VIEW_H = 640;
const SCALE_Y = 49.5;
const SCALE_X = SCALE_Y * Math.cos((37.2 * Math.PI) / 180); // ~39.43 px/deg
const LON_MIN = -124.41;
const LAT_MAX = 42.01;
const PAD_X = 116;
const PAD_Y = 58;

/**
 * Project [latitude, longitude] into SVG viewBox coordinates.
 * @param {number} lat
 * @param {number} lon
 * @returns {[number, number]}
 */
function project(lat, lon) {
  const x = PAD_X + (lon - LON_MIN) * SCALE_X;
  const y = PAD_Y + (LAT_MAX - lat) * SCALE_Y;
  return [Number(x.toFixed(1)), Number(y.toFixed(1))];
}

// Accurate California political & coastal boundary (clockwise from NW OR border):
// Del Norte/Oregon -> Modoc -> Lake Tahoe -> angled Nevada border -> Colorado River ->
// Baja/Mexico border -> San Diego -> LA Bight -> Point Conception -> Big Sur ->
// Monterey Bay -> San Francisco Bay indentation -> Point Reyes -> Cape Mendocino.
const CALIFORNIA_OUTLINE_COORDS = [
  [42.0, -124.21],
  [42.0, -120.0],
  [39.0, -120.0],
  [38.94, -119.99],
  [38.0, -118.73],
  [37.0, -117.42],
  [36.0, -116.05],
  [35.0, -114.63],
  [34.72, -114.48],
  [34.45, -114.33],
  [34.25, -114.13],
  [33.95, -114.52],
  [33.55, -114.62],
  [33.03, -114.68],
  [32.72, -114.56],
  [32.68, -115.49],
  [32.53, -117.12],
  // Pacific Coast (south to north)
  [32.68, -117.25],
  [32.85, -117.28],
  [33.2, -117.39],
  [33.46, -117.71],
  [33.62, -117.93],
  [33.74, -118.11],
  [33.75, -118.41],
  [34.01, -118.5],
  [34.04, -118.92],
  [34.15, -119.22],
  [34.41, -119.7],
  [34.45, -120.47],
  [34.58, -120.64],
  [35.15, -120.68],
  [35.37, -120.87],
  [35.66, -121.29],
  [36.3, -121.89],
  [36.62, -121.93],
  [36.6, -121.85],
  [36.8, -121.79],
  [36.96, -122.02],
  [37.18, -122.4],
  [37.48, -122.46],
  [37.78, -122.51],
  // San Francisco Bay indentation
  [37.8, -122.42],
  [37.72, -122.36],
  [37.5, -122.15],
  [37.46, -122.06],
  [37.64, -122.18],
  [37.82, -122.31],
  [37.96, -122.37],
  [38.05, -122.46],
  [37.83, -122.48],
  // North Coast up to Cape Mendocino & Oregon border
  [37.9, -122.64],
  [38.0, -123.02],
  [38.31, -123.06],
  [38.95, -123.73],
  [39.44, -123.81],
  [40.02, -124.08],
  [40.44, -124.41],
  [40.8, -124.2],
  [41.13, -124.16],
  [41.75, -124.2],
];

// Stylized Central Valley / High-Speed Rail 171-mile Initial Operating Segment
// (Merced -> Madera -> Fresno -> Kings/Tulare -> Bakersfield)
const HSR_CORRIDOR_STOPS = [
  { name: 'Merced', lat: 37.3, lon: -120.48 },
  { name: 'Madera', lat: 36.96, lon: -120.06 },
  { name: 'Fresno', lat: 36.74, lon: -119.79 },
  { name: 'Kings/Tulare', lat: 36.33, lon: -119.52 },
  { name: 'Bakersfield', lat: 35.37, lon: -119.02 },
];

// Deterministic geographic anchor + editorial leader-line callout geometry for all 8 regions.
// Every callout sits cleanly in open Pacific Ocean or Nevada/Southern margin space with
// >= 48px vertical separation between stacked tags and zero leader-line crossings.
const REGION_LAYOUT = Object.freeze({
  'sacramento-capitol': {
    lat: 38.58,
    lon: -121.49,
    elbow: [284, 178],
    labelX: 354,
    labelY: 178,
    anchor: 'start',
    cardW: 192,
  },
  'alameda-east-bay': {
    lat: 37.79,
    lon: -122.02,
    elbow: [182, 224],
    labelX: 158,
    labelY: 224,
    anchor: 'end',
    cardW: 146,
  },
  'san-francisco': {
    lat: 37.75,
    lon: -122.52,
    elbow: [176, 294],
    labelX: 158,
    labelY: 294,
    anchor: 'end',
    cardW: 146,
  },
  'central-valley': {
    lat: 36.74,
    lon: -119.79,
    elbow: [348, 272],
    labelX: 392,
    labelY: 272,
    anchor: 'start',
    cardW: 156,
  },
  'los-angeles': {
    lat: 34.05,
    lon: -118.24,
    elbow: [298, 452],
    labelX: 222,
    labelY: 452,
    anchor: 'end',
    cardW: 162,
  },
  'orange-county': {
    lat: 33.7,
    lon: -117.83,
    elbow: [340, 504],
    labelX: 222,
    labelY: 504,
    anchor: 'end',
    cardW: 162,
  },
  'san-diego': {
    lat: 32.72,
    lon: -117.16,
    elbow: [364, 556],
    labelX: 222,
    labelY: 556,
    anchor: 'end',
    cardW: 162,
  },
  'inland-empire-statewide': {
    lat: 34.02,
    lon: -116.82,
    elbow: [452, 556],
    labelX: 452,
    labelY: 582,
    anchor: 'middle',
    cardW: 184,
  },
});

const CARD_H = 36;

/**
 * Resolve taxonomy item from either a Map or plain object.
 * @param {Map<string, any> | Record<string, any> | null | undefined} taxonomyMap
 * @param {string} id
 */
function lookupTaxonomy(taxonomyMap, id) {
  if (!taxonomyMap || !id) return null;
  if (typeof taxonomyMap.get === 'function') return taxonomyMap.get(id) || null;
  return taxonomyMap[id] || null;
}

/**
 * Inject minimal map-specific CSS rules once.
 */
function ensureMapStyles() {
  if (typeof document === 'undefined') return;
  if (document.getElementById('ca-map-styles')) return;
  const style = document.createElement('style');
  style.id = 'ca-map-styles';
  style.textContent = `
    .ca-map-region {
      cursor: pointer;
      outline: none;
    }
    .ca-map-region .ca-map-leader {
      transition: stroke-opacity 140ms ease, stroke-width 140ms ease;
    }
    .ca-map-region .ca-map-tag-bg {
      transition: fill 140ms ease, stroke 140ms ease, stroke-width 140ms ease;
    }
    .ca-map-region .ca-map-pin-core {
      transition: transform 140ms ease, stroke-width 140ms ease;
    }
    .ca-map-region:hover .ca-map-leader,
    .ca-map-region:focus-visible .ca-map-leader {
      stroke-opacity: 0.95;
      stroke-width: 1.6;
    }
    .ca-map-region:hover .ca-map-tag-bg,
    .ca-map-region:focus-visible .ca-map-tag-bg {
      fill: var(--surface-hover, #ece6da);
      stroke: var(--ink, #151921);
      stroke-width: 1.25;
    }
    .ca-map-region:focus-visible .ca-map-tag-bg {
      stroke: var(--accent, #1a365d);
      stroke-width: 2;
    }
    @media (prefers-reduced-motion: reduce) {
      .ca-map-region .ca-map-leader,
      .ca-map-region .ca-map-tag-bg,
      .ca-map-region .ca-map-pin-core {
        transition: none !important;
      }
    }
  `;
  document.head.appendChild(style);
}

/**
 * Compute marker radius proportional to case_count + corruption_count.
 * Bounded to stay crisp and prevent Metro overlap (SF/Alameda, LA/OC).
 * @param {number} caseCount
 * @param {number} corruptionCount
 * @returns {number}
 */
function computeMarkerRadius(caseCount, corruptionCount) {
  const total = Math.max(1, (Number(caseCount) || 0) + (Number(corruptionCount) || 0));
  return Number((5.2 + Math.sqrt(total) * 1.65).toFixed(1));
}

/**
 * Render an interactive pure-SVG California regional audit map + WCAG summary table.
 *
 * @param {HTMLElement} container
 * @param {Array<any>} regions
 * @param {Map<string, any> | Record<string, any>} taxonomyMap
 * @param {{ selectedRegionId?: string | null, onSelectRegion?: (region: any) => void }} [options]
 */
export function renderCaliforniaMap(
  container,
  regions,
  taxonomyMap,
  { selectedRegionId = null, onSelectRegion } = {}
) {
  if (!container) return;
  ensureChartStyles();
  ensureMapStyles();
  container.innerHTML = '';

  const list = Array.isArray(regions) ? regions : [];
  if (list.length === 0) {
    const empty = document.createElement('div');
    empty.className = 'ca-empty-state';
    empty.textContent = 'No regional audit data available.';
    container.appendChild(empty);
    return;
  }

  const shell = document.createElement('div');
  shell.className = 'ca-chart-shell ca-map-shell';
  container.appendChild(shell);

  const tooltip = createTooltip(shell);

  // Collect distinct taxonomy buckets represented across regions for compact inline legend
  const legendOrder = ['confirmed_fraud', 'unverified_spending', 'cost_overruns'];
  const seenTaxIds = new Set(list.map((r) => r.top_taxonomy_id).filter(Boolean));
  const legendTaxIds = [
    ...legendOrder.filter((id) => seenTaxIds.has(id)),
    ...[...seenTaxIds].filter((id) => !legendOrder.includes(id)),
  ];

  const legend = document.createElement('div');
  legend.className = 'ca-chart-legend';
  legend.setAttribute('aria-label', 'Map legend');
  legend.innerHTML =
    legendTaxIds
      .map((taxId) => {
        const tax = lookupTaxonomy(taxonomyMap, taxId);
        const colorKey = tax?.color_key || taxId;
        const label = tax?.label || taxId.replaceAll('_', ' ');
        return `<span class="ca-legend-item"><span class="ca-legend-swatch" style="background:${getColorVar(colorKey)};border-radius:50%;"></span><span>${escapeHtml(label)}</span></span>`;
      })
      .join('') +
    `<span class="ca-legend-item"><svg width="20" height="10" viewBox="0 0 20 10" aria-hidden="true" style="flex:none;"><line x1="0" y1="5" x2="20" y2="5" stroke="${getColorVar('cobalt')}" stroke-width="2" stroke-dasharray="4 2.5"/></svg><span>HSR Merced–Bakersfield IOS</span></span>` +
    `<span class="ca-legend-item"><span style="font-family:var(--font-mono,monospace);font-size:0.72rem;color:var(--ink-muted);">Dot size = cases + legal</span></span>`;
  shell.appendChild(legend);

  const svgWrap = document.createElement('div');
  svgWrap.className = 'ca-chart-svg-wrap';
  shell.appendChild(svgWrap);

  const svg = svgEl('svg', {
    class: 'ca-chart-svg',
    viewBox: `0 0 ${VIEW_W} ${VIEW_H}`,
    role: 'img',
    'aria-label': `Interactive California regional audit map covering ${list.length} regions`,
  });

  // Subtle archival frame & geographic graticule hairlines
  const bgLayer = svgEl('g', { 'aria-hidden': 'true' });

  // Horizontal latitude hairlines (40°N, 38°N, 36°N, 34°N)
  for (const lat of [40, 38, 36, 34]) {
    const [, gy] = project(lat, LON_MIN);
    bgLayer.appendChild(
      svgEl('line', {
        x1: 12,
        y1: gy,
        x2: VIEW_W - 12,
        y2: gy,
        stroke: 'var(--rule, #dcd5c9)',
        'stroke-width': 0.75,
        'stroke-dasharray': '2 4',
        'stroke-opacity': 0.65,
      })
    );
    bgLayer.appendChild(
      svgEl(
        'text',
        {
          x: 14,
          y: (gy - 4).toFixed(1),
          fill: 'var(--ink-muted, #4e5664)',
          'fill-opacity': 0.55,
          'font-size': 8.5,
          class: 'ca-mono',
        },
        `${lat}°N`
      )
    );
  }

  // Vertical longitude hairlines (122°W, 120°W, 118°W, 116°W)
  for (const lon of [-122, -120, -118, -116]) {
    const [gx] = project(LAT_MAX, lon);
    bgLayer.appendChild(
      svgEl('line', {
        x1: gx,
        y1: 24,
        x2: gx,
        y2: VIEW_H - 18,
        stroke: 'var(--rule, #dcd5c9)',
        'stroke-width': 0.75,
        'stroke-dasharray': '2 4',
        'stroke-opacity': 0.55,
      })
    );
    bgLayer.appendChild(
      svgEl(
        'text',
        {
          x: (gx + 3).toFixed(1),
          y: 20,
          fill: 'var(--ink-muted, #4e5664)',
          'fill-opacity': 0.55,
          'font-size': 8.5,
          class: 'ca-mono',
        },
        `${Math.abs(lon)}°W`
      )
    );
  }

  // Subtle neighboring state & ocean cartographic cues
  const cartoLabels = [
    { x: 205, y: 44, text: 'OREGON', size: 9, spacing: '0.16em' },
    { x: 408, y: 124, text: 'NEVADA', size: 9, spacing: '0.16em' },
    { x: 526, y: 468, text: 'AZ', size: 9, spacing: '0.12em' },
    { x: 78, y: 378, text: 'PACIFIC', size: 9.5, spacing: '0.2em' },
    { x: 78, y: 392, text: 'OCEAN', size: 9.5, spacing: '0.2em' },
  ];
  for (const cl of cartoLabels) {
    bgLayer.appendChild(
      svgEl(
        'text',
        {
          x: cl.x,
          y: cl.y,
          'text-anchor': 'middle',
          fill: 'var(--ink-muted, #4e5664)',
          'fill-opacity': 0.42,
          'font-size': cl.size,
          'letter-spacing': cl.spacing,
          class: 'ca-mono',
        },
        cl.text
      )
    );
  }

  svg.appendChild(bgLayer);

  // State of California silhouette path
  const statePathData =
    CALIFORNIA_OUTLINE_COORDS.map(([lat, lon], idx) => {
      const [px, py] = project(lat, lon);
      return `${idx === 0 ? 'M' : 'L'} ${px},${py}`;
    }).join(' ') + ' Z';

  const landLayer = svgEl('g', { 'aria-hidden': 'true' });

  // Soft archival offset shadow under silhouette for broadsheet crispness
  landLayer.appendChild(
    svgEl('path', {
      d: statePathData,
      transform: 'translate(2.5, 3)',
      fill: 'var(--ink, #151921)',
      'fill-opacity': 0.05,
    })
  );

  // Primary California silhouette
  landLayer.appendChild(
    svgEl('path', {
      d: statePathData,
      fill: 'var(--surface-well, #f2ede4)',
      stroke: 'var(--ink-muted, #4e5664)',
      'stroke-width': 1.5,
      'stroke-linejoin': 'round',
      'stroke-linecap': 'round',
    })
  );

  // Subtle Central Valley basin tint along the San Joaquin corridor
  const valleyPoly = [
    [38.55, -121.65],
    [37.45, -120.75],
    [36.7, -120.25],
    [35.3, -119.35],
    [35.25, -118.8],
    [36.75, -119.4],
    [37.65, -120.25],
    [38.65, -121.1],
  ]
    .map(([lat, lon], i) => {
      const [px, py] = project(lat, lon);
      return `${i === 0 ? 'M' : 'L'} ${px},${py}`;
    })
    .join(' ') + ' Z';

  landLayer.appendChild(
    svgEl('path', {
      d: valleyPoly,
      fill: getColorVar('cobalt'),
      'fill-opacity': 0.06,
      stroke: 'none',
    })
  );

  // Central Valley High-Speed Rail Merced–Bakersfield IOS corridor highlight
  const hsrPoints = HSR_CORRIDOR_STOPS.map((s) => ({
    ...s,
    xy: project(s.lat, s.lon),
  }));
  const hsrPath = hsrPoints
    .map((s, idx) => `${idx === 0 ? 'M' : 'L'} ${s.xy[0]},${s.xy[1]}`)
    .join(' ');

  landLayer.appendChild(
    svgEl('path', {
      d: hsrPath,
      fill: 'none',
      stroke: getColorVar('cobalt'),
      'stroke-width': 2.3,
      'stroke-dasharray': '5 3.5',
      'stroke-linecap': 'round',
      'stroke-opacity': 0.82,
    })
  );

  // Terminal ticks for Merced & Bakersfield along HSR corridor
  for (const stop of [hsrPoints[0], hsrPoints[hsrPoints.length - 1]]) {
    landLayer.appendChild(
      svgEl('circle', {
        cx: stop.xy[0],
        cy: stop.xy[1],
        r: 2.8,
        fill: 'var(--surface-card, #ffffff)',
        stroke: getColorVar('cobalt'),
        'stroke-width': 1.5,
      })
    );
  }

  // Subtle HSR micro-annotation neatly tucked west of Bakersfield terminus
  const bakersfieldXY = hsrPoints[hsrPoints.length - 1].xy;
  landLayer.appendChild(
    svgEl(
      'text',
      {
        x: (bakersfieldXY[0] - 8).toFixed(1),
        y: (bakersfieldXY[1] + 4).toFixed(1),
        'text-anchor': 'end',
        fill: getColorVar('cobalt'),
        'font-size': 8.5,
        'font-weight': 600,
        class: 'ca-mono',
      },
      'HSR 171 mi'
    )
  );

  svg.appendChild(landLayer);

  // Interactive Regions Layer (leader lines + pins + callout cards)
  const regionsLayer = svgEl('g', { class: 'ca-map-regions-layer' });
  svg.appendChild(regionsLayer);

  function buildRegionTooltipHtml(region, tax, color) {
    const taxLabel = tax?.label || (region.top_taxonomy_id || '').replaceAll('_', ' ');
    const caseCount = Number(region.case_count) || 0;
    const corrCount = Number(region.corruption_count) || 0;
    const budgetSnippet = truncateText(region.local_budget_note || '', 155);
    const findingSnippet = truncateText(region.headline_finding || '', 195);
    return `
      <div class="ca-tooltip-kicker">${escapeHtml(taxLabel)}</div>
      <div class="ca-tooltip-title">${escapeHtml(region.name || region.short_name)}</div>
      <div class="ca-tooltip-value" style="color:${color};">${caseCount} audited ${caseCount === 1 ? 'case' : 'cases'} · ${corrCount} legal ${corrCount === 1 ? 'case' : 'cases'}</div>
      <p class="ca-tooltip-body">${escapeHtml(findingSnippet)}</p>
      ${
        budgetSnippet
          ? `<div class="ca-tooltip-meta"><div><strong>Local Budget:</strong> ${escapeHtml(budgetSnippet)}</div></div>`
          : ''
      }
      <div class="ca-tooltip-cta">Click to inspect regional dossier →</div>
    `;
  }

  // Render unselected regions first so the selected region's reticle & callout sit cleanly on top
  const orderedRegions = [...list].sort((a, b) => {
    const aSel = a.id === selectedRegionId ? 1 : 0;
    const bSel = b.id === selectedRegionId ? 1 : 0;
    return aSel - bSel;
  });

  for (const region of orderedRegions) {
    const layout = REGION_LAYOUT[region.id];
    if (!layout) continue;

    const [px, py] = project(layout.lat, layout.lon);
    const tax = lookupTaxonomy(taxonomyMap, region.top_taxonomy_id);
    const colorKey = tax?.color_key || region.top_taxonomy_id || 'slate';
    const color = getColorVar(colorKey);
    const caseCount = Number(region.case_count) || 0;
    const corrCount = Number(region.corruption_count) || 0;
    const r = computeMarkerRadius(caseCount, corrCount);
    const isSelected = Boolean(selectedRegionId && region.id === selectedRegionId);

    const g = svgEl('g', {
      class: `ca-map-region${isSelected ? ' is-selected' : ''}`,
      tabindex: '0',
      role: 'button',
      'aria-pressed': isSelected ? 'true' : 'false',
      'aria-label': `${region.name || region.short_name}: ${caseCount} audited cases, ${corrCount} legal cases. Click to inspect regional dossier.`,
      'data-region-id': region.id,
    });

    // Compute callout card box & leader line endpoint
    let cardX;
    let cardY;
    let lineEndX;
    let lineEndY;
    const cardW = layout.cardW;

    if (layout.anchor === 'end') {
      cardX = layout.labelX - cardW;
      cardY = layout.labelY - CARD_H / 2;
      lineEndX = layout.labelX;
      lineEndY = layout.labelY;
    } else if (layout.anchor === 'start') {
      cardX = layout.labelX;
      cardY = layout.labelY - CARD_H / 2;
      lineEndX = layout.labelX;
      lineEndY = layout.labelY;
    } else {
      // middle (bottom-right Inland Empire & Rural card)
      cardX = layout.labelX - cardW / 2;
      cardY = layout.labelY - CARD_H / 2;
      lineEndX = layout.labelX;
      lineEndY = cardY;
    }

    // Clamp cardX strictly within SVG viewBox bounds
    cardX = Math.max(8, Math.min(VIEW_W - cardW - 8, cardX));
    cardY = Math.max(8, Math.min(VIEW_H - CARD_H - 8, cardY));

    const [ex, ey] = layout.elbow;
    const leaderD = `M ${px},${py} L ${ex},${ey} L ${lineEndX},${lineEndY}`;

    // Editorial horizontal/elbow leader line
    g.appendChild(
      svgEl('path', {
        class: 'ca-map-leader',
        d: leaderD,
        fill: 'none',
        stroke: isSelected ? color : 'var(--ink-muted, #4e5664)',
        'stroke-width': isSelected ? 1.75 : 1.1,
        'stroke-opacity': isSelected ? 0.95 : 0.65,
        'stroke-linejoin': 'round',
      })
    );

    // Subtle leader terminal dot on card edge
    g.appendChild(
      svgEl('circle', {
        cx: lineEndX,
        cy: lineEndY,
        r: 2.2,
        fill: isSelected ? color : 'var(--ink-muted, #4e5664)',
      })
    );

    // Callout editorial tag background card
    g.appendChild(
      svgEl('rect', {
        class: 'ca-map-tag-bg',
        x: cardX.toFixed(1),
        y: cardY.toFixed(1),
        width: cardW,
        height: CARD_H,
        rx: 3,
        fill: 'var(--surface-card, #ffffff)',
        stroke: isSelected ? color : 'var(--rule, #dcd5c9)',
        'stroke-width': isSelected ? 1.6 : 1,
      })
    );

    // Left (or right) taxonomy color accent stripe on callout card
    const stripeX = layout.anchor === 'end' ? cardX + cardW - 3.5 : cardX;
    g.appendChild(
      svgEl('rect', {
        x: stripeX.toFixed(1),
        y: (cardY + 1).toFixed(1),
        width: 3.5,
        height: CARD_H - 2,
        rx: 1.5,
        fill: color,
      })
    );

    // Two-line editorial tag text: short_name + "{case_count} cases · {corruption_count} legal"
    const textX =
      layout.anchor === 'end'
        ? cardX + cardW - 10
        : layout.anchor === 'start'
          ? cardX + 10
          : cardX + cardW / 2;

    g.appendChild(
      svgEl(
        'text',
        {
          x: textX.toFixed(1),
          y: (cardY + 14.5).toFixed(1),
          'text-anchor': layout.anchor,
          fill: 'var(--ink, #151921)',
          'font-size': 11.2,
          'font-weight': 700,
        },
        region.short_name || region.name
      )
    );

    g.appendChild(
      svgEl(
        'text',
        {
          x: textX.toFixed(1),
          y: (cardY + 28.5).toFixed(1),
          'text-anchor': layout.anchor,
          fill: isSelected ? color : 'var(--ink-muted, #4e5664)',
          'font-size': 9.8,
          'font-weight': isSelected ? 600 : 500,
          class: 'ca-mono',
        },
        `${caseCount} cases · ${corrCount} legal`
      )
    );

    // Selected region: crisp static double-ring editorial reticle (NO pulsing animations!)
    if (isSelected) {
      const innerRingR = Number((r + 4.2).toFixed(1));
      const outerRingR = Number((r + 8.2).toFixed(1));

      g.appendChild(
        svgEl('circle', {
          cx: px,
          cy: py,
          r: outerRingR,
          fill: 'none',
          stroke: 'var(--ink, #151921)',
          'stroke-width': 1,
          'stroke-dasharray': '3 2.5',
          'stroke-opacity': 0.72,
        })
      );

      g.appendChild(
        svgEl('circle', {
          cx: px,
          cy: py,
          r: innerRingR,
          fill: 'none',
          stroke: color,
          'stroke-width': 1.8,
        })
      );

      // Four crisp cardinal reticle ticks (N, E, S, W)
      const tickIn = outerRingR + 0.8;
      const tickOut = outerRingR + 4.2;
      const ticks = [
        [px, py - tickIn, px, py - tickOut],
        [px + tickIn, py, px + tickOut, py],
        [px, py + tickIn, px, py + tickOut],
        [px - tickIn, py, px - tickOut, py],
      ];
      for (const [x1, y1, x2, y2] of ticks) {
        g.appendChild(
          svgEl('line', {
            x1: x1.toFixed(1),
            y1: y1.toFixed(1),
            x2: x2.toFixed(1),
            y2: y2.toFixed(1),
            stroke: color,
            'stroke-width': 1.4,
            'stroke-linecap': 'round',
          })
        );
      }
    }

    // Geographic marker pin (proportional radius + crisp paper halo)
    g.appendChild(
      svgEl('circle', {
        class: 'ca-map-pin-core',
        cx: px,
        cy: py,
        r,
        fill: color,
        'fill-opacity': isSelected ? 1 : 0.9,
        stroke: 'var(--surface-card, #ffffff)',
        'stroke-width': isSelected ? 2.2 : 1.75,
      })
    );

    // Center count numeral inside larger pins (always legible white mono)
    g.appendChild(
      svgEl(
        'text',
        {
          x: px,
          y: (py + 3.2).toFixed(1),
          'text-anchor': 'middle',
          fill: '#ffffff',
          'font-size': 8.8,
          'font-weight': 700,
          class: 'ca-mono',
          'pointer-events': 'none',
        },
        String(caseCount + corrCount)
      )
    );

    // Interactive hover, focus, click, and keyboard activation
    const showTipAt = (clientX, clientY) => {
      tooltip.style.setProperty('--tooltip-accent', color);
      tooltip.innerHTML = buildRegionTooltipHtml(region, tax, color);
      positionTooltip(tooltip, shell, clientX, clientY);
    };

    g.addEventListener('pointerenter', (e) => {
      showTipAt(e.clientX, e.clientY);
    });
    g.addEventListener('pointermove', (e) => {
      positionTooltip(tooltip, shell, e.clientX, e.clientY);
    });
    g.addEventListener('pointerleave', () => {
      hideTooltip(tooltip);
    });
    g.addEventListener('focus', () => {
      tooltip.style.setProperty('--tooltip-accent', color);
      tooltip.innerHTML = buildRegionTooltipHtml(region, tax, color);
      positionTooltipForElement(tooltip, shell, g);
    });
    g.addEventListener('blur', () => {
      hideTooltip(tooltip);
    });
    g.addEventListener('click', () => {
      if (typeof onSelectRegion === 'function') onSelectRegion(region);
    });
    bindKeyboardActivate(g, () => {
      if (typeof onSelectRegion === 'function') onSelectRegion(region);
    });

    regionsLayer.appendChild(g);
  }

  svgWrap.appendChild(svg);

  // Compact collapsible WCAG semantic summary table below SVG
  const details = document.createElement('details');
  details.className = 'sr-table-toggle';
  const summary = document.createElement('summary');
  summary.textContent = `View regional summary table (${list.length} regions)`;
  details.appendChild(summary);

  const tableWrap = document.createElement('div');
  tableWrap.className = 'sr-table-wrap';
  const rowsHtml = list
    .map((r) => {
      const tax = lookupTaxonomy(taxonomyMap, r.top_taxonomy_id);
      const taxLabel = tax?.label || (r.top_taxonomy_id || '').replaceAll('_', ' ');
      const counties = Array.isArray(r.counties) ? r.counties.join(', ') : '';
      return `
        <tr>
          <td><strong>${escapeHtml(r.name || r.short_name)}</strong>${counties ? `<br><span style="color:var(--ink-muted);font-size:0.72rem;">${escapeHtml(counties)}</span>` : ''}</td>
          <td>${escapeHtml(taxLabel)}</td>
          <td class="ca-num">${Number(r.case_count) || 0}</td>
          <td class="ca-num">${Number(r.corruption_count) || 0}</td>
          <td>${escapeHtml(r.headline_finding || '')}</td>
        </tr>
      `;
    })
    .join('');

  tableWrap.innerHTML = `
    <table>
      <caption>California Regional &amp; County Audit Summary (${list.length} regions — counts are non-additive where statewide cases span multiple regions)</caption>
      <thead>
        <tr>
          <th scope="col">Region &amp; Counties</th>
          <th scope="col">Primary Classification</th>
          <th scope="col" style="text-align:right;">Cases</th>
          <th scope="col" style="text-align:right;">Legal</th>
          <th scope="col">Headline Audit Finding</th>
        </tr>
      </thead>
      <tbody>${rowsHtml}</tbody>
    </table>
  `;

  details.appendChild(tableWrap);
  shell.appendChild(details);
}
