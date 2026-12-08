# Checkpoint único — ejecución del plan general de implementación

## MAN-CP-PLAN-MANUAL-WEB-IMAGENES-M2-001 — 2026-12-08

- **Estado:** M1 y M2 revisados en la fase de imágenes; M1 incluye corrección de proporción de iconos y M2 queda documentado sin cambios productivos.
- **Plan rector:** `documentos/gestion/Plan_general_implementacion_manual_web.md`.
- **Rama:** `redesign/manual-ux-2026-11-30`.
- **HEAD anterior:** `1d13d3447d37b7de163e5f11d9fd99b3918f5503`.
- **Migración textual:** contenido trazable y publicable integrado. Los bloqueos OEM/firmware/privacidad permanecen registrados y no se convierten en instrucciones universales.
- **M1:** dos iconos de aviso verificados; proporción preservada con ancho 34 px y altura automática. Fuente PDF páginas 5–8 no permite cotejo de figuras por PNG marcadores.
- **M2:** 36 elementos `img`, 33 rutas únicas, todas existentes. Cotejadas las páginas fuente 9–13 y las imágenes de periféricos. Los recortes front/rear del compuesto de modelos son intencionales. Sin QR/YouTube. Test Chromium focalizado M2 PASS.
- **Pendiente M2:** validar las ubicaciones de micrófono frente a airbags por vehículo y cerrar política de privacidad/consentimiento de audio.
- **Incidencia M3:** el test Chromium de orden/composición de imágenes de baterías M3 falla en el workflow actual; revisar durante la etapa M3, no modificar antes de esa revisión.
- **Siguiente paso:** verificar imágenes de M3 contra sus fuentes, incluyendo el orden de baterías y cualquier QR presente. Si un QR conduce a YouTube, validarlo e insertar el reproductor integrado en el módulo.
- **Commits:** checkpoint actualizado en cada commit de la rama.
- **Rama protegida `main`:** sin modificaciones.
