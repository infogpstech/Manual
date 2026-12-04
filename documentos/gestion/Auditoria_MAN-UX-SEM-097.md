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


## Revalidación y respaldo antes de implementación (2026-12-04)
- HEAD actual: `79d8df177914e301dce1c0906bfe507494276831`; M10 mantiene blob `b8ab67a707390d746a98ff8184701ea6b9f08b11` (una sección); M11 incorpora ya la corrección MAN-UX-HTML-096 y contiene una sección introductoria.
- Respaldo exacto actualizado de M11 previo a la sustitución semántica: `300bc8921f66a7a0ceb6c0bb32c954e1bd7780c0`.
- El alcance sigue limitado a cambiar el wrapper introductorio section/text-block por div/text-block en cada módulo; se conserva texto y contenido interno.


## Implementación aplicada (2026-12-04)
- M10 y M11: cada wrapper introductorio cambia `section.text-block` a `div.text-block`, incluido su cierre. Texto y nodos hijos sin cambios.
- Respaldos exactos: M10 `b8ab67a707390d746a98ff8184701ea6b9f08b11`; M11 `300bc8921f66a7a0ceb6c0bb32c954e1bd7780c0`.
- QA Nu y Chromium pendiente.


## Cierre verificado (2026-12-04)
- Nu HTML Checker run 47434486639: desaparecen los dos warnings section sin encabezado en M10/M11; 0 errores/0 warnings globales.
- M10/M11 cambian solo los wrappers introductorios section.text-block a div.text-block; se conserva clase, texto y todos los descendientes. Sin headings inventados.
- QA Chromium run 47434486806: navegación 200/200 PASS, responsive 84/84 PASS/0 incidencias, axe 26 escaneos/0 violaciones/0 fatales. Pages run 47434485175 SUCCESS.
- MAN-UX-SEM-097 COMPLETADA.
