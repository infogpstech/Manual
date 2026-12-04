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
