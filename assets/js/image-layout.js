document.addEventListener("DOMContentLoaded", () => {
  const parents = Array.from(document.querySelectorAll(".text-block, .panel"));
  const processed = new WeakSet();

  const isLargeGraphic = figure => {
    const image = figure.querySelector("img");
    const source = image?.getAttribute("src") || "";
    const alt = image?.getAttribute("alt") || "";
    return figure.matches(
      ".img-area-aseguramiento, .img-procedimiento-recepcion, " +
      ".img-protocolo-inspeccion-visual, .img-identificacion-vehiculo, " +
      ".img-formulario-orden, .img-formato-orden-trabajo, .img-paso-inspeccion"
    ) || /infograf|orden[-_ ]?(de[-_ ]?)?(trabajo|instalaci[oó]n)|formulario[-_ ]?orden/i.test(source + " " + alt);
  };

  const imageReady = image => new Promise(resolve => {
    if (!image) return resolve(false);
    const finish = () => resolve(image.naturalWidth > 0 && image.naturalHeight > 0);
    if (image.complete) return finish();
    image.addEventListener("load", finish, { once: true });
    image.addEventListener("error", () => resolve(false), { once: true });
  });

  const availableWidth = parent => {
    const style = getComputedStyle(parent);
    return Math.max(1, parent.clientWidth -
      parseFloat(style.paddingLeft || 0) - parseFloat(style.paddingRight || 0));
  };

  const sizeFigure = (figure, width, grouped) => {
    const image = figure.querySelector("img");
    if (!image?.naturalWidth || !image?.naturalHeight) return;
    const largeGraphic = isLargeGraphic(figure);
    const maxHeight = largeGraphic ? Math.max(1, window.innerHeight * 0.9) : 260;
    const scale = Math.min(maxHeight / image.naturalHeight, 1);
    const naturalDisplayWidth = image.naturalWidth * scale;
    const ratio = naturalDisplayWidth / width;
    let imageWidth;
    let slotWidth;

    figure.classList.remove("figure-layout-large", "figure-layout-medium", "figure-layout-small");
    if (ratio > 0.65) {
      figure.classList.add("figure-layout-large");
      imageWidth = width * 0.8;
      slotWidth = width;
    } else if (ratio > 0.5) {
      figure.classList.add("figure-layout-medium");
      imageWidth = width * 0.5;
      slotWidth = imageWidth;
    } else {
      figure.classList.add("figure-layout-small");
      imageWidth = Math.min(naturalDisplayWidth, width * 0.5);
      slotWidth = imageWidth;
    }

    figure.style.width = figure.classList.contains("figure-layout-large") ? `${width}px` : grouped ? `${slotWidth}px` : `${imageWidth}px`;
    figure.style.maxWidth = "100%";
    figure.style.flex = grouped ? `0 1 ${slotWidth}px` : "none";
    figure.style.marginInline = "auto";
    image.style.width = `${imageWidth}px`;
    image.style.maxWidth = "100%";
    image.style.height = "auto";
    image.style.maxHeight = `${maxHeight}px`;
    image.style.objectFit = "contain";
  };

  const makeSequence = (parent, group) => {
    const isM7SourceSequence = group.every(figure => figure.classList.contains("m7-source-figure"));
    if (isM7SourceSequence) {
      group.forEach(figure => {
        figure.classList.remove("figure-float", "figure-float-left", "figure-float-right",
          "figure-block-horizontal", "figure-block-unknown", "figure-sequence-item");
        figure.classList.add("figure-block-context");
        figure.dataset.imageLayoutProcessed = "true";
      });
      return null;
    }

    const sequence = document.createElement("div");
    sequence.className = "image-sequence image-layout-responsive";
    sequence.setAttribute("role", "group");
    const panel = parent.closest(".panel");
    const accordion = panel?.previousElementSibling?.classList.contains("accordion")
      ? panel.previousElementSibling : null;
    let previous = group[0].previousElementSibling;
    let precedingHeading = null;
    while (previous) {
      if (/^H[1-4]$/.test(previous.tagName)) {
        precedingHeading = previous;
        break;
      }
      previous = previous.previousElementSibling;
    }
    const sectionHeading = parent.closest("section")?.querySelector("h2, h3, h4");
    const moduleHeading = document.querySelector("header h1");
    const contextTitle = (accordion?.textContent || precedingHeading?.textContent ||
      sectionHeading?.textContent || moduleHeading?.textContent || "Contenido del módulo")
      .replace(/\s+/g, " ").trim();
    sequence.setAttribute("aria-label", `Imágenes relacionadas: ${contextTitle}`);
    group[0].before(sequence);
    group.forEach(figure => {
      figure.classList.remove("figure-float", "figure-float-left", "figure-float-right",
        "figure-block-horizontal", "figure-block-unknown");
      figure.classList.add("figure-sequence-item");
      figure.dataset.imageLayoutProcessed = "true";
      sequence.appendChild(figure);
    });
    return sequence;
  };

  const applyLayout = async (parent, figures, sequence) => {
    const width = availableWidth(parent);
    if (!width) return;
    await Promise.all(figures.map(figure => imageReady(figure.querySelector("img"))));
    figures.forEach(figure => sizeFigure(figure, width, Boolean(sequence)));
    if (sequence) {
      const hasLargeFigure = figures.some(figure => figure.classList.contains("figure-layout-large"));
      sequence.style.width = hasLargeFigure ? "100%" : "95%";
      sequence.style.maxWidth = hasLargeFigure ? "100%" : "95%";
      sequence.style.marginInline = "auto";
    }
  };

  parents.forEach(parent => {
    const children = Array.from(parent.children);
    let index = 0;
    while (index < children.length) {
      const figure = children[index];
      if (!figure.classList.contains("img-container") ||
          figure.dataset.imageLayout === "static" || processed.has(figure)) {
        index++;
        continue;
      }
      const group = [];
      while (index < children.length &&
          children[index].classList.contains("img-container") &&
          children[index].dataset.imageLayout !== "static" &&
          !processed.has(children[index])) {
        group.push(children[index]);
        processed.add(children[index]);
        index++;
      }
      const sequence = group.length > 1 ? makeSequence(parent, group) : null;
      applyLayout(parent, group, sequence);
    }
  });

  if ("ResizeObserver" in window) {
    const observer = new ResizeObserver(entries => {
      entries.forEach(entry => {
        const parent = entry.target;
        const figures = Array.from(parent.querySelectorAll(
          ":scope > .img-container, :scope > .image-sequence > .img-container"
        )).filter(figure => figure.dataset.imageLayout !== "static");
        const sequences = new Set(figures.map(figure => figure.parentElement)
          .filter(element => element.classList.contains("image-sequence")));
        figures.forEach(figure => {
          const grouped = sequences.has(figure.parentElement);
          sizeFigure(figure, availableWidth(parent), grouped);
        });
        sequences.forEach(sequence => {
          const hasLargeFigure = Array.from(sequence.children)
            .some(figure => figure.classList.contains("figure-layout-large"));
          sequence.style.width = hasLargeFigure ? "100%" : "95%";
          sequence.style.maxWidth = hasLargeFigure ? "100%" : "95%";
        });
      });
    });
    parents.forEach(parent => observer.observe(parent));
  } else {
    window.addEventListener("resize", () => {
      parents.forEach(parent => {
        const width = availableWidth(parent);
        parent.querySelectorAll(":scope > .img-container, :scope > .image-sequence > .img-container")
          .forEach(figure => sizeFigure(figure, width,
            figure.parentElement.classList.contains("image-sequence")));
      });
    }, { passive: true });
  }
});
