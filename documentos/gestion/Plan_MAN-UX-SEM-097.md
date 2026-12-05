# Plan MAN-UX-SEM-097 — normalizar contenedores introductorios

## Fase 1 — Auditoría y respaldo
- Confirmar que los dos elementos section carecen de heading propio y son wrappers genéricos.
- Respaldos exactos: M10 blob `b8ab67a707390d746a98ff8184701ea6b9f08b11`; M11 blob `fd7af99cff8a2b56e9e419f5ad950e29017169e9`.
- Estado: completada.

## Fase 2 — Corrección
- En M10 y M11 sustituir únicamente el nombre de las etiquetas de los dos wrappers introductorios: section→div y /section→/div.
- Mantener `class="text-block"` y todos los hijos.

## Fase 3 — Validación
- Diff limitado a cuatro sustituciones.
- Nu HTML Checker confirma desaparición de ambos warnings.
- Comparar estilos, estructura y contenido; repetir QA Chromium.


## Revalidación (2026-12-04)
- Se verifica HEAD tras MAN-UX-HTML-096. M10 sin cambios; M11 incluye el cierre div sobrante ya retirado.
- Respaldo M11 para esta subfase: `300bc8921f66a7a0ceb6c0bb32c954e1bd7780c0`. Se mantiene la modificación exclusiva de las etiquetas section/div.


## Implementación aplicada (2026-12-04)
- Sustituidas solo las etiquetas section/div de los wrappers introductorios en M10 y M11; clases, texto y contenido interno intactos.
- Comparación inversa limitada a cuatro nombres de etiqueta. QA pendiente.


## Cierre (2026-12-04)
- Se sustituyen los wrappers genéricos section por div en M10/M11; texto, clase y contenido descendiente intactos.
- Nu 47434486639: 0 errores/0 warnings. QA 47434486806: navegación 200/200, responsive 84/84 sin incidencias, axe 0 violaciones/0 fatales. Pages 47434485175 SUCCESS.
- MAN-UX-SEM-097 COMPLETADA.
