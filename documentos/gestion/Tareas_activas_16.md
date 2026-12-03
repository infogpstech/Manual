# Tareas activas — continuación 16

## MAN-UX114/117-M8-TABLE-01 — legibilidad responsive de tabla de fallas
- Fecha: 2026-12-03.
- Estado: AUDITORÍA COMPLETADA; IMPLEMENTACIÓN EN CURSO.
- Rama: `redesign/manual-ux-2026-11-30`.
- Archivo: `modulos/modulo8.html`, sección 8.1.2 «Fallas comunes».
- Hallazgo: la tabla de dos columnas contiene textos extensos y no está envuelta en el patrón desplazable compartido. En captura Chromium a 390 px, las columnas quedan excesivamente estrechas.
- Referencia existente: M10 10.5 ya usa `.table-scroll.table-scroll--wide`, `role=region`, `aria-label` y `tabindex=0`. CSS centralizado define `overflow-x:auto` y ancho mínimo de 520 px.
- Implementación: aplicar el mismo wrapper accesible a la tabla M8; no cambiar encabezados, filas, orden ni texto.
- QA: ampliar `scripts/qa/visual-manual.cjs` para validar M8/M10 en 390/1366 px: wrapper, etiqueta, foco por teclado, scroll interno cuando corresponda y ausencia de overflow horizontal de página.
- Respaldo exacto de M8 y script: pendiente de crear antes de editar.
- No modificar contenido técnico ni procedimientos.
- Beta post-despliegue está registrada en `Pruebas_Beta_Manual.md` y no bloquea.
- Siguiente: respaldo, implementación, Code Review, QA Chromium y Pages.
