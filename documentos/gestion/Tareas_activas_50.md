# Registro de tareas activas — continuación 50

## MAN-QA-VISUAL-FUNCIONAL-002 — auditoría visual comparativa por módulos
- **Rama:** redesign/manual-ux-2026-11-30.
- **Fase:** auditoría observacional y comparación visual renderizada; no modificar ni corregir código, contenido, estilos, imágenes o estructura.
- **Auditoría única:** documentos/gestion/Auditoria_QA_Visual_Funcional_2026-12-07.md.
- **Normas:** documentos/gestion/NORMAS_DESARROLLO.md y documentos/gestion/Normas_repositorio.md.

### Estado
- **M1–M11: CERRADOS** mediante QA-VIS-055, 070, 072, 073, 074, 075, 076, 077, 078, 079 y 080.
- **M12: CERRADO** mediante QA-VIS-088. Auditoría M1–M12 completada en fase observacional.

### Fuentes y alcance M12
- **Web:** modulos/modulo12.html.
- **Word:** documentos/fuentes/Dashcam_JC371_Manual_v2.docx.
- **PDF:** documentos/fuentes/Dashcam_JC371_Manual_v2.pdf.
- **Alcance:** introducción y componentes, descripción de funciones, accesorios, avisos, preparación, diagramas, instalación, cámaras adicionales, accesorios, pruebas de alimentación/GNSS/comunicación/cámaras, funciones básicas y registro de orden de trabajo.
- **Tamaño inicial:** 19 acordeones y 29 imágenes HTML identificadas.
- **Viewports:** 360, 390, 768 y 1366 px; expandir los 19 acordeones.

### Cierre M12 — QA-VIS-088 (2026-12-07)
- Se renderizaron Dashcam_JC371_Manual_v2.pdf (15 páginas) y Dashcam_JC371_Manual_v2.docx (16 páginas convertidas con LibreOffice).
- Se compararon visualmente las fuentes con `modulos/modulo12.html` en 360, 390, 768 y 1366 px; se expandieron los 19 acordeones.
- Resultado web: 29 referencias de imagen, 28 archivos WebP únicos, 0 imágenes rotas, 0 alt ausentes/vacíos, 0 overflow horizontal, 0 errores JavaScript/consola y 0 solicitudes fallidas.
- Hallazgos registrados en la auditoría única: QA-VIS-081–087 (agrupación/jerarquía, colores LED, numeración duplicada, disposición de fotografías, duplicación/escala de figura celular, encabezado 4.7 desplazado y solapamiento sticky).
- QA-VIS-088 cierra el cotejo observacional de M12. No se modificó contenido productivo. Los hallazgos quedan para fase posterior con autorización expresa.
- El auxiliar `scripts/qa/visual-m12.cjs` tenía prefijo de captura `m11-`; se corrigió a `m12-` sin alterar la URL ni la lógica de captura. El primer artefacto se conserva como evidencia histórica.

### Restricciones
- No inventar especificaciones eléctricas, compatibilidades ni funciones que no aparezcan en el manual JC371.
- No modificar contenido productivo durante auditoría observacional. Las correcciones de QA-VIS-081–087 requieren autorización expresa en una fase separada.
- No modificar main.
- **Adenda de evidencia:** auxiliar corregido y reejecutado; run 47948110709 SUCCESS, cuatro capturas M12, cero fallos, artifact 16116703377 (SHA-256 43b9ffb68e5672e690fac6a5cd4d4a3918e83d4f2b1931bae10734bcad12e2b1).
- Se registró QA-VIS-089 por colisiones históricas de IDs y se definieron alias de desambiguación sin reescribir registros previos.

