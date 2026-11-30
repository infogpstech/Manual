document.addEventListener("DOMContentLoaded", async () => {
  const sidebar = document.getElementById("manual-sidebar");
  const toc = document.getElementById("manual-toc");
  const toggle = document.getElementById("manual-nav-toggle");
  const layout = document.querySelector(".manual-layout");
  const currentMatch = window.location.pathname.match(/modulo(\d+)\.html$/i);
  const currentModule = currentMatch ? Number(currentMatch[1]) : 0;
  if (!sidebar || !toc || !toggle || !layout) return;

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
  const closeMenu = () => {
    sidebar.classList.remove("is-open");
    layout.classList.remove("nav-open");
    updateToggleState(false);
  };
  toggle.addEventListener("click", () => {
    const open = sidebar.classList.toggle("is-open");
    layout.classList.toggle("nav-open", open);
    updateToggleState(open);
  });
  toc.addEventListener("click", (event) => {
    const link = event.target.closest("a");
    if (!link) return;
    closeMenu();
    const targetUrl = new URL(link.href, window.location.href);
    if (targetUrl.pathname === window.location.pathname && targetUrl.hash) {
      event.preventDefault();
      history.pushState(null, "", targetUrl.hash);
      navigateToHash();
      updateActiveLink();
    }
  });
  function navigateToHash() {
    if (!location.hash) return;
    const id = decodeURIComponent(location.hash.slice(1));
    const target = document.getElementById(id);
    if (!target) return;
    if (target.classList.contains("panel")) {
      const button = target.previousElementSibling;
      if (button && button.classList.contains("accordion")) {
        button.classList.add("active");
        button.setAttribute("aria-expanded", "true");
        target.style.display = "block";
      }
    } else if (target.classList.contains("accordion")) {
      const panel = target.nextElementSibling;
      if (panel && panel.classList.contains("panel")) {
        target.classList.add("active");
        target.setAttribute("aria-expanded", "true");
        panel.style.display = "block";
      }
    }
    requestAnimationFrame(() => target.scrollIntoView({ behavior: "smooth", block: "start" }));
  }
  function updateActiveLink() {
    toc.querySelectorAll("a[aria-current]").forEach(link => link.removeAttribute("aria-current"));
    if (!location.hash) return;
    const active = toc.querySelector(`a[href$="#${CSS.escape(decodeURIComponent(location.hash.slice(1)))}"]`);
    if (active) active.setAttribute("aria-current", "location");
  }
  layout.addEventListener("click", event => {
    if (layout.classList.contains("nav-open") && !sidebar.contains(event.target) && event.target !== toggle) closeMenu();
  });
  document.addEventListener("keydown", event => { if (event.key === "Escape") closeMenu(); });
  window.addEventListener("hashchange", () => { navigateToHash(); updateActiveLink(); });
  window.addEventListener("popstate", () => { navigateToHash(); updateActiveLink(); });
  if (location.hash) { navigateToHash(); updateActiveLink(); }
});
