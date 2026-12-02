document.addEventListener("DOMContentLoaded", () => {
  const parents = document.querySelectorAll(".panel, .text-block");
  parents.forEach(parent => {
    const children = Array.from(parent.children);
    let index = 0;
    while (index < children.length) {
      if (!children[index].classList.contains("img-container")) { index++; continue; }
      const group = [];
      while (index < children.length && children[index].classList.contains("img-container")) {
        group.push(children[index]);
        index++;
      }
      if (group.length === 1) {
        group[0].classList.add("figure-float", (parent.dataset.figureSide || "left") === "left" ? "figure-float-left" : "figure-float-right");
        parent.dataset.figureSide = parent.dataset.figureSide === "left" ? "right" : "left";
      } else {
        const sequence = document.createElement("div");
        sequence.className = "image-sequence";
        group[0].before(sequence);
        group.forEach(figure => {
          figure.classList.add("figure-sequence-item");
          sequence.appendChild(figure);
        });
      }
    }
  });
});
