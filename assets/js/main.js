document.addEventListener("DOMContentLoaded", () => {
  const accordions = Array.from(document.querySelectorAll(".accordion"));
  let activeAccordion = null;
  let lastScrollY = window.scrollY;
  let scrollIntentAt = Number.NEGATIVE_INFINITY;
  let touchStartY = null;
  let scrollCheckPending = false;

  const getPanel = (button) => {
    const panel = button?.nextElementSibling;
    return panel?.classList.contains("panel") ? panel : null;
  };

  const setAccordionOpen = (button, open) => {
    const panel = getPanel(button);
    if (!panel) return false;

    button.classList.toggle("active", open);
    button.setAttribute("aria-expanded", String(open));
    if (panel.id) button.setAttribute("aria-controls", panel.id);
    panel.style.display = open ? "block" : "none";
    return true;
  };

  const accordionForTarget = (target) => {
    if (!(target instanceof Element)) return null;
    if (target.classList.contains("accordion")) return target;

    const panel = target.classList.contains("panel")
      ? target
      : target.closest(".panel");
    const button = panel?.previousElementSibling;
    return button?.classList.contains("accordion") ? button : null;
  };

  const activateFromHash = () => {
    const rawId = window.location.hash.slice(1);
    if (!rawId) {
      activeAccordion = null;
      scrollIntentAt = Number.NEGATIVE_INFINITY;
      return;
    }

    let id = rawId;
    try {
      id = decodeURIComponent(rawId);
    } catch {
      // Keep the original fragment if it is not valid URI encoding.
    }
    activeAccordion = accordionForTarget(document.getElementById(id));
    scrollIntentAt = Number.NEGATIVE_INFINITY;
  };

  const findNextAccordion = (button) => {
    const scope = button.closest(".panel");
    const index = accordions.indexOf(button);
    if (index < 0) return null;

    return accordions
      .slice(index + 1)
      .find((candidate) =>
        candidate.closest(".panel") === scope && getPanel(candidate)
      ) || null;
  };

  const markScrollIntent = () => {
    scrollIntentAt = performance.now();
  };

  accordions.forEach((button) => {
    const panel = getPanel(button);
    if (!panel) return;

    button.setAttribute(
      "aria-expanded",
      button.classList.contains("active") ? "true" : "false"
    );
    if (panel.id) button.setAttribute("aria-controls", panel.id);

    button.addEventListener("click", () => {
      const open = !button.classList.contains("active");
      setAccordionOpen(button, open);
      activeAccordion = open ? button : (activeAccordion === button ? null : activeAccordion);
      scrollIntentAt = Number.NEGATIVE_INFINITY;
    });
  });

  document.addEventListener("click", (event) => {
    if (!(event.target instanceof Element)) return;
    const link = event.target.closest("a[href]");
    if (!link) return;

    let url;
    try {
      url = new URL(link.href, window.location.href);
    } catch {
      return;
    }

    if (
      url.origin !== window.location.origin ||
      url.pathname !== window.location.pathname ||
      !url.hash
    ) return;

    let id = url.hash.slice(1);
    try {
      id = decodeURIComponent(id);
    } catch {
      // Keep the original fragment if it is not valid URI encoding.
    }
    activeAccordion = accordionForTarget(document.getElementById(id));
    scrollIntentAt = Number.NEGATIVE_INFINITY;
  });

  window.addEventListener("hashchange", activateFromHash);
  window.addEventListener("popstate", activateFromHash);
  window.addEventListener("manual:accordion-opened", (event) => {
    const button = event.detail?.button;
    if (button?.classList.contains("accordion")) {
      activeAccordion = button;
      scrollIntentAt = Number.NEGATIVE_INFINITY;
    }
  });

  window.addEventListener("wheel", (event) => {
    if (event.deltaY > 0) markScrollIntent();
  }, { passive: true });

  document.addEventListener("touchstart", (event) => {
    touchStartY = event.touches[0]?.clientY ?? null;
  }, { passive: true });

  document.addEventListener("touchmove", (event) => {
    const currentY = event.touches[0]?.clientY;
    if (touchStartY !== null && currentY !== undefined && currentY < touchStartY) {
      markScrollIntent();
    }
    touchStartY = currentY ?? touchStartY;
  }, { passive: true });

  document.addEventListener("touchend", () => {
    touchStartY = null;
  }, { passive: true });

  document.addEventListener("keydown", (event) => {
    if (event.altKey || event.ctrlKey || event.metaKey) return;
    const target = event.target instanceof Element ? event.target : null;
    if (target?.closest("input, textarea, select, [contenteditable='true']")) return;

    const isPageScrollKey =
      event.key === "PageDown" ||
      event.key === "End" ||
      (event.key === "ArrowDown" && !target?.closest("button, a")) ||
      (event.key === " " && !target?.closest("button, a"));

    if (isPageScrollKey) markScrollIntent();
  });

  window.addEventListener("scroll", () => {
    const currentY = window.scrollY;
    const scrollingDown = currentY > lastScrollY;
    lastScrollY = currentY;
    if (!scrollingDown || scrollCheckPending) return;

    scrollCheckPending = true;
    window.requestAnimationFrame(() => {
      scrollCheckPending = false;
      if (!activeAccordion?.classList.contains("active")) return;
      if (performance.now() - scrollIntentAt > 1200) return;

      const panel = getPanel(activeAccordion);
      const nextButton = findNextAccordion(activeAccordion);
      if (!panel || panel.style.display === "none" || !nextButton) return;

      const panelBottom = panel.getBoundingClientRect().bottom;
      const nextRect = nextButton.getBoundingClientRect();
      const threshold = window.innerHeight -
        Math.min(160, Math.max(80, window.innerHeight * 0.15));
      const nextHeaderNear =
        nextRect.bottom > 0 && nextRect.top < window.innerHeight + 80;

      if (panelBottom <= threshold && nextHeaderNear) {
        setAccordionOpen(nextButton, true);
        activeAccordion = nextButton;
        scrollIntentAt = Number.NEGATIVE_INFINITY;
      }
    });
  }, { passive: true });

  activateFromHash();
  window.requestAnimationFrame(activateFromHash);
});

function openSection(id) {
  const panel = document.getElementById(id);
  if (!panel) return;

  panel.style.display = "block";
  const accordion = panel.previousElementSibling;
  if (accordion && accordion.classList.contains("accordion")) {
    accordion.classList.add("active");
    accordion.setAttribute("aria-expanded", "true");
    if (panel.id) accordion.setAttribute("aria-controls", panel.id);
    window.dispatchEvent(new CustomEvent("manual:accordion-opened", {
      detail: { button: accordion }
    }));
  }

  const behavior = window.matchMedia("(prefers-reduced-motion: reduce)").matches
    ? "auto"
    : "smooth";
  panel.scrollIntoView({ behavior, block: "start" });
}
