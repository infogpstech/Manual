# Tareas activas — continuación 23

Repositorio: infogpstech/Manual  
Rama de trabajo: redesign/manual-ux-2026-11-30  
Rama base protegida: main (NO MODIFICAR).

## Cierres QA — 2026-12-03
- MAN-UX-IMG-LOCK-001 y MAN-UX-PARTV-IMG-006C: COMPLETADAS; M7 lock/unlock, Sleep Mode y testigo de motor visibles en 390/1366.
- MAN-UX-WARN-CLASS-002: COMPLETADA; 17 cuadros (13 advertencias, 4 notas), iconos correctos.
- MAN-UX-DOC-CONTROL-001: COMPLETADA; M10 §10.5 cuatro registros/dos columnas; M1 sin tabla histórica.
- MAN-UX-RECEPTION-012: responsive/teclado PASS; lector de pantalla trasladado a Beta post-despliegue, no bloquea.
- MAN-UX-INDICATORS-001: COMPLETADA CON LIMITACIÓN; no existe fuente EPC dedicada, no se inventa ni se equipara con Check Engine.
- Chromium run 47121400697: responsive 67/67 PASS; navigation 110/110 PASS; Pages 47121400273 SUCCESS; axe 0 violaciones/0 fatales, REVIEW por tres incomplete (M7 iframes, tablas M8/M10).

## MAN-UX-RECEPTION-IMG-009F — legibilidad móvil del formulario de recepción
- Estado: COMPLETADA. Chromium run 47125309976: navigation 115/115 PASS; responsive 67/67 PASS; axe 0 violaciones/0 hallazgos críticos/serios, estado REVIEW por 3 incomplete (M7 iframes, M8/M10 tablas).
- Fuente: assets/images/m3_formato_orden_trabajo_recepcion.webp, 1200×1031 px.
- En viewport 390 px se renderiza a 308×265 px; los campos pequeños son difíciles de leer en la vista previa.
- Respaldo exacto M3: blob 346443f3b66d5a981fe65b30f7b9004f885bc64a.
- Corrección propuesta: añadir enlace accesible «Ver formulario ampliado» que abra el WebP original en una pestaña nueva; conservar la vista previa y el recurso sin edición/redibujo.
- Aceptación: enlace visible y teclado accesible; href al asset original; popup carga HTTP 200; M3 390/1366 sin overflow ni errores; no cambiar texto técnico ni formulario.

## Pruebas Beta no bloqueantes
- M3: lector de pantalla para recepción y discrepancias.
- M7: cuatro reproductores externos.
- M8/M10: tablas con teclado/lector de pantalla y asociación de encabezados.


### Implementación MAN-UX-RECEPTION-IMG-009F — 2026-12-03
- Se conserva la vista previa del formulario y se añade debajo el enlace «Ver formulario ampliado» al WebP original.
- El enlace usa target=_blank, rel=noopener noreferrer y aria-label descriptivo; no se edita ni redibuja el formulario.
- Respaldo M3 previo: blob 346443f3b66d5a981fe65b30f7b9004f885bc64a. Respaldo de navigation-manual.cjs: blob af219ab22cced139d88d802169071763f5f5b032.
- Se agrega prueba Playwright para visibilidad, atributos accesibles/seguros, popup y dimensiones originales 1200×1031; ejecución pendiente.


### Hallazgo axe y corrección — 2026-12-03
- Navigation run 47123754804: 115/115 PASS; responsive run: 67/67 PASS.
- axe-core: FAIL por 2 hallazgos serios `label-content-name-mismatch`, ambos en M3 (390 y 1366 px). La causa es el aria-label del enlace «Ver formulario ampliado», cuyo texto accesible no contiene el texto visible.
- Corrección mínima: retirar aria-label redundante y conservar el texto visible como nombre accesible nativo; ajustar test para verificar texto visible y que cualquier aria-label (si existiera) lo contenga.
- Respaldo M3: blob 85a70a233bb11c0ed68ca42606d6e1a406c7288c. Respaldo navigation script: blob df14e15148b60b40c1a4941fb41369f695b1f9d9.


### Corrección de nombre accesible — 2026-12-03
- Se elimina aria-label redundante del enlace «Ver formulario ampliado»; el texto visible queda como nombre accesible nativo.
- La prueba ahora verifica visibilidad real (display/visibility/opacity/width/height), texto visible, foco nativo y que cualquier aria-label futuro incluya el texto visible.
- Backups previos: M3 blob 85a70a233bb11c0ed68ca42606d6e1a406c7288c; script blob df14e15148b60b40c1a4941fb41369f695b1f9d9.
- QA axe/Chromium pendiente.


### Cierre MAN-UX-RECEPTION-IMG-009F — 2026-12-03
- Enlace «Ver formulario ampliado» visible bajo la vista previa, con texto como nombre accesible nativo; target=_blank y rel=noopener noreferrer.
- Navigation run 47125309976: 115/115 PASS; el popup abre el WebP original, content-type image/webp y dimensiones naturales 1200×1031.
- Responsive run: 67/67 PASS en 360/390/768/1366; 0 imágenes rotas, alt ausentes, overflow, errores JS o consola.
- axe-core: 0 violaciones y 0 hallazgos críticos/serios; estado REVIEW por tres elementos incomplete ajenos al enlace (iframes M7, tablas M8/M10), trasladados a Beta manual post-despliegue.
- Pages run 47125307949 SUCCESS. Tarea COMPLETADA.


## QA adicional M3/M5 — 2026-12-03
- MAN-UX-RECEPTION-IMG-009C: COMPLETADA; procedimiento de recepción e identificación del vehículo visibles en contexto, M3 390/1366.
- MAN-UX-RECEPTION-IMG-009E: COMPLETADA; imágenes de llave/encendido/testigos y controles de arranque visibles en su secuencia, M3 390/1366.
- MAN-UX-IMG-MATRIX-004D: COMPLETADA; infografía de inspección visual interna aparece después del protocolo y antes de la sección siguiente.
- MAN-UX-RECEPTION-IMG-009D: QA responsive completado; queda pendiente cotejar la correspondencia de image23/image25 y collages 27–30 contra sus fuentes antes de cerrar el subtema.
- MAN-UX-TOOLS-IMG-001: QA responsive M5 completado; herramientas y multímetro cargan en sus contextos. Permanecen pendientes el cotejo de relay image8 frente a M7 y la trazabilidad/licencia del asset de multímetro.
- Chromium run 47125309976: 67/67 responsive PASS; 0 imágenes rotas, alt ausentes, overflow o errores JS/consola. imageContext revisado en M3 y M5.
- Siguiente tarea: MAN-UX-TOOLS-IMG-001, auditoría de origen/licencia y correspondencia del relé; conservar los recursos actuales hasta verificar fuentes.
