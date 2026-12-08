document.addEventListener("DOMContentLoaded", () => {
  const parents = document.querySelectorAll(".text-block, .panel");

  const readImageRatio = image => new Promise(resolve => {
    const read = () => {
      if (image.naturalWidth > 0 && image.naturalHeight > 0) {
        resolve(image.naturalWidth / image.naturalHeight);
      } else {
        resolve(null);
      }
    };

    if (image.complete) {
      read();
      return;
    }

    image.addEventListener("load", read, { once: true });
    image.addEventListener("error", () => resolve(null), { once: true });
  });

  let sequenceNumber = 0;

  parents.forEach(async parent => {
    const children = Array.from(parent.children);
    let index = 0;

    while (index < children.length) {
      if (!children[index].classList.contains("img-container") ||
          children[index].dataset.imageLayout === "static") {
        index++;
        continue;
      }

      const group = [];
      while (index < children.length &&
          children[index].classList.contains("img-container") &&
          children[index].dataset.imageLayout !== "static") {
        group.push(children[index]);
        index++;
      }

      if (group.length > 1) {
        const isM7SourceSequence = group.every(figure => figure.classList.contains("m7-source-figure"));
        if (isM7SourceSequence) {
          group.forEach(figure => {
            figure.classList.remove("figure-float", "figure-float-left", "figure-float-right", "figure-block-horizontal", "figure-block-unknown", "figure-sequence-item");
            figure.classList.add("figure-block-context");
            figure.dataset.imageLayoutProcessed = "true";
          });
          continue;
        }

        const sequence = document.createElement("div");
        sequence.className = "image-sequence";
        sequence.setAttribute("role", "region");
        const panel = parent.closest(".panel");
        const accordion = panel?.previousElementSibling?.classList.contains("accordion")
          ? panel.previousElementSibling
          : null;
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
          .replace(/\s+/g, " ")
          .trim();
        sequenceNumber += 1;
        sequence.setAttribute("aria-label", `Imágenes relacionadas: ${contextTitle} (grupo ${sequenceNumber})`);
        sequence.tabIndex = 0;
        group[0].before(sequence);
        group.forEach(figure => {
          figure.classList.remove("figure-float", "figure-float-left", "figure-float-right", "figure-block-horizontal", "figure-block-unknown");
          figure.classList.add("figure-sequence-item");
          figure.dataset.imageLayoutProcessed = "true";
          sequence.appendChild(figure);
        });
        const hint = document.createElement("p");
        hint.className = "image-sequence-hint";
        hint.textContent = "Desliza horizontalmente para ver las demás imágenes.";
        sequence.after(hint);
        sequence.dataset.imageLayoutProcessed = "true";
        continue;
      }

      const figure = group[0];
      if (figure.dataset.imageLayoutProcessed === "true") continue;

      const image = figure.querySelector("img");
      const ratio = image ? await readImageRatio(image) : null;
      figure.classList.remove("figure-float", "figure-float-left", "figure-float-right", "figure-block-horizontal", "figure-block-unknown");

      const previous = figure.previousElementSibling;
      const next = figure.nextElementSibling;
      const paragraphContext = previous && next &&
        previous.tagName === "P" && next.tagName === "P";
      const hasAdjacentCaption = [previous, next].some(sibling =>
        sibling && sibling.tagName === "P" && sibling.querySelector("em")
      );

      if (ratio !== null && ratio < 1.25 && paragraphContext && !hasAdjacentCaption) {
        const side = parent.dataset.figureSide || "left";
        figure.classList.add("figure-float", side === "left" ? "figure-float-left" : "figure-float-right");
        parent.dataset.figureSide = side === "left" ? "right" : "left";
      } else if (ratio !== null && ratio >= 1.25) {
        figure.classList.add("figure-block-horizontal");
      } else if (ratio === null) {
        figure.classList.add("figure-block-unknown");
      } else {
        figure.classList.add("figure-block-context");
      }

      figure.dataset.imageLayoutProcessed = "true";
    }
  });
});
