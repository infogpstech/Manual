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


### Cierre MAN-UX-AUD-039 — 2026-12-03
- Estado: COMPLETADA.
- Commit de QA: 2de67d0895698333006003a573df17a57d08ffe1.
- Chromium run 47108360094 SUCCESS: 67 ejecuciones, 0 incidencias; axe-core SUCCESS; navegación/teclado SUCCESS.
- Pages build/deploy run 47108357506 SUCCESS.
- Capacitación: 11/11 imágenes cargadas en 390/1366; Plantilla: 2/2. En ambas páginas: 0 imágenes rotas, 0 alt ausentes, sin overflow.
- Artefacto 15719253558 y capturas móviles/escritorio inspeccionados. No se modificaron las rutas porque ya eran correctas.
- Beta post-despliegue queda como seguimiento no bloqueante.
