document.addEventListener("DOMContentLoaded", () => {
  const sidebar = document.getElementById("manual-sidebar");
  const toc = document.getElementById("manual-toc");
  const toggle = document.getElementById("manual-nav-toggle");
  const layout = document.querySelector(".manual-layout");
  const currentMatch = window.location.pathname.match(/modulo(\d+)\.html$/i);
  const currentModule = currentMatch ? Number(currentMatch[1]) : 0;
  if (!sidebar || !toc || !toggle || !layout) return;
  if (currentModule > 0) {
    document.querySelectorAll(".accordion").forEach((button, index) => {
      if (!button.id) button.id = `tema-m${currentModule}-${index + 1}`;
    });
  }

  if (currentModule > 0) {
    const main = document.querySelector("main");
    if (main) {
      document.querySelectorAll(".back-to-top").forEach(control => control.remove());
      const pagination = document.createElement("nav");
      pagination.className = "module-pagination";
      pagination.setAttribute("aria-label", "Navegación del manual");
      const createLink = (label, href, modifier) => {
        const link = document.createElement("a");
        link.className = "module-pagination__link " + modifier;
        link.href = href;
        link.textContent = label;
        return link;
      };
      if (currentModule > 1) {
        pagination.appendChild(createLink("Anterior", `modulo${currentModule - 1}.html`, "module-pagination__link--previous"));
      } else {
        const spacer = document.createElement("span");
        spacer.className = "module-pagination__spacer";
        spacer.setAttribute("aria-hidden", "true");
        pagination.appendChild(spacer);
      }
      pagination.appendChild(createLink("Volver al inicio", "#inicio-modulo", "module-pagination__link--top"));
      if (currentModule < 12) {
        pagination.appendChild(createLink("Siguiente", `modulo${currentModule + 1}.html`, "module-pagination__link--next"));
      } else {
        const spacer = document.createElement("span");
        spacer.className = "module-pagination__spacer";
        spacer.setAttribute("aria-hidden", "true");
        pagination.appendChild(spacer);
      }
      main.appendChild(pagination);
    }
  }

  const searchForm = document.createElement("form");
  searchForm.className = "manual-search";
  searchForm.setAttribute("role", "search");
  const searchLabel = document.createElement("label");
  searchLabel.htmlFor = "manual-search-input";
  searchLabel.textContent = "Buscar en el manual";
  const searchInput = document.createElement("input");
  searchInput.id = "manual-search-input";
  searchInput.type = "search";
  searchInput.name = "q";
  searchInput.placeholder = "Tema o palabra clave";
  searchInput.autocomplete = "off";
  searchInput.setAttribute("aria-controls", "manual-search-results");
  searchInput.disabled = true;
  searchForm.append(searchLabel, searchInput);
  searchForm.addEventListener("submit", event => event.preventDefault());

  const searchResults = document.createElement("div");
  searchResults.className = "manual-search-results";
  searchResults.id = "manual-search-results";
  searchResults.hidden = true;
  searchResults.setAttribute("role", "region");
  searchResults.setAttribute("aria-label", "Resultados de búsqueda");
  const searchStatus = document.createElement("p");
  searchStatus.id = "manual-search-status";
  searchStatus.className = "manual-search-status";
  searchStatus.setAttribute("role", "status");
  searchStatus.setAttribute("aria-live", "polite");
  searchResults.appendChild(searchStatus);
  sidebar.insertBefore(searchResults, sidebar.firstChild);
  sidebar.insertBefore(searchForm, searchResults);

  const sidebarStateKey = "manual-sidebar-context-v1";
  const readSidebarState = () => {
    try { return JSON.parse(window.sessionStorage.getItem(sidebarStateKey) || "{}"); }
    catch { return {}; }
  };
  const saveSidebarState = (patch = {}) => {
    try {
      const previous = readSidebarState();
      window.sessionStorage.setItem(sidebarStateKey, JSON.stringify({
        ...previous,
        scrollTop: sidebar.scrollTop,
        ...patch
      }));
    } catch { /* La navegación sigue funcionando si el almacenamiento no está disponible. */ }
  };
  const isMobileNav = () => window.matchMedia("(max-width: 850px)").matches;
  sidebar.setAttribute("aria-hidden", isMobileNav() ? "true" : "false");

  const updateToggleState = (open) => {
    toggle.setAttribute("aria-expanded", String(open));
    toggle.setAttribute("aria-label", open ? "Cerrar panel de contenido" : "Abrir panel de contenido");
    if (currentModule === 0) return;
    toggle.textContent = open ? "✕ Cerrar contenido" : "☰ Contenido";
  };
  const closeMenu = (restoreFocus = false) => {
    sidebar.classList.remove("is-open");
    layout.classList.remove("nav-open");
    document.body.classList.remove("manual-menu-open");
    sidebar.setAttribute("aria-hidden", isMobileNav() ? "true" : "false");
    updateToggleState(false);
    if (restoreFocus) toggle.focus();
  };
  const openMenu = () => {
    sidebar.classList.add("is-open");
    layout.classList.add("nav-open");
    document.body.classList.add("manual-menu-open");
    sidebar.setAttribute("aria-hidden", "false");
    updateToggleState(true);
    const state = readSidebarState();
    const tocLinks = Array.from(sidebar.querySelectorAll(".toc-list a[href]"));
    const currentHashLink = location.hash
      ? tocLinks.find(link => {
          const url = new URL(link.href, window.location.href);
          return url.pathname === window.location.pathname && url.hash === location.hash;
        })
      : null;
    const sameModule = !state.lastModule || state.lastModule === currentModule;
    const rememberedLink = currentHashLink
      || (sameModule && state.lastLinkHref ? tocLinks.find(link => new URL(link.href, window.location.href).href === state.lastLinkHref) : null)
      || (sameModule && state.lastSectionId ? tocLinks.find(link => {
          const url = new URL(link.href, window.location.href);
          return url.pathname === window.location.pathname && url.hash === "#" + state.lastSectionId;
        }) : null)
      || (sameModule && state.lastLinkText ? tocLinks.find(link => link.textContent.trim() === state.lastLinkText) : null);
    if (rememberedLink) setActiveLink(rememberedLink);
    const firstControl = searchInput.disabled ? sidebar.querySelector("a[href]") : searchInput;
    requestAnimationFrame(() => {
      if (typeof state.scrollTop === "number") sidebar.scrollTop = state.scrollTop;
      if (rememberedLink) {
        const sidebarRect = sidebar.getBoundingClientRect();
        const linkRect = rememberedLink.getBoundingClientRect();
        if (linkRect.top < sidebarRect.top) sidebar.scrollTop -= sidebarRect.top - linkRect.top;
        else if (linkRect.bottom > sidebarRect.bottom) sidebar.scrollTop += linkRect.bottom - sidebarRect.bottom;
      }
      if (firstControl) firstControl.focus({ preventScroll: true });
      saveSidebarState({ scrollTop: sidebar.scrollTop });
    });
  };
  sidebar.addEventListener("scroll", () => saveSidebarState(), { passive: true });
  toggle.addEventListener("click", () => {
    if (sidebar.classList.contains("is-open")) closeMenu(true);
    else openMenu();
  });
  toc.addEventListener("click", (event) => {
    const link = event.target.closest("a");
    if (!link) return;
    setActiveLink(link);
    closeMenu();
    const targetUrl = new URL(link.href, window.location.href);
    if (targetUrl.pathname === window.location.pathname && targetUrl.hash) {
      event.preventDefault();
      history.pushState(null, "", targetUrl.hash);
      navigateToHash(true);
      updateActiveLink();
    }
  });
  searchResults.addEventListener("click", event => {
    const link = event.target.closest("a[href]");
    if (!link) return;
    const targetUrl = new URL(link.href, window.location.href);
    const tocDestination = Array.from(toc.querySelectorAll(".toc-list a[href]"))
      .find(item => new URL(item.href, window.location.href).href === targetUrl.href);
    if (tocDestination) setActiveLink(tocDestination);
    else saveSidebarState({ lastLinkHref: targetUrl.href, lastLinkText: link.textContent.trim() });
    closeMenu();
    if (targetUrl.pathname === window.location.pathname && targetUrl.hash) {
      event.preventDefault();
      history.pushState(null, "", targetUrl.hash);
      navigateToHash(true);
      updateActiveLink();
    }
  });

  function focusElement(element) {
    if (!element) return;
    const canReceiveFocus = element.matches('a[href], button:not([disabled]), input:not([disabled]), select:not([disabled]), textarea:not([disabled]), [tabindex]');
    if (!canReceiveFocus) element.setAttribute("tabindex", "-1");
    try {
      element.focus({ preventScroll: true });
    } catch {
      element.focus();
    }
  }
  function navigateToHash(moveFocus = false) {
    if (!location.hash) return;
    const id = decodeURIComponent(location.hash.slice(1));
    const target = document.getElementById(id);
    if (!target) {
      if (moveFocus) toggle.focus();
      return;
    }
    let focusTarget = target;
    if (target.classList.contains("accordion")) {
      const ownPanel = target.nextElementSibling;
      if (ownPanel?.classList.contains("panel")) {
        target.classList.add("active");
        target.setAttribute("aria-expanded", "true");
        ownPanel.style.display = "block";
      }
    }
    let containingPanel = target.classList.contains("panel") ? target : target.closest(".panel");
    while (containingPanel) {
      const button = containingPanel.previousElementSibling;
      if (button?.classList.contains("accordion")) {
        button.classList.add("active");
        button.setAttribute("aria-expanded", "true");
        if (containingPanel.id) button.setAttribute("aria-controls", containingPanel.id);
        containingPanel.style.display = "block";
        if (target === containingPanel) focusTarget = button;
        window.dispatchEvent(new CustomEvent("manual:accordion-opened", { detail: { button } }));
      }
      containingPanel = containingPanel.parentElement?.closest(".panel") || null;
    }
    const scrollTarget = moveFocus ? focusTarget : target;
    requestAnimationFrame(() => {
      const behavior = window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth";
      scrollTarget.scrollIntoView({ behavior, block: "start" });
      if (moveFocus) focusElement(focusTarget);
    });
  }
  function setActiveLink(link) {
    toc.querySelectorAll('a[aria-current="location"]').forEach(active => active.removeAttribute("aria-current"));
    if (link) {
      link.setAttribute("aria-current", "location");
      const url = new URL(link.href, window.location.href);
      const moduleMatch = url.pathname.match(/modulo(\d+)\.html$/i);
      saveSidebarState({
        lastLinkHref: url.href,
        lastLinkText: link.textContent.trim(),
        lastModule: moduleMatch ? Number(moduleMatch[1]) : 0,
        lastSectionId: url.hash ? decodeURIComponent(url.hash.slice(1)) : ""
      });
    } else {
      saveSidebarState({ lastLinkHref: "", lastLinkText: "", lastModule: currentModule, lastSectionId: "" });
    }
  }
  function updateActiveLink() {
    if (!location.hash) {
      setActiveLink(null);
      return;
    }
    const targetId = decodeURIComponent(location.hash.slice(1));
    const active = Array.from(toc.querySelectorAll("a[href]")).find(link => {
      const url = new URL(link.href, window.location.href);
      return url.pathname === window.location.pathname && decodeURIComponent(url.hash.slice(1)) === targetId;
    });
    setActiveLink(active || null);
  }
  function initializeScrollTracking() {
    if (currentModule === 0) return;
    const targetLinks = new Map();
    toc.querySelectorAll("a[href]").forEach(link => {
      const url = new URL(link.href, window.location.href);
      if (url.pathname !== window.location.pathname || !url.hash) return;
      const targetId = decodeURIComponent(url.hash.slice(1));
      const target = document.getElementById(targetId);
      if (target && !targetLinks.has(target)) targetLinks.set(target, link);
    });
    const targets = Array.from(targetLinks.keys());
    if (!targets.length) return;

    const getActivationBand = () => {
      const offset = isMobileNav() ? 72 : 16;
      const bandHeight = Math.max(80, Math.round(window.innerHeight * 0.2));
      return { offset, bandHeight };
    };

    if (typeof IntersectionObserver === "function") {
      const visibleTargets = new Set();
      let scrollObserver;
      const createObserver = () => {
        if (scrollObserver) scrollObserver.disconnect();
        visibleTargets.clear();
        const { offset, bandHeight } = getActivationBand();
        const bottomInset = Math.max(0, window.innerHeight - offset - bandHeight);
        scrollObserver = new IntersectionObserver(entries => {
          entries.forEach(entry => {
            if (entry.isIntersecting) visibleTargets.add(entry.target);
            else visibleTargets.delete(entry.target);
          });
          const candidates = Array.from(visibleTargets).map(target => ({
            target,
            link: targetLinks.get(target),
            top: target.getBoundingClientRect().top
          })).filter(item => item.link)
            .sort((a, b) => Math.abs(a.top - offset) - Math.abs(b.top - offset));
          if (candidates.length) setActiveLink(candidates[0].link);
        }, {
          rootMargin: `-${offset}px 0px -${bottomInset}px 0px`,
          threshold: 0
        });
        targets.forEach(target => scrollObserver.observe(target));
      };
      createObserver();
      if (!toc.querySelector('a[aria-current="location"]')) {
        const firstRelevant = targets.find(target => target.getBoundingClientRect().bottom > getActivationBand().offset);
        if (firstRelevant) setActiveLink(targetLinks.get(firstRelevant));
      }
      window.addEventListener("resize", createObserver, { passive: true });
      return;
    }

    let framePending = false;
    const updateFromScroll = () => {
      if (framePending) return;
      framePending = true;
      requestAnimationFrame(() => {
        framePending = false;
        const { offset, bandHeight } = getActivationBand();
        const bandBottom = offset + bandHeight;
        const candidates = targets.map(target => ({
          target,
          link: targetLinks.get(target),
          rect: target.getBoundingClientRect()
        })).filter(item => item.link && item.rect.top <= bandBottom && item.rect.bottom > offset)
          .sort((a, b) => Math.abs(a.rect.top - offset) - Math.abs(b.rect.top - offset));
        if (candidates.length) setActiveLink(candidates[0].link);
        else if (!toc.querySelector('a[aria-current="location"]')) {
          const firstRelevant = targets.find(target => target.getBoundingClientRect().bottom > offset);
          if (firstRelevant) setActiveLink(targetLinks.get(firstRelevant));
        }
      });
    };
    window.addEventListener("scroll", updateFromScroll, { passive: true });
    window.addEventListener("resize", updateFromScroll, { passive: true });
    updateFromScroll();
  }
  layout.addEventListener("click", event => {
    if (layout.classList.contains("nav-open") && !sidebar.contains(event.target) && !toggle.contains(event.target)) {
      const clickedControl = event.target.closest('a[href], button:not([disabled]), input:not([disabled]), select:not([disabled]), textarea:not([disabled]), [tabindex]:not([tabindex="-1"])');
      closeMenu(!clickedControl);
      if (clickedControl) focusElement(clickedControl);
    }
  });
  document.addEventListener("keydown", event => {
    if (!sidebar.classList.contains("is-open")) return;
    if (event.key === "Escape") {
      if (document.activeElement === searchInput && searchInput.value) {
        event.preventDefault();
        searchInput.value = "";
        renderSearchResults();
        return;
      }
      event.preventDefault();
      closeMenu(true);
      return;
    }
    if (event.key === "Tab") {
      const focusable = Array.from(sidebar.querySelectorAll('input:not([disabled]), a[href], button:not([disabled]), select:not([disabled]), textarea:not([disabled]), [tabindex]:not([tabindex="-1"])'));
      if (!focusable.length) {
        event.preventDefault();
        toggle.focus();
        return;
      }
      const first = focusable[0];
      const last = focusable[focusable.length - 1];
      if (event.shiftKey && document.activeElement === first) {
        event.preventDefault();
        last.focus();
      } else if (!event.shiftKey && document.activeElement === last) {
        event.preventDefault();
        first.focus();
      }
    }
  });
  window.addEventListener("resize", () => {
    if (!isMobileNav()) {
      sidebar.classList.remove("is-open");
      layout.classList.remove("nav-open");
      document.body.classList.remove("manual-menu-open");
      sidebar.setAttribute("aria-hidden", "false");
      updateToggleState(false);
    } else if (!sidebar.classList.contains("is-open")) {
      sidebar.setAttribute("aria-hidden", "true");
      if (sidebar.contains(document.activeElement)) toggle.focus();
    }
  });
  if (currentModule === 0 && location.hash && document.getElementById(decodeURIComponent(location.hash.slice(1)))) {
    navigateToHash(true);
  }

  const searchIndex = [];
  const normalizeSearchText = value => (value || "")
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase()
    .replace(/\s+/g, " ")
    .trim();

  const addSearchRecord = (number, title, content, href) => {
    const cleanContent = (content || "").replace(/\s+/g, " ").trim();
    const cleanTitle = (title || "").replace(/\s+/g, " ").trim();
    const normalizedText = normalizeSearchText(cleanTitle + " " + cleanContent);
    if (!normalizedText) return;
    searchIndex.push({
      number,
      title: cleanTitle,
      content: cleanContent,
      normalizedTitle: normalizeSearchText(cleanTitle),
      normalizedText,
      href
    });
  };

  function renderSearchResults() {
    const query = normalizeSearchText(searchInput.value);
    searchResults.replaceChildren(searchStatus);
    if (!query) {
      searchResults.hidden = true;
      searchStatus.textContent = "";
      return;
    }
    searchResults.hidden = false;
    const terms = query.split(" ").filter(Boolean);
    const matches = searchIndex
      .filter(record => terms.every(term => record.normalizedText.includes(term)))
      .map(record => ({
        ...record,
        score: terms.reduce((score, term) => score + (record.normalizedTitle.includes(term) ? 4 : 0), 0)
      }))
      .sort((a, b) => b.score - a.score || a.number - b.number);

    if (!matches.length) {
      searchStatus.textContent = "No se encontraron resultados. Prueba con otras palabras.";
      return;
    }

    const visibleMatches = matches.slice(0, 8);
    searchStatus.textContent = matches.length > 8
      ? `Se muestran 8 de ${matches.length} resultados.`
      : `Resultados encontrados: ${matches.length}.`;
    const list = document.createElement("ul");
    visibleMatches.forEach(record => {
      const item = document.createElement("li");
      const link = document.createElement("a");
      link.href = record.href;
      link.textContent = `M${record.number} · ${record.title}`;
      const snippet = document.createElement("p");
      const matchPosition = normalizeSearchText(record.content).indexOf(terms[0]);
      const snippetStart = matchPosition > 45 ? matchPosition - 45 : 0;
      const snippetEnd = Math.min(record.content.length, snippetStart + 150);
      snippet.textContent = (snippetStart ? "…" : "") + record.content.slice(snippetStart, snippetEnd) + (snippetEnd < record.content.length ? "…" : "");
      item.append(link, snippet);
      list.appendChild(item);
    });
    searchResults.appendChild(list);
  }

  searchInput.addEventListener("input", renderSearchResults);

  const loadingNotice = document.createElement("p");
  loadingNotice.className = "toc-load-warning";
  loadingNotice.setAttribute("role", "status");
  loadingNotice.textContent = "Cargando índice de módulos...";
  toc.setAttribute("aria-busy", "true");
  toc.appendChild(loadingNotice);

  async function loadModule(number) {
    if (number === currentModule) return { number, document, error: null };
    const path = currentModule ? `modulo${number}.html` : `modulos/modulo${number}.html`;
    const controller = typeof AbortController === "function" ? new AbortController() : null;
    let timeoutId;
    try {
      const request = (async () => {
        const response = await fetch(path, controller ? { signal: controller.signal } : {});
        if (!response.ok) throw new Error("No disponible");
        return await response.text();
      })();
      const timeout = new Promise((resolve, reject) => {
        timeoutId = window.setTimeout(() => {
          if (controller) controller.abort();
          const error = new Error("Tiempo de espera agotado");
          error.name = "TimeoutError";
          reject(error);
        }, 10000);
      });
      const html = await Promise.race([request, timeout]);
      return { number, document: new DOMParser().parseFromString(html, "text/html"), error: null };
    } catch (error) {
      const reason = error && (error.name === "AbortError" || error.name === "TimeoutError")
        ? "tiempo de espera agotado"
        : "no disponible";
      return { number, document: null, error: reason };
    } finally {
      if (timeoutId !== undefined) window.clearTimeout(timeoutId);
    }
  }

  async function loadTOC() {
    const moduleFiles = Array.from({ length: 12 }, (_, index) => index + 1);
    const entries = new Map();
    moduleFiles.forEach(number => {
      const group = document.createElement("section");
      group.className = "toc-group";
      const title = document.createElement("a");
      title.className = "toc-module";
      title.href = currentModule ? `modulo${number}.html` : `modulos/modulo${number}.html`;
      title.textContent = `${number}. Módulo ${number}`;
      const list = document.createElement("ul");
      list.className = "toc-list";
      group.appendChild(title);
      group.appendChild(list);
      toc.appendChild(group);
      entries.set(number, { title, list });
    });

    const results = await Promise.all(moduleFiles.map(async number => {
      const result = await loadModule(number);
      const entry = entries.get(number);
      if (!result.document) {
        const item = document.createElement("li");
        item.className = "toc-load-warning";
        item.textContent = `Índice no disponible (${result.error}).`;
        entry.list.appendChild(item);
        return result;
      }
      const page = result.document;
      const heading = page.querySelector("header h1");
      const headingText = heading ? heading.textContent.trim() : `Módulo ${number}`;
      entry.title.textContent = /^\d+\.\s*/.test(headingText) ? headingText : `${number}. ${headingText}`;
      const modulePath = currentModule ? `modulo${number}.html` : `modulos/modulo${number}.html`;
      addSearchRecord(number, headingText, headingText, modulePath);
      page.querySelectorAll("main > section[id], main > .text-block[id]").forEach(block => {
        if (block.closest(".panel") || block.querySelector(".accordion")) return;
        const blockHeading = block.querySelector("h2, h3, h4");
        addSearchRecord(number, blockHeading ? blockHeading.textContent : headingText, block.textContent, `${modulePath}#${block.id}`);
      });
      const m3RootPanel = number === 3 ? page.querySelector("#m1_inspeccion_de_vehiculo") : null;
      const m3OuterButton = m3RootPanel && m3RootPanel.previousElementSibling?.classList.contains("accordion")
        ? m3RootPanel.previousElementSibling
        : null;
      page.querySelectorAll(".accordion").forEach((button, index) => {
        if (number === 3 && m3RootPanel && button === m3OuterButton) return;
        const id = `tema-m${number}-${index + 1}`;
        button.id = id;
        const panel = button.nextElementSibling;
        const label = button.textContent.trim().replace(/\s+/g, " ");
        addSearchRecord(number, label, panel && panel.classList.contains("panel") ? panel.textContent : "", `${modulePath}#${id}`);
        const item = document.createElement("li");
        const link = document.createElement("a");
        link.href = `${currentModule ? `modulo${number}.html` : `modulos/modulo${number}.html`}#${id}`;
        link.textContent = label;
        item.appendChild(link);
        if (number === 3 && panel?.classList.contains("panel")) {
          const nestedTopics = Array.from(panel.querySelectorAll("h2[id^='m3-'][data-toc-label], h3[id^='m3-'][data-toc-label], h4[id^='m3-'][data-toc-label]"));
          if (nestedTopics.length) {
            const sublist = document.createElement("ul");
            sublist.className = "toc-sublist";
            nestedTopics.forEach((topic, topicIndex) => {
              const subitem = document.createElement("li");
              const sublink = document.createElement("a");
              if (topic.classList.contains("accordion")) {
                const nestedPanel = topic.nextElementSibling;
                const nestedId = nestedPanel && nestedPanel.classList.contains("panel") && nestedPanel.id
                  ? nestedPanel.id
                  : topic.id;
                sublink.href = `${link.href.split("#")[0]}#${nestedId}`;
                sublink.textContent = topic.textContent.trim().replace(/\s+/g, " ");
                addSearchRecord(3, sublink.textContent, nestedPanel && nestedPanel.classList.contains("panel") ? nestedPanel.textContent : "", `${modulePath}#${nestedId}`);
              } else {
                sublink.href = `${link.href.split("#")[0]}#${topic.id}`;
                const topicLabel = topic.dataset.tocLabel || topic.textContent.trim().replace(/\s+/g, " ");
                sublink.textContent = topicLabel;
                addSearchRecord(3, topicLabel, topic.parentElement?.textContent || "", `${modulePath}#${topic.id}`);
              }
              subitem.appendChild(sublink);
              sublist.appendChild(subitem);
            });
            item.appendChild(sublist);
          }
        }
        entry.list.appendChild(item);
      });
      if (number === currentModule && location.hash) {
        navigateToHash(true);
        updateActiveLink();
      }
      return result;
    }));

    loadingNotice.remove();
    searchInput.disabled = false;
    toc.setAttribute("aria-busy", "false");
    initializeScrollTracking();
    const savedSidebarState = readSidebarState();
    if (typeof savedSidebarState.scrollTop === "number") sidebar.scrollTop = savedSidebarState.scrollTop;
    const unavailable = results.filter(result => !result.document).map(result => result.number);
    if (unavailable.length) {
      const notice = document.createElement("p");
      notice.className = "toc-load-warning";
      notice.setAttribute("role", "status");
      notice.textContent = `No se pudieron cargar los índices de los módulos: ${unavailable.join(", ")}. Puede abrir cada módulo directamente.`;
      toc.appendChild(notice);
    }
  }

  window.addEventListener("hashchange", () => { navigateToHash(true); updateActiveLink(); });
  window.addEventListener("popstate", () => { navigateToHash(true); updateActiveLink(); });
  loadTOC().catch(() => {
    loadingNotice.remove();
    toc.setAttribute("aria-busy", "false");
    const notice = document.createElement("p");
    notice.className = "toc-load-warning";
    notice.setAttribute("role", "status");
    notice.textContent = "No se pudo cargar el índice. Puede abrir los módulos desde la portada.";
    toc.appendChild(notice);
    searchInput.disabled = false;
    searchStatus.textContent = "La búsqueda no está disponible porque no se pudo cargar el índice.";
  });
});

/* Visor independiente del índice y de los paneles. */
(() => {
  function init() {
    const overlay = document.createElement("div");
    overlay.className = "manual-viewer";
    overlay.hidden = true;
    overlay.setAttribute("role", "dialog");
    overlay.setAttribute("aria-modal", "true");
    overlay.setAttribute("aria-label", "Visor de imagen");
    overlay.innerHTML = '<button type="button" class="manual-viewer-close" aria-label="Cerrar imagen">×</button><img alt=""><p></p>';
    document.body.append(overlay);
    const picture = overlay.querySelector("img");
    const close = overlay.querySelector("button");
    let previous = null, pushed = false, position = null, restoration = null;
    function hide() {
      overlay.hidden = true;
      picture.removeAttribute("src");
      document.body.classList.remove("manual-viewer-open");
      previous?.focus({preventScroll:true});
      if (position) {
        const {x,y} = position;
        const restore = () => window.scrollTo({left:x,top:y,behavior:'instant'});
        restore(); requestAnimationFrame(() => { restore(); requestAnimationFrame(restore); });
      }
    }
    function dismiss() {
      if (overlay.hidden) return;
      hide();
      if (pushed && history.state?.manualViewer) {
        pushed = false;
        history.back();
      } else {
        if (restoration) history.scrollRestoration = restoration;
        position = null; restoration = null;
      }
    }
    function open(img) {
      previous = img;
      position = {x:window.scrollX,y:window.scrollY};
      restoration = history.scrollRestoration;
      history.scrollRestoration = 'manual';
      picture.src = img.dataset.full || img.currentSrc || img.src;
      picture.alt = img.alt || "Imagen del manual";
      overlay.querySelector("p").textContent = img.closest("figure")?.querySelector("figcaption")?.textContent.trim() || img.alt || "";
      try { history.pushState({...history.state, manualViewer:true}, "", location.href); pushed = true; }
      catch (_) { pushed = false; }
      overlay.hidden = false;
      document.body.classList.add("manual-viewer-open");
      close.focus();
    }
    const eligible = img => img instanceof HTMLImageElement && !img.closest(".manual-viewer, a, button") && !img.matches(".portal-toc-icon");
    document.querySelectorAll("img").forEach(img => {
      if (!eligible(img)) return;
      img.classList.add("manual-zoomable");
      img.tabIndex = 0;
      img.setAttribute("role", "button");
      img.setAttribute("aria-label", "Ampliar imagen: " + (img.alt || "manual"));
      const retry = () => {
        if (img.dataset.manualRetried || !img.getAttribute("src")) return;
        img.dataset.manualRetried = "1";
        const url = new URL(img.src, location.href);
        if (url.origin !== location.origin) return;
        url.searchParams.set("_retry", Date.now().toString());
        img.src = url.href;
      };
      img.addEventListener("error", retry);
      if (img.complete && !img.naturalWidth) retry();
    });
    document.addEventListener("click", event => {
      if (!overlay.hidden) {
        if (overlay.contains(event.target)) dismiss();
        return;
      }
      if (eligible(event.target)) { event.preventDefault(); open(event.target); }
    });
    document.addEventListener("keydown", event => {
      if (!overlay.hidden && event.key === "Escape") { event.preventDefault(); dismiss(); }
      else if (overlay.hidden && eligible(event.target) && (event.key === "Enter" || event.key === " ")) {
        event.preventDefault(); open(event.target);
      }
    });
    window.addEventListener("popstate", event => {
      if (!position) return;
      event.stopImmediatePropagation();
      if (!overlay.hidden) hide();
      pushed = false;
      const saved = restoration;
      position = null; restoration = null;
      requestAnimationFrame(() => { if (saved) history.scrollRestoration = saved; });
    }, true);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
