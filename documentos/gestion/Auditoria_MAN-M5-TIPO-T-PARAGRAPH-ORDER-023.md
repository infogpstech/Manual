# Auditoría — MAN-M5-TIPO-T-PARAGRAPH-ORDER-023

- Fecha: 2026-12-16.
- Rama: `redesign/manual-ux-2026-11-30`; `main` permanece fuera del alcance.
- Requerimiento: mantener los dos primeros párrafos y la imagen `m5_empalme_tipoT_1.png` en su ubicación actual; reorganizar únicamente desde el tercer párrafo.
- Disposición solicitada:
  1. Mantener imagen 1 en la columna izquierda y párrafos 1 y 2 en la derecha.
  2. Colocar `m5_empalme_tipoT_2.png` al final del segundo párrafo, debajo de este y en la misma columna derecha (a la derecha de imagen 1).
  3. Párrafo 3 a la izquierda e imagen `m5_empalme_tipoT_derivacion.png` a la derecha, en 50/50.
  4. Párrafo 4 a la izquierda e imagen `m5_empalme_tipoT_derivacion_panico.png` a la derecha, en 50/50.
- Archivos verificados en el árbol Git:
  - `assets/images/m5_empalme_tipoT_1.png` — blob `b7c7891957e3d38ef413c73f496910789ccfd6b3`.
  - `assets/images/m5_empalme_tipoT_2.png` — blob `a56d6379b14c71ec8d214aee243c1d0b5d6fa776`.
  - `assets/images/m5_empalme_tipoT_derivacion.png` — blob `a17942bed3179429767c9dc46dacca049cf2d418`.
  - `assets/images/m5_empalme_tipoT_derivacion_panico.png` — blob `0e4e680851248f71d8a3cd5934cf2a781733e5de`.
- Hallazgo HTML: §5.3.2 contiene una única composición con la imagen 1 y los cuatro párrafos en una sola columna. Las cuatro imágenes solicitadas están disponibles en el repositorio.
- Impacto y dependencias: solo se modificarán el bloque HTML de §5.3.2 y las reglas CSS específicas `.m5-type-t-*`; no se modificarán los textos ni estilos globales.
- Riesgo controlado: preservar literalmente los párrafos 1 y 2, mantener el primer figure en su posición y limitar la nueva disposición a los párrafos 3 y 4 y sus figuras.
- Validación prevista: textos de los cuatro párrafos idénticos; figura 1 conserva su ubicación relativa; imágenes 2, derivación y derivación_pánico en sus posiciones; cada composición en columnas 50/50; HTML/CSS balanceados; CSS previo idéntico al respaldo.
- QA visual real en navegador: pendiente.
- Respaldo previo obligatorio: HTML y CSS completos, guardados antes de modificar.
