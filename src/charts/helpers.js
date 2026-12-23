/**
 * Shared formatting, color token, tooltip, keyboard accessibility,
 * and SVG utilities for California Public Spending Audit charts.
 *
 * Uses CSS custom properties defined by the editorial design system
 * so all visualizations adapt automatically to Light Archival Paper
 * and Dark Slate themes without external charting dependencies.
 */

const SVG_NS = 'http://www.w3.org/2000/svg';

const COLOR_VAR_MAP = Object.freeze({
  crimson: 'var(--tone-crimson, #b42318)',
  amber: 'var(--tone-amber, #b54708)',
  ochre: 'var(--tone-ochre, #9a6700)',
  slate: 'var(--tone-slate, #475467)',
  cobalt: 'var(--tone-cobalt, #1d4ed8)',
  teal: 'var(--tone-teal, #0f6b74)',
  sage: 'var(--tone-sage, #1f6f4a)',
  // Taxonomy ID aliases
  confirmed_fraud: 'var(--tone-crimson, #b42318)',
  estimated_fraud: 'var(--tone-amber, #b54708)',
  improper_payments: 'var(--tone-ochre, #9a6700)',
  unverified_spending: 'var(--tone-slate, #475467)',
  cost_overruns: 'var(--tone-cobalt, #1d4ed8)',
  legal_political: 'var(--tone-teal, #0f6b74)',
  // UI aliases
  accent: 'var(--accent, #1a365d)',
  ink: 'var(--ink, #151921)',
  muted: 'var(--ink-muted, #4e5664)',
});

/**
 * Resolve a palette key or taxonomy_id to its CSS custom property.
 * @param {string} key
 * @returns {string}
 */
export function getColorVar(key) {
  if (!key) return COLOR_VAR_MAP.slate;
  return COLOR_VAR_MAP[key] || COLOR_VAR_MAP.slate;
}

/**
 * Escape untrusted text for safe insertion into HTML strings.
 * @param {unknown} value
 * @returns {string}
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

/**
 * Format a USD dollar amount compactly ($231.3B, $24.0B, $511M, $240K).
 * @param {number | null | undefined} usd
 * @param {{ signed?: boolean }} [opts]
 * @returns {string}
 */
export function formatCurrencyShort(usd, { signed = false } = {}) {
  if (usd === null || usd === undefined || !Number.isFinite(Number(usd))) {
    return 'N/A';
  }
  const num = Number(usd);
  const abs = Math.abs(num);
  const sign = num < 0 ? '−' : signed && num > 0 ? '+' : '';

  if (abs >= 1e12) {
    return `${sign}$${(abs / 1e12).toFixed(2)}T`;
  }
  if (abs >= 1e9) {
    const b = abs / 1e9;
    const digits = b >= 100 ? 1 : b >= 10 ? 1 : 2;
    return `${sign}$${stripTrailingZero(b, digits)}B`;
  }
  if (abs >= 1e6) {
    const m = abs / 1e6;
    const digits = m >= 100 ? 0 : m >= 10 ? 1 : 2;
    return `${sign}$${stripTrailingZero(m, digits)}M`;
  }
  if (abs >= 1e3) {
    const k = abs / 1e3;
    const digits = k >= 100 ? 0 : 1;
    return `${sign}$${stripTrailingZero(k, digits)}K`;
  }
  return `${sign}$${Math.round(abs).toLocaleString('en-US')}`;
}

/**
 * Format a dollar value already expressed in billions ($538.9B, +$97.5B, −$46.8B).
 * @param {number} billions
 * @param {{ signed?: boolean, decimals?: number }} [opts]
 * @returns {string}
 */
export function formatBillions(billions, { signed = false, decimals = 1 } = {}) {
  if (billions === null || billions === undefined || !Number.isFinite(Number(billions))) {
    return 'N/A';
  }
  const num = Number(billions);
  const abs = Math.abs(num);
  const sign = num < 0 ? '−' : signed && num > 0 ? '+' : '';
  return `${sign}$${abs.toFixed(decimals)}B`;
}

function stripTrailingZero(num, maxDigits) {
  const fixed = num.toFixed(maxDigits);
  if (maxDigits >= 2 && fixed.endsWith('0')) {
    return fixed.slice(0, -1);
  }
  return fixed;
}

/**
 * Create an SVG element with attributes and optional text content.
 * @param {string} tag
 * @param {Record<string, string | number | null | undefined>} [attrs]
 * @param {string} [text]
 * @returns {SVGElement}
 */
export function svgEl(tag, attrs = {}, text = undefined) {
  const el = document.createElementNS(SVG_NS, tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (v !== undefined && v !== null) {
      el.setAttribute(k, String(v));
    }
  }
  if (text !== undefined) {
    el.textContent = text;
  }
  return el;
}

/**
 * Wrap a label into up to `maxLines` lines at word boundaries.
 * @param {string} text
 * @param {number} maxChars
 * @param {number} [maxLines=2]
 * @returns {string[]}
 */
export function wrapLabel(text, maxChars = 22, maxLines = 2) {
  const clean = String(text || '').trim();
  if (!clean) return [''];
  if (clean.length <= maxChars) return [clean];

  const words = clean.split(/\s+/);
  const lines = [];
  let current = '';

  for (const word of words) {
    const candidate = current ? `${current} ${word}` : word;
    if (candidate.length <= maxChars) {
      current = candidate;
    } else if (!current) {
      lines.push(word.slice(0, Math.max(4, maxChars - 1)) + '…');
      current = '';
    } else {
      lines.push(current);
      current = word;
      if (lines.length === maxLines - 1) {
        break;
      }
    }
  }

  // Gather any remaining words into the last line
  const usedWordCount = lines.join(' ').split(/\s+/).filter(Boolean).length;
  const remaining =
    lines.length === maxLines - 1
      ? words.slice(usedWordCount).join(' ')
      : current;

  if (remaining) {
    if (remaining.length > maxChars) {
      lines.push(remaining.slice(0, Math.max(4, maxChars - 1)).trimEnd() + '…');
    } else {
      lines.push(remaining);
    }
  }

  return lines.slice(0, maxLines);
}

/**
 * Truncate text cleanly with an ellipsis.
 * @param {string} text
 * @param {number} maxChars
 * @returns {string}
 */
export function truncateText(text, maxChars = 36) {
  const str = String(text || '').trim();
  if (str.length <= maxChars) return str;
  return str.slice(0, Math.max(4, maxChars - 1)).trimEnd() + '…';
}

/**
 * Attach accessible keyboard activation matching native <button> semantics:
 * Enter activates on keydown; Space prevents page scroll on keydown and activates on keyup.
 * @param {Element} el
 * @param {(event: Event) => void} onActivate
 */
export function bindKeyboardActivate(el, onActivate) {
  el.addEventListener('keydown', (e) => {
    if (e.key === 'Enter') {
      e.preventDefault();
      onActivate(e);
    } else if (e.key === ' ') {
      e.preventDefault();
    }
  });
  el.addEventListener('keyup', (e) => {
    if (e.key === ' ') {
      e.preventDefault();
      onActivate(e);
    }
  });
}

/**
 * Create (or reuse) a floating tooltip element anchored inside `container`.
 * @param {HTMLElement} container
 * @returns {HTMLDivElement}
 */
export function createTooltip(container) {
  ensureChartStyles();
  if (container && getComputedStyle(container).position === 'static') {
    container.style.position = 'relative';
  }
  let tip = container.querySelector(':scope > .ca-chart-tooltip');
  if (!tip) {
    tip = document.createElement('div');
    tip.className = 'ca-chart-tooltip';
    tip.setAttribute('role', 'tooltip');
    tip.hidden = true;
    container.appendChild(tip);
  }
  return tip;
}

/**
 * Show and position `tooltip` inside `container` bounds relative to pointer coordinates.
 * @param {HTMLElement} tooltip
 * @param {HTMLElement} container
 * @param {number} clientX
 * @param {number} clientY
 */
export function positionTooltip(tooltip, container, clientX, clientY) {
  if (!tooltip || !container) return;
  tooltip.hidden = false;

  const cRect = container.getBoundingClientRect();
  const tRect = tooltip.getBoundingClientRect();
  const pad = 12;
  const offset = 14;

  let x = clientX - cRect.left + offset;
  let y = clientY - cRect.top - tRect.height / 2;

  if (x + tRect.width + pad > cRect.width) {
    x = clientX - cRect.left - tRect.width - offset;
  }
  if (x < pad) {
    x = pad;
  }
  if (y < pad) {
    y = pad;
  }
  if (y + tRect.height + pad > cRect.height) {
    y = Math.max(pad, cRect.height - tRect.height - pad);
  }

  tooltip.style.transform = `translate3d(${Math.round(x)}px, ${Math.round(y)}px, 0)`;
}

/**
 * Position `tooltip` near the center of an SVG or DOM element (for keyboard focus).
 * @param {HTMLElement} tooltip
 * @param {HTMLElement} container
 * @param {Element} targetEl
 */
export function positionTooltipForElement(tooltip, container, targetEl) {
  if (!tooltip || !container || !targetEl) return;
  const rect = targetEl.getBoundingClientRect();
  positionTooltip(tooltip, container, rect.left + rect.width / 2, rect.top + rect.height / 2);
}

/**
 * Hide a tooltip element.
 * @param {HTMLElement} tooltip
 */
export function hideTooltip(tooltip) {
  if (tooltip) {
    tooltip.hidden = true;
  }
}

/**
 * Inject minimal, theme-aware chart CSS once so charts render cleanly in both
 * Light Archival Paper and Dark Slate modes without colliding with site styles.
 */
export function ensureChartStyles() {
  if (typeof document === 'undefined') return;
  if (document.getElementById('ca-charts-styles')) return;

  const style = document.createElement('style');
  style.id = 'ca-charts-styles';
  style.textContent = `
    .ca-chart-shell {
      position: relative;
      width: 100%;
      font-family: var(--font-sans, -apple-system, BlinkMacSystemFont, sans-serif);
      color: var(--ink, #151921);
    }

    .ca-chart-header {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 0.75rem 1rem;
      margin-bottom: 0.85rem;
    }

    .ca-chart-title-group {
      min-width: 0;
    }

    .ca-chart-kicker {
      font-family: var(--font-mono, ui-monospace, monospace);
      font-size: 0.72rem;
      letter-spacing: 0.06em;
      text-transform: uppercase;
      color: var(--ink-muted, #4e5664);
      margin: 0 0 0.2rem;
    }

    .ca-chart-subtitle {
      font-size: 0.86rem;
      color: var(--ink-muted, #4e5664);
      margin: 0;
      line-height: 1.4;
    }

    .ca-segmented {
      display: inline-flex;
      flex-wrap: wrap;
      gap: 2px;
      padding: 2px;
      border: 1px solid var(--rule, #dcd5c9);
      background: var(--surface-well, #f2ede4);
      border-radius: 4px;
    }

    .ca-segmented-btn {
      appearance: none;
      border: 1px solid transparent;
      background: transparent;
      color: var(--ink-muted, #4e5664);
      font-family: var(--font-sans, sans-serif);
      font-size: 0.8rem;
      font-weight: 500;
      padding: 0.42rem 0.75rem;
      min-block-size: 34px;
      border-radius: 3px;
      cursor: pointer;
      transition: background-color 140ms ease, color 140ms ease, border-color 140ms ease;
    }

    .ca-segmented-btn:hover {
      color: var(--ink, #151921);
    }

    .ca-segmented-btn[aria-pressed="true"] {
      background: var(--surface-card, #ffffff);
      color: var(--ink, #151921);
      border-color: var(--rule, #dcd5c9);
      font-weight: 600;
    }

    .ca-segmented-btn:focus-visible {
      outline: 3px solid var(--accent, #1a365d);
      outline-offset: 2px;
    }

    .ca-chart-legend {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 0.5rem 1.15rem;
      margin: 0 0 0.75rem;
      font-size: 0.78rem;
      color: var(--ink-muted, #4e5664);
    }

    .ca-legend-item {
      display: inline-flex;
      align-items: center;
      gap: 0.4rem;
    }

    .ca-legend-swatch {
      width: 11px;
      height: 11px;
      border-radius: 2px;
      flex: none;
      display: inline-block;
    }

    .ca-legend-swatch--hatched {
      background: repeating-linear-gradient(
        -45deg,
        var(--ink-muted, #4e5664) 0px,
        var(--ink-muted, #4e5664) 2px,
        transparent 2px,
        transparent 5px
      );
      border: 1px solid var(--ink-muted, #4e5664);
    }

    .ca-legend-swatch--diamond {
      width: 9px;
      height: 9px;
      transform: rotate(45deg);
      border-radius: 1px;
      background: var(--surface-card, #ffffff);
      border: 2px solid var(--ink, #151921);
    }

    .ca-legend-swatch--check {
      width: 13px;
      height: 13px;
      border-radius: 50%;
      background: var(--tone-sage, #1f6f4a);
      color: #ffffff;
      font-size: 9px;
      font-weight: 700;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      line-height: 1;
    }

    .ca-chart-svg-wrap {
      width: 100%;
      overflow-x: auto;
      -webkit-overflow-scrolling: touch;
    }

    .ca-chart-svg {
      display: block;
      width: 100%;
      height: auto;
      overflow: visible;
      font-family: var(--font-sans, sans-serif);
    }

    .ca-mono {
      font-family: var(--font-mono, ui-monospace, SFMono-Regular, monospace);
      font-variant-numeric: tabular-nums;
    }

    .ca-interactive {
      cursor: pointer;
      transition: opacity 150ms ease, filter 150ms ease;
    }

    .ca-interactive:focus-visible {
      outline: 3px solid var(--accent, #1a365d);
      outline-offset: 2px;
    }

    .ca-sankey-link {
      cursor: pointer;
      transition: opacity 160ms ease;
    }

    .ca-sankey-link:focus-visible {
      outline: 2px solid var(--accent, #1a365d);
      outline-offset: 1px;
    }

    .ca-sankey-node {
      cursor: pointer;
      transition: opacity 160ms ease;
    }

    .ca-sankey-node:focus-visible rect.ca-sankey-node-bar {
      stroke: var(--accent, #1a365d);
      stroke-width: 2.5px;
    }

    .ca-row-hit {
      fill: transparent;
      transition: fill 120ms ease;
    }

    .ca-interactive:hover .ca-row-hit,
    .ca-interactive:focus-visible .ca-row-hit {
      fill: var(--surface-well, #f2ede4);
      fill-opacity: 0.72;
    }

    .ca-chart-tooltip {
      position: absolute;
      top: 0;
      left: 0;
      z-index: 30;
      pointer-events: none;
      max-width: min(330px, calc(100% - 24px));
      padding: 0.7rem 0.85rem;
      background: var(--surface-card, #ffffff);
      color: var(--ink, #151921);
      border: 1px solid var(--rule, #dcd5c9);
      border-top: 3px solid var(--tooltip-accent, var(--accent, #1a365d));
      border-radius: 3px;
      box-shadow: 0 8px 24px rgba(15, 23, 42, 0.16);
      font-size: 0.8rem;
      line-height: 1.42;
      will-change: transform;
    }

    .ca-tooltip-kicker {
      font-family: var(--font-mono, ui-monospace, monospace);
      font-size: 0.68rem;
      letter-spacing: 0.05em;
      text-transform: uppercase;
      color: var(--ink-muted, #4e5664);
      margin-bottom: 0.2rem;
    }

    .ca-tooltip-title {
      font-weight: 700;
      font-size: 0.86rem;
      color: var(--ink, #151921);
      margin: 0 0 0.25rem;
    }

    .ca-tooltip-value {
      font-family: var(--font-mono, ui-monospace, monospace);
      font-variant-numeric: tabular-nums;
      font-weight: 600;
      font-size: 0.88rem;
      color: var(--tooltip-accent, var(--ink, #151921));
      margin-bottom: 0.35rem;
    }

    .ca-tooltip-body {
      margin: 0;
      color: var(--ink-muted, #4e5664);
      font-size: 0.77rem;
    }

    .ca-tooltip-meta {
      margin-top: 0.4rem;
      padding-top: 0.35rem;
      border-top: 1px solid var(--rule, #dcd5c9);
      display: grid;
      gap: 0.18rem;
      font-size: 0.74rem;
      color: var(--ink-muted, #4e5664);
    }

    .ca-tooltip-meta strong {
      color: var(--ink, #151921);
      font-weight: 600;
    }

    .ca-tooltip-cta {
      margin-top: 0.45rem;
      font-family: var(--font-mono, ui-monospace, monospace);
      font-size: 0.71rem;
      font-weight: 600;
      color: var(--accent, #1a365d);
    }

    .ca-callout-strip {
      display: flex;
      flex-wrap: wrap;
      align-items: baseline;
      justify-content: space-between;
      gap: 0.4rem 1rem;
      padding: 0.65rem 0.9rem;
      margin-bottom: 0.85rem;
      background: var(--surface-well, #f2ede4);
      border-left: 3px solid var(--callout-accent, var(--tone-teal, #0f6b74));
      border-top: 1px solid var(--rule, #dcd5c9);
      border-right: 1px solid var(--rule, #dcd5c9);
      border-bottom: 1px solid var(--rule, #dcd5c9);
      font-size: 0.82rem;
      line-height: 1.4;
    }

    .ca-callout-strip strong {
      color: var(--ink, #151921);
    }

    .ca-callout-metric {
      font-family: var(--font-mono, ui-monospace, monospace);
      font-variant-numeric: tabular-nums;
      font-weight: 700;
      font-size: 1.05rem;
      color: var(--callout-accent, var(--tone-teal, #0f6b74));
    }

    .ca-scale-box {
      margin-top: 1.25rem;
      padding-top: 1rem;
      border-top: 1px solid var(--rule, #dcd5c9);
    }

    .ca-scale-heading {
      font-size: 0.85rem;
      font-weight: 700;
      margin: 0 0 0.25rem;
      color: var(--ink, #151921);
    }

    .ca-scale-sub {
      font-size: 0.78rem;
      color: var(--ink-muted, #4e5664);
      margin: 0 0 0.7rem;
    }

    .ca-macro-strip {
      display: flex;
      flex-wrap: wrap;
      gap: 0.45rem 1.2rem;
      margin-top: 0.75rem;
      padding: 0.55rem 0.8rem;
      border: 1px solid var(--rule, #dcd5c9);
      background: var(--surface-well, #f2ede4);
      font-size: 0.76rem;
      color: var(--ink-muted, #4e5664);
    }

    .ca-macro-strip strong {
      color: var(--ink, #151921);
      font-family: var(--font-mono, ui-monospace, monospace);
      font-variant-numeric: tabular-nums;
    }

    .ca-empty-state {
      padding: 2rem 1.25rem;
      text-align: center;
      border: 1px dashed var(--rule, #dcd5c9);
      background: var(--surface-well, #f2ede4);
      color: var(--ink-muted, #4e5664);
      font-size: 0.9rem;
    }

    .sr-table-toggle {
      margin-top: 0.9rem;
      border: 1px solid var(--rule, #dcd5c9);
      border-radius: 3px;
      background: var(--surface-card, #ffffff);
      font-size: 0.8rem;
    }

    .sr-table-toggle summary {
      cursor: pointer;
      padding: 0.55rem 0.85rem;
      font-weight: 600;
      color: var(--ink-muted, #4e5664);
      list-style-position: inside;
      user-select: none;
    }

    .sr-table-toggle summary:hover {
      color: var(--ink, #151921);
    }

    .sr-table-toggle summary:focus-visible {
      outline: 3px solid var(--accent, #1a365d);
      outline-offset: -2px;
    }

    .sr-table-wrap {
      overflow-x: auto;
      padding: 0 0.85rem 0.85rem;
    }

    .sr-table-toggle table {
      width: 100%;
      border-collapse: collapse;
      font-size: 0.78rem;
      text-align: left;
    }

    .sr-table-toggle caption {
      text-align: left;
      font-size: 0.75rem;
      color: var(--ink-muted, #4e5664);
      padding: 0.25rem 0 0.5rem;
    }

    .sr-table-toggle th,
    .sr-table-toggle td {
      padding: 0.42rem 0.6rem;
      border-top: 1px solid var(--rule, #dcd5c9);
      vertical-align: top;
    }

    .sr-table-toggle th {
      font-weight: 600;
      color: var(--ink, #151921);
      background: var(--surface-well, #f2ede4);
    }

    .sr-table-toggle td.ca-num {
      font-family: var(--font-mono, ui-monospace, monospace);
      font-variant-numeric: tabular-nums;
      white-space: nowrap;
      text-align: right;
    }

    @media (prefers-reduced-motion: reduce) {
      .ca-segmented-btn,
      .ca-interactive,
      .ca-sankey-link,
      .ca-sankey-node,
      .ca-row-hit {
        transition: none !important;
      }
    }
  `;
  document.head.appendChild(style);
}
