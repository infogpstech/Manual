# Tareas activas — continuación 17

Repositorio: `infogpstech/Manual`
Rama de trabajo: `redesign/manual-ux-2026-11-30`
Rama base protegida: `main` (NO MODIFICAR).

## MAN-UX114/117 — inspección visual comparativa M1–M10
- Estado: EN CURSO.
- Dependencias: MAN-UX110/111 M3, MAN-UX114/117 M8 tabla, MAN-UX-AUD-128 M5 figura y MAN-UX-AUD-039 presentaciones completadas con Chromium.
- Objetivo: revisar las capturas Chromium de mockups y páginas productivas M1–M10 en 390 y 1366 px; comprobar correspondencia de imágenes/texto, alineación de encabezados, párrafos, tarjetas, tablas, avisos, legibilidad y ausencia de superposiciones/overflow.
- Evidencia base: QA run 47108360094, artefacto 15719253558 (67 ejecuciones, 0 fallos); axe run integrado SUCCESS; navegación/teclado SUCCESS; Pages run 47108357506 SUCCESS.
- Revisar visualmente artefactos; los PASS automáticos no sustituyen la inspección visual.
- Corregir solo hallazgos confirmados, con respaldo de blobs y QA Chromium.
- Beta con usuarios posterior al despliegue, no bloqueante.
- MAN-UX-AUD-040 se clasifica como SUPERSEDED: el M1 actual no contiene el glosario descrito en la auditoría histórica. No reintroducirlo sin fuente aprobada.


### Resultado de inspección global Chromium — run 47108360094
- Responsive 67/67 PASS; páginas M1–M10 y mockups inspeccionados en vistas móviles y de escritorio mediante capturas del artefacto.
- No se observan imágenes rotas, desbordamientos horizontales ni superposiciones generales en el conjunto revisado.
- axe: 0 violaciones; M7 incomplete por 4 iframes externos con title; M8/M10 móvil incomplete en color-contrast por recorte horizontal de las celdas.
- Siguiente actividad: verificación explícita de contraste de tablas M8/M10 mediante estilos computados, sin quitar su scroll accesible.
