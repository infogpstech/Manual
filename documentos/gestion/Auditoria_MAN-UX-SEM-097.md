# Auditoría MAN-UX-SEM-097 — section sin encabezado M10/M11

Fecha: 2026-12-04  
HEAD auditado: `dcd7160ad31a65f690329265f5bd1b1035d3b57e`  
Archivos: `modulos/modulo10.html`, `modulos/modulo11.html`

## Hallazgos
Nu HTML Checker run `47433424179` reporta «Section lacks heading» en M10 línea 28 y M11 línea 22.
- M10: `section.text-block` contiene un párrafo introductorio y agrupa acordeones de fabricantes 10.1–10.4. No hay encabezado propio para el elemento; los títulos temáticos ya están en los botones de acordeón.
- M11: `section.text-block` agrupa dos párrafos introductorios sobre el ST-907, sin encabezado interno. El título del módulo está en el `h1` del header.
En ambos casos son contenedores genéricos de agrupación, no secciones independientes con un título propio. Añadir headings inventaría jerarquía y repetiría títulos existentes. Cambiar las etiquetas de agrupación a `div` mantiene la clase CSS y el contenido sin atribuir semántica de sección.

## Alcance
En cada módulo, cambiar solo la etiqueta de apertura `section` por `div` y su cierre `/section` por `/div` en el contenedor introductorio identificado. Preservar clase, atributos restantes, texto y orden.

## Respaldos
- M10: blob `b8ab67a707390d746a98ff8184701ea6b9f08b11`.
- M11: blob `fd7af99cff8a2b56e9e419f5ad950e29017169e9`.

## Criterios
- Diff de dos etiquetas por archivo, sin cambio de texto.
- Los dos warnings desaparecen en Nu.
- No se crean headings ni warnings nuevos.
- CSS, JS y contenido técnico permanecen intactos.
