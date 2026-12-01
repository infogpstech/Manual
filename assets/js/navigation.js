document.addEventListener("DOMContentLoaded", async () => {
  const sidebar = document.getElementById("manual-sidebar");
  const toc = document.getElementById("manual-toc");
  const toggle = document.getElementById("manual-nav-toggle");
  const layout = document.querySelector(".manual-layout");
  const currentMatch = window.location.pathname.match(/modulo(\d+)\.html$/i);
  const currentModule = currentMatch ? Number(currentMatch[1]) : 0;
  if (!sidebar || !toc || !toggle || !layout) return;

  const isMobileNav = () => window.matchMedia("(max-width: 850px)").matches;
  sidebar.setAttribute("aria-hidden", isMobileNav() ? "true" : "false");

  const moduleFiles = Array.from({ length: 10 }, (_, index) => index + 1);
  const pages = await Promise.all(moduleFiles.map(async (number) => {
    if (number === currentModule) return { number, document };
    const path = currentModule ? `modulo${number}.html` : `modulos/modulo${number}.html`;
    try {
      const response = await fetch(path);
      if (!response.ok) throw new Error("No disponible");
      return { number, document: new DOMParser().parseFromString(await response.text(), "text/html") };
    } catch {
      return { number, document: null };
    }
  }));

  const unavailable = pages.filter(page => !page.document).map(page => page.number);
  if (unavailable.length) {
    const notice = document.createElement("p");
    notice.className = "toc-load-warning";
    notice.setAttribute("role", "status");
    notice.textContent = `No se pudieron cargar los módulos: ${unavailable.join(", ")}. Compruebe la conexión e inténtelo de nuevo.`;
    toc.appendChild(notice);
  }

  pages.forEach(({ number, document: page }) => {
    if (!page) return;
    const heading = page.querySelector("header h1");
    const group = document.createElement("section");
    group.className = "toc-group";
    const title = document.createElement("a");
    title.className = "toc-module";
    title.href = currentModule ? `modulo${number}.html` : `modulos/modulo${number}.html`;
    title.textContent = `${number}. ${heading ? heading.textContent.trim() : `Módulo ${number}`}`;
    group.appendChild(title);
    const list = document.createElement("ul");
    list.className = "toc-list";
    page.querySelectorAll(".accordion").forEach((button, index) => {
      const id = `tema-m${number}-${index + 1}`;
      button.id = id;
      const item = document.createElement("li");
      const link = document.createElement("a");
      link.href = `${currentModule ? `modulo${number}.html` : `modulos/modulo${number}.html`}#${id}`;
      link.textContent = button.textContent.trim().replace(/\s+/g, " ");
      item.appendChild(link);
      if (number === 3) {
        const subheadings = page.querySelectorAll(".panel h3[id][data-toc-label], .panel h4[id][data-toc-label]");
        if (subheadings.length) {
          const sublist = document.createElement("ul");
          sublist.className = "toc-sublist";
          subheadings.forEach(heading => {
            const subitem = document.createElement("li");
            const sublink = document.createElement("a");
            sublink.href = `${link.href.split("#")[0]}#${heading.id}`;
            sublink.textContent = heading.dataset.tocLabel;
            subitem.appendChild(sublink);
            sublist.appendChild(subitem);
          });
          item.appendChild(sublist);
        }
      }
      list.appendChild(item);
    });
    group.appendChild(list);
    toc.appendChild(group);
  });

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
    const firstLink = sidebar.querySelector("a");
    if (firstLink) firstLink.focus();
  };
  toggle.addEventListener("click", () => {
    if (sidebar.classList.contains("is-open")) closeMenu(true);
    else openMenu();
  });
  toc.addEventListener("click", (event) => {
    const link = event.target.closest("a");
    if (!link) return;
    closeMenu();
    const targetUrl = new URL(link.href, window.location.href);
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
    const containingPanel = target.classList.contains("panel") ? target : target.closest(".panel");
    if (containingPanel) {
      const button = containingPanel.previousElementSibling;
      if (button && button.classList.contains("accordion")) {
        button.classList.add("active");
        button.setAttribute("aria-expanded", "true");
        containingPanel.style.display = "block";
        if (target === containingPanel) focusTarget = button;
      }
    } else if (target.classList.contains("accordion")) {
      const panel = target.nextElementSibling;
      if (panel && panel.classList.contains("panel")) {
        target.classList.add("active");
        target.setAttribute("aria-expanded", "true");
        panel.style.display = "block";
      }
    }
    const scrollTarget = moveFocus ? focusTarget : target;
    requestAnimationFrame(() => {
      const behavior = window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth";
      scrollTarget.scrollIntoView({ behavior, block: "start" });
      if (moveFocus) focusElement(focusTarget);
    });
  }
  function updateActiveLink() {
    toc.querySelectorAll("a[aria-current]").forEach(link => link.removeAttribute("aria-current"));
    if (!location.hash) return;
    const active = toc.querySelector(`a[href$="#${CSS.escape(decodeURIComponent(location.hash.slice(1)))}"]`);
    if (active) active.setAttribute("aria-current", "location");
  }
  layout.addEventListener("click", event => {
    if (layout.classList.contains("nav-open") && !sidebar.contains(event.target) && !toggle.contains(event.target)) {
      const clickedControl = event.target.closest('a[href], button:not([disabled]), input:not([disabled]), select:not([disabled]), textarea:not([disabled]), [tabindex]:not([tabindex="-1"])');
      const focusWasInsideSidebar = sidebar.contains(document.activeElement);
      closeMenu();
      if (clickedControl) focusElement(clickedControl);
      else if (focusWasInsideSidebar) toggle.focus();
    }
  });
  document.addEventListener("keydown", event => {
    if (!sidebar.classList.contains("is-open")) return;
    if (event.key === "Escape") {
      event.preventDefault();
      closeMenu(true);
      return;
    }
    if (event.key === "Tab") {
      const focusable = Array.from(sidebar.querySelectorAll('a[href], button:not([disabled]), [tabindex]:not([tabindex="-1"])'));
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
  window.addEventListener("hashchange", () => { navigateToHash(true); updateActiveLink(); });
  window.addEventListener("popstate", () => { navigateToHash(true); updateActiveLink(); });
  if (location.hash) { navigateToHash(true); updateActiveLink(); }
});
