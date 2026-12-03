# Tareas activas — continuación 20

Repositorio: `infogpstech/Manual`  
Rama de trabajo: `redesign/manual-ux-2026-11-30`  
Rama base protegida: `main` (NO MODIFICAR).

## Cierres QA — 2026-12-03

### MAN-UX-PRESABERES-002
- Estado: COMPLETADA.
- M1 conserva los cuatro apartados 1.1.1–1.1.4 en orden, con IDs únicos y material suplementario intacto.
- Chromium run 47111390734: HTTP 200 a 390/1366; sin overflow, imágenes rotas, alt ausentes ni errores JS/consola/locales.

### MAN-UX-TOOLS-MULTIMETER-001
- Estado: COMPLETADA.
- SVG original `m5_multimetro_digital.svg` visible en M5, con alt y nota referencial; la foto image13 con marca de agua se excluye.
- Chromium run 47111390734: M5 390/1366 PASS; sin imágenes rotas, alt ausentes, overflow ni errores.

### MAN-UX-IMG-HEIGHT-002
- Estado: COMPLETADA.
- 20 escenarios productivos M1–M10 × 390/1366: cero desviaciones de 260 px para figuras, 34×34 px para warning icons y 24 px para remote icons.

### MAN-UX-RECEPTION-012
- Estado: QA responsive y teclado PASS; lector de pantalla pendiente.
- Chromium run 47111390734: M3 390/1366 HTTP 200; sin overflow, imágenes rotas, alt ausentes ni errores.

## MAN-UX-IMG-FLOW-003 — revisión semántica individual de imágenes
- Estado: EN CURSO; sin cambios de código.
- Evidencia: run 47111390734, artefacto 15722008638; 120 registros de contexto de imagen en producción M1–M10 a 390 px.
- Reglas observadas: figuras hijas de `.text-block` únicamente; floats solo entre párrafos hermanos y sin captions adyacentes; horizontales/desconocidas/sin contexto permanecen en bloque; secuencias consecutivas agrupadas.
- Primera comprobación: cero gaps negativos en el reporte y sin solapamientos generales en capturas M1–M10.
- Siguiente: inspeccionar cada relación fuente→figura→texto y revisar excepciones (figuras directas de panel, secuencias, captions, avisos y diagramas anchos); documentar solo hallazgos reproducibles.
- No modificar `assets/js/image-layout.js` ni CSS hasta que se confirme una incidencia concreta.

## Seguimientos no bloqueantes
- MAN-UX-RECEPTION-012: ejecutar lector de pantalla cuando exista el entorno de prueba; no detiene tareas independientes.
- M7: probar reproducción de los cuatro iframes externos según `Pruebas_Beta_Manual.md` después del despliegue.
- MAN-UX-SAFETY-011/P0: permanece bloqueada por documentación OEM y aprobación técnica; no bloquea el trabajo UX/editorial seguro.
