# Tareas activas — continuación 16

Repositorio: `infogpstech/Manual`
Rama de trabajo: `redesign/manual-ux-2026-11-30`
Rama base protegida: `main` (NO MODIFICAR).

## MAN-UX-AUD-039 — validación visual de imágenes en páginas de presentación
- Estado: QA Chromium ampliado; ejecución pendiente.
- HEAD base: b212d4235b010193bb72d89ed4d2509634afdebf.
- La corrección de rutas ya está presente: Capacitación contiene 11 referencias `../assets/images/`; Plantilla contiene 2. No reescribir rutas correctas.
- Respaldos exactos: script `dad535b12b4672b8d88db9e277ce090eee09a886`; Capacitación `1cfc54dba8a151dafc42237e0279484eb144a57b`; Plantilla `8bfaaee751c63066388a1f4360122c6e18380478`.
- Implementación QA: cuatro ejecuciones Chromium para ambas páginas en 390×844 y 1366×900; verificar HTTP 200, 11/2 imágenes esperadas, carga real, alt no vacío, ausencia de overflow y capturas.
- No modificar contenido ni diseño de las presentaciones salvo que QA muestre una incidencia real.
- Beta posterior al despliegue es seguimiento no bloqueante.
- Siguiente después del cierre: MAN-UX-AUD-040, revisión del glosario M1 contra fuente legible antes de tocar definiciones o términos.
