# Auditoría — MAN-UX-RECEPTION-IMG-009E: idempotencia de recursos WMF/EMF
Fecha: 2026-12-03
Rama: redesign/manual-ux-2026-11-30
HEAD auditado: e87bd1a10cb19d556a829c37e170e90666966676

## Hallazgo
El integrador busca un grid HTML exacto y una ancla que dependía de una estructura antigua de M3. El módulo actual presenta las imágenes dentro de figuras asociadas a los pasos de encendido y transmisión. La reinserción generaría duplicados o fallaría por ancla ausente.

## Evidencia
- M3 actual: blob e445333b34cfc45a1f748b9c9d60444e18684ef9.
- `m3_giro_llave_y_testigos.webp`: blob 9f894faf0736f8d1a72ff75387963039638d8d37.
- `m3_cambio_manual_velocidades.webp`: blob 66da4b84af7968820a68794ead1dff47f32a3875.
- Ambas imágenes ya aparecen en figuras de los pasos correspondientes, con alt descriptivo.
- La tarea 009E ya tenía cierre histórico en commit 48af679c1223a6dda15f52b7ead14c3d9a0eeb35 y Actions 46795675689 SUCCESS.

## Corrección
- El script se convierte en auditor idempotente: valida hashes de las fuentes WMF/EMF, WebP existente y legible, referencia única, alt no vacío, ubicación en figure e IDs únicos.
- No convierte, escribe, inserta ni crea commits funcionales; conserva la estructura contextual de M3.
- Respaldo del script: blob 034debf0fdc7944fa39f164e1a7047c3044cdba3.
- Se agrega el script a on.push.paths y py_compile del workflow.
- Code Review estático preliminar; py_compile y Actions pendientes.

