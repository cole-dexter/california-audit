/**
 * Clean History API SPA Router with View Transitions, Legacy Hash Redirects,
 * Deep-Link Query Support, and Accessible Focus Management.
 */

export const LEGACY_HASH_TO_ROUTE = Object.freeze({
  top: { viewId: 'overview', sectionId: null },
  overview: { viewId: 'overview', sectionId: null },
  discoveries: { viewId: 'forensics', sectionId: 'discoveries' },
  flows: { viewId: 'money', sectionId: 'flows' },
  budget: { viewId: 'money', sectionId: 'budget' },
  cases: { viewId: 'cases', sectionId: 'cases' },
  ledger: { viewId: 'cases', sectionId: 'ledger' },
  regions: { viewId: 'regions', sectionId: 'regions' },
  timeline: { viewId: 'regions', sectionId: 'timeline' },
  politics: { viewId: 'politics', sectionId: 'politics' },
  network: { viewId: 'politics', sectionId: 'network' },
  entities: { viewId: 'politics', sectionId: 'entities' },
  oversight: { viewId: 'oversight', sectionId: 'oversight' },
});

/**
 * Resolve a section selector or ID (e.g. '#budget', 'timeline') to its SPA view & section.
 * @param {string} sectionOrSelector
 * @returns {{ viewId: string, sectionId: string | null }}
 */
export function resolveSectionRoute(sectionOrSelector) {
  const clean = String(sectionOrSelector || '').replace(/^#/, '').trim().toLowerCase();
  if (clean && LEGACY_HASH_TO_ROUTE[clean]) {
    return { ...LEGACY_HASH_TO_ROUTE[clean] };
  }
  return { viewId: 'overview', sectionId: null };
}

function normalizePath(pathname) {
  const raw = String(pathname || '/').trim();
  if (!raw || raw === '/') return '/';
  const stripped = raw.replace(/\/+$/, '').toLowerCase();
  return stripped || '/';
}

function prefersReducedMotion() {
  return Boolean(
    window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches
  );
}

/**
 * Initialize the History API SPA router.
 * @param {object} config
 * @param {Array<{ id: string, path: string, aliases?: string[], title: string, primarySection?: string }>} config.routes
 * @param {string} [config.defaultView='overview']
 * @param {(ctx: { viewId: string, prevViewId: string | null, sectionId: string | null, query: Record<string, string>, isInitial: boolean }) => Promise<void> | void} [config.onRouteChange]
 */
export function initRouter({ routes, defaultView = 'overview', onRouteChange }) {
  const routeById = new Map();
  const routeByPath = new Map();

  for (const r of routes) {
    routeById.set(r.id, r);
    routeByPath.set(normalizePath(r.path), r);
    for (const alias of r.aliases || []) {
      routeByPath.set(normalizePath(alias), r);
    }
  }

  let currentView = null;
  let navigationSeq = 0;
  let activeTransition = null;

  function parseLocation(loc = window.location) {
    const pathname = normalizePath(loc.pathname);
    const hash = loc.hash ? loc.hash.replace(/^#/, '').trim() : '';
    const params = new URLSearchParams(loc.search || '');
    const query = {};
    for (const key of ['case', 'corruption', 'entity', 'tab', 'q']) {
      const val = params.get(key);
      if (val !== null && val !== '') {
        query[key] = val;
      }
    }

    const matchedRoute = routeByPath.get(pathname);
    const hashLower = hash.toLowerCase();
    const legacyTarget = hashLower ? LEGACY_HASH_TO_ROUTE[hashLower] : null;

    // Redirect legacy hash URLs on root/overview (e.g. /#budget -> /money#budget)
    if ((!matchedRoute || matchedRoute.id === defaultView) && legacyTarget && legacyTarget.viewId !== defaultView) {
      const targetRoute = routeById.get(legacyTarget.viewId);
      const sectionId =
        legacyTarget.sectionId && legacyTarget.sectionId !== targetRoute?.primarySection
          ? legacyTarget.sectionId
          : null;
      return {
        viewId: legacyTarget.viewId,
        sectionId,
        query,
        needsCanonicalReplace: true,
      };
    }

    if (matchedRoute) {
      // The Lab builds these sections after its dataset has loaded.
      const labSection = matchedRoute.id === 'forensics' && ['lab-highlights', 'forensic-tabs'].includes(hash);
      const sectionId = hash && (document.getElementById(hash) || labSection) ? hash : null;
      const needsCanonicalReplace = pathname !== normalizePath(matchedRoute.path);
      return {
        viewId: matchedRoute.id,
        sectionId,
        query,
        needsCanonicalReplace,
      };
    }

    return {
      viewId: defaultView,
      sectionId: null,
      query,
      needsCanonicalReplace: pathname !== '/',
    };
  }

  function buildUrl(viewId, { sectionId = null, query = null } = {}) {
    const route = routeById.get(viewId) || routeById.get(defaultView);
    let url = route.path;

    if (query && typeof query === 'object') {
      const params = new URLSearchParams();
      for (const [k, v] of Object.entries(query)) {
        if (v !== null && v !== undefined && v !== '') {
          params.set(k, String(v));
        }
      }
      const qs = params.toString();
      if (qs) url += `?${qs}`;
    }

    if (sectionId && sectionId !== route.primarySection) {
      url += `#${encodeURIComponent(sectionId)}`;
    }
    return url;
  }

  function setMetaContent(selector, value) {
    if (!value) return;
    const el = document.querySelector(selector);
    if (el) el.setAttribute('content', value);
  }

  function updateNavAndTitle(viewId, sectionId) {
    const route = routeById.get(viewId) || routeById.get(defaultView);
    if (route?.title) {
      document.title = route.title;
      setMetaContent('meta[property="og:title"]', route.title);
      setMetaContent('meta[name="twitter:title"]', route.title);
    }

    if (route?.description) {
      setMetaContent('meta[name="description"]', route.description);
      setMetaContent('meta[property="og:description"]', route.description);
      setMetaContent('meta[name="twitter:description"]', route.description);
    }

    const canonicalUrl = `https://california.co-dex.io${route?.path === '/' ? '/' : route?.path || '/'}`;
    const canonicalEl = document.querySelector('link[rel="canonical"]');
    if (canonicalEl) canonicalEl.setAttribute('href', canonicalUrl);
    setMetaContent('meta[property="og:url"]', canonicalUrl);

    // Update top-level navigation links
    for (const link of document.querySelectorAll('.site-nav .nav-link[data-route]')) {
      const isActive = link.dataset.route === viewId;
      link.classList.toggle('is-active', isActive);
      if (isActive) {
        link.setAttribute('aria-current', 'page');
      } else {
        link.removeAttribute('aria-current');
      }
    }

    // Update in-view subnav jump pills if present
    const activeViewEl = document.querySelector(`.spa-view[data-view="${CSS.escape(viewId)}"]`);
    if (activeViewEl) {
      const subLinks = [...activeViewEl.querySelectorAll('.view-subnav-link[data-section]')];
      if (subLinks.length > 0) {
        const activeSec = sectionId || route.primarySection || subLinks[0].dataset.section;
        for (const sl of subLinks) {
          const match = sl.dataset.section === activeSec;
          sl.classList.toggle('is-active', match);
          if (match) sl.setAttribute('aria-current', 'location');
          else sl.removeAttribute('aria-current');
        }
      }
    }
  }

  function toggleViewContainers(viewId) {
    for (const el of document.querySelectorAll('.spa-view[data-view]')) {
      const isTarget = el.dataset.view === viewId;
      el.hidden = !isTarget;
    }
  }

  function scrollAndFocus(viewId, sectionId, viewChanged, focusMain) {
    const route = routeById.get(viewId);
    const reduced = prefersReducedMotion();

    if (sectionId && (!viewChanged || sectionId !== route?.primarySection)) {
      const targetEl = document.getElementById(sectionId);
      if (targetEl) {
        targetEl.scrollIntoView({
          behavior: viewChanged || reduced ? 'auto' : 'smooth',
          block: 'start',
        });
      }
    } else if (viewChanged) {
      window.scrollTo({ top: 0, behavior: 'auto' });
    }

    if (viewChanged && focusMain) {
      const activeViewEl = document.querySelector(`.spa-view[data-view="${CSS.escape(viewId)}"]`);
      const heading = activeViewEl?.querySelector('h1, h2');
      if (heading) {
        if (!heading.hasAttribute('tabindex')) {
          heading.setAttribute('tabindex', '-1');
        }
        heading.focus({ preventScroll: true });
      } else {
        document.getElementById('main-content')?.focus({ preventScroll: true });
      }
    }

    // Notify scroll-linked UI (reading progress & back-to-top FAB)
    window.dispatchEvent(new Event('spa:viewchange'));
  }

  async function navigate(viewId, opts = {}) {
    const {
      sectionId = null,
      query = null,
      replace = false,
      skipHistory = false,
      skipTransition = false,
      focusMain = true,
      isInitial = false,
    } = opts;

    const targetId = routeById.has(viewId) ? viewId : defaultView;
    const prevViewId = currentView;
    const viewChanged = prevViewId !== targetId;
    const seq = ++navigationSeq;

    if (activeTransition) {
      const prevTransition = activeTransition;
      activeTransition = null;
      try {
        prevTransition.skipTransition?.();
      } catch {}
    }

    if (!skipHistory) {
      const targetUrl = buildUrl(targetId, { sectionId, query });
      const currentUrl = `${window.location.pathname}${window.location.search}${window.location.hash}`;
      if (replace || targetUrl === currentUrl) {
        window.history.replaceState({ viewId: targetId, sectionId }, '', targetUrl);
      } else {
        window.history.pushState({ viewId: targetId, sectionId }, '', targetUrl);
      }
    }

    const applyDomUpdate = async () => {
      if (seq !== navigationSeq) return;
      toggleViewContainers(targetId);
      currentView = targetId;
      updateNavAndTitle(targetId, sectionId);
      if (typeof onRouteChange === 'function') {
        await onRouteChange({
          viewId: targetId,
          prevViewId,
          sectionId,
          query: query || {},
          isInitial,
        });
      }
    };

    const useViewTransition =
      viewChanged &&
      !isInitial &&
      !skipTransition &&
      !prefersReducedMotion() &&
      typeof document.startViewTransition === 'function';

    if (useViewTransition) {
      let updateCompleted = false;
      try {
        const transition = document.startViewTransition(async () => {
          if (seq !== navigationSeq) return;
          await applyDomUpdate();
          updateCompleted = true;
        });
        activeTransition = transition;
        transition.ready?.catch(() => {});
        transition.finished
          ?.catch(() => {})
          .finally(() => {
            if (activeTransition === transition) {
              activeTransition = null;
            }
          });
        await transition.updateCallbackDone;
      } catch {
        // Fallback if transition was skipped or aborted by rapid navigation
        if (!updateCompleted && seq === navigationSeq) {
          await applyDomUpdate();
        }
      }
    } else {
      await applyDomUpdate();
    }

    if (seq === navigationSeq) {
      scrollAndFocus(targetId, sectionId, viewChanged, focusMain && !isInitial);
    }
  }

  // Intercept internal [data-route] clicks cleanly (preserve Cmd/Ctrl/Shift/middle-click)
  document.addEventListener('click', (e) => {
    if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) {
      return;
    }

    const link = e.target.closest('a[data-route]');
    if (link) {
      if (link.target && link.target !== '_self') return;
      const targetView = link.dataset.route;
      const targetSection = link.dataset.section || null;
      e.preventDefault();
      navigate(targetView, { sectionId: targetSection });
      return;
    }

    // Handle "#top" back-to-top anchor without changing SPA route
    const topAnchor = e.target.closest('a[href="#top"]');
    if (topAnchor) {
      e.preventDefault();
      window.scrollTo({
        top: 0,
        behavior: prefersReducedMotion() ? 'auto' : 'smooth',
      });
    }
  });

  // Handle browser Back / Forward
  window.addEventListener('popstate', () => {
    const parsed = parseLocation(window.location);
    navigate(parsed.viewId, {
      sectionId: parsed.sectionId,
      query: parsed.query,
      skipHistory: true,
      skipTransition: true,
    });
  });

  // Handle manual hash edits to legacy section anchors
  window.addEventListener('hashchange', () => {
    const hash = window.location.hash.replace(/^#/, '').trim().toLowerCase();
    if (!hash || hash === 'top') return;
    const mapped = LEGACY_HASH_TO_ROUTE[hash];
    if (mapped && mapped.viewId !== currentView) {
      navigate(mapped.viewId, {
        sectionId: mapped.sectionId,
        replace: true,
      });
    }
  });

  // Initial route resolution
  const initial = parseLocation(window.location);
  const initialPromise = navigate(initial.viewId, {
    sectionId: initial.sectionId,
    query: initial.query,
    replace: true,
    skipHistory: !initial.needsCanonicalReplace,
    skipTransition: true,
    focusMain: false,
    isInitial: true,
  });

  return {
    navigate,
    getCurrentView: () => currentView || defaultView,
    parseLocation,
    ready: initialPromise,
  };
}
