# Tareas activas — continuación 17

Repositorio: `infogpstech/Manual`
Rama de trabajo: `redesign/manual-ux-2026-11-30`
Rama base protegida: `main` (NO MODIFICAR).

## MAN-UX114/117 — inspección visual comparativa M1–M10
- Estado: COMPLETADA — cierre visual M1–M10 registrado el 2026-12-03.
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


### Resultado MAN-UX114/117-AXE-TABLE-CONTRAST
- Subtarea completada con run 47109886548 SUCCESS.
- M8 18 celdas y M10 10 celdas verificadas por contraste computado a 390/1366 px; ratio mínimo 13.57:1.
- No hay violaciones axe. Los incomplete de M8/M10 móvil no se eliminan del informe: se documenta que axe no puede resolver el fondo en las celdas recortadas, mientras el cálculo explícito confirma el contraste.
- M7 conserva cuatro iframes cross-origin con title; requieren revisión del contenido externo fuera del alcance del origen.
- MAN-UX114/117 global continúa abierta para cierre de inspección visual de M1–M10.


### Hallazgo visual confirmado en tablas móviles M8/M10
- Las capturas de producción Chromium 47109886548 muestran scroll horizontal correcto, pero sin pista visual para indicar al usuario que puede deslizar.
- Se inicia ajuste de UX: pista textual bajo ambas tablas, visible solo en móvil, replicada en mockups.
- QA comprobará visibilidad en 390 px y ocultamiento en 1366 px. No se altera el patrón accesible ni el contenido.


### Cierre de ajuste de tablas M8/M10
- MAN-UX114/117-TABLE-SCROLL-HINT completada con run 47111390734 SUCCESS (67/67; 0 incidencias).
- Se inspeccionaron capturas M8/M10 móvil y escritorio: pista visible en móvil y oculta en escritorio, sin superposiciones.
- Se conserva la revisión visual global de M1–M10; los incomplete axe de M7/M8/M10 siguen documentados con su análisis.


### Cierre MAN-UX114/117 — inspección visual comparativa M1–M10 — 2026-12-03
- Estado: COMPLETADA; no se detectaron defectos de composición que justifiquen cambios en HTML/CSS/JS.
- HEAD revisado: 98eba40cfd1dc2fcd06c37430ee015c5dee11f51; QA Chromium run 47111390734, artefacto 15722008638.
- Se revisaron las capturas de mockups M1–M10 y páginas productivas M1–M10 en 390 y 1366 px; se usaron hojas de contacto del conjunto y aperturas individuales para validar composición, imágenes, tablas, avisos, tarjetas y legibilidad.
- QA: responsive 67/67 PASS; navegación/teclado 105/105 PASS; axe sin violaciones; Pages run 47111388237 SUCCESS. Las páginas productivas no presentan imágenes rotas, alt ausentes, overflow horizontal ni errores JS/locales.
- Los títulos permanecen alineados a la izquierda; las imágenes acompañan su contexto; las tarjetas y avisos no muestran solapamientos; las tablas M8/M10 conservan scroll y pista móvil.
- La aparente estrechez de M2–M5 en la vista previa se descartó como falso positivo: las capturas son 1366 px y sus contenedores CSS alcanzan 1120 px.
- Hallazgo de seguimiento no bloqueante: cuatro reproductores externos de M7 aparecen como superficies negras en el artefacto Chromium. Los iframes tienen título, pero su contenido cross-origin no puede validarse desde axe. Se añade comprobación de reproducción a Pruebas_Beta_Manual.md.
- Sin cambios funcionales ni de contenido. La revisión visual global queda cerrada; Beta real sigue siendo posterior al despliegue y no bloquea la siguiente tarea.
