/**
 * 3-Column Interactive Editorial Sankey Diagram (Pure SVG + Vanilla ES Module)
 * Renders flow-conserved California Public Spending Audit Sankey views
 * (`overview`, `fraud`, `waste`, `politics`) with exact Bézier ribbon alignment,
 * non-overlapping labels, keyboard accessibility, and WCAG tabular breakdown.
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
  wrapLabel,
} from './helpers.js';

let sankeyInstanceCounter = 0;

/**
 * Compute proportional node heights with iterative minimum-height clamping
 * so small high-importance flows remain readable and clickable.
 * @param {Array<{ value_m: number }>} colNodes
 * @param {number} availHeight
 * @param {number} gap
 * @param {number} minH
 * @returns {number[]}
 */
function allocateColumnHeights(colNodes, availHeight, gap, minH) {
  const n = colNodes.length;
  if (n === 0) return [];
  const totalGaps = Math.max(0, n - 1) * gap;
  const usable = Math.max(n * minH, availHeight - totalGaps);

  const heights = new Array(n).fill(0);
  const locked = new Array(n).fill(false);
  let remainingH = usable;

  for (let iter = 0; iter < n; iter++) {
    let freeSum = 0;
    let freeCount = 0;
    for (let i = 0; i < n; i++) {
      if (!locked[i]) {
        freeSum += Math.max(0, Number(colNodes[i].value_m) || 0);
        freeCount++;
      }
    }
    if (freeCount === 0) break;

    let newlyLocked = false;
    for (let i = 0; i < n; i++) {
      if (locked[i]) continue;
      const val = Math.max(0, Number(colNodes[i].value_m) || 0);
      const raw = freeSum > 0 ? (val / freeSum) * remainingH : remainingH / freeCount;
      if (raw < minH) {
        heights[i] = minH;
        locked[i] = true;
        remainingH = Math.max(0, remainingH - minH);
        newlyLocked = true;
      }
    }

    if (!newlyLocked) {
      for (let i = 0; i < n; i++) {
        if (!locked[i]) {
          const val = Math.max(0, Number(colNodes[i].value_m) || 0);
          heights[i] = freeSum > 0 ? (val / freeSum) * remainingH : remainingH / freeCount;
        }
      }
      break;
    }
  }

  return heights;
}

/**
 * Relax vertical label centers to eliminate overlap while staying within bounds.
 * @param {number[]} idealYs
 * @param {number} minGap
 * @param {number} minY
 * @param {number} maxY
 * @returns {number[]}
 */
function relaxLabelPositions(idealYs, minGap, minY, maxY) {
  if (idealYs.length === 0) return [];
  const ys = idealYs.map((y) => Math.max(minY, Math.min(maxY, y)));

  // Top-down pass
  for (let i = 1; i < ys.length; i++) {
    if (ys[i] - ys[i - 1] < minGap) {
      ys[i] = ys[i - 1] + minGap;
    }
  }

  // Clamp bottom and sweep bottom-up
  const last = ys.length - 1;
  if (ys[last] > maxY) {
    ys[last] = maxY;
    for (let i = last - 1; i >= 0; i--) {
      if (ys[i + 1] - ys[i] < minGap) {
        ys[i] = ys[i + 1] - minGap;
      }
    }
  }

  // Final clamp top if extremely crowded
  if (ys[0] < minY) {
    ys[0] = minY;
    for (let i = 1; i < ys.length; i++) {
      if (ys[i] - ys[i - 1] < minGap) {
        ys[i] = Math.min(maxY, ys[i - 1] + minGap);
      }
    }
  }

  return ys;
}

/**
 * Build a smooth filled cubic Bézier ribbon path between vertical intervals
 * [y0Top, y0Bot] at x0 and [y1Top, y1Bot] at x1.
 */
function buildRibbonPath(x0, y0Top, y0Bot, x1, y1Top, y1Bot) {
  const dx = x1 - x0;
  const cx0 = x0 + dx * 0.46;
  const cx1 = x1 - dx * 0.46;
  const f = (v) => v.toFixed(2);
  return [
    `M ${f(x0)},${f(y0Top)}`,
    `C ${f(cx0)},${f(y0Top)} ${f(cx1)},${f(y1Top)} ${f(x1)},${f(y1Top)}`,
    `L ${f(x1)},${f(y1Bot)}`,
    `C ${f(cx1)},${f(y1Bot)} ${f(cx0)},${f(y0Bot)} ${f(x0)},${f(y0Bot)}`,
    'Z',
  ].join(' ');
}

/**
 * Render an interactive 3-column SVG Sankey diagram + semantic tabular fallback.
 *
 * @param {HTMLElement} container
 * @param {{
 *   id?: string,
 *   title?: string,
 *   subtitle?: string,
 *   unit_note?: string,
 *   columns: string[],
 *   nodes: Array<{
 *     id: string, col: number, label: string, sublabel?: string,
 *     value_m: number, display_value: string, color_key?: string,
 *     description?: string, case_ids?: string[]
 *   }>,
 *   links: Array<{
 *     source: string, target: string, value_m: number,
 *     display_value: string, label?: string, note?: string,
 *     taxonomy_id?: string, case_ids?: string[]
 *   }>
 * }} sankeyView
 * @param {{ onSelectNode?: (node: any) => void, onSelectLink?: (link: any) => void }} [callbacks]
 */
export function renderSankeyChart(
  container,
  sankeyView,
  { onSelectNode, onSelectLink } = {}
) {
  if (!container) return;
  ensureChartStyles();
  container.innerHTML = '';

  if (!sankeyView || !Array.isArray(sankeyView.nodes) || sankeyView.nodes.length === 0) {
    const empty = document.createElement('div');
    empty.className = 'ca-empty-state';
    empty.textContent = 'No flow data available for this view.';
    container.appendChild(empty);
    return;
  }

  const instanceId = ++sankeyInstanceCounter;
  const shell = document.createElement('div');
  shell.className = 'ca-chart-shell';
  container.appendChild(shell);

  const tooltip = createTooltip(shell);

  // Geometry constants (viewBox="0 0 1120 620")
  const VIEW_W = 1120;
  const VIEW_H = 620;
  const TOP_PAD = 56;
  const BOT_PAD = 24;
  const AVAIL_H = VIEW_H - TOP_PAD - BOT_PAD;
  const NODE_W = 20;
  const NODE_GAP = 14;
  const MIN_NODE_H = 18;

  // Col 0 left at x=190, Col 1 centered at x=560 (550..570), Col 2 right at x=930 (910..930)
  const COL_X = [190, 560 - NODE_W / 2, 930 - NODE_W];
  const COL_HEADER_X = [190 + NODE_W / 2, 560, 930 - NODE_W / 2];

  const columns = Array.isArray(sankeyView.columns)
    ? sankeyView.columns
    : ['Source', 'Channel', 'Outcome'];
  const rawNodes = sankeyView.nodes;
  const rawLinks = Array.isArray(sankeyView.links) ? sankeyView.links : [];

  // Index nodes by column preserving dataset order
  const colGroups = [[], [], []];
  const nodeMap = new Map();

  for (const node of rawNodes) {
    const col = Math.max(0, Math.min(2, Number(node.col) || 0));
    const entry = {
      ...node,
      _raw: node,
      col,
      x: COL_X[col],
      y: 0,
      w: NODE_W,
      h: MIN_NODE_H,
      outLinks: [],
      inLinks: [],
      sumOut: 0,
      sumIn: 0,
    };
    colGroups[col].push(entry);
    nodeMap.set(entry.id, entry);
  }

  // Position nodes vertically in each column
  for (let col = 0; col < 3; col++) {
    const group = colGroups[col];
    const heights = allocateColumnHeights(group, AVAIL_H, NODE_GAP, MIN_NODE_H);
    const totalUsed =
      heights.reduce((a, b) => a + b, 0) + Math.max(0, group.length - 1) * NODE_GAP;
    let y = TOP_PAD + Math.max(0, (AVAIL_H - totalUsed) / 2);
    for (let i = 0; i < group.length; i++) {
      group[i].y = y;
      group[i].h = heights[i];
      y += heights[i] + NODE_GAP;
    }
  }

  // Build resolved link records
  const links = rawLinks
    .map((l, idx) => {
      const src = nodeMap.get(l.source);
      const tgt = nodeMap.get(l.target);
      if (!src || !tgt) return null;
      const val = Math.max(0, Number(l.value_m) || 0);
      return {
        ...l,
        _raw: l,
        _idx: idx,
        sourceNode: src,
        targetNode: tgt,
        val,
      };
    })
    .filter(Boolean);

  for (const l of links) {
    l.sourceNode.outLinks.push(l);
    l.sourceNode.sumOut += l.val;
    l.targetNode.inLinks.push(l);
    l.targetNode.sumIn += l.val;
  }

  // Sort outgoing links by target y, incoming links by source y to minimize crossings
  for (const node of nodeMap.values()) {
    node.outLinks.sort((a, b) => a.targetNode.y - b.targetNode.y);
    node.inLinks.sort((a, b) => a.sourceNode.y - b.sourceNode.y);

    let yOut = node.y;
    for (const l of node.outLinks) {
      const share = node.sumOut > 0 ? l.val / node.sumOut : 1 / node.outLinks.length;
      const thickness = Math.max(1.5, node.h * share);
      l.y0Top = yOut;
      l.y0Bot = Math.min(node.y + node.h, yOut + thickness);
      yOut += node.h * share;
    }

    let yIn = node.y;
    for (const l of node.inLinks) {
      const share = node.sumIn > 0 ? l.val / node.sumIn : 1 / node.inLinks.length;
      const thickness = Math.max(1.5, node.h * share);
      l.y1Top = yIn;
      l.y1Bot = Math.min(node.y + node.h, yIn + thickness);
      yIn += node.h * share;
    }
  }

  // Precompute non-overlapping label Y positions per column
  const labelYMap = new Map();
  for (let col = 0; col < 3; col++) {
    const group = colGroups[col];
    const ideal = group.map((n) => n.y + n.h / 2);
    const minLabelGap = col === 1 ? 46 : 44;
    const relaxed = relaxLabelPositions(ideal, minLabelGap, TOP_PAD + 18, VIEW_H - 22);
    group.forEach((n, i) => labelYMap.set(n.id, relaxed[i]));
  }

  // Build SVG
  const svgWrap = document.createElement('div');
  svgWrap.className = 'ca-chart-svg-wrap';
  shell.appendChild(svgWrap);

  const ariaTitle = `${sankeyView.title || 'Public Spending Flow Diagram'} — 3-column interactive Sankey diagram`;
  const svg = svgEl('svg', {
    class: 'ca-chart-svg',
    viewBox: `0 0 ${VIEW_W} ${VIEW_H}`,
    role: 'img',
    'aria-label': ariaTitle,
  });
  svg.appendChild(svgEl('title', {}, ariaTitle));

  // Gradient definitions for smooth source->target ribbon tinting
  const defs = svgEl('defs');
  for (const l of links) {
    const gradId = `sk-grad-${instanceId}-${l._idx}`;
    l._gradId = gradId;
    const grad = svgEl('linearGradient', {
      id: gradId,
      gradientUnits: 'userSpaceOnUse',
      x1: l.sourceNode.x + l.sourceNode.w,
      y1: (l.y0Top + l.y0Bot) / 2,
      x2: l.targetNode.x,
      y2: (l.y1Top + l.y1Bot) / 2,
    });
    grad.appendChild(
      svgEl('stop', {
        offset: '0%',
        'stop-color': getColorVar(l.sourceNode.color_key || l.taxonomy_id),
      })
    );
    grad.appendChild(
      svgEl('stop', {
        offset: '100%',
        'stop-color': getColorVar(l.targetNode.color_key || l.taxonomy_id),
      })
    );
    defs.appendChild(grad);
  }
  svg.appendChild(defs);

  // Column headers & top editorial rule
  const headerGroup = svgEl('g', { 'aria-hidden': 'true' });
  headerGroup.appendChild(
    svgEl('line', {
      x1: 12,
      y1: 36,
      x2: VIEW_W - 12,
      y2: 36,
      stroke: 'var(--rule, #dcd5c9)',
      'stroke-width': 1,
    })
  );

  for (let col = 0; col < 3; col++) {
    const colTitle = String(columns[col] || '').toUpperCase();
    const anchor = col === 0 ? 'end' : col === 2 ? 'start' : 'middle';
    const xPos = col === 0 ? COL_X[0] + NODE_W : col === 2 ? COL_X[2] : COL_HEADER_X[1];
    headerGroup.appendChild(
      svgEl(
        'text',
        {
          x: xPos,
          y: 23,
          'text-anchor': anchor,
          fill: 'var(--ink-muted, #4e5664)',
          'font-size': 11,
          'font-weight': 700,
          'letter-spacing': '0.07em',
          class: 'ca-mono',
        },
        colTitle
      )
    );
  }
  svg.appendChild(headerGroup);

  // Layer groups: ribbons below nodes, center pills above ribbons
  const linksLayer = svgEl('g', { class: 'ca-sankey-links' });
  const nodesLayer = svgEl('g', { class: 'ca-sankey-nodes' });
  svg.appendChild(linksLayer);
  svg.appendChild(nodesLayer);

  const linkEls = new Map();
  const nodeEls = new Map();

  // State highlight helper
  function resetHighlight() {
    for (const el of linkEls.values()) {
      el.setAttribute('opacity', '0.36');
    }
    for (const el of nodeEls.values()) {
      el.setAttribute('opacity', '1');
    }
  }

  function highlightNode(node) {
    const activeNodes = new Set([node.id]);
    const activeLinks = new Set();

    if (node.col === 1) {
      for (const l of node.inLinks) {
        activeLinks.add(l._idx);
        activeNodes.add(l.sourceNode.id);
      }
      for (const l of node.outLinks) {
        activeLinks.add(l._idx);
        activeNodes.add(l.targetNode.id);
      }
    } else if (node.col === 0) {
      for (const l of node.outLinks) {
        activeLinks.add(l._idx);
        const mid = l.targetNode;
        activeNodes.add(mid.id);
        // Trace downstream when this source drives >=50% of the middle channel
        if (mid.sumIn > 0 && l.val / mid.sumIn >= 0.5) {
          for (const outL of mid.outLinks) {
            activeLinks.add(outL._idx);
            activeNodes.add(outL.targetNode.id);
          }
        }
      }
    } else {
      for (const l of node.inLinks) {
        activeLinks.add(l._idx);
        const mid = l.sourceNode;
        activeNodes.add(mid.id);
        // Trace upstream when this destination absorbs >=50% of the middle channel
        if (mid.sumOut > 0 && l.val / mid.sumOut >= 0.5) {
          for (const inL of mid.inLinks) {
            activeLinks.add(inL._idx);
            activeNodes.add(inL.sourceNode.id);
          }
        }
      }
    }

    for (const [idx, el] of linkEls.entries()) {
      el.setAttribute('opacity', activeLinks.has(idx) ? '0.8' : '0.09');
    }
    for (const [id, el] of nodeEls.entries()) {
      el.setAttribute('opacity', activeNodes.has(id) ? '1' : '0.16');
    }
  }

  function highlightLink(link) {
    const activeNodes = new Set([link.sourceNode.id, link.targetNode.id]);
    for (const [idx, el] of linkEls.entries()) {
      el.setAttribute('opacity', idx === link._idx ? '0.84' : '0.09');
    }
    for (const [id, el] of nodeEls.entries()) {
      el.setAttribute('opacity', activeNodes.has(id) ? '1' : '0.16');
    }
  }

  function renderNodeTooltip(node) {
    const color = getColorVar(node.color_key);
    const colLabel = columns[node.col] || `Column ${node.col + 1}`;
    const caseCount = Array.isArray(node.case_ids) ? node.case_ids.length : 0;
    tooltip.style.setProperty('--tooltip-accent', color);
    tooltip.innerHTML = `
      <div class="ca-tooltip-kicker">${escapeHtml(colLabel)}</div>
      <div class="ca-tooltip-title">${escapeHtml(node.label)}</div>
      <div class="ca-tooltip-value">${escapeHtml(node.display_value)}</div>
      ${node.sublabel ? `<div class="ca-tooltip-body" style="margin-bottom:0.25rem;"><strong>${escapeHtml(node.sublabel)}</strong></div>` : ''}
      ${node.description ? `<p class="ca-tooltip-body">${escapeHtml(node.description)}</p>` : ''}
      <div class="ca-tooltip-cta">${caseCount > 0 ? `Click to inspect dossier (${caseCount} linked ${caseCount === 1 ? 'case' : 'cases'}) →` : 'Click to inspect dossier →'}</div>
    `;
  }

  function renderLinkTooltip(link) {
    const color = getColorVar(link.taxonomy_id || link.sourceNode.color_key);
    const title = link.label || `${link.sourceNode.label} → ${link.targetNode.label}`;
    const caseCount = Array.isArray(link.case_ids) ? link.case_ids.length : 0;
    tooltip.style.setProperty('--tooltip-accent', color);
    tooltip.innerHTML = `
      <div class="ca-tooltip-kicker">Flow Connection</div>
      <div class="ca-tooltip-title">${escapeHtml(title)}</div>
      <div class="ca-tooltip-value">${escapeHtml(link.display_value)}</div>
      ${link.note ? `<p class="ca-tooltip-body">${escapeHtml(link.note)}</p>` : ''}
      <div class="ca-tooltip-meta">
        <div><strong>From:</strong> ${escapeHtml(link.sourceNode.label)}</div>
        <div><strong>To:</strong> ${escapeHtml(link.targetNode.label)}</div>
      </div>
      <div class="ca-tooltip-cta">${caseCount > 0 ? `Click to inspect flow (${caseCount} linked ${caseCount === 1 ? 'case' : 'cases'}) →` : 'Click to inspect dossier →'}</div>
    `;
  }

  // Render ribbons (sorted descending by thickness so smaller flows sit on top and remain easy to hover!)
  const linksByDrawOrder = [...links].sort((a, b) => b.val - a.val);
  for (const l of linksByDrawOrder) {
    const x0 = l.sourceNode.x + l.sourceNode.w;
    const x1 = l.targetNode.x;
    const dPath = buildRibbonPath(x0, l.y0Top, l.y0Bot, x1, l.y1Top, l.y1Bot);

    const pathEl = svgEl('path', {
      d: dPath,
      fill: `url(#${l._gradId})`,
      opacity: '0.36',
      class: 'ca-sankey-link',
      role: 'button',
      tabindex: '0',
      'aria-label': `${l.sourceNode.label} to ${l.targetNode.label}: ${l.display_value}. ${l.note || ''}`.trim(),
    });

    pathEl.addEventListener('pointerenter', (e) => {
      highlightLink(l);
      renderLinkTooltip(l);
      positionTooltip(tooltip, shell, e.clientX, e.clientY);
    });
    pathEl.addEventListener('pointermove', (e) => {
      positionTooltip(tooltip, shell, e.clientX, e.clientY);
    });
    pathEl.addEventListener('pointerleave', () => {
      resetHighlight();
      hideTooltip(tooltip);
    });
    pathEl.addEventListener('focus', () => {
      highlightLink(l);
      renderLinkTooltip(l);
      positionTooltipForElement(tooltip, shell, pathEl);
    });
    pathEl.addEventListener('blur', () => {
      resetHighlight();
      hideTooltip(tooltip);
    });
    pathEl.addEventListener('click', () => {
      if (typeof onSelectLink === 'function') onSelectLink(l._raw);
    });
    bindKeyboardActivate(pathEl, () => {
      if (typeof onSelectLink === 'function') onSelectLink(l._raw);
    });

    linkEls.set(l._idx, pathEl);
    linksLayer.appendChild(pathEl);
  }

  // Render nodes & labels
  for (let col = 0; col < 3; col++) {
    for (const node of colGroups[col]) {
      const color = getColorVar(node.color_key);
      const labelCenterY = labelYMap.get(node.id);
      const nodeMidY = node.y + node.h / 2;

      const g = svgEl('g', {
        class: 'ca-sankey-node',
        role: 'button',
        tabindex: '0',
        'aria-label': `${node.label}: ${node.display_value}. ${node.description || ''}`.trim(),
      });

      // Main vertical node rectangle
      g.appendChild(
        svgEl('rect', {
          class: 'ca-sankey-node-bar',
          x: node.x,
          y: node.y,
          width: node.w,
          height: node.h,
          rx: 2,
          fill: color,
          stroke: 'var(--surface-card, #ffffff)',
          'stroke-width': 1,
        })
      );

      if (col === 0 || col === 2) {
        const isLeft = col === 0;
        const lines = wrapLabel(node.label, 23, 2);
        const textX = isLeft ? node.x - 10 : node.x + node.w + 10;
        const anchor = isLeft ? 'end' : 'start';

        // Delicate leader line if collision relaxation nudged label noticeably
        if (Math.abs(labelCenterY - nodeMidY) > 10) {
          const tickX1 = isLeft ? node.x - 1 : node.x + node.w + 1;
          const tickX2 = isLeft ? node.x - 7 : node.x + node.w + 7;
          g.appendChild(
            svgEl('path', {
              d: `M ${tickX1},${nodeMidY.toFixed(1)} L ${tickX2},${labelCenterY.toFixed(1)}`,
              stroke: 'var(--rule, #dcd5c9)',
              'stroke-width': 1,
              fill: 'none',
            })
          );
        }

        const lineHeight = 13.5;
        const totalTextH = lines.length * lineHeight + 14;
        const startY = labelCenterY - totalTextH / 2 + 10;

        lines.forEach((line, idx) => {
          g.appendChild(
            svgEl(
              'text',
              {
                x: textX,
                y: (startY + idx * lineHeight).toFixed(1),
                'text-anchor': anchor,
                fill: 'var(--ink, #151921)',
                'font-size': 11.5,
                'font-weight': 600,
              },
              line
            )
          );
        });

        g.appendChild(
          svgEl(
            'text',
            {
              x: textX,
              y: (startY + lines.length * lineHeight + 1.5).toFixed(1),
              'text-anchor': anchor,
              fill: color,
              'font-size': 11,
              'font-weight': 700,
              class: 'ca-mono',
            },
            node.display_value
          )
        );
      } else {
        // Center column: legible contrast pill centered directly on x=560
        const lines = wrapLabel(node.label, 24, 2);
        const maxLineChars = Math.max(
          ...lines.map((s) => s.length),
          String(node.display_value || '').length + 2
        );
        const pillW = Math.min(204, Math.max(122, maxLineChars * 6.8 + 24));
        const pillH = lines.length === 2 ? 42 : 31;
        const pillX = 560 - pillW / 2;
        const pillY = labelCenterY - pillH / 2;

        g.appendChild(
          svgEl('rect', {
            x: pillX.toFixed(1),
            y: pillY.toFixed(1),
            width: pillW.toFixed(1),
            height: pillH,
            rx: 4,
            fill: 'var(--surface-card, #ffffff)',
            'fill-opacity': '0.94',
            stroke: 'var(--rule, #dcd5c9)',
            'stroke-width': 1,
          })
        );

        // Left taxonomy accent stripe inside pill
        g.appendChild(
          svgEl('rect', {
            x: pillX.toFixed(1),
            y: pillY.toFixed(1),
            width: 4,
            height: pillH,
            rx: 2,
            fill: color,
          })
        );

        const textStartY = pillY + 13;
        lines.forEach((line, idx) => {
          g.appendChild(
            svgEl(
              'text',
              {
                x: 562,
                y: (textStartY + idx * 12.5).toFixed(1),
                'text-anchor': 'middle',
                fill: 'var(--ink, #151921)',
                'font-size': 11,
                'font-weight': 600,
              },
              line
            )
          );
        });

        g.appendChild(
          svgEl(
            'text',
            {
              x: 562,
              y: (textStartY + lines.length * 12.5 + 1.5).toFixed(1),
              'text-anchor': 'middle',
              fill: color,
              'font-size': 10.5,
              'font-weight': 700,
              class: 'ca-mono',
            },
            node.display_value
          )
        );
      }

      g.addEventListener('pointerenter', (e) => {
        highlightNode(node);
        renderNodeTooltip(node);
        positionTooltip(tooltip, shell, e.clientX, e.clientY);
      });
      g.addEventListener('pointermove', (e) => {
        positionTooltip(tooltip, shell, e.clientX, e.clientY);
      });
      g.addEventListener('pointerleave', () => {
        resetHighlight();
        hideTooltip(tooltip);
      });
      g.addEventListener('focus', () => {
        highlightNode(node);
        renderNodeTooltip(node);
        positionTooltipForElement(tooltip, shell, g);
      });
      g.addEventListener('blur', () => {
        resetHighlight();
        hideTooltip(tooltip);
      });
      g.addEventListener('click', () => {
        if (typeof onSelectNode === 'function') onSelectNode(node._raw);
      });
      bindKeyboardActivate(g, () => {
        if (typeof onSelectNode === 'function') onSelectNode(node._raw);
      });

      nodeEls.set(node.id, g);
      nodesLayer.appendChild(g);
    }
  }

  svgWrap.classList.add('ca-sankey-scroll');
  svgWrap.appendChild(svg);

  // Subtle mobile pan hint (hidden on desktop via CSS)
  const mobileHint = document.createElement('p');
  mobileHint.className = 'ca-sankey-mobile-hint';
  mobileHint.textContent = 'Tip: Swipe horizontally across the diagram to inspect all three columns, or expand the table below.';
  shell.appendChild(mobileHint);

  // Collapsible WCAG semantic table fallback
  const details = document.createElement('details');
  details.className = 'sr-table-toggle';
  const summary = document.createElement('summary');
  summary.textContent = `View tabular flow breakdown (${links.length} flows)`;
  details.appendChild(summary);

  const tableWrap = document.createElement('div');
  tableWrap.className = 'sr-table-wrap';
  const rowsHtml = links
    .map(
      (l) => `
      <tr>
        <td>${escapeHtml(l.sourceNode.label)}</td>
        <td>${escapeHtml(l.targetNode.label)}</td>
        <td class="ca-num">${escapeHtml(l.display_value)}</td>
        <td>${escapeHtml(l.note || l.label || '')}</td>
      </tr>`
    )
    .join('');

  tableWrap.innerHTML = `
    <table>
      <caption>${escapeHtml(sankeyView.title || 'Sankey Flow Breakdown')} — ${escapeHtml(columns.join(' → '))}</caption>
      <thead>
        <tr>
          <th scope="col">From</th>
          <th scope="col">To</th>
          <th scope="col" style="text-align:right;">Amount</th>
          <th scope="col">Context Note</th>
        </tr>
      </thead>
      <tbody>${rowsHtml}</tbody>
    </table>
  `;
  details.appendChild(tableWrap);
  shell.appendChild(details);
}
